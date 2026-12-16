"""Build the authored course bank and linked knowledge base, deterministically.

Not a language-model endpoint: content lives in content_source.py and calculation_source.py.
Questions use different tasks (identify, apply, critique, explain, design, calculate).
"""
from collections import Counter, deque
from pathlib import Path
from urllib.parse import quote
import hashlib
import json
import random
import re
import unicodedata

from content_source import BLOCKS, TITLES, FLOWS
from calculation_source import MATH

BASE=Path(__file__).resolve().parents[1]
RNG=random.Random(20261217)
LAB_CACHE={}

def dump(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def normalize(text):
    text=unicodedata.normalize('NFD',text.lower().replace('đ','d'))
    return ''.join(c for c in text if not unicodedata.combining(c))

class Flow:
    def __init__(self):self.g={};self.tracked=[]
    def edge(self,a,b,cap,cost=0,label=None):
        self.g.setdefault(a,[]);self.g.setdefault(b,[])
        fw=[b,cap,cost,len(self.g[b])];rv=[a,0,-cost,len(self.g[a])]
        self.g[a].append(fw);self.g[b].append(rv)
        if label is not None:self.tracked.append((label,fw))
    def solve(self,n):
        for _ in range(n):
            dist={k:float('inf') for k in self.g};dist['s']=0;parents={}
            todo=deque(['s']);queued={'s'}
            while todo:
                a=todo.popleft();queued.remove(a)
                for i,e in enumerate(self.g[a]):
                    b,cap,cost,_=e
                    if cap and dist[b]>dist[a]+cost:
                        dist[b]=dist[a]+cost;parents[b]=(a,i)
                        if b not in queued:todo.append(b);queued.add(b)
            if 't' not in parents:raise ValueError(f'Content allocation impossible at {_}/{n}')
            b='t'
            while b!='s':
                a,i=parents[b];e=self.g[a][i];e[1]-=1;self.g[b][e[3]][1]+=1;b=a
        return [label for label,e in self.tracked if e[1]==0]

def parse_units():
    units={}
    for day,block in BLOCKS.items():
        rows=[r.strip() for r in block.strip().splitlines() if r.strip()]
        assert len(rows)==7,(day,len(rows))
        units[day]=[]
        for i,row in enumerate(rows):
            fields=row.split('|');assert len(fields)==8,(day,i,len(fields))
            topic,pages,case,claim,reason,*wrong=fields
            units[day].append(dict(topic=topic,pages=[int(x) for x in pages.split(',')],case=case,claim=claim,reason=reason,wrong=wrong,anchor=f'unit-{i+1:02d}'))
    return units

def choose_lab(source,unit):
    cache_key=(source['day'],unit['topic'])
    if cache_key in LAB_CACHE:return LAB_CACHE[cache_key]
    repo=BASE.parent/source['repo']
    tokens=set(re.findall(r'[a-z0-9]{3,}',normalize(unit['topic'])))
    candidates=[]
    for name in source['files']:
        if not name.lower().endswith('.md') or any(x in name.lower() for x in ('agent','rule','submission','team','secret','legal','report/','scratch/')):continue
        text=(repo/name).read_text(encoding='utf-8',errors='replace')
        plain=normalize(text)
        score=sum(min(plain.count(t),4) for t in tokens)
        if name=='README.md':score+=2
        if '/guide' in name.lower():score+=1
        candidates.append((score,-len(name),name,text))
    _,_,name,text=max(candidates)
    LAB_CACHE[cache_key]=(name,text)
    return name,text

def refs(source,unit,lab):
    return {'kb_file':f'knowledge/day{source["day"]:02d}.md','kb_anchor':unit['anchor'],
            'slide':{'file':source['slide'],'pages':unit['pages']},'lab':{'repo':source['repo'],'file':lab}}

def options(truths,falsehoods):
    choices=[(t,True) for t in truths]+[(s,False) for s in falsehoods]
    RNG.shuffle(choices)
    return ([{'key':chr(65+i),'text':text} for i,(text,_) in enumerate(choices)],
            [chr(65+i) for i,(_,correct) in enumerate(choices) if correct])

def rubric(answer,method,case=False):
    return {'key_points':[{'text':answer,'weight':.45},{'text':method,'weight':.35},
                          {'text':'Nêu giả định/giới hạn và cách kiểm chứng kết luận bằng nguồn hoặc phép đo phù hợp.','weight':.2}]}

def make_concept(day,i,kind,units,source):
    u=units[day][i];other=units[day][(i+1)%7]
    lab,labtext=choose_lab(source,u)
    q={'day':day,'phase':'GD1' if day<=15 else 'GD2-T2','topic':u['topic'],'options':None,'correct_answers':None,
       'hint':f'Xác định ranh giới quyết định trong “{u["topic"]}”; phân biệt dữ kiện, kiểm soát và bằng chứng.',
       'explanation':u['claim']+' '+u['reason'],'model_answer':None,'rubric':None,
       'references':refs(source,u,lab),'tags':[u['topic'],f'day{day:02d}',kind],
       'learning_unit':f'D{day:02d}-U{i+1:02d}','task':kind}
    if kind=='define':
        q.update(format='mcq_single',category='knowledge',difficulty='easy',question=f'Một đồng nghiệp nói: “{u["wrong"][2]}”\n\nVề {u["topic"]}, nhận định nào sửa đúng cách hiểu này?')
        q['options'],q['correct_answers']=options([u['claim']],u['wrong'])
    elif kind in {'case_lab','case_scenario'}:
        q.update(format='mcq_single',category='lab_practical' if kind=='case_lab' else 'scenario',difficulty='medium',
                 question=u['case']+f'\n\nKhi xử lý tình huống này theo {u["topic"]}, hướng nào phù hợp nhất?')
        q['options'],q['correct_answers']=options([u['claim']],u['wrong'])
    elif kind=='critique':
        q.update(format='mcq_single',category='comparison',difficulty='hard',
                 question=u['case']+f'\n\nTrong bản review về {u["topic"]}, nhận định nào dưới đây cần bác bỏ vì trái với nguyên tắc của bài học?')
        q['options'],q['correct_answers']=options([u['wrong'][0]],[u['claim'],u['reason'],f'Cần đối chiếu {u["topic"]} với tình huống thực tế và evidence trước khi ra quyết định.'])
        q['explanation']=f'Nhận định “{u["wrong"][0]}” sai. '+u['claim']+' '+u['reason']
    elif kind.startswith('multi'):
        q.update(format='mcq_multi',category='comparison' if kind=='multi_compare' else 'lab_practical',difficulty='medium',
                 question=u['case']+f'\n\nChọn tất cả nhận định đúng về {u["topic"]} trong tình huống này.')
        q['options'],q['correct_answers']=options([u['claim'],u['reason']],u['wrong'][1:])
    elif kind=='explain':
        q.update(format='short_answer',category='knowledge',difficulty='easy',
                 question=f'Giải thích nguyên tắc {u["topic"]} bằng 1–3 câu. Nêu cơ chế hoặc lý do khiến “{u["wrong"][1]}” là một hiểu lầm.')
        q['model_answer']=u['claim']+' '+u['reason'];q['rubric']=rubric(u['claim'],u['reason'])
    elif kind=='method':
        q.update(format='short_answer',category='lab_practical',difficulty='medium',
                 question=u['case']+f'\n\nHãy nêu cách kiểm tra trong lab cho vấn đề {u["topic"]}: cần quan sát gì, đối chiếu nguồn nào và dấu hiệu nào đủ để xác nhận?')
        q['model_answer']=u['claim']+' '+u['reason']+f' Đối chiếu `{lab}` của lab Day{day:02d} và trang PDF '+', '.join(map(str,u['pages']))+'. Nêu dữ kiện thực cần quan sát; không tự khẳng định đã chạy.'
        q['rubric']=rubric(u['claim'],f'Chỉ ra đầu vào, output/evidence và kiểm tra phù hợp; liên hệ file lab {lab}.')
    elif kind=='design':
        q.update(format='essay_case',category='scenario',difficulty='hard',
                 question=u['case']+f'\n\nBạn chịu trách nhiệm khắc phục và ngăn tái diễn. Đề xuất phương án theo {u["topic"]}, đồng thời xét {other["topic"]}. Trình bày ranh giới trách nhiệm, cách kiểm chứng, trade-off và điều kiện dừng/điều chỉnh. Phân biệt đề xuất với số đo đã có.')
        q['model_answer']=u['claim']+' '+u['reason']+' Khi nối với '+other['topic']+': '+other['claim']+' '+other['reason']+' Cần kiểm chứng bằng evidence của lab trước khi kết luận đạt; không bịa kết quả đo.'
        q['rubric']={'key_points':[{'text':u['claim'],'weight':.35},{'text':other['claim'],'weight':.3},
                                  {'text':'Nêu kiểm soát và evidence cụ thể để kiểm chứng thành công/thất bại.','weight':.2},
                                  {'text':'Nêu trade-off, giả định còn thiếu và điều kiện dừng/điều chỉnh.','weight':.15}]}
        q['references']['additional']=[refs(source,other,choose_lab(source,other)[0])]
    else:raise ValueError(kind)
    if q['options']:
        correct=set(q['correct_answers'])
        q['explanation']+='\n\n'+'\n'.join(f'- {o["key"]}: '+('Đáp ứng yêu cầu của câu hỏi theo nguyên tắc đã giải thích.' if o['key'] in correct else f'Không đáp ứng câu hỏi. Cần phân biệt: {u["reason"]}') for o in q['options'])
    return q

def parse_math():
    result=[]
    for day,block in MATH.items():
        for i,row in enumerate(block.strip().splitlines()):
            topic,page,prompt,answer,method,*wrong=row.split('|')
            assert len(wrong)==3,(day,i)
            result.append(dict(day=day,index=i,topic=topic,pages=[int(page)],question=prompt,claim=answer,reason=method,wrong=wrong,anchor=f'calculation-{i+1:02d}'))
    assert len(result)==100,len(result)
    return result

def make_math(row,fmt,source):
    lab,_=choose_lab(source,row)
    prompt='Bài tập giả định (các số dưới đây dùng để luyện tính, không phải kết quả đo của lab).\n\n'+row['question']
    q={'day':row['day'],'phase':'GD1' if row['day']<=15 else 'GD2-T2','topic':row['topic'],'format':fmt,
       'category':'calculation_metrics','difficulty':'medium','question':prompt,'options':None,'correct_answers':None,
       'hint':'Xác định mẫu số, đơn vị và giả định trước khi thay số. Đừng nhầm số đo, ngưỡng và kết quả tính.',
       'explanation':row['reason'],'model_answer':None,'rubric':None,'references':refs(source,row,lab),
       'tags':['calculation',row['topic'],'hypothetical'],'learning_unit':f'D{row["day"]:02d}-C{row["index"]+1:02d}','task':'calculate'}
    if fmt=='mcq_single':q['options'],q['correct_answers']=options([row['claim']],row['wrong'])
    elif fmt=='mcq_multi':
        q['question']+='\n\nChọn tất cả nhận định đúng về kết quả và cách tính.'
        q['options'],q['correct_answers']=options([row['claim'],row['reason']],row['wrong'][:2])
    else:
        q['question']+='\n\n'+('Trình bày kết quả, công thức, thay số và đơn vị. Nêu một giả định khiến phép tính này chưa đủ để ra quyết định vận hành.' if fmt=='essay_case' else 'Ghi kết quả và giải thích ngắn cách tính, kèm đơn vị.')
        q['model_answer']=row['claim']+'. '+row['reason']
        q['rubric']=rubric('Kết quả: '+row['claim'],row['reason'])
    return q

def main():
    sources=json.loads((BASE/'knowledge/sources.json').read_text(encoding='utf-8'))
    units=parse_units();math_rows=parse_math();math_by_day=Counter(r['day'] for r in math_rows)
    assert set(units)==set(range(1,29))
    # Allocate math formats across days without changing the final question totals.
    shuffled=list(math_rows);RNG.shuffle(shuffled)
    fmts=['mcq_single']*50+['mcq_multi']*10+['short_answer']*25+['essay_case']*15;RNG.shuffle(fmts)
    bank={d:[] for d in range(1,29)}
    for row,fmt in zip(shuffled,fmts):bank[row['day']].append(make_math(row,fmt,sources[row['day']-1]))
    # Every authored concept has one foundational question; remaining tasks are
    # allocated by exact global quota and per-day count using min-cost flow.
    for d in range(1,29):
        for i in range(7):bank[d].append(make_concept(d,i,'define',units,sources[d-1]))
    quotas={'critique':85,'case_lab':64,'case_scenario':55,'multi_lab':95,'multi_compare':45,'explain':104,'method':91,'design':165}
    flow=Flow()
    for kind,n in quotas.items():flow.edge('s',kind,n)
    for d in range(1,29):
        need=sources[d-1]['target']-len(bank[d]);flow.edge(f'd{d}','t',need)
        for i in range(7):
            for shared in ['case','multi']:
                flow.edge(f'{shared}-{d}-{i}',f'd{d}',1)
            for kind in quotas:
                group='case' if kind.startswith('case_') else 'multi' if kind.startswith('multi_') else None
                target=f'{group}-{d}-{i}' if group else f'd{d}'
                flow.edge(kind,target,1,RNG.randrange(1000),label=(d,i,kind))
    for d,i,kind in flow.solve(sum(quotas.values())):
        bank[d].append(make_concept(d,i,kind,units,sources[d-1]))
    allq=[];index=[]
    notes={3:'Slide Day03 nói về Agent/ReAct; lab Day03 tập trung Prompt/Function Calling/Tool Design. Hai nguồn được nối theo khái niệm, không coi là cùng một giáo án.',
           4:'Slide Day04 nói về Prompt/Tool Calling; lab Day04 là ReAct Loop Agent. Giữ nguyên tên PDF và làm rõ nguồn của mỗi phần.',
           5:'Slide là Quản trị sản phẩm AI; lab T1 áp dụng UX và mức tự chủ trong prototype mô phỏng.',
           9:'Slide thiên về Multi-Agent/MCP/A2A; lab đi sâu Evaluation & Failure Analysis. Cả hai mạch được giữ trong tài liệu.',
           12:'Slide là Deployment — Đưa Agent Lên Cloud; lab AI SDLC là game Đảo Đèn Lồng. Phần thực hành phản ánh đúng repo game, không đổi thành lab cloud.',
           15:'Slide là retrospective và chọn track; lab là ứng dụng lập lịch gia đình với dữ liệu mô phỏng.',
           26:'Dùng repo K5-Track2-DAY26 đang có nội dung; không dùng thư mục K5-L3L4-Track2-DAY26 rỗng.'}
    for d in range(1,29):
        source=sources[d-1];questions=bank[d]
        RNG.shuffle(questions)
        for n,q in enumerate(questions,1):q['id']=f'D{d:02d}-Q{n:03d}'
        assert len(questions)==source['target']
        dump(BASE/'questions'/f'day{d:02d}.json',questions);allq+=questions
        page_title=TITLES[d-1];repo_url='/docs/lab/'+quote(source['repo'],safe='/')
        lecture=f'/docs/lecture/Day{d:02d}.pdf'
        lines=[f'# Day {d:02d} · {page_title}', '',f'{"Giai đoạn 1" if d<=15 else "Giai đoạn 2 · Track 2"} · {source["pages"]} trang PDF · {len(questions)} câu hỏi.',
               '', '## Tổng quan {#overview}', '',
               f'Ngày {d:02d} tập trung vào '+', '.join(u['topic'] for u in units[d])+'.',
               f'Liên kết lộ trình: '+(f'[Day {d-1:02d}](#knowledge/{d-1}) ← ' if d>1 else '')+f'Day {d:02d}'+(f' → [Day {d+1:02d}](#knowledge/{d+1})' if d<28 else '')+'.',
               '', '> Nguồn slide và lab có thể khác trọng tâm. '+notes.get(d,'Kiến thức được đối chiếu giữa bài giảng và tài liệu thực hành; các câu tính toán luôn ghi rõ dữ kiện giả định.'),
               '', 'Số trang bên dưới là trang của file PDF, không phải số slide nhỏ nằm trong ảnh chụp. Giá API, phiên bản sản phẩm và số liệu thị trường trong slide chỉ có giá trị theo thời điểm tài liệu; không dùng làm báo giá hiện tại.',
               '', '## Luồng xử lý và điểm kiểm soát {#architecture}', '', '```text', FLOWS[d], '```',
               '', 'Dùng sơ đồ này để xác định đầu vào, nơi quyết định và evidence ở đầu ra. Luồng là bản tổng hợp phục vụ ôn tập từ các mục bên dưới, không khẳng định mọi lab dùng cùng một implementation.', '']
        for i,u in enumerate(units[d]):
            lab,_=choose_lab(source,u)
            lines += [f'## {u["topic"]} {{#{u["anchor"]}}}', '',u['claim'], '',u['reason'],'',f'**Áp dụng:** {u["case"]}',
                      '', '**Các nhận định SAI cần tránh:**','']+['- '+w for w in u['wrong']]+['',
                      '**Cách kiểm tra:** Đối chiếu input, hành vi thực thi và output/evidence; tách kết quả đã đo khỏi đề xuất. Không lấy việc chạy không lỗi làm bằng chứng duy nhất về đúng nghiệp vụ.', '',
                      '**Nguồn:** '+', '.join(f'[Slide PDF p.{p}]({lecture}#page={p})' for p in u['pages'])+f' · [Lab: {lab}]({repo_url}/{quote(lab,safe="/")})','']
        lines+=['## Công thức và bài tập định lượng {#calculations}','','Các số trong mục này là dữ kiện giả định để luyện tính, không phải số đo của người học hoặc benchmark đã chạy.','']
        for row in [r for r in math_rows if r['day']==d]:
            lines += [f'### {row["topic"]} {{#{row["anchor"]}}}', '',row['question'],'',f'**Kết quả:** {row["claim"]}. {row["reason"]}',
                      '',f'[Cụm slide tham khảo p.{row["pages"][0]}]({lecture}#page={row["pages"][0]})','']
        labname,labtext=choose_lab(source,units[d][0])
        codeblocks=re.findall(r'```(?:bash|sh|powershell|text)?\n(.*?)```',labtext,re.S)
        cmds=[]
        for block in codeblocks:
            for line in block.splitlines():
                line=line.strip()
                if re.match(r'^(?:python3? |python -m |pytest |npm (?:test|run) |make (?:test|verify)|docker compose (?:ps|logs))',line) and len(line)<170 and not any(s in line.lower() for s in ('key','token','secret','password','destroy')):
                    cmds.append(line)
        cmds=list(dict.fromkeys(cmds))[:4]
        lines+=['## Lab thực hành {#lab}','','**Lab gốc:** `'+source['repo']+'`.', '',
                'Xem mục tiêu, cấu hình, checkpoint và cách tạo evidence trong tài liệu gốc. Chỉ chạy các lệnh dưới đây khi bạn muốn tái thực hành và đã kiểm điều kiện môi trường; web ôn tập không tự chạy lab.',
                '',f'[Mở README lab]({repo_url}/README.md) · [Tài liệu đối chiếu]({repo_url}/{quote(labname,safe="/")})','']
        if cmds:lines+=['```sh']+cmds+['```','']
        lines+=['**Pitfalls khi tự thực hành:**','','- Kiểm đúng môi trường, phiên bản và phạm vi input trước khi đo.',
                '- Giữ nguyên evidence cũ; nếu thực hành lại, lưu output mới ở vị trí riêng.',
                '- Phân biệt fixture/mock của đề với kết quả hệ thống thật và số đo cá nhân.',
                '- Không đưa credential hoặc dữ liệu riêng vào trace, báo cáo hay repository.','',
                '## Checklist ôn nhanh {#quick-review}','']+['- Giải thích và áp dụng: '+u['topic']+'.' for u in units[d]]+[
                '- Nêu ít nhất một failure mode và cách kiểm chứng tại ranh giới liên quan.',
                '- Tính lại các bài định lượng, nói rõ mẫu số, đơn vị và giả định.',
                '- Mở được trang slide và file lab dùng làm căn cứ cho câu trả lời.','',
                '## Tài liệu gốc {#sources}','',f'- [Bài giảng Day{d:02d}.pdf]({lecture}#page=1)',f'- [README lab]({repo_url}/README.md)',
                '- [Bản đồ toàn khóa](#knowledge/map)','']
        (BASE/'knowledge'/f'day{d:02d}.md').write_text('\n'.join(lines),encoding='utf-8')
        index.append({'day':d,'title':page_title,'phase':'GD1' if d<=15 else 'GD2-T2','pages':source['pages'],
                      'question_count':len(questions),'keywords':[u['topic'] for u in units[d]],'source_note':notes.get(d,'')})
    dump(BASE/'knowledge'/'index.json',{'days':index,'total_questions':len(allq),'total_pdf_pages':sum(s['pages'] for s in sources)})
    assert len(allq)==1000
    print('Questions',len(allq))
    for field in ['format','category','difficulty']:print(field,dict(Counter(q[field] for q in allq)))

if __name__=='__main__':main()
