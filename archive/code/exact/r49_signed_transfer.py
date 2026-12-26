"""Integer enclosures for R49.  Python 3.11 or later, no third party packages."""
from collections import defaultdict
from argparse import ArgumentParser

BITS, PAD = 80, 160
UNIT = 1 << BITS

def syracuse(x):
    t = 3*x + 1
    return t // (t & -t)

def signed_round(num, den):
    return num//den if num >= 0 else -((-num)//den)

def next_rho(old):
    """Lower approximations in units of 2**(-BITS), by R48 reverse doubling."""
    m = 3*len(old)
    layer = [0]*m
    i, h = pow(2, PAD, m), 0
    for _ in range(PAD+2*len(old)):
        y = i
        i = (y+(y%2)*m)//2
        h = (h + (3*old[y//3] if y%3 == 1 else 0))//2
        layer[i] = h
    assert i == 1
    return layer

def transport(v, n):
    """Return numerator of lazy norm, average absorbed absolute mass, cancellation."""
    original = sum(map(abs,v.values()))
    live_norm, hit, canceled = original, 0, 0
    for _ in range(n):
        after = defaultdict(int)
        removed = 0
        for a,mass in v.items():
            after[a] += mass
            y = syracuse(a)
            if y == 1:
                removed += abs(mass)
            else:
                after[y] += mass
        new_norm = sum(map(abs,after.values()))
        hit = 2*hit + removed
        canceled = 2*canceled + 2*live_norm - removed - new_norm
        v, live_norm = after, new_norm
    assert canceled >= 0 and live_norm+hit+canceled == (original<<n)
    return live_norm,hit,canceled

def run(N):
    Y = 2*3**N
    old, prev, diff = [UNIT], [0], [UNIT]
    correction = {}
    # mantissa error bound on rho, old and previous
    err, olderr = 0,0
    E = 0
    print("n   Habs         Uabs>1       lazy_abs     hit          cancel       signed>1     bound")
    for n in range(1,N+1):
        pushed = defaultdict(int)
        for x,v in correction.items():
            pushed[syracuse(x)] += v
        for x in range(1,Y,2):
            w = signed_round(diff[x%len(diff)], x*(3*x+1))
            if w:
                pushed[syracuse(x)] += w
        E += (Y//2)*(1+err+olderr)
        correction = pushed
        prev, old = old, next_rho(old)
        olderr, err = err, 3*err+2
        assert (2**n)*UNIT < 2**PAD
        m = len(old)
        assert 0 <= m*UNIT-sum(old) <= m*err
        diff = [v-prev[j%len(prev)] for j,v in enumerate(old)]
        v, absH = {}, 0
        for a in range(1,2*m,2):
            dh = signed_round(diff[a%m],a)
            absH += abs(dh)
            x = dh + correction.get(a,0)
            if a!=1 and x:
                v[a] = x
        norm = sum(map(abs,v.values()))
        lazy,hit,cancel = transport(v,n)
        total_error = E + m*(1+err+olderr)
        # Correction tail < 0.55*n/Y. Display error rounded upwards.
        bound = (total_error*10**10+UNIT-1)//UNIT + (55*n*10**8+Y-1)//Y + 1
        def decimal(val,shift=0):
            a = (abs(val)*10**10)//(UNIT<<shift)
            return ("-" if val<0 else "")+str(a//10**10)+"."+str(a%10**10).zfill(10)
        print(n,decimal(absH),decimal(norm),decimal(lazy,n),decimal(hit,n),
              decimal(cancel,n),decimal(sum(v.values())),str(bound)+"e-10",flush=True)

if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("depth",nargs="?",type=int,choices=range(1,13),default=10)
    run(parser.parse_args().depth)
