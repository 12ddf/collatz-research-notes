"""Finite forward/reverse checks for the exact R05 descent decomposition."""
from fractions import Fraction
from pathlib import Path
import argparse
import hashlib
import json


def v3(n):
    count=0
    while n%3==0:
        n//=3
        count+=1
    return count


def ascent_closure(v):
    assert v>1 and v%2
    return [(2**k*(v+1)//3**k)-1 for k in range(v3(v+1)+1)]


def inverse_block(v,r_cap):
    out=set()
    for r in range(2,r_cap+1):
        numerator=2**r*v-1
        if numerator%3==0:
            w=numerator//3
            assert w>v and w%2
            out.update(ascent_closure(w))
    return out


def forward(source,cap=100000):
    n=source
    seen=set()
    valuations=[]
    odd_values=[]
    while n!=1 and n not in seen and len(valuations)<cap:
        seen.add(n)
        odd_values.append(n)
        value=3*n+1
        r=(value&-value).bit_length()-1
        valuations.append(r)
        n=value>>r
    if n!=1:
        return None
    assert valuations and valuations[-1]%2==0
    j=valuations[-1]//2
    assert odd_values[-1]==(4**j-1)//3
    return dict(j=j,D=sum(r>=2 for r in valuations[:-1]),valuations=valuations,
                terminal=odd_values[-1])


def check(limit,max_budget):
    closure_checks=0
    for v in range(3,1002,2):
        values=ascent_closure(v)
        assert all(x>1 and x%2 for x in values)
        assert all((3*values[k]+1)==2*values[k-1] for k in range(1,len(values)))
        assert (2*values[-1]-1)%3!=0
        left=sum((Fraction(1,x+1) for x in values),Fraction())
        right=sum((Fraction(3,2)**k/Fraction(v+1) for k in range(len(values))),Fraction())
        assert left==right
        closure_checks+=1
    unknown=[]
    observed={}
    eligible={}
    for n in range(3,limit+1,2):
        info=forward(n)
        if info is None:
            unknown.append(n)
            continue
        observed[n]=info
        if info['D']<=max_budget:
            eligible[n]=info
    assert not unknown
    r_cap=max([2]+[r for info in eligible.values() for r in info['valuations'][:-1]])
    j_cap=max(info['j'] for info in observed.values())
    state_counts=[]
    membership_checks=0
    for j in range(2,j_cap+1):
        w=(4**j-1)//3
        assert v3(w+1)==v3(2*j-1)
        layers=[set(ascent_closure(w))]
        for _ in range(max_budget):
            layers.append({z for v in layers[-1] for z in inverse_block(v,r_cap)})
        for R,layer in enumerate(layers):
            state_counts.append(dict(j=j,R=R,generated_states=len(layer)))
            for n in sorted(layer)[:20]:
                info=forward(n)
                assert info is not None and info['j']==j and info['D']==R
            for n,info in eligible.items():
                if info['j']==j and info['D']==R:
                    assert n in layer
                    membership_checks+=1
    assert membership_checks==len(eligible)
    return dict(schema='collatz-r05-finite-block-check-v1',source_odd_max=limit,
                max_budget=max_budget,r_cap=r_cap,j_cap=j_cap,
                closure_identity_checks=closure_checks,
                forward_sources_checked=len(observed),unknown=unknown,
                forward_reverse_membership_checks=membership_checks,
                generated_layer_sizes=state_counts,
                limitations=['Inverse r values are capped in this check; the report sums all r analytically.',
                             'Only finite forward sources are compared; no density or terminal moment estimate is inferred from samples.'],
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--limit',type=int,default=511)
    p.add_argument('--max-budget',type=int,default=2)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    assert not a.out.exists()
    result=check(a.limit,a.max_budget)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:result[k] for k in ['source_odd_max','max_budget','r_cap','j_cap','closure_identity_checks','forward_sources_checked','unknown','forward_reverse_membership_checks']},ensure_ascii=False))
