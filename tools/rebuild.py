"""Rebuild the portable local search, its catalog and the release hashes."""
from pathlib import Path
from hashlib import sha256
import json
import re

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {'.git', '__pycache__', '.venv', '.idea', '.vscode', 'private',
           'work', 'history', 'evidence', '.DS_Store', 'Thumbs.db'}
CATEGORIES = {'results':'成果', 'obstacles':'失败记录', 'related':'同题异证',
              'open':'开放问题', 'continuation':'续写', 'archive':'档案'}
ORDER = 'collatz-r69-ternary-fractional-moments collatz-r62-inverse-path-coupling collatz-r34-bounded-descents collatz-r55-ternary-digit-transition collatz-r47-predecessor-growth collatz-r66-minimum-phase-mass collatz-r70-first-hits-and-coalescence collatz-r24-r38-path-edit-distance'.split()
GENERATED = ['index.html','catalog.json','SHA256SUMS']


def files():
    for f in sorted(ROOT.rglob('*'), key=lambda x:x.relative_to(ROOT).as_posix()):
        rel = f.relative_to(ROOT)
        if rel.parts[0]=='scratch' or any(x in IGNORED for x in rel.parts) or f.name.startswith('.env'):
            continue
        if f.is_symlink():
            raise ValueError('Do not publish symlinks: ' + str(f))
        if f.is_file() and f.suffix not in ('.pyc','.log','.zip','.local') and rel.as_posix() != 'SUPPORT.md':
            yield rel.as_posix(), f


def description(path, content):
    group = CATEGORIES.get(path.split('/')[0], '指南')
    title = re.search(r'^#\s+([^\n]+)', content, re.M)
    title = title[1].strip() if title else Path(path).stem
    title = re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',title)
    stem = Path(path).stem.lower()
    idx = ORDER.index(stem)+1 if group=='成果' and stem in ORDER else 0
    if path=='README.md':
        title = 'Collatz Research Notes · 考拉兹猜想研究手记'
    aliases = []
    if path=='archive/03_CLAIMS.md':
        for a,b in re.findall(r'L(\d{3})[–—-]L?(\d{3})', content):
            if 0<int(b)-int(a)<100:
                aliases.extend(f'L{i:03d}' for i in range(int(a)+1,int(b)))
    note = dict(path=path, section=group, title=title, order=idx, aliases=sorted(set(aliases)))
    if idx:
        lines=content.splitlines()
        note['round']=stem.split('-')[1].upper()
        if '-r38-' in stem:
            note['round']='R24/R38'
        note['title_en']=lines[2].strip().strip('*')
        note['abstract_en']=next(line.split('**Abstract.**',1)[1].strip() for line in lines if '**Abstract.**' in line)
        note['keywords']=[v.strip() for v in next(line.split('**Keywords**',1)[1] for line in lines if '**Keywords**' in line).split(',')]
        note['status']='working draft, independent review pending'
    elif 'collatz-a002-' in stem:
        note.update(claim='A002',title_en='Natural density of attraction basins for 3x+b',keywords=['generalized Collatz map','positive odd b','natural density','attraction basins'],status='overlapping result, proof comparison')
    elif stem=='collatz-r70-open-problems':
        note.update(round='R70',title_en='Open problem on normalized merger losses',status='open')
    elif group=='失败记录' and re.fullmatch(r'f[0-9]+',stem):
        note['record']='F-'+stem[1:]
    return note


def encoded(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',',':')).replace('<',r'\u003c')


def render():
    docs = []
    version = (ROOT/'VERSION').read_text(encoding='utf8').strip()
    for path, f in files():
        if not path.endswith('.md') or path.startswith('.github/'):
            continue
        source = f.read_text(encoding='utf-8-sig')
        docs.append({**description(path,source), 'source':source})
    priority = ['成果','开放问题','同题异证','失败记录','续写','指南','档案']
    docs.sort(key=lambda d:(priority.index(d['section']), d['order'] or 999,
                             not d['path'].endswith('README.md'), d['path']))
    catalog = dict(project="Collatz Research Notes", subject="Collatz conjecture (3x+1), Syracuse map, generalized 3x+b", version=version, documents=[{k:v for k,v in d.items() if k!='source'} for d in docs])
    template = (ROOT/'tools'/'reader.html').read_text(encoding='utf8')
    html = template.replace('@@VERSION@@',version).replace('/*NOTES*/[]',encoded(docs))
    return {'index.html':html.encode(), 'catalog.json':(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n').encode()}


def inventory():
    lines = []
    for path, f in files():
        if path=='SHA256SUMS':
            continue
        data = f.read_bytes()
        if f.suffix != '.zlib':
            data=data.replace(b'\r\n', b'\n')
        lines.append(sha256(data).hexdigest()+'  '+path+'\n')
    return ''.join(lines).encode()


if __name__=='__main__':
    for name, data in render().items():
        (ROOT/name).write_bytes(data)
    data = inventory()
    (ROOT/'SHA256SUMS').write_bytes(data)
    print('Rebuilt catalog and index. Files in manifest:',len(data.splitlines()))
