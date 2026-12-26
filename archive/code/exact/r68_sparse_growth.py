"""R68 finite checks. Exact integer and rational identities, root estimates by integer intervals."""
from fractions import Fraction as F
from math import isqrt

def step(x):
    y=3*x+1
    e=(y&-y).bit_length()-1
    return y>>e,e

def tests():
    checks=0
    for seed in list(range(1,200,2))+[2**i-1 for i in range(2,34)]+[(4**i-1)//3 for i in range(2,34)]:
        for u,v in [(1,0),(1,1),(11,4)]:
            x=seed
            E=c=0
            for j in range(1,34):
                x,e=step(x)
                old=E
                E+=e
                c=3*c+(u+((1<<e)-3)*v)*(1<<old)
                assert c>=0 and (u*x+v)*(1<<E)==3**j*(u*seed+v)+c
                checks+=1
    print("affine checks",checks)

def approach():
    count=0
    for q in (1,2,4,7,12,41,53):
        p=(3**q).bit_length()-1
        A=3**q
        m=1
        while A<1<<(m*p+1):
            m+=1
            A*=3**q
        for x in range(1,80,2):
            E=total=0
            for i in range(m):
                z=x
                for j in range(q):
                    x,e=step(x)
                    E+=e
                k=E+x.bit_length()-z.bit_length()-p
                assert k>=0
                total+=k
                E=0
                count+=1
            assert total>=1
        print("q=%d p=%d m=%d"%(q,p,m))
    print("jump checks",count)

def law(old):
    q=3*len(old)
    period=2*len(old)
    weights=[F(3*4**(period-s),4**period-1) for s in range(1,period+1)]
    arr=[F(0)]*q
    for y in range(q):
        t=y
        for w in weights:
            t=2*t%q
            if t%3==1:
                arr[y]+=w*old[t//3]
    assert sum(arr)==1
    return arr

unit=10**18
def root_floor(x):
    return isqrt(x.numerator*unit**2//x.denominator)
def tables():
    old=[F(1)]
    paths=[(x,x,F(1),F(1)) for x in range(1,200,2)]
    assert 3**53*2**147<3**147
    for d in range(6):
        q=len(old)
        src={x:q*old[x%q]/x**2 for x in range(1,2*q,2)}
        new=law(old)
        tgt={x:3*q*new[x%(3*q)]/x**2 for x in range(1,6*q,2)}
        incoming={y:[] for y in tgt}
        for x,b in src.items():
            y,e=step(x)
            incoming[y].append(F(3*x,3*x+1)**2*b)
        sub={y:sum(vals,F(0)) for y,vals in incoming.items()}
        assert all(sub[y]<=tgt[y] for y in tgt)
        A=sum(map(root_floor,src.values()))
        B=sum(map(root_floor,sub.values()))
        AN=sum(map(root_floor,tgt.values()))
        W=sum(root_floor(v) for vs in incoming.values() for v in vs)
        maxsum=sum(root_floor(max(vs,default=F(0))) for vs in incoming.values())
        # Comparison between loss and sum excluding the largest parent, within root enclosures
        assert W-B+3*q>=0 and A-W+q>=0
        assert 2*(W+q-B)>=W-maxsum-3*q
        assert B+3*q>=maxsum
        # Certify influx below (68.22) using fourth powers
        assert AN-B+3*q>=0
        # (8/3)^3 > 16 so rho^4 > 3/(5/3)^3=81/125. C_*^4 = 12
        assert F(AN-B+3*q,unit)**4 < 12*F(81,125)**d
        J=sum((x*x*v/4**(x.bit_length()-1) for x,v in src.items()),F(0))
        print("d=%d A=%d J=%d R=%d P=%d I=%d p_ppm=%d"%(
           d,A,root_floor(J*J),A-W,W-B,AN-B,(A-B)*10**6//A))
        for i,(x,z,D,P) in enumerate(paths):
            y,e=step(z)
            cond=F(3,4**e)*old[z%q]/new[y%(3*q)]
            assert 0<cond<=1
            P*=cond
            D*=F(3*z+1,3*z)
            assert P*(3*q)*new[y%(3*q)]*(x*D)**2 == y*y
            paths[i]=(x,y,D,P)
        old=new
    print("600 posterior products OK")

if __name__=="__main__":
    tests()
    approach()
    tables()

