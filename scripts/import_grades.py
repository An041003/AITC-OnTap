"""Import rubric-based grades from a JSON file, validate, then refresh local progress."""
from pathlib import Path
import argparse
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from server import Store, read_json, write_json, POINTS, LOCK

def import_grades(store,id,grades):
    obj=store.load(id)
    if obj['status']!='submitted':raise ValueError('Chỉ chấm bài đã nộp.')
    if grades.get('attempt_id')!=id:raise ValueError('attempt_id không khớp bài cần chấm.')
    expected={q['id']:POINTS[q['format']] for q in obj['questions'] if not q['format'].startswith('mcq')}
    seen=set()
    for item in grades.get('grades',[]):
        qid=item.get('id')
        if qid not in expected or qid in seen:raise ValueError('Mã câu không thuộc phần viết hoặc bị trùng.')
        seen.add(qid);score=item.get('score')
        if type(score) not in {int,float} or not 0<=score<=expected[qid]:raise ValueError(f'Điểm {qid} vượt [0, {expected[qid]}].')
        if not isinstance(item.get('feedback'),str) or not item['feedback'].strip():raise ValueError('Mỗi câu cần có nhận xét.')
    if not seen:raise ValueError('Chưa có kết quả chấm nào.')
    path=store.attempts/(id+'_graded.json')
    previous=read_json(path,{'attempt_id':id,'grades':[]})
    merged={g['id']:g for g in previous['grades']};merged.update({g['id']:g for g in grades['grades']})
    result={'attempt_id':id,'grades':list(merged.values())}
    write_json(path,result);store.sync_progress()
    return store.load(id)['result']

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--attempt',required=True);p.add_argument('--grades',type=Path,required=True)
    args=p.parse_args()
    with LOCK:result=import_grades(Store(),args.attempt,json.loads(args.grades.read_text(encoding='utf-8')))
    print(json.dumps(result,ensure_ascii=False,indent=2))
