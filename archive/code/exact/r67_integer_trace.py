"""Round 67. Integer upper bounds and finite identities, no input files."""
from fractions import Fraction as F
from decimal import Decimal, localcontext, ROUND_CEILING
from math import log2

def survivor_count(b, j):
    # Words of length n=b+j, odd input first, upper end of shell excluded.
    B = 1 << b
    n = b+j
    counts = [0, 1]
    num, den = 3*B+1, B
    l = 0
    u = v = 1
    for i in range(1, n+1):
        if i > 1:
            counts = [a+c for a,c in zip([0]+counts,counts+[0])]
        while (u << (j+1)) <= (v << i):
            l += 1
            u *= num
            v *= den
        for k in range(l):
            counts[k] = 0
    return sum(counts)

def step(x):
    return x//2 if x%2 == 0 else (3*x+1)//2

def brute(b,j):
    B = 1 << b
    n = b+j
    real = allowed = 0
    for x in range((1<<n)+1, 1<<(n+1), 2):
        y=x
        ok=surv=True
        q=0
        for i in range(1,n+1):
            q+=y%2
            y=step(y)
            ok &= (3*B+1)**q * 2**(j+1) > 2**i * B**q
            surv &= y>=B
        assert not surv or ok
        allowed+=ok
        real+=surv
    assert allowed==survivor_count(b,j)
    return real,allowed

def bound(b,J):
    parts=[F(survivor_count(b,j),1<<(2*(b+j))) for j in range(J+1)]
    return sum(parts) + F(1,1<<(b+J+1))

def upper(v):
    with localcontext() as c:
        c.prec=11
        c.rounding=ROUND_CEILING
        return str(Decimal(v.numerator)/Decimal(v.denominator))

def check_product(x,depth,t):
    y=x
    e=0
    p=F(1)
    for d in range(depth+1):
        a=t*F(3,4)**d
        A=F(2**e,3**d)
        assert p*x == F(3,4)**d*A*y
        assert F(1,x*(x+a*y*A))==F(1,x*x*(1+t*p))
        if y!=1:
            assert p<=F(5,6)**d
        p*=F(3*y+1,4*y)
        y=3*y+1
        while y%2==0:
            y//=2
            e+=1

if __name__ == "__main__":
    for b in range(2,10):
        for j in range(5):
            brute(b,j)
    for x in range(1,1000,2):
        check_product(x,16,F(13,5))
    print("40 shell counts, 8500 product checks OK")
    p=1/log2(3)
    eta=1+p*log2(p)+(1-p)*log2(1-p)
    print("eta ~ %.10f"%eta)
    for b in (8,16,32,64,71,128,256):
        z=bound(b,64)
        print("b=%3d  U<=%s  B*U<=%s"%(b,upper(z),upper((1<<b)*z)))
    z=bound(71,64)
    print("N(71,0) =",survivor_count(71,0))
    print("U(71,64) =",z)
    print("best integer k with U < 2^-k:", (z.denominator.bit_length()-1)-z.numerator.bit_length())


def tilted_law(d):
    # Law of the mod 3^d series using gap probabilities 3*4^-s.
    law=[F(1)]
    for k in range(1,d+1):
        q=3**k
        period=2*(q//3)
        weights=[F(3*4**(period-s),4**period-1) for s in range(1,period+1)]
        arr=[F(0)]*q
        for y in range(q):
            r=y
            for w in weights:
                r=2*r%q
                if r%3==1:
                    arr[y]+=w*law[r//3]
        assert sum(arr)==1
        law=arr
    return law

def verify_tilt(d):
    law=tilted_law(d)
    cut=1800
    front={}
    for x in range(1,cut+1,2):
        y=x
        D=F(1)
        for i in range(d):
            D*=F(3*y+1,3*y)
            y=3*y+1
            while y%2==0:
                y//=2
        front[y]=front.get(y,F(0))+(x*D)**(-2)
    def L(y):
        return len(law)*law[y%len(law)]/y**2
    check=set(front)|set(range(1,2*len(law),2))
    err=[L(y)-front.get(y,0) for y in check]
    assert min(err)>=0 and sum(err) <= F(1,cut)
    print("d=%d  targets=%d  partial gap<=%s"%(d,len(check),upper(sum(err))))

if __name__ == "__main__":
    for d in range(1,6):
        verify_tilt(d)


def check_sparse(x,limit):
    initial=x
    R=0
    terms=[]
    for i in range(limit):
        z=3*x+1
        e=(z & -z).bit_length()-1
        r=e-1
        if r:
            terms.append((i,R,r))
            assert (z>>e)+1<=x+1
        R+=r
        x=z>>e
        d=i+1
        rhs=3**d*(initial+1)+sum((2**r0-1)*2**(j+1+R0)*3**(d-1-j)
                                  for j,R0,r0 in terms)
        assert (x+1)*2**(d+R)==rhs
        assert (x+1)*2**(d-len(terms))<=(initial+1)*3**(d-len(terms))

if __name__ == "__main__":
    seeds=list(range(1,1000,2))+[2**k-1 for k in range(2,42)]+[(4**k-1)//3 for k in range(2,42)]
    for x in seeds:
        check_sparse(x,40)
    print("sparse positive sum and growth checks:",40*len(seeds))

