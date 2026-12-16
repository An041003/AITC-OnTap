"""Integration tests against the real authored bank. Attempts live only in a temp dir."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import json
import sys
import threading
import time
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from server import Store, Handler, ThreadingHTTPServer, write_json, SECRET_FIELDS
from scripts.exam_generator import FORMATS, POINTS, generate, grade_mcq
from scripts.import_grades import import_grades
from scripts.validate_bank import validate

class Integration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=TemporaryDirectory(prefix='aitc-tests-')
        cls.store=Store(submissions=Path(cls.tmp.name))
        cls.http=ThreadingHTTPServer(('127.0.0.1',0),Handler);cls.http.store=cls.store
        cls.thread=threading.Thread(target=cls.http.serve_forever,daemon=True);cls.thread.start()
        cls.url=f'http://127.0.0.1:{cls.http.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.http.shutdown();cls.http.server_close();cls.tmp.cleanup()

    def tearDown(self):
        active=self.store.active()
        if active:self.store.submit(active)

    def request(self,path,payload=None,headers=None):
        h=headers or {};data=None if payload is None else json.dumps(payload).encode()
        if data is not None:h['Content-Type']='application/json'
        with urlopen(Request(self.url+path,data=data,headers=h),timeout=30) as response:
            return response.status,response.headers,response.read()

    def assert_status(self,code,path,payload=None,headers=None):
        with self.assertRaises(HTTPError) as e:self.request(path,payload,headers)
        self.assertEqual(code,e.exception.code)

    def test_bank_validation(self):
        stats=validate(write=False)
        self.assertTrue(stats['valid'],stats['errors']);self.assertEqual(1000,stats['total'])
        self.assertEqual([],stats['warnings'])

    def test_twenty_stratified_exams(self):
        history={};seen=set();overlaps=[];previous=set();difficulty=[]
        for seed in range(20):
            qs=generate(self.store.bank,history,seed=seed)
            self.assertEqual(50,len(qs));self.assertEqual(50,len({q['id'] for q in qs}))
            self.assertEqual(FORMATS,Counter(q['format'] for q in qs))
            days=Counter(q['day'] for q in qs)
            self.assertEqual(set(range(1,29)),set(days));self.assertLessEqual(max(days.values()),3)
            self.assertEqual(26,sum(q['day']<=15 for q in qs))
            self.assertEqual(5,len({q['category'] for q in qs}))
            diff=Counter(q['difficulty'] for q in qs);difficulty.append(dict(diff))
            self.assertTrue(12<=diff['easy']<=18, diff)
            self.assertTrue(20<=diff['medium']<=26, diff)
            self.assertTrue(9<=diff['hard']<=15, diff)
            ids={q['id'] for q in qs};overlaps.append(len(ids & previous));previous=ids;seen|=ids
            for q in qs:
                prior=history.get(q['id'],{})
                history[q['id']]={'seen':prior.get('seen',0)+1,'last_ratio':1}
        self.assertGreaterEqual(len(seen),800)
        self.assertLessEqual(len(seen),900) # format quota makes 1000 impossible in 20 exams.
        out=Path(__file__).resolve().parents[1]/'.agents'/'testing';out.mkdir(parents=True,exist_ok=True)
        (out/'sampling.json').write_text(json.dumps({'exams':20,'unique_questions':len(seen),'adjacent_overlap':overlaps,'difficulty':difficulty},indent=2),encoding='utf-8')

    def test_exam_redaction_and_document_lock(self):
        old=self.store.create({'mode':'study','days':[1],'count':10})
        self.store.submit(self.store.load(old['id']))
        _,_,raw=self.request('/api/exam',{'mode':'exam'})
        obj=json.loads(raw)
        for q in obj['questions']:self.assertFalse(SECRET_FIELDS & q.keys())
        self.assert_status(403,'/api/knowledge')
        self.assert_status(403,'/api/history')
        self.assert_status(403,f'/api/exam/{old["id"]}/submit',{})
        self.assert_status(403,f'/api/exam/{old["id"]}/save',{})
        self.assert_status(403,f'/api/exam/{old["id"]}')
        _,_,raw_status=self.request('/api/status')
        self.assertEqual([],json.loads(raw_status)['progress']['history'])
        self.assert_status(403,'/docs/lecture/Day01.pdf')
        source=self.store.sources[0];self.assert_status(403,'/docs/lab/'+source['repo']+'/README.md')
        self.assert_status(403,f'/api/exam/{obj["id"]}/reveal',{'question_id':obj['questions'][0]['id']})
        for path in ['/questions/day01.json','/submissions/active_exam.json','/.agents/AGENTS.md','/../server.py','/%2e%2e/server.py']:
            with self.assertRaises(HTTPError):self.request(path)
        _,_,raw=self.request(f'/api/exam/{obj["id"]}/submit',{})
        result=json.loads(raw)
        self.assertTrue(SECRET_FIELDS<=result['questions'][0].keys())
        self.assertEqual(15,len(result['result']['pending']))
        self.assertEqual(40,result['result']['auto_max'])
        self.assertIsNone(result['result']['total_score'])

    def test_pdf_ranges_and_sources(self):
        status,headers,body=self.request('/docs/lecture/Day01.pdf',headers={'Range':'bytes=0-99'})
        self.assertEqual(206,status);self.assertEqual(100,len(body));self.assertTrue(body.startswith(b'%PDF'))
        self.assertIn('bytes 0-99/',headers['Content-Range'])
        self.assert_status(416,'/docs/lecture/Day01.pdf',headers={'Range':'bytes=99999999999-'})
        source=self.store.sources[0]
        self.assertEqual(200,self.request('/docs/lab/'+source['repo']+'/README.md')[0])
        self.assert_status(404,'/docs/lab/'+source['repo']+'/.env')

    def test_resume_revision_and_grading_import(self):
        obj=self.store.create({'mode':'study','count':50})
        full=self.store.load(obj['id']);answers={}
        for q in full['questions']:
            answers[q['id']]=q['correct_answers'] if q['options'] else 'Bài kiểm thử tự động trong temporary directory; không phải bài người dùng.'
        self.store.save(full,{'revision':2,'answers':answers,'flagged':[full['questions'][0]['id']],'current_index':3})
        stale=self.store.save(self.store.load(obj['id']),{'revision':1,'answers':{}})
        self.assertEqual(2,stale['revision'])
        restarted=Store(submissions=self.store.submissions)
        recovered=restarted.active();self.assertEqual(answers,recovered['answers']);self.assertEqual(3,recovered['current_index'])
        submitted=restarted.submit(recovered)
        self.assertEqual(submitted['result']['auto_max'],submitted['result']['auto_score'])
        export=restarted.attempts/(obj['id']+'_for_grading.md')
        self.assertTrue(export.is_file());self.assertIn('Rubric',export.read_text(encoding='utf-8'))
        grades=[{'id':q['id'],'score':POINTS[q['format']]*.8,'feedback':'Kiểm thử cơ chế nhập điểm, không phải đánh giá học viên.'} for q in full['questions'] if not q['format'].startswith('mcq')]
        if grades:
            result=import_grades(restarted,obj['id'],{'attempt_id':obj['id'],'grades':grades})
            self.assertFalse(result['pending']);self.assertIsNotNone(result['total_score'])
            invalid={'attempt_id':obj['id'],'grades':[{**grades[0],'score':999}]}
            with self.assertRaises(ValueError):import_grades(restarted,obj['id'],invalid)

    def test_server_deadline_survives_restart(self):
        obj=self.store.create({'mode':'exam'});full=self.store.load(obj['id'])
        full['deadline']=time.time()-1;write_json(self.store.path(obj['id']),full)
        restarted=Store(submissions=self.store.submissions)
        self.assertIsNone(restarted.active());saved=restarted.load(obj['id'])
        self.assertEqual('submitted',saved['status']);self.assertTrue(saved['expired'])
        # Late writes cannot change already submitted answers.
        after=restarted.save(saved,{'revision':99,'answers':{saved['questions'][0]['id']:['A']}})
        self.assertEqual({},after['answers'])

    def test_multi_partial_and_strict(self):
        q=next(q for q in self.store.bank if q['format']=='mcq_multi')
        correct=q['correct_answers'];wrong=next(o['key'] for o in q['options'] if o['key'] not in correct)
        self.assertEqual(1.5,grade_mcq(q,correct));self.assertEqual(.75,grade_mcq(q,correct[:1]))
        self.assertEqual(0,grade_mcq(q,correct[:1],'strict'));self.assertEqual(0,grade_mcq(q,[wrong]))
        self.assertEqual(0,grade_mcq(q,[]));self.assertEqual(0,grade_mcq(q,correct+[wrong]))

    def test_origin_and_input_validation(self):
        self.assert_status(403,'/api/exam',{'mode':'study'},headers={'Origin':'https://untrusted.example'})
        self.assert_status(400,'/api/exam',{'mode':'exam','days':[1],'count':10})
        self.assert_status(400,'/api/exam',{'mode':'study','days':[]})
        self.assert_status(400,'/api/exam',{'mode':'study','count':-1})
        obj=self.store.create({'mode':'study','days':[1],'count':10})
        self.assert_status(400,f'/api/exam/{obj["id"]}/save',{'revision':1,'answers':{'not-in-exam':['A']}})

    def test_wrong_only_empty_pool(self):
        with self.assertRaises(ValueError):generate(self.store.bank,{},mode='study',wrong_only=True,count=10)

if __name__=='__main__':unittest.main(verbosity=2)
