"""Validate the public edition and replay selected finite checks, offline."""
from pathlib import Path
from urllib.parse import unquote
import argparse
import difflib
import posixpath
import re
import subprocess
import sys
import unicodedata

sys.dont_write_bytecode = True
from tools.rebuild import ROOT, files, render, inventory, ORDER

CASES = {
    'r24':'checks/r24.py', 'r34':'checks/r34.py', 'r47':'checks/r47.py',
    'r47a':'archive/code/exact/r47_syracuse_atom.py',
    'r47b':'archive/code/exact/r47_crosscheck.py',
    'r55':'archive/code/exact/r55_boundary.py', 'r56':'archive/code/exact/r56_marks.py',
    'r59':'archive/code/exact/r59_joint.py', 'r60':'archive/code/exact/r60_empty.py',
    'r62':'archive/code/exact/r62_losses.py','r66':'archive/code/exact/r66_positive_parity.py',
    'r69':'archive/code/exact/r69_competition.py', 'r70':'archive/code/exact/r70_fresh.py',
}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def slug(s):
    s=re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1',s).strip().lower()
    return ''.join('-' if c==' ' else c for c in s
                   if c in '-_ ' or unicodedata.category(c)[0] in 'LMN')


def validate():
    pages = dict(files())
    needed = {f'obstacles/f{i:02d}.md' for i in range(1,58)}
    needed.update('results/'+name+'.md' for name in ORDER)
    require(needed <= pages.keys(), 'Missing pages '+str(needed-pages.keys()))
    rounds = pages['archive/archive/ROUNDS.md'].read_text(encoding='utf8')
    require(all(f'| R{i:02d} |' in rounds for i in range(1,71)), 'Incomplete round directory')
    faults = []
    count = anchors = 0
    heads = {}
    for path, f in pages.items():
        if f.suffix != '.md':
            continue
        source = re.sub(r'^ *```.*?^ *```[ \t]*$', '',f.read_text(encoding='utf8'),flags=re.S|re.M)
        for raw in re.findall(r'\]\(([^)\n]+)\)', source):
            if raw.startswith(('https:', 'http:', 'mailto:')):
                continue
            name, _, anchor = unquote(raw.strip('<>')).partition('#')
            target = posixpath.normpath(posixpath.join(posixpath.dirname(path),name)) if name else path
            if target+'/README.md' in pages:
                target += '/README.md'
            if target not in pages:
                faults.append(f'{path} -> {raw}')
                continue
            count += 1
            if anchor and target.endswith('.md'):
                if target not in heads:
                    txt = pages[target].read_text(encoding='utf8')
                    heads[target]={slug(x) for x in re.findall(r'^#{1,6} +([^\n]+)',txt,re.M)}
                anchors += 1
                if anchor not in heads[target]:
                    faults.append(f'anchor: {path} -> {raw}')
    require(not faults, '\n'.join(faults))
    print('OK: 70 rounds, 8 selected results, F-01..F-57,',count,'internal links,',anchors,'headings')
    for name, contents in render().items():
        require((ROOT/name).read_bytes().replace(b'\r\n',b'\n')==contents,'Stale '+name)
    listed = (ROOT/'SHA256SUMS').read_bytes().replace(b'\r\n',b'\n')
    current = inventory()
    require(current==listed, 'Manifest mismatch. Inspect changes before rebuilding.\n' +
            '\n'.join(difflib.unified_diff(listed.decode().splitlines(),current.decode().splitlines(),n=0)))
    print('OK: catalog, offline reader and', len(listed.splitlines()), 'file hashes')


def replay(key):
    result = subprocess.run([sys.executable,'-I','-B','-X','utf8',str(ROOT/CASES[key])],
                            cwd=ROOT,check=True,stdout=subprocess.PIPE, timeout=300)
    actual = result.stdout.decode('utf8').splitlines()
    expected = (ROOT/'expected'/(key+'.txt')).read_text(encoding='utf8').splitlines()
    require(actual==expected,'\n'.join(difflib.unified_diff(expected,actual,fromfile=key+' expected',tofile=key+' actual')))
    if key not in ('r24','r47'):
        log=next((ROOT/'archive/runs').glob(key[:3].upper()+'_*.md')).read_text(encoding='utf8')
        record = '\n'.join(x.strip() for x in log.splitlines() if x.strip())
        require('\n'.join(x.strip() for x in actual if x.strip()) in record, key+' differs from archived run')
    print(key.upper(),'OK',len(actual),'lines',flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cases',nargs='*',help='Optional keys: '+', '.join(CASES))
    parser.add_argument('--docs',action='store_true',help='Validate the release only')
    args = parser.parse_args()
    if args.docs or not args.cases:
        validate()
    if not args.docs or args.cases:
        for key in args.cases or CASES:
            key = key.lower()
            require(key in CASES,'Unknown key '+key)
            replay(key)
        print('Finite checks passed. This does not certify any general theorem.')
