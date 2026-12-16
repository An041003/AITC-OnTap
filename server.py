"""AITC offline study server. Run: python server.py. Python standard library only."""
from __future__ import annotations
from collections import Counter
from copy import deepcopy
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, unquote
import argparse
import hashlib
import json
import mimetypes
import os
import re
import secrets
import threading
import time
import webbrowser

from scripts.exam_generator import generate, grade_mcq, POINTS

BASE=Path(__file__).resolve().parent
WORKSPACE=BASE.parent
SECRET_FIELDS={'correct_answers','hint','explanation','rubric','model_answer','references'}
LOCK=threading.RLock()

def read_json(path, default=None):
    if not path.exists():return deepcopy(default)
    return json.loads(path.read_text(encoding='utf-8'))

def write_json(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.'+secrets.token_hex(4)+'.tmp')
    try:
        with tmp.open('w',encoding='utf-8',newline='\n') as f:
            json.dump(data,f,ensure_ascii=False,indent=2,allow_nan=False)
            f.flush();os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()

def utc(ts=None):
    return datetime.fromtimestamp(time.time() if ts is None else ts,timezone.utc).isoformat()

class Store:
    def __init__(self, base=BASE, workspace=WORKSPACE, submissions=None):
        self.base=base;self.workspace=workspace
        self.submissions=submissions or base/'submissions'
        self.attempts=self.submissions/'attempts';self.attempts.mkdir(parents=True,exist_ok=True)
        self.bank=[]
        for path in sorted((base/'questions').glob('day??.json')):
            self.bank.extend(read_json(path,[]))
        self.questions={q['id']:q for q in self.bank}
        self.index=read_json(base/'knowledge'/'index.json',{'days':[]})
        self.sources=read_json(base/'knowledge'/'sources.json',[])
        self.lab_allowed={f'{d["repo"]}/{f}' for d in self.sources for f in d['files']}
        self.lab_allowed={s for s in self.lab_allowed if Path(s).name.lower() not in {'agent.md','agents.md','rules.md'}}
        self.progress={}
        self.sync_progress()

    def path(self,id):
        if not re.fullmatch(r'attempt_\d{8}_\d{6}_[a-f0-9]{12}',id):raise ValueError('Mã lượt làm bài không hợp lệ.')
        return self.attempts/(id+'.json')

    def load(self,id):
        obj=read_json(self.path(id))
        if obj is None:raise FileNotFoundError('Không tìm thấy lượt làm bài.')
        return obj

    def active(self):
        marker=read_json(self.submissions/'active_exam.json',{})
        if not marker.get('id'):return None
        obj=self.load(marker['id'])
        if obj['status']!='active':return None
        if obj['deadline'] is not None and time.time()>=obj['deadline']:
            return self.submit(obj,expired=True) and None
        return obj

    def locked(self):
        a=self.active()
        return bool(a and a['mode']=='exam')

    def view(self,obj):
        result=deepcopy(obj)
        if obj['status']=='active':
            result['questions']=[{k:v for k,v in q.items() if k not in SECRET_FIELDS} for q in result['questions']]
        result['server_now']=time.time()
        return result

    def create(self,data):
        if self.active():raise ValueError('Bạn có bài đang làm. Hãy tiếp tục hoặc nộp bài trước.')
        mode=data.get('mode','study')
        if mode not in {'exam','study'}:raise ValueError('Chế độ không hợp lệ.')
        days=data.get('days')
        if days is not None and (not isinstance(days,list) or not days or any(type(d)!=int or not 1<=d<=28 for d in days)):
            raise ValueError('Danh sách ngày phải nằm trong 1–28.')
        count=data.get('count',50)
        if type(count)!=int or count not in {10,20,30,50}:raise ValueError('Số câu phải là 10, 20, 30 hoặc 50.')
        policy=data.get('multi_policy','partial')
        if policy not in {'partial','strict'}:raise ValueError('Quy tắc chấm không hợp lệ.')
        self.sync_progress()
        questions=generate(self.bank,self.progress.get('questions',{}),mode=mode,days=days,count=count,wrong_only=bool(data.get('wrong_only')))
        now=time.time();stamp=datetime.now().strftime('%Y%m%d_%H%M%S')
        id=f'attempt_{stamp}_{secrets.token_hex(6)}'
        obj={'id':id,'mode':mode,'status':'active','started_at':utc(now),'started_ts':now,'deadline':now+3600 if mode=='exam' else None,
             'questions':questions,'answers':{},'flagged':[],'current_index':0,'revision':0,'multi_policy':policy,
             'saved_at':utc(),'result':None,'revealed':[]}
        write_json(self.path(id),obj);write_json(self.submissions/'active_exam.json',{'id':id})
        return self.view(obj)

    def save(self,obj,data):
        if obj['status']!='active':return self.view(obj)
        if obj['deadline'] is not None and time.time()>=obj['deadline']:
            return self.view(self.submit(obj,expired=True))
        revision=data.get('revision',obj['revision']+1)
        if type(revision)!=int or revision<=obj['revision']:return self.view(obj)
        answers=data.get('answers',{})
        if not isinstance(answers,dict):raise ValueError('Đáp án không hợp lệ.')
        qmap={q['id']:q for q in obj['questions']}
        for id,answer in answers.items():
            if id not in qmap:raise ValueError('Câu hỏi không thuộc đề.')
            q=qmap[id]
            if q['format'].startswith('mcq'):
                valid={o['key'] for o in q['options']}
                if not isinstance(answer,list) or any(not isinstance(x,str) or x not in valid for x in answer):raise ValueError('Phương án không hợp lệ.')
                if len(answer)!=len(set(answer)) or (q['format']=='mcq_single' and len(answer)>1):raise ValueError('Số lựa chọn không hợp lệ.')
            elif not isinstance(answer,str) or len(answer)>30000:raise ValueError('Bài viết quá dài hoặc không hợp lệ.')
        flagged=data.get('flagged',obj['flagged'])
        if not isinstance(flagged,list) or any(x not in qmap for x in flagged):raise ValueError('Đánh dấu không hợp lệ.')
        index=data.get('current_index',obj['current_index'])
        if type(index)!=int or not 0<=index<len(obj['questions']):raise ValueError('Vị trí câu không hợp lệ.')
        obj['answers'].update(answers);obj.update(flagged=flagged,current_index=index,revision=revision,saved_at=utc())
        write_json(self.path(obj['id']),obj)
        return self.view(obj)

    def submit(self,obj,expired=False):
        if obj['status']!='active':return obj
        score=0;maximum=0;items=[];pending=[]
        for q in obj['questions']:
            points=POINTS[q['format']]
            if q['format'].startswith('mcq'):
                earned=grade_mcq(q,obj['answers'].get(q['id']),obj['multi_policy'])
                score+=earned;maximum+=points
                items.append({'id':q['id'],'score':earned,'max_score':points})
            else:pending.append(q['id'])
        obj.update(status='submitted',submitted_at=utc(),expired=expired)
        obj['result']={'auto_score':score,'auto_max':maximum,'subjective_max':sum(POINTS[q['format']] for q in obj['questions'] if not q['format'].startswith('mcq')),
                       'auto_items':items,'pending':pending,'graded_items':[], 'total_score':None if pending else score,
                       'max_score':sum(POINTS[q['format']] for q in obj['questions'])}
        write_json(self.path(obj['id']),obj)
        self.export_grading(obj)
        marker=read_json(self.submissions/'active_exam.json',{})
        if marker.get('id')==obj['id']:write_json(self.submissions/'active_exam.json',{})
        self.sync_progress()
        return obj

    def export_grading(self,obj):
        lines=[f'# Bài làm cần chấm: {obj["id"]}', '',f'Điểm trắc nghiệm: {obj["result"]["auto_score"]} / {obj["result"]["auto_max"]}',
               '', 'Chấm theo từng tiêu chí rubric; không coi đáp án mẫu là cách diễn đạt duy nhất. Bài bỏ trống được 0 điểm.',
               'Ghi JSON dạng {"attempt_id": "...", "grades": [{"id": "Dxx-Qxxx", "score": 0, "feedback": "..."}]} rồi nhập bằng scripts/import_grades.py.', '']
        for q in obj['questions']:
            if q['format'].startswith('mcq'):continue
            lines.extend([f'## {q["id"]} · Day {q["day"]:02d} · {POINTS[q["format"]]} điểm', '',q['question'],'', '### Bài làm',
                          obj['answers'].get(q['id'],'').strip() or '(Bỏ trống)', '', '### Đáp án tham chiếu', q['model_answer'], '', '### Rubric',
                          json.dumps(q['rubric'],ensure_ascii=False,indent=2),'','### Nguồn',json.dumps(q['references'],ensure_ascii=False,indent=2),''])
        (self.attempts/(obj['id']+'_for_grading.md')).write_text('\n'.join(lines),encoding='utf-8')

    def sync_progress(self):
        questions={};history=[]
        for p in sorted(self.attempts.glob('attempt_*.json')):
            if p.stem.endswith('_graded'):continue
            obj=read_json(p)
            if not obj or obj['status']!='submitted':continue
            result=obj['result'];grades=read_json(self.attempts/(obj['id']+'_graded.json'))
            subjective={q['id']:q for q in obj['questions'] if not q['format'].startswith('mcq')}
            graded={}
            if grades is not None:
                if grades.get('attempt_id')!=obj['id']:raise ValueError('File chấm có attempt_id không khớp.')
                for g in grades.get('grades',[]):
                    if g['id'] in graded or g['id'] not in subjective:raise ValueError('File chấm có mã câu trùng hoặc không thuộc phần tự luận.')
                    score=g.get('score');maximum=POINTS[subjective[g['id']]['format']]
                    if type(score) not in {float,int} or not 0<=score<=maximum:raise ValueError('Điểm tự luận không hợp lệ.')
                    if not isinstance(g.get('feedback'),str) or not g['feedback'].strip():raise ValueError('Thiếu nhận xét chấm.')
                    graded[g['id']]={**g,'max_score':maximum}
                result['graded_items']=list(graded.values())
                result['pending']=[id for id in subjective if id not in graded]
                result['total_score']=None if result['pending'] else result['auto_score']+sum(g['score'] for g in graded.values())
                write_json(p,obj)
            scores={g['id']:g['score']/g['max_score'] for g in result['auto_items']+result.get('graded_items',[])}
            for q in obj['questions']:
                state=questions.setdefault(q['id'],{'seen':0,'correct':0,'day':q['day']})
                state['seen']+=1;state['last_ratio']=scores.get(q['id']);state['last_at']=obj['submitted_at']
                if scores.get(q['id'],0)>=.6:state['correct']+=1
            history.append({k:obj[k] for k in ('id','mode','started_at','submitted_at','expired')} | {'count':len(obj['questions']),'result':result})
        self.progress={'questions':questions,'history':history[::-1],'updated_at':utc()}
        write_json(self.submissions/'progress.json',self.progress)

class Handler(BaseHTTPRequestHandler):
    server_version='AITC/1.0'
    def log_message(self,fmt,*args):
        print(f'{self.log_date_time_string()} {fmt % args}',flush=True)

    @property
    def store(self):return self.server.store

    def send_headers(self,status,content_type,length=None):
        self.send_response(status);self.send_header('Content-Type',content_type)
        self.send_header('X-Content-Type-Options','nosniff');self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','same-origin')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; object-src 'self'; frame-src 'self'; base-uri 'none'; frame-ancestors 'self'")
        if length is not None:self.send_header('Content-Length',str(length))

    def json(self,data,status=200):
        body=json.dumps(data,ensure_ascii=False,allow_nan=False).encode('utf-8')
        self.send_headers(status,'application/json; charset=utf-8',len(body));self.end_headers()
        if self.command!='HEAD':self.wfile.write(body)

    def error(self,error,status=400):self.json({'error':str(error)},status)

    def trusted(self,post=False):
        host=self.headers_in.get('Host','') if hasattr(self,'headers_in') else self.headers.get('Host','')
        expected={f'127.0.0.1:{self.server.server_port}',f'localhost:{self.server.server_port}'}
        if host not in expected:raise PermissionError('Host không được phép.')
        origin=self.headers.get('Origin')
        if origin is not None and origin not in {'http://'+h for h in expected}:raise PermissionError('Origin không được phép.')

    def do_HEAD(self):self.do_GET()

    def do_GET(self):
        try:
            self.trusted()
            path=unquote(urlsplit(self.path).path)
            with LOCK:
                active=self.store.active()
                locked=bool(active and active['mode']=='exam')
                if path=='/api/status':
                    self.store.sync_progress()
                    visible_progress={'questions':{},'history':[],'updated_at':utc()} if locked else self.store.progress
                    return self.json({'bank_count':len(self.store.bank),'days':self.store.index['days'],'active':self.store.view(active) if active else None,
                                      'progress':visible_progress,'server_now':time.time()})
                if path=='/api/exam/active':return self.json(self.store.view(active) if active else None)
                if path=='/api/history':
                    if locked:raise PermissionError('Lịch sử đang khóa trong lúc thi.')
                    self.store.sync_progress();return self.json(self.store.progress)
                match=re.fullmatch(r'/api/exam/(attempt_[^/]+)',path)
                if match:
                    obj=self.store.load(match[1])
                    if locked and obj['id']!=active['id']:raise PermissionError('Lịch sử chi tiết đang khóa trong lúc thi.')
                    return self.json(self.store.view(obj))
                if path.startswith('/api/knowledge'):
                    if locked:raise PermissionError('Tra cứu đang khóa trong lúc thi.')
                    if path=='/api/knowledge':
                        return self.json({'days':[{**d,'markdown':(self.store.base/'knowledge'/f'day{d["day"]:02d}.md').read_text(encoding='utf-8')} for d in self.store.index['days']],
                                          'cross_day':(self.store.base/'knowledge'/'cross_day_map.md').read_text(encoding='utf-8')})
                if path.startswith('/docs/'):
                    if locked:raise PermissionError('Tài liệu đang khóa trong lúc thi.')
                    if path.startswith('/docs/lecture/'):
                        name=path.removeprefix('/docs/lecture/')
                        if not re.fullmatch(r'Day(?:0[1-9]|1[0-9]|2[0-8])\.pdf',name):raise FileNotFoundError('PDF không hợp lệ.')
                        return self.file(self.store.workspace/'Bài giảng'/name)
                    if path.startswith('/docs/lab/'):
                        relative=path.removeprefix('/docs/lab/')
                        if relative not in self.store.lab_allowed:raise FileNotFoundError('File không nằm trong danh mục tài liệu được mở.')
                        target=(self.store.workspace/relative).resolve()
                        if not target.is_relative_to(self.store.workspace.resolve()):raise PermissionError('Đường dẫn không hợp lệ.')
                        return self.file(target,force_text=True)
                    if re.fullmatch(r'/docs/attempt/attempt_\d{8}_\d{6}_[a-f0-9]{12}_for_grading\.md',path):
                        return self.file(self.store.attempts/path.rsplit('/',1)[1],force_text=True)
                if path=='/' or path=='/index.html':return self.file(self.store.base/'app'/'index.html')
                relative=path.lstrip('/')
                target=(self.store.base/'app'/relative).resolve()
                if not target.is_relative_to((self.store.base/'app').resolve()):raise PermissionError('Đường dẫn không hợp lệ.')
                if target.suffix not in {'.css','.js','.svg','.ico'}:raise FileNotFoundError('Không tìm thấy trang.')
                return self.file(target)
        except PermissionError as e:self.error(e,403)
        except FileNotFoundError as e:self.error(e,404)
        except (ValueError,KeyError,TypeError) as e:self.error(e)
        except (BrokenPipeError,ConnectionResetError):pass

    def do_POST(self):
        try:
            self.trusted(post=True)
            length=int(self.headers.get('Content-Length','0'))
            if not 0<length<=2_000_000:raise ValueError('Kích thước yêu cầu không hợp lệ.')
            data=json.loads(self.rfile.read(length))
            if not isinstance(data,dict):raise ValueError('Nội dung JSON phải là object.')
            path=urlsplit(self.path).path
            with LOCK:
                active=self.store.active()
                if path=='/api/exam':return self.json(self.store.create(data),201)
                match=re.fullmatch(r'/api/exam/(attempt_[^/]+)/(save|submit|reveal)',path)
                if not match:raise FileNotFoundError('Không tìm thấy API.')
                id,action=match.groups();obj=self.store.load(id)
                if active and active['mode']=='exam' and id!=active['id']:
                    raise PermissionError('Bài làm khác đang khóa trong lúc thi.')
                if action=='save':return self.json(self.store.save(obj,data))
                if action=='submit':
                    if obj['status']=='active' and data:self.store.save(obj,data);obj=self.store.load(id)
                    return self.json(self.store.view(self.store.submit(obj)))
                if action=='reveal':
                    if obj['mode']!='study' or self.store.locked():raise PermissionError('Đáp án đang khóa trong lúc thi.')
                    question=next((q for q in obj['questions'] if q['id']==data.get('question_id')),None)
                    if not question:raise ValueError('Câu hỏi không thuộc đề.')
                    if question['id'] not in obj['revealed']:
                        obj['revealed'].append(question['id']);write_json(self.store.path(id),obj)
                    return self.json(question)
        except PermissionError as e:self.error(e,403)
        except FileNotFoundError as e:self.error(e,404)
        except (ValueError,KeyError,TypeError) as e:self.error(e)
        except (BrokenPipeError,ConnectionResetError):pass

    def file(self,path,force_text=False):
        if not path.is_file():raise FileNotFoundError('Không tìm thấy tài liệu.')
        size=path.stat().st_size;start=0;end=size-1;status=200
        range_header=self.headers.get('Range')
        if range_header:
            match=re.fullmatch(r'bytes=(\d*)-(\d*)',range_header)
            if not match or not any(match.groups()):return self.json({'error':'Range không hợp lệ.'},416)
            a,b=match.groups()
            if a:start=int(a);end=min(int(b) if b else end,end)
            else:start=max(0,size-int(b))
            if start>=size or start>end:return self.json({'error':'Range vượt kích thước file.'},416)
            status=206
        content_type='text/plain; charset=utf-8' if force_text else mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
        self.send_headers(status,content_type,end-start+1);self.send_header('Accept-Ranges','bytes')
        if status==206:self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
        self.end_headers()
        if self.command=='HEAD':return
        with path.open('rb') as f:
            f.seek(start);remaining=end-start+1
            while remaining:
                block=f.read(min(131072,remaining))
                if not block:break
                self.wfile.write(block);remaining-=len(block)

def serve(port=8765, submissions=None, open_browser=False):
    store=Store(submissions=submissions)
    if not store.bank:raise SystemExit('Chưa có ngân hàng câu hỏi. Chạy scripts/build_content.py trước.')
    try:server=ThreadingHTTPServer(('127.0.0.1',port),Handler)
    except OSError as error:raise SystemExit(f'Không mở được cổng {port}: {error}. Kiểm tra server đang chạy hoặc dùng --port khác.')
    server.store=store
    def expire():
        while True:
            time.sleep(1)
            with LOCK:store.active()
    threading.Thread(target=expire,daemon=True).start()
    if open_browser:threading.Timer(.4,lambda:webbrowser.open(f'http://127.0.0.1:{port}')).start()
    print(f'AITC: http://127.0.0.1:{port} · {len(store.bank)} câu · Ctrl+C để dừng',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=8765)
    parser.add_argument('--submissions',type=Path)
    parser.add_argument('--open-browser',action='store_true')
    args=parser.parse_args();serve(args.port,args.submissions,args.open_browser)
