"""Check the finite last-odd decomposition; no asymptotic tail claim."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import json
from height_flux import orbit


def check(limit):
    terminal=Counter()
    harmonic={}
    traces={}
    unknown=[]
    nonconvergent=[]
    for n in range(1,limit+1):
        result=orbit(1,n)
        if result is None:
            unknown.append(n)
            continue
        transient,cycle=result
        if set(cycle)!={1,2}:
            nonconvergent.append(n)
            continue
        traces[n]=set(transient+cycle)
        odds=[v for v in transient if v%2]
        if not odds:
            assert n&(n-1)==0
            j=0
        else:
            w=odds[-1]
            x=3*w+1
            assert x&(x-1)==0
            exponent=x.bit_length()-1
            assert exponent%2==0
            j=exponent//2
            assert j>=2 and w==(4**j-1)//3
        terminal[j]+=1
        harmonic[j]=harmonic.get(j,Fraction())+Fraction(1,n)
    assert not unknown
    rows=[]
    for J in range(1,7):
        direct=sum(4**J in path for path in traces.values())
        powers=sum(1 for n in traces if n>=4**J and n&(n-1)==0)
        tail=sum(count for j,count in terminal.items() if j>J)
        assert direct==powers+tail
        wdirect=sum((Fraction(1,n) for n,path in traces.items() if 4**J in path),Fraction())
        wpowers=sum((Fraction(1,n) for n in traces if n>=4**J and n&(n-1)==0),Fraction())
        wtail=sum((weight for j,weight in harmonic.items() if j>J),Fraction())
        assert wdirect==wpowers+wtail
        rows.append(dict(J=J,target=4**J,direct_count=direct,pure_powers_count=powers,
                         last_odd_tail_count=tail,harmonic_lhs=str(wdirect),harmonic_rhs=str(wpowers+wtail)))
    return dict(source_limit=limit,unknown=unknown,detected_other_cycle_starts=nonconvergent,
                terminal_counts=dict(sorted(terminal.items())),checks=rows,
                note='j=0 denotes powers of two. Finite decomposition only; no uniform moment or infinite tail bound is proved.',
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--limit',type=int,default=256)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    assert not a.out.exists()
    result=check(a.limit)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:result[k] for k in ['source_limit','unknown','terminal_counts']},ensure_ascii=False))
