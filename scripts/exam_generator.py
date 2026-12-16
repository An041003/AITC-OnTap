"""Local, source-independent constrained question selection. No third party modules."""
from collections import Counter, deque
import random

FORMATS = {'mcq_single':25,'mcq_multi':10,'short_answer':10,'essay_case':5}
POINTS = {'mcq_single':1.0,'mcq_multi':1.5,'short_answer':2.5,'essay_case':7.0}

def preference(q, progress, rng):
    state=progress.get(q['id'],{})
    if not state.get('seen',0):
        weight=3.0
    elif state.get('last_ratio') is not None and state['last_ratio']<.6:
        weight=2.5
    else:
        weight=.3
    # History is the primary priority; random tie breaking still provides variety.
    return int(1000/weight + min(state.get('seen',0),10)*45 + rng.random()*250)

def constrained(bank, progress, rng, quotas):
    # Min-cost flow: phase quotas -> daily slots -> question formats.
    # First slot per day carries a dominating reward, enforcing all 28 days.
    graph={}
    def edge(a,b,cap,cost,question=None):
        graph.setdefault(a,[]);graph.setdefault(b,[])
        fw=[b,cap,cost,len(graph[b]),question]
        rv=[a,0,-cost,len(graph[a]),None]
        graph[a].append(fw);graph[b].append(rv)
        return fw
    for phase,quota in [('GD1',26),('GD2-T2',24)]:
        edge('source',phase,quota,0)
    for d in range(1,29):
        phase='GD1' if d<=15 else 'GD2-T2'
        edge(phase,f'd{d}',1,-100000)
        edge(phase,f'd{d}',2,0)
    tracked=[]
    shuffled=list(bank);rng.shuffle(shuffled)
    for q in shuffled:
        bucket=q['format']+'__'+q['difficulty']
        if bucket not in quotas:continue
        e=edge(f'd{q["day"]}',bucket,1,preference(q,progress,rng),q)
        tracked.append((q,e))
    for bucket,quota in quotas.items():
        edge(bucket,'sink',quota,0)
    for _ in range(50):
        dist={n:float('inf') for n in graph};dist['source']=0
        queue=deque(['source']);queued={'source'};parent={}
        while queue:
            node=queue.popleft();queued.remove(node)
            for i,e in enumerate(graph[node]):
                nxt,cap,cost,_,_=e
                if cap>0 and dist[nxt]>dist[node]+cost:
                    dist[nxt]=dist[node]+cost;parent[nxt]=(node,i)
                    if nxt not in queued:
                        queue.append(nxt);queued.add(nxt)
        if 'sink' not in parent:
            raise ValueError('Ngân hàng chưa đủ câu để soạn đề đúng cơ cấu 50 câu.')
        node='sink'
        while node!='source':
            prev,i=parent[node];e=graph[prev][i]
            e[1]-=1;graph[node][e[3]][1]+=1;node=prev
    selected=[q for q,e in tracked if e[1]==0]
    if len({q['day'] for q in selected})!=28:
        raise ValueError('Ngân hàng chưa đáp ứng ràng buộc phủ đủ 28 ngày.')
    return selected

def generate(bank, progress=None, *, mode='exam', days=None, count=50, wrong_only=False, seed=None):
    rng=random.Random(seed);progress=progress or {}
    pool=[q for q in bank if not days or q['day'] in days]
    if wrong_only:
        pool=[q for q in pool if progress.get(q['id'],{}).get('last_ratio',1) is not None and progress.get(q['id'],{}).get('last_ratio',1)<.6]
    if not pool:
        raise ValueError('Chưa có câu phù hợp với bộ lọc. Hãy chọn ngày khác hoặc làm bài trước.')
    standard=count==50 and (not days or set(days)==set(range(1,29))) and not wrong_only
    if mode=='exam' and not standard:
        raise ValueError('Thi thật luôn gồm 50 câu và đủ 28 ngày; bộ lọc dùng cho Ôn tập.')
    if standard:
        best=None;best_cost=float('inf')
        for trial in range(8):
            # Different feasible format/difficulty intersections preserve exact
            # totals without permanently excluding medium mathematical essays.
            essay_hard=rng.choices([3,4,5],[1,3,6])[0]
            short_easy=rng.choice([4,5,6,7])
            single_easy=15-short_easy;single_hard=12-essay_hard
            quotas={'mcq_single__easy':single_easy,'mcq_single__hard':single_hard,
                    'mcq_single__medium':25-single_easy-single_hard,'mcq_multi__medium':10,
                    'short_answer__easy':short_easy,'short_answer__medium':10-short_easy,
                    'essay_case__hard':essay_hard,'essay_case__medium':5-essay_hard}
            quotas={k:v for k,v in quotas.items() if v}
            try:selected=constrained(pool,progress,rng,quotas)
            except ValueError:continue
            cats={q['category'] for q in selected}
            penalty=(5-len(cats))*100000 + sum(preference(q,progress,rng) for q in selected)
            if penalty<best_cost:
                best=selected;best_cost=penalty
            if trial>=3 and best_cost<100000:break
        if best is None or len({q['category'] for q in best})<5:
            raise ValueError('Ngân hàng chưa đáp ứng đồng thời các ràng buộc định dạng, ngày, độ khó và nội dung.')
        selected=best
    else:
        count=min(count,len(pool))
        selected=sorted(pool,key=lambda q:preference(q,progress,rng))[:count]
    rng.shuffle(selected)
    return selected

def grade_mcq(q, answer, multi_policy='partial'):
    expected=set(q['correct_answers'] or [])
    chosen=set(answer or [])
    maximum=POINTS[q['format']]
    if chosen==expected:
        return maximum
    if q['format']=='mcq_multi' and multi_policy=='partial' and chosen and chosen<expected:
        return maximum/2
    return 0.0
