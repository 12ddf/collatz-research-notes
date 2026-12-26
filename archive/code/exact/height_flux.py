"""Finite exact checks for R04; no asymptotic-density estimation."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import json


def step(b,n):
    return n//2 if n%2==0 else (3*n+b)//2


def orbit(b,n,cap=200000):
    path,seen=[],{}
    while n not in seen and len(path)<cap:
        seen[n]=len(path)
        path.append(n)
        n=step(b,n)
    if n not in seen:
        return None
    k=seen[n]
    return path[:k],path[k:]


def children(v):
    out=[2*v]
    if v%3==2:
        w=(2*v-1)//3
        if w%3:
            out.append(w)
    return out


def model_mass(v,eps=Fraction(1,4)):
    assert v>2 and v%3
    value=v
    split_count=0
    seen=set()
    while value!=4:
        assert value not in seen
        seen.add(value)
        parent=step(1,value)
        assert parent>2 and parent%3
        if len(children(parent))==2:
            split_count+=1
        value=parent
    fair=Fraction(1,2**split_count)
    q=v//4
    on_doubling_ray=(v%4==0 and q>0 and q&(q-1)==0)
    return (eps if on_doubling_ray else 0)+(1-eps)*fair


def check(limit):
    cases=[(1,(1,2),[2,4,7,16,31,64,127]),
           (5,(1,4,2),[4,7,16,31,64,127]),
           (5,(19,31,49,76,38),[76,96,127,255])]
    results=[]
    unknown=[]
    ordinary_return_examples=[]
    known_by_b={}
    for b,cycle,cuts in cases:
        assert all(step(b,v)==cycle[(i+1)%len(cycle)] for i,v in enumerate(cycle))
        bound=max(limit,2*max(cuts))
        if b not in known_by_b:
            known_by_b[b]={}
        traces=known_by_b[b]
        for n in range(1,bound+1):
            if n not in traces:
                traces[n]=orbit(b,n)
            if traces[n] is None:
                unknown.append((b,n))
        assert not unknown, 'Unknown trajectories retained; no verification claimed.'
        basin={n for n in range(1,bound+1) if set(traces[n][1])==set(cycle)}
        counts=defaultdict(int)
        weights=defaultdict(Fraction)
        for n in range(1,limit+1):
            if n not in basin:
                continue
            transient,periodic=traces[n]
            for v in set(transient+periodic):
                counts[v]+=1
                weights[v]+=Fraction(1,n)
        for A in cuts:
            down_targets=[2*a for a in range(A//2+1,A+1) if a in basin]
            up_targets=[c for c in range(1,A+1,2) if c in basin and 3*c+b>2*A]
            down=sum(counts[v] for v in down_targets)
            up=sum(counts[v] for v in up_targets)
            rhs=sum(n in basin for n in range(A+1,limit+1))
            wdown=sum((weights[v] for v in down_targets),Fraction())
            wup=sum((weights[v] for v in up_targets),Fraction())
            wrhs=sum((Fraction(1,n) for n in range(A+1,limit+1) if n in basin),Fraction())
            assert down-up==rhs
            assert wdown-wup==wrhs
            results.append(dict(b=b,cycle=cycle,A=A,ordinary_down=down,
                                ordinary_up=up,ordinary_rhs=rhs,
                                harmonic_down=str(wdown),harmonic_up=str(wup),harmonic_rhs=str(wrhs)))
            if up and len(ordinary_return_examples)<3:
                ordinary_return_examples.append(dict(b=b,A=A,down=down,up=up,net=rhs))

    genuine_first_depth={}
    for residue in (1,2,4,5,7,8):
        r=residue
        j=0
        while r%9 not in (2,8):
            r*=2
            j+=1
        assert j<=3
        genuine_first_depth[str(residue)]=j
    layer=[7]
    seven_layers=[layer]
    for _ in range(4):
        layer=sorted(w for v in layer for w in children(v))
        seven_layers.append(layer)
    assert seven_layers==[[7],[14],[28],[56],[37,112]]

    model_checks=0
    for v in range(4,257):
        if v%3 and v in known_by_b[1] and set(known_by_b[1][v][1])=={1,2}:
            assert model_mass(v)==sum((model_mass(w) for w in children(v)),Fraction())
            model_checks+=1
    for A in (4,7,16,31,64,127):
        down=sum((model_mass(2*a) for a in range(A//2+1,A+1) if a%3),Fraction())
        up=sum((model_mass(c) for c in range(3,A+1,2) if c%3 and 3*c+1>2*A),Fraction())
        assert down-up==1
    ray=[dict(depth=k,target=4*2**k,mass=str(model_mass(4*2**k))) for k in (0,4,8,12)]
    return dict(source_limit=limit,unknown=unknown,finite_flux_checks=results,
                check_count=len(results),ordinary_return_examples=ordinary_return_examples,
                first_genuine_split_depth_by_residue=genuine_first_depth,
                seven_inverse_layers=seven_layers,model_local_conservation_checks=model_checks,
                model_doubling_ray=ray,
                limits='Finite identities only. The model flow is not claimed to be realizable by actual logarithmic source sampling.',
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--limit',type=int,default=256)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    assert not args.out.exists()
    result=check(args.limit)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:result[k] for k in ['source_limit','check_count','unknown','ordinary_return_examples','seven_inverse_layers','model_local_conservation_checks','model_doubling_ray']},ensure_ascii=False))
