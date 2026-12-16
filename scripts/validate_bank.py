"""Validate schema, quotas, duplicates and actual local source references; no dependencies.

Similarity is a lexical screening aid, never a claim of semantic or pedagogical review.
"""
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path
import argparse
import hashlib
import json
import re
import unicodedata

BASE=Path(__file__).resolve().parents[1]
TARGETS={'format':{'mcq_single':450,'mcq_multi':150,'short_answer':220,'essay_case':180},
         'category':{'knowledge':300,'lab_practical':250,'scenario':220,'comparison':130,'calculation_metrics':100},
         'difficulty':{'easy':300,'medium':450,'hard':250}}

def normalized(text):
    text=unicodedata.normalize('NFKC',text).casefold()
    return re.sub(r'\s+',' ',re.sub(r'[^\w\s]',' ',text)).strip()

def schema_check(value,schema,path='question'):
    errors=[];types=schema.get('type')
    def matches(t):return {'object':isinstance(value,dict),'array':isinstance(value,list),'string':isinstance(value,str),'integer':type(value)==int,'number':type(value) in {int,float},'null':value is None,'boolean':type(value)==bool}[t]
    if types and not any(matches(t) for t in ([types] if isinstance(types,str) else types)):return [f'{path}: type']
    if 'enum' in schema and value not in schema['enum']:errors.append(f'{path}: enum')
    if isinstance(value,str):
        if len(value)<schema.get('minLength',0):errors.append(f'{path}: minLength')
        if 'pattern' in schema and not re.search(schema['pattern'],value):errors.append(f'{path}: pattern')
    if type(value) in {int,float}:
        if not schema.get('minimum',float('-inf'))<=value<=schema.get('maximum',float('inf')):errors.append(f'{path}: number range')
    if isinstance(value,dict):
        for key in schema.get('required',[]):
            if key not in value:errors.append(f'{path}: missing {key}')
        for key,spec in schema.get('properties',{}).items():
            if key in value:errors+=schema_check(value[key],spec,path+'.'+key)
    if isinstance(value,list):
        if not schema.get('minItems',0)<=len(value)<=schema.get('maxItems',float('inf')):errors.append(f'{path}: item count')
        for i,item in enumerate(value):errors+=schema_check(item,schema.get('items',{}),f'{path}[{i}]')
    for rule in schema.get('allOf',[]):
        if not schema_check(value,rule['if'],path):errors+=schema_check(value,rule['then'],path)
    return errors

def validate(base=BASE, *, write=True):
    schema=json.loads((base/'questions/schema.json').read_text(encoding='utf-8'))
    sources=json.loads((base/'knowledge/sources.json').read_text(encoding='utf-8'))
    index=json.loads((base/'knowledge/index.json').read_text(encoding='utf-8'))
    bank=[];errors=[];warnings=[]
    for path in sorted((base/'questions').glob('day??.json')):
        rows=json.loads(path.read_text(encoding='utf-8'));bank+=rows
        expected=sources[int(path.stem[-2:])-1]['target']
        if len(rows)!=expected:errors.append(f'{path.name}: {len(rows)} != {expected}')
    if len(bank)!=1000:errors.append(f'Total {len(bank)} != 1000')
    ids=Counter(q.get('id') for q in bank)
    for id,count in ids.items():
        if count!=1:errors.append(f'Duplicate id: {id}')
    texts=defaultdict(list);pdfpages={d['slide']:d['pages'] for d in sources};kb_cache={};ref_count=0
    for q in bank:
        id=q.get('id','?');errors += [id+': '+e for e in schema_check(q,schema)]
        texts[normalized(q['question'])].append(id)
        if q['phase']!=('GD1' if q['day']<=15 else 'GD2-T2'):errors.append(id+': phase mismatch')
        if q['options'] is not None:
            keys=[o['key'] for o in q['options']];options_text=[normalized(o['text']) for o in q['options']]
            if len(set(keys))!=4 or len(set(options_text))!=4:errors.append(id+': duplicate option')
            answers=q['correct_answers']
            if len(set(answers))!=len(answers) or not set(answers)<=set(keys):errors.append(id+': invalid correct_answers')
            if q['format']=='mcq_single' and len(answers)!=1:errors.append(id+': expected single answer')
            if q['format']=='mcq_multi' and not 2<=len(answers)<4:errors.append(id+': expected 2–3 correct options')
            if q['format']=='mcq_single':
                correct=next(o for o in q['options'] if o['key'] in answers)
                lengths=[len(o['text']) for o in q['options'] if o['key'] not in answers]
                if len(correct['text'])>max(lengths)*2.5:warnings.append(id+': correct option much longer; review wording')
        else:
            rubric=q['rubric']
            if not rubric or abs(sum(p['weight'] for p in rubric['key_points'])-1)>1e-9:errors.append(id+': rubric weights must total 1')
        for r in [q['references']]+q['references'].get('additional',[]):
            ref_count+=1
            kb=base/r['kb_file'];slide=base.parent/r['slide']['file'];lab=base.parent/r['lab']['repo']/r['lab']['file']
            for target in [kb,slide,lab]:
                if not target.is_file():errors.append(id+': missing source '+str(target))
            if kb.is_file():
                if kb not in kb_cache:kb_cache[kb]=kb.read_text(encoding='utf-8')
                if '{#'+r['kb_anchor']+'}' not in kb_cache[kb]:errors.append(id+': missing KB anchor '+r['kb_anchor'])
            if r['slide']['file'] not in pdfpages:errors.append(id+': unregistered PDF')
            elif any(type(p)!=int or not 1<=p<=pdfpages[r['slide']['file']] for p in r['slide']['pages']):errors.append(id+': invalid PDF page')
            if r['lab']['repo']!=sources[q['day']-1]['repo']:errors.append(id+': wrong lab mapping')
    for text,group in texts.items():
        if len(group)>1:errors.append('Duplicate question: '+', '.join(group))
    # Screen same-format questions globally, including different days. This is
    # lexical screening; it is not proof of semantic uniqueness.
    near=[]
    buckets=defaultdict(list)
    norm={q['id']:normalized(q['question']) for q in bank}
    for q in bank:buckets[q['format']].append(q)
    for rows in buckets.values():
        for i,a in enumerate(rows):
            for b in rows[i+1:]:
                ta=norm[a['id']];tb=norm[b['id']]
                if min(len(ta),len(tb))/max(len(ta),len(tb))<.94:continue
                matcher=SequenceMatcher(None,ta,tb,autojunk=False)
                if matcher.quick_ratio()>.94 and matcher.ratio()>.94:near.append([a['id'],b['id']])
    if near:errors.append(f'{len(near)} near-duplicate pairs require review')
    stats={'total':len(bank),'by_day':dict(sorted(Counter(q['day'] for q in bank).items())),
           'counts':{k:dict(Counter(q[k] for q in bank)) for k in TARGETS},'source_references_checked':ref_count,
           'unique_learning_units':len({q['learning_unit'] for q in bank}),'near_duplicate_pairs':near,
           'warnings':warnings,'errors':errors,'valid':not errors,
           'limits':'Structural and lexical validation only. Does not certify full pedagogical coverage or semantic correctness of every source claim.'}
    for field,target in TARGETS.items():
        if stats['counts'][field]!=target:errors.append(f'{field} counts mismatch: {stats["counts"][field]}')
    if len(index['days'])!=28:errors.append('Knowledge index must contain 28 days')
    stats['valid']=not errors
    stats['bank_sha256']=hashlib.sha256(''.join(json.dumps(q,ensure_ascii=False,sort_keys=True) for q in bank).encode('utf-8')).hexdigest()
    if write:(base/'questions/bank_stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return stats

if __name__=='__main__':
    stats=validate();print(json.dumps(stats,ensure_ascii=False,indent=2))
    raise SystemExit(0 if stats['valid'] else 1)
