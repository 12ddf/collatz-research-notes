"""R63 finite integer/rational checks. No extrapolation."""
from fractions import Fraction as F
from collections import Counter
from math import comb
from itertools import combinations

def T(x):
    return (3*x+1)//2 if x%2 else x//2

def sg(x):
    return 2*(x%2)-1

def step(x,m):
    q=0
    for _ in range(m):
        q+=x%2
        x=T(x)
    return x,q

def go(z):
    return F(3*int(z%3==2)-1,2)

def g(z):
    return F(3*int(z%3==2),2*z-1)-F(1,2*z)

def b(n,k):
    return F(comb(n,k),2**n) if 0<=k<=n else F(0)

def direct_tables(z,M):
    table={z:0}
    terms=[]
    for m in range(M+1):
        A,U=Counter(),Counter()
        after={}
        for x,q in table.items():
            assert step(x,m)==(z,q)
            A[q]+=F(1,x)
            U[q]+=F(3**q,2**m*z)
            after[2*x]=q
            if x%3==2:
                after[(2*x-1)//3]=q+1
        for k in range(m+1):
            a=u=b(m,k)/z
            for t,i,p,r in terms:
                f=b(m-1-t,k-1-i)
                a+=p*f
                u+=r*f
            assert A[k]==a and U[k]==u
        for x,q in table.items():
            terms.append((m,q,g(x),go(x)*F(3**q,2**m*z)))
        table=after

def crossing(m):
    k=(11*m+19)//20
    B=[[sum((b(j,r) for r in range(max(0,k-q),j+1)),F()) for q in range(m+1)] for j in range(m+1)]
    for x in range(1,2**m+1):
        y=x
        q=0
        for t in range(m):
            p=B[m-t][q]
            left=sg(y)*b(m-1-t,k-1-q)
            q+=y%2
            y=T(y)
            assert left==2*(B[m-1-t][q]-p)
        assert 2*(int(q>=k)-B[m][0])==2*(B[0][q]-B[m][0])

def count_residues(m):
    k=(11*m+19)//20
    Z=m*3**(2*k-m)//2**(2*k-m)
    M=3**k
    assert Z<M
    inverse=pow(2**m,-1,M)
    rows=Counter()
    for W in combinations(range(m),k):
        B=0
        for pos in W:
            B=3*B+(1<<pos)
        z=(inverse*B)%M
        if 3<=z<=Z:
            rows[z]+=1
    raw=Counter()
    for x in range(1,m*4**(m-k)//3**(m-k)+1):
        z,q=step(x,m)
        if q==k and 3<=z<=Z:
            raw[z]+=1
    assert rows==raw
    return sum(rows.values())

def integer_bins(n):
    m=16*n
    k=(11*m+19)//20
    counts=[0,0,0]
    for x in range(1,(1<<n)+1):
        z,q=step(x,m)
        c=int(q>=k)+int(3**q>=2**(15*n))
        counts[c]+=1
    return counts

def sparse(m):
    # 2^(m/20) is integral for these test values.
    assert m%20==0
    possible={}
    for z in range(3,2**(m//20)+1):
        y=z
        q=0
        for j in range(1,m+1):
            q+=y%2
            y=T(y)
            if 20*q<=11*j:
                break
        else:
            a=0
            while z**20*3**(11*(a+1))>=2**(20*(a+1)):
                a+=1
            n=m-a
            possible[z]=(n,(11*n+19)//20)
    # Only the target test and integer bounds on n, k.
    assert all(5*n>3*m and n<=m for n,k in possible.values())
    return len(possible)

if __name__=="__main__":
    for z in range(1,33):
        direct_tables(z,16)
    for m in range(1,12):
        crossing(m)
    print("63.1 and unweighted propagation: z=1..32, m=0..16, all k OK")
    print("63.13: m=1..11, x=1..2^m, t=0..m-1 OK")
    print("63.10 input: exact short-table matches for even m=6..20",
          [count_residues(m) for m in range(6,21,2)])
    print("63.18: n / count by observed bin (no eventual labels)")
    for n in (6,8,10,12,14,16):
        print(n,*integer_bins(n))
    print("63.23: m / number of selected targets only")
    for m in (100,160,220,280):
        print(m,sparse(m))
