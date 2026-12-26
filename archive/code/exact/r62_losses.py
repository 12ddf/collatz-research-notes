"""Small exact checks for R62, using only the Python standard library."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb

def T(x):
    return (3*x+1)//2 if x % 2 else x//2

def g(x):
    return (F(3,2*x-1) if x % 3 == 2 else 0) - F(1,2*x)

def total(v):
    return sum(map(abs,v.values()),F())

def advance(v):
    out = defaultdict(F)
    for x,a in v.items():
        if T(x) >= 3:
            out[T(x)] += a
    return out

def check_losses():
    v = {x:g(x) for x in range(3,257)}
    for _ in range(8):
        v = advance(v)
    saved = v
    A = C = H = I = F()
    p = {x:max(0,a) for x,a in v.items()}
    n = {x:max(0,-a) for x,a in v.items()}
    for _ in range(60):
        a = abs(v.get(4,0))
        A += a
        u = advance(v)
        C += total(v)-total(u)-a
        H += p.get(4,0)+n.get(4,0)
        I += min(p.get(4,0),n.get(4,0))
        v,p,n = u, advance(p), advance(n)
        D = sum((min(p[x],n[x]) for x in p),F())
        assert A == H-2*I and C == 2*(I+D)
        assert A+C == total(saved)-total(v)
    print("62.3: M=8 n=8 r=1..60 exact OK")

def arrivals(z,limit):
    # Reverse edges for unrestricted layers. Keep the complete trajectory
    # only via the source and recompute its first hit independently.
    layer = {z:0}
    b = [[F(comb(n,k),1<<n) for k in range(n+1)] for n in range(limit+1)]
    def kernel(n,k):
        return b[n][k] if 0 <= k <= n else 0
    sources = []
    u,period,qcycle = z,0,0
    for s in range(1,limit+1):
        qcycle += u%2
        u = T(u)
        if u == z:
            period = s
            break
    for m in range(limit+1):
        A,D = defaultdict(F),defaultdict(F)
        after = {}
        for x,q in layer.items():
            a,j,first=x,0,True
            for _ in range(m):
                first &= a != z
                j += a%2
                a = T(a)
            assert (a,j) == (z,q)
            if first:
                A[q] += F(1,x)
                D[q] += g(x)
            after[2*x] = q
            if x%3 == 2:
                after[(2*x-1)//3] = q+1
        for q in range(m+1):
            val = kernel(m,q)/z + sum(v*kernel(m-1-t,q-1-i) for t,i,v in sources)
            if 0 < period <= m:
                val -= kernel(m-period,q-qcycle)/z
            assert A[q] == val,(z,m,q)
        sources.extend((m,i,w) for i,w in D.items())
        layer = after

def words(m):
    k=(11*m+19)//20
    Z=m*3**(2*k-m)//2**(2*k-m)
    M=3**k
    if Z>=M:
        return
    u=pow(2**m,-1,M)
    rows=defaultdict(set)
    low=F(1)
    for pos in combinations(range(m),k):
        B=0
        for j in pos:
            B=3*B+(1<<j)
        z=(u*B)%M
        if not 3<=z<=Z:
            continue
        x,rem=divmod((z<<m)-B,M)
        assert rem==0 and 1<=x and x*3**(m-k)<=m*4**(m-k)
        y=x
        for j in range(m):
            assert y%2 == int(j in pos)
            y=T(y)
        assert y==z and x not in rows[z]
        rows[z].add(x)
        low=min(low,F(x*M,z<<m))
    direct=defaultdict(set)
    for x in range(1,m*4**(m-k)//3**(m-k)+1):
        y=x
        q=0
        for _ in range(m):
            q+=y%2
            y=T(y)
        if q==k and 3<=y<=Z:
            direct[y].add(x)
    assert rows==direct
    peak=max((F(len(xs),z) for z,xs in rows.items()),default=F())
    weighted=max((sum(F(1,x) for x in xs) for xs in rows.values()),default=F())
    assert peak*M/(1<<m)<=weighted<=peak*M/((1<<m)*low)
    print(m,k,Z,sum(map(len,rows.values())),peak,low)

def log_bounds(t):
    # 1 <= t <= 2. ln t = 2 atanh((t-1)/(t+1)).
    r=(t-1)/(t+1)
    s=sum(2*r**(2*i+1)/(2*i+1) for i in range(12))
    return s,s+2*r**25/(25*(1-r*r))

def entropy_checks():
    # Work in nats. Compute outward-rounded rational intervals for logs.
    lo2,hi2=log_bounds(F(2))
    def ln(n):
        r=n.bit_length()-1
        a,b=log_bounds(F(n,1<<r))
        return a+r*lo2,b+r*hi2
    lo3,hi3=ln(3)
    for extra,top in [(0,14),(1,20)]:
        for d in range(1,top+2):
            n=d-extra
            lo,hi=d*lo3/2,d*hi3/2
            for i in range(n+1):
                c=comb(n,i)
                a,b=ln(c)
                lo-=F(c,1<<n)*b
                hi-=F(c,1<<n)*a
            assert (lo>0) if d<=top else (hi<0)
        print("62.7.2: extra =",extra,"excluded d = 1.."+str(top),
              "next sign negative; certified rational bounds")

if __name__=="__main__":
    check_losses()
    for z in range(1,41):
        arrivals(z,18)
    print("62.31: z=1..40 n=0..18 all q incl. first returns OK")
    entropy_checks()
    print("m k Z #words max(N/z) L")
    for m in (6,8,10,12,14,16,18,20):
        words(m)
