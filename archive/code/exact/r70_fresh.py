"""R70 finite identities. Run with Python 3. No third party dependencies."""
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache

def step(x):
    u = 3*x+1
    return u//(u & -u)

def w(x):
    return F(3*x,3*x+1)

def push(table, debit=False):
    result = defaultdict(F)
    for x,a in table.items():
        result[step(x)] += a*w(x)**2 if debit else a
    return dict(result)

def tables(n, cutoff):
    raw, adj = defaultdict(F), defaultdict(F)
    for u in range(1,cutoff,2):
        x, cost, t = u, F(1,u*u), 0
        entered = (u == 1)
        for j in range(1,n+1):
            cost *= w(x)**2
            r = 3*x+1
            t += (r & -r).bit_length()-1
            x = step(x)
            assert not entered or x < 2*3**j
            entered = (x < 2*3**j)
        assert cost == F(9**n,4**t*x*x)
        raw[x] += F(1,u*u)
        adj[x] += cost
    return dict(raw), dict(adj)

unit = 1 << 64
@lru_cache(None)
def power(a):
    # floor(2^64 * a^(19/40)), comparisons only, no floating point.
    assert a >= 0
    if a == 0:
        return 0
    r = ((a.numerator**19) << (64*40)) // a.denominator**19
    lo, hi = 0, 1 << ((r.bit_length()+39)//40)
    while lo+1 < hi:
        z = (lo+hi)//2
        if z**40 <= r:
            lo = z
        else:
            hi = z
    assert lo**40 <= r < (lo+1)**40
    return lo

assert 3**40 < 18**19
assert 5**5 * 3**8 > 8**8 and (5**5*3**8)**19 < 3**100*4**152
assert 8*sum(F(51,10)**j for j in range(5))/8000 < F(89,100)
assert F(6,5)*F(19,20) > 1
print("constants: OK")
print("n sources nodes_away_from_1 branches_removed W_floor_sum B_floor_sum (units 2^-64)")
groups = 0
for n in range(1,11):
    limit = 2**(n+1)
    v, l = tables(n,limit)
    v1, l1 = tables(n+1,limit)
    assert push(v)==v1 and push(l,True)==l1
    r = {z:v[z]-l[z] for z in v if z!=1}
    assert v[2*3**n-1]>0 and all(a>0 for a in r.values())
    assert all(z<2*3**n for z in v)
    incoming = push(r)
    vn, ln = tables(n+1,2*limit)
    assert all(vn[y]-ln[y]>=a for y,a in incoming.items() if y>1)
    fibers = defaultdict(list)
    for z in r:
        fibers[step(z)].append(z)
    W = sum(map(power,r.values()))
    B = removed = 0
    for y, zs in fibers.items():
        zz = sorted(zs,key=r.get, reverse=True)
        discard = zz if y==1 else zz[1:]
        B += sum(power(r[z]) for z in discard)
        removed += len(discard)
        if y==1 or len(zs)<2:
            continue
        groups += 1
        # Verify the two-sided powers separately for each nontrivial group.
        left = sum(power(r[z]) for z in zs)-power(incoming[y])
        rest = sum(power(r[z]) for z in discard)
        assert 40*(left-1) >= 21*(rest+len(discard)) and left+len(zs)<=rest
        zz = sorted(zs,key=v.get, reverse=True)
        h = zz[0]
        t = {z:w(z)**2*l[z] for z in zs}
        N = sum(power(v[z])-power(t[z]) for z in zz[1:])
        b = v1[y]-v[h]
        P = power(v[h])-power(t[h])-power(v[h]+b)+power(t[h]+b)
        K = N+power(v[h])-power(t[h])-power(v1[y])+power(l1[y])
        err = len(zs)+1
        # 2^(p-1)=power(2)/(2*unit) within 1/(2*unit).
        assert 2*unit*(K-err)>=(2*unit-power(F(2)))*max(0,N-err)
        assert K-err>=P+2 and K+err<=N+P-err
    assert 0<=B<=W and W>0
    print(n,limit//2,len(r),removed,W,B)
print("nontrivial positive sibling groups checked:",groups)
# Use a real finite initial segment of 27 ending at 1, no escape assumption.
path = [27]
while path[-1]!=1:
    path.append(step(path[-1]))
assert len(path)==len(set(path))
by_loc = {x:i for i,x in enumerate(path)}
count = 0
for u in range(1,1024):
    y = u//(u & -u)
    odd_path = [y]
    while y!=1:
        y = step(y)
        odd_path.append(y)
        assert len(odd_path)<10000
    vals = set(odd_path)
    m = next(i for i,z in enumerate(odd_path) if z in by_loc)
    j = by_loc[odd_path[m]]
    for i in range(1,len(path)):
        via_p = path[i] in vals and path[i-1] not in vals
        own = (odd_path[0]==path[i])
        side = m>0 and j==i and odd_path[m-1] not in by_loc
        assert via_p == (own or side) and not (own and side)
        count += 1
print("first-entry label identities checked:",count)
print("finite checks: OK")

# (70.30): two genuinely increasing clocks, one run with empty tables.
def risk_run(clock, cut):
    first = {}
    last = F()
    empty = exits = 0
    for i in range(1,33):
        a, b = clock(i), clock(i+1)
        for u in range(1,cut(i)+1,2):
            if u in first:
                continue
            y, j = u, 0
            while y!=1 and j<clock(33):
                y = step(y)
                j += 1
            first[u] = j if y==1 else clock(33)+1
        mass = sum((F(1,u*u) for u in first if first[u]>a),F())
        hits = sum((F(1,u*u) for u in first if a<first[u]<=b),F())
        direct = F()
        for u in first:
            y = u
            for j in range(a):
                y = step(y)
            if y==1:
                continue
            for j in range(a,b):
                y = step(y)
            if y==1:
                direct += F(1,u*u)
        assert direct==hits and 0<=hits<=mass and mass>=last
        last = mass-hits
        empty += int(not mass)
        exits += int(bool(hits))
    print("risk windows=32 empty=%d with_hits=%d"%(empty,exits))
risk_run(lambda i:i,lambda i:i*i)
risk_run(lambda i:i*(i+1)//2,lambda i:3*i+1)
# Mixed 2-adic / 3-adic progression check: v(y+m)-v(y)=3^(q+ell).
cnt = 0
for t in range(7):
    for ell in range(4):
        m = (2**t)*(3**ell)
        for c in range(1,m+1):
            x,y,q = c,c+m,0
            for j in range(t):
                assert (x-y)%2==0
                q += x%2
                x = (3*x+1)//2 if x%2 else x//2
                y = (3*y+1)//2 if y%2 else y//2
            assert y-x==3**(q+ell)
            cnt += 1
print("mixed residue checks:",cnt)
print("all checks passed")

def charges(a,b,limit):
    v=defaultdict(F)
    for u in range(1,limit+1,2):
        x=u
        for j in range(a):
            x=step(x)
        if x!=1:
            v[x]+=F(1,u*u)
    fibers=defaultdict(list)
    for z,r0 in v.items():
        x=z
        for j in range(a,b):
            x=step(x)
        fibers[x].append(r0)
    charges={y:sum(group,F())-(max(group) if y>1 else F())
             for y,group in fibers.items()}
    return charges, sum(v.values(),F())
for a,b in [(0,1),(1,4),(4,13),(13,15),(15,24),(24,41)]:
    small,ss=charges(a,b,99)
    large,ls=charges(a,b,511)
    assert all(large.get(y,F())>=s for y,s in small.items())
    assert 0<=sum(large.values())-sum(small.values())<=ls-ss
    assert sum(large.values())<=ls
    assert large.get(1,F())==ls-charges(b,b,511)[1]
print("raw blocks: 6 pairs of nested cutoffs, monotonicity and mass bounds OK")
for y in range(3,2048,2):
    if y%3:
        r=1 if y%3==2 else 2
        x,z=[((2**j)*y-1)//3 for j in (r,r+2)]
        assert 1<x<z<6*y and x%2==z%2==1 and step(x)==step(z)==y
print("two explicit parents for each odd unit 1<y<2048: OK")
