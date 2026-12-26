"""Independent checks via elementary inverse steps and rational finite laws."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

def replay(D=36, H=50):
    # Direct shortcut inverses on positive magnitudes. First edge must double.
    # A layer starts immediately after a doubling. Walk all possible odd inverses.
    layer = [(1,0)]
    S = 1<<D
    totals = [1]
    for d in range(1,D+1):
        next_layer = []
        for x,h in layer:
            z = 2*x
            next_layer.append((z,h))
            while z%3==1 and h+1<H:
                z=(2*z+1)//3
                assert z>1 and z%2==1
                h+=1
                S+=1<<(D-d)
                next_layer.append((z,h))
        totals.append(len(next_layer)-len(layer))
        layer=next_layer
    # Boundary weight by immediate double followed by first odd inverse
    # after leaving total cost D. State before doubling may be even.
    B = sum(1 if z%3==1 else 2 if z%3==2 else 0
            for z,h in layer if h<H-1)
    assert S==100482573737 and B==1097135
    print("shortcut S, 3*2^D R, layer size",S,B,len(layer))
    print("odd endpoints by even cost",totals)

def small():
    law=[F(1)]
    for n in range(1,7):
        q=3**n
        v=[F(0)]*q
        t=2*q//3
        for j in range(1,t+1):
            weight=F(1<<(t-j),(1<<t)-1)
            s=pow(2,-j,q)
            for i,x in enumerate(law):
                v[(s*(3*i+1))%q]+=x*weight
        assert sum(v)==1 and max(v[:-1])<v[-1]
        assert (1<<n)*v[-1]<F(1463,1000)
        print("n, maximizing residue, floor(10^10*f_n(-1))",n,q-1,int((1<<n)*v[-1]*10**10))
        law=v

def affine(s):
    j=C=0
    for i,k in enumerate(s):
        if k=="1":
            j+=1
            C=3*C+2**i
    return j,C

def gates():
    nw=0
    for L in range(9):
        words={''.join(s):affine(s) for s in product("01",repeat=L)}
        lhs={c-3**p for p,c in words.values()}
        hits=[s for s,(j,c) in words.items() if c-5*3**j in lhs]
        print("L, number of native words with -1",L,len(hits))
        if L==5: assert hits==["00001"]
        if L<5: assert not hits
        for u in ("10010001","00000","0011"):
            if len(u)!=L: continue
            j,c=words[u]
            R=c-5*3**j
            ds={q:(R-C)//3**p for q,(p,C) in words.items() if (R-C)%3**p==0}
            print("U, D_Q",u,ds)
            if u=="10010001":
                assert [s for s in ds if ds[s]==-1]==["10000100","10100100"]
            if u=="00000": assert -1 not in ds.values()
            for r in range(max(3,L),max(3,L)+8):
                for m in range(1,2**L+1):
                    if (3**j*(9**r*m-5)+c)%(2**L): continue
                    w=8**r*m-5
                    def path(y,t):
                        v=[y]
                        for _ in range(t):
                            y=(3*y+1)//2 if y%2 else y//2
                            v.append(y)
                        return v
                    a=path(w,3*r+L)
                    for q,d in ds.items():
                        if d!=-1: continue
                        b=2*r+j-words[q][0]
                        z=2**b*m-1
                        v=path(z,b+L)
                        assert v[-1]==a[-1] and w not in v
                        assert sum(x%2 for x in v[:-1])==2*r+j
                        if u=="10010001":
                            assert set(v)&set(a)=={a[-1]}
                            nw+=1
    print("direct paths for U=10010001",nw)

if __name__=="__main__":
    replay()
    small()
    gates()
    print("PASS")
