"""Finite certificates for the symbolically proved convergent family L014."""
from pathlib import Path
import argparse
import hashlib
import json


def check(max_k):
    rows=[]
    for k in range(1,max_k+1):
        j=(3**k+1)//2
        w=(4**j-1)//3
        assert (w+1)%(3**k)==0
        p=(w+1)//3**k
        assert p%2==0
        n=2**k*p-1
        a=n
        for i in range(k):
            assert a==3**i*2**(k-i)*p-1
            assert a%2
            x=3*a+1
            assert x%4==2
            a=x//2
        assert a==w and 3*w+1==4**j
        assert 3**k*(n+1)==2**k*(w+1)
        a=(3*w+1)//2
        assert a==2**(2*j-1)
        for _ in range(2*j-1):
            assert a%2==0
            a//=2
        assert a==1
        row=dict(k=k,j=j,start_bit_length=n.bit_length(),terminal_odd_bit_length=w.bit_length(),
                 exact_plus_one_amplification=f'{3**k}/{2**k}',syracuse_steps=k+1,
                 shortcut_steps=k+2*j,ordinary_steps=2*k+2*j+1)
        if k<=3:
            row.update(start=n,terminal_odd=w)
        rows.append(row)
    return dict(family='L014',max_k=max_k,certificates=rows,
                note='General family and asymptotics are proved symbolically in the report; finite certificates alone are not the proof.',
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--max-k',type=int,default=6)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    assert not a.out.exists()
    result=check(a.max_k)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result['certificates'][:3],ensure_ascii=False))
