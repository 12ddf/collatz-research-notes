"""Small exact consistency tests of (54.9) and (54.12)--(54.17)."""
from collections import defaultdict
from fractions import Fraction as Q

def step(x):
    return (3*x+1)//2 if x%2 else x//2

def g(r):
    return Q(3*(r%3==2)-1,2)

def eps(t):
    # Histogram of raw affine offsets for all t-bit parity words.
    rows = defaultdict(int)
    powers = [3**p for p in range(t+2)]
    for w in range(2**t):
        p = b = 0
        for i in range(t):
            if (w>>i)&1:
                b = 3*b+(1<<i)
                p += 1
        mod = powers[p+1]
        for r in range(3):
            rows[p,(b+powers[p]*r)%mod] += 2 if r==2 else -1
    return Q(sum(map(abs,rows.values())),6*2**t)

def complete(t):
    # Independent calculation comparing the exact (p, T^t x) histograms of
    # one integer block with (54.12) before edge correction.
    h = defaultdict(int)
    for n in range(1,3*2**t+1):
        x, p = n,0
        for _ in range(t):
            p += x%2
            x = step(x)
        h[p,x % (3**(p+1))] += 2 if n%3==2 else -1
    return Q(sum(map(abs,h.values())),6*2**t)

def power_mass(y,x):
    if x <= 0 or x <= y:
        return Q(0)
    return (1-Q(y,x))/x

def triangle(y,x):
    return max(0,Q(y-abs(2*x-2*y),4*x*x))

def check_window(y):
    total = Q(0)
    for x in range(1,3*y+1):
        v = power_mass(y,2*x)-power_mass(y,x)
        if x%3==2:
            v += power_mass(y,(2*x-1)//3)
        err = (power_mass(y,Q(2*x-1,3))-power_mass(y,Q(2*x,3))) if x%3==2 else 0
        assert abs(err) <= Q(3,x*x)
        assert v == triangle(y,x) + g(x)*power_mass(Q(3*y,2),x)+err
        total += triangle(y,x)
    return total

def tagged(nmax,cut):
    # For exact equality tests keep fractions and use small depths.
    cells = defaultdict(Q)
    layer = [(4,0)]
    for n in range(nmax+1):
        for x,k in layer:
            cells[n,k] += Q(1,x)
        layer = [(2*x,k) for x,k in layer]+[((2*x-1)//3,k+1) for x,k in layer if x%3==2]
    err = defaultdict(Q)
    for start in range(1,4*2**cut+1):
        x,k = start,0
        for t in range(nmax):
            if x==4:
                if (1<<t) <= 2**cut * 3**k:
                    err[t,k] += Q(3*(start%3==2),2*start-1)-Q(1,2*start)
                break
            k += x%2
            x = step(x)
    approx = {0:Q(1,4)}
    loss = Q(0)
    worst = Q(0)
    for n in range(nmax):
        a = defaultdict(Q)
        for k in range(n+1):
            d = cells[n+1,k+1]-(cells[n,k]+cells[n,k+1])/2
            if 2**n<=2**cut*3**k:
                assert d==err[n,k]
            else:
                loss += abs(d)
            a[k] += approx[k]/2
            a[k+1] += approx[k]/2+err[n,k]
        approx = a
        worst = max(worst,sum(abs(a[k]-cells[n+1,k]) for k in range(n+2)))
        assert worst<=loss
    return worst,loss

def interval(x):
    lo=x*10**10
    return (lo.numerator//lo.denominator, -((-lo.numerator)//lo.denominator))

if __name__ == '__main__':
    print("t epsilon_t (exact), checked against one integer block")
    for t in range(13):
        val = eps(t)
        assert val == complete(t)
        print(t,val)
    print("Y total triangle weight / units 1e-10")
    for y in [4,16,64,256,1024]:
        print(y, interval(check_window(y)))
    print("nmax H maximum l1 error; omitted absolute sum / units 1e-10")
    for cut in [3,5,7,9,11]:
        print(22,cut,*map(interval,tagged(22,cut)))

