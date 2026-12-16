"""Inventory local sources; optional render of image PDFs for human review/OCR."""
from pathlib import Path
import argparse
import json
import re
import os

BASE = Path(__file__).resolve().parents[1]
WORKSPACE = BASE.parent
COUNTS = [35,35,36,35,35,36,38,36,36,35,36,34,35,38,30,35,36,35,35,38,35,37,37,35,36,37,34,40]
SKIP = {'.git','.agents','.myagents','.local-review','.venv','venv','node_modules','.work','__pycache__','data','models','outputs','runs','submissions','evidence','traces','artifacts'}
EXTENSIONS = {'.md','.py','.js','.ts','.json','.yaml','.yml','.toml','.sh','.ps1','.tf','.sql','.html','.css','.txt','.csv','.ipynb'}

def safe_source(path):
    return (not any(p.startswith('.') or p in SKIP for p in path.parts)
            and path.suffix.lower() in EXTENSIONS
            and not re.search(r'(secret|credential|api.?key|token|session|private)',path.name,re.I)
            and path.name.lower() not in {'progress.json','package-lock.json','uv.lock'})

def inventory():
    import fitz
    days=[]
    for day in range(1,29):
        candidates=[p for p in WORKSPACE.iterdir() if p.is_dir() and re.search(rf'day{day:02d}(?:\D|$)',p.name,re.I)]
        if day==21:
            candidates=list((WORKSPACE/'Day21_NguyenBinhAn_Completion').glob('K5-*DAY21*'))
        if day==26:
            candidates=list(WORKSPACE.glob('K5-Track2-DAY26-*'))
        candidates.sort(key=lambda p:('integration' in p.name.lower(),p.name))
        repo=candidates[0]
        files=[]
        for directory,subdirs,names in os.walk(repo):
            subdirs[:]=[s for s in subdirs if not s.startswith('.') and s not in SKIP]
            for name in names:
                p=Path(directory)/name
                if safe_source(p.relative_to(repo)) and p.stat().st_size<2_000_000:
                    files.append(p.relative_to(repo).as_posix())
        files.sort(key=lambda s:(s.lower()!='readme.md',len(s.split('/')),s.lower()))
        pdf=WORKSPACE/'Bài giảng'/f'Day{day:02d}.pdf'
        with fitz.open(pdf) as doc:
            pages=len(doc)
        days.append({'day':day,'repo':repo.relative_to(WORKSPACE).as_posix(),'files':files,'slide':f'Bài giảng/Day{day:02d}.pdf','pages':pages,'target':COUNTS[day-1]})
    target=BASE/'knowledge'/'sources.json'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(days,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(days)} days, {sum(d["pages"] for d in days)} PDF pages, {sum(d["target"] for d in days)} target questions')
    for d in days:
        print(f'Day{d["day"]:02d}: {len(d["files"])} source files; '+', '.join(d['files'][:12]))
    return days

def render(days):
    import fitz
    dest=BASE/'.agents'/'slides'
    dest.mkdir(parents=True,exist_ok=True)
    for d in days:
        with fitz.open(WORKSPACE/d['slide']) as doc:
            for i,page in enumerate(doc):
                path=dest/f'day{d["day"]:02d}-p{i+1:02d}.jpg'
                if not path.exists():
                    scale=min(2300/page.rect.width,2500/page.rect.height)
                    page.get_pixmap(matrix=fitz.Matrix(scale,scale)).save(path,jpg_quality=87)
        print(f'Rendered Day{d["day"]:02d}',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--render',action='store_true')
    args=parser.parse_args()
    days=inventory()
    if args.render:
        render(days)
