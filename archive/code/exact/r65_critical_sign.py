"""Exact finite identities for R65. No claims about an infinite orbit."""
from fractions import Fraction as F
from collections import Counter
from math import gcd


def T(x):
    return (3*x+1)//2 if x%2 else x//2


def path(x, t):
    q=0
    for _ in range(t):
        q += x % 2
        x = T(x)
    return x,q


def digits(word,n):
    B=q=0
    for j in range(n):
        if (word>>j)&1:
            q+=1
            B=3*B+(1<<j)
    return q,B


def verify_character():
    # Signed phase histogram (65.8), doubled modulus for the parity sign.
    tests=0
    for n in range(1,10):
        M=2**(n+1)
        words=[digits(w,n) for w in range(1<<n)]
        assert len(set(words))==len(words)
        for c in [1,5,-7]:
            for k in range(n+1):
                direct=Counter(((-c*3**k*x)+M//2*(path(x,n)[0]%2))%M
                               for x in range(M))
                via=Counter()
                for q,B in words:
                    d=q-k
                    if d<=0:
                        h=c*3**(-d)*B
                    else:
                        N=3**d
                        z=c*B*pow(M,-1,N)%N
                        assert (c*B-z*M)%N==0
                        h=(c*B-z*M)//N
                    via[h%M]+=2
                assert via==direct
                tests+=1
    return tests


def add(dst,x,weight):
    dst[x]=dst.get(x,F(0))+weight


def combine(*args):
    out={}
    for scalar,table in args:
        for x,v in table.items():
            add(out,x,scalar*v)
    return {x:v for x,v in out.items() if v}


def jump(num,k):
    # Apply T to num/3**k until k odd steps have occurred.
    while k:
        if num%2:
            num=(num+3**(k-1))//2
            k-=1
        else:
            num//=2
    return num


def push_grid(tab,k):
    result={}
    for x,p in tab.items():
        add(result,jump(x,k),p)
    return combine((1,result))


def EO(tab,k):
    even,odd={},{}
    for a,v in tab.items():
        if a%2:
            add(odd,(a+3**(k-1))//2,v)
        else:
            add(even,a//2,v)
    return even,odd


def grid(tab,k,factor=1):
    out={}
    for x,v in tab.items():
        assert x>0
        y=x*3**k*factor
        add(out,(y.numerator+y.denominator-1)//y.denominator,v)
    return out


def check_grid():
    rows=0
    for depth in range(7):
        data={F(1,7):F(1,3),F(2,3):F(1,3),F(1):F(1,3)}
        for _ in range(depth):
            data=iterate(data)
        nxt=iterate(data)
        for k in range(1,7):
            A=grid(data,k)
            even,odd=EO(A,k)
            _,other=EO(grid(data,k+1),k+1)
            half=grid(nxt,k,2)
            half={j//2:2*v for j,v in half.items() if j%2==0}
            assert combine((1,even),(1,other))==half
            defect=combine((1,half),(-1,A))
            assert push_grid(defect,k)==combine((1,push_grid(other,k)),
                                                (-1,push_grid(odd,k-1)))
            rows+=1
    return rows


def iterate(data):
    new={}
    for x,v in data.items():
        add(new,x/2,v/2)
        add(new,(3*x+1)/2,v/2)
    return new


def check_grid_pairing():
    n=0
    for b in range(1,5000):
        if b%3==0:
            continue
        r=next(r for r in range(5,11) if (2**r*b)%9 in (4,7))
        c=(2**r*b-1)//3
        assert c%2 and c%3 and c>2*b
        assert path(c,r)==(b,1)
        assert (1-F(1,2**15*b))**6 >= 1-F(1,2**r*b)
        n+=1
    return n


def check_triangle():
    # Twice-sized uniform as a mixture of translates, residual as two differences.
    plus={0:1,1:-1}
    minus={0:1,-1:-1}
    coeff=Counter()
    for i,a in plus.items():
        for j,b in minus.items():
            coeff[i+j]+=a*b
    assert dict(coeff)=={0:2,1:-1,-1:-1}
    print("K_h-K_2h (units of K_h/4)",sorted(coeff.items()))


block=[]
for width in range(11):
    block.append([(y,q,3**q) for y,q in
                  (path(x,width) for x in range(2**width))])


def fast(x,n):
    t=q=0
    while n:
        r=min(n,10)
        y,i,p=block[r][x%2**r]
        x=(x>>r)*p+y
        t+=r
        q+=i
        n-=r
    return x,q


def sample(m):
    n=2*m
    X=4**m//3**m
    odd=both=excess=negative=0
    for x in range(1,X+1):
        z,q=fast(x,n)
        odd+=z%2
        both+=int(z%4==3)
        excess+=q-m
        negative+=fast(-x,n)[0]%2
        assert (z%4==3)==(z%2 and T(z)%2)
    print(m,X,odd,2*odd-X,both,8*both-X,negative,excess)


if __name__=="__main__":
    check_triangle()
    print("Fourier histograms",verify_character())
    print("grid pushforwards",check_grid())
    print("two-branch parameters",check_grid_pairing())
    print("m X odd 2odd-X class3 8class3-X odd_negative sum(q-m)")
    for m in [8,16,24,28,32,36,40,44]:
        sample(m)

