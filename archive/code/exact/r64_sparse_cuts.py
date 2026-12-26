"""R64. Positive shortcut T. Finite checks, integer arithmetic only."""
from collections import defaultdict



def T(x):
    return (3*x+1)//2 if x & 1 else x//2


def path(x, n):
    q = 0
    for _ in range(n):
        q += x & 1
        x = T(x)
    return x, q


def floor_root20(n):
    a, b = 0, 1 << (n.bit_length()//20 + 1)
    while a + 1 < b:
        v = (a+b)//2
        if v**20 <= n:
            a = v
        else:
            b = v
    return a


def dates(m):
    y_max = floor_root20(1 << m)
    old, new = defaultdict(dict), defaultdict(dict)
    for z in range(3, y_max+1):
        q, h, y = 0, 10, z
        for t in range(1, m+1):
            q += y & 1
            y = T(y)
            h = min(h, 20*q-11*t)
            if h <= 0:
                break
        if h <= 0:
            continue
        assert h <= 9
        # floor(log_2(z)/lambda)
        r = 0
        while z**20 * 3**(11*(r+1)) >= 1 << (20*(r+1)):
            r += 1
        n = m-r
        old[n][z] = (11*n+19)//20
        for u in range(h):
            n = m
            while (11*n+8-u) % 20 or z**20 * 3**(11*(m-n)+u) > 1 << (20*(m-n)):
                n -= 1
            assert n > 0 and z not in new[n]
            assert z**20 * 3**(11*(m-n)+u) * (1 << 400) > (1 << (20*(m-n))) * 3**220
            new[n][z] = (11*n+8-u)//20
    return old, new


# Chunk lookup uses T^l(2^l a + b) = 3^q a + T^l b.
def table(l):
    return [(z, q, 3**q) for z, q in (path(x, l) for x in range(1 << l))]


chunks = [table(l) for l in range(13)]


def advance(y, n):
    k = 0
    while n:
        v = min(n, 12)
        z, q, p = chunks[v][y & ((1 << v)-1)]
        y, k = (y >> v)*p+z, k+q
        n -= v
    return y, k


def cuts(m):
    old, new = dates(m)
    days = sorted(set(old) | set(new))
    bound = floor_root20((1 << (20*(m+1))) // 3**(11*(m+1)))
    distinct = double = phase = 0
    witness = None
    for x in range(1, bound+1):
        y, k, last = x, 0, 0
        hits, cnt = [], 0
        for n in days:
            y, q = advance(y, n-last)
            last, k = n, k+q
            if old[n].get(y) == k:
                hits.append((n, y, k))
            if new[n].get(y) == k:
                cnt += 1
            if y <= 2:
                break
        assert cnt <= 1 and len(hits) <= 2
        distinct += bool(hits)
        phase += cnt
        if len(hits) == 2:
            double += 1
            (t, z, i), (u, w, j) = hits
            assert (u-t)%20 == 9 and z > 2*w and 20*(j-i)-11*(u-t) == 1
            if witness is None:
                witness = x, hits
    print(m, bound, sum(map(len, old.values())), distinct, double, phase, witness)


def clock(m):
    n = 2*m
    X = 4**m//3**m
    votes, counts = [0]*3, [0]*4
    below = s = score = 0
    for x in range(1, X+1):
        z, k = advance(x, n)
        votes[(k > m)-(k < m)+1] += 1
        counts[z % 4] += 1
        score += (z & 1)+(T(z) & 1)-1
        s += k-m
        below += k < m and 4*(m-k)**2 > 2*m
    assert sum(votes) == sum(counts) == X
    assert score == counts[3]-counts[0]
    print(m, X, *votes, below, s, *counts, score)


def frequency_check():
    # Equality of signed exponent counts implies the exact identity at all roots.
    cases=0
    for r in range(8):
        M=2**(r+1)
        base=[2*(path(x,r)[0]&1)-1 for x in range(M)]
        for h in range(2*M):
            j=h*pow(3,-1,M)%M
            delta=[0]*(2*M)
            rev=[0]*(2*M)
            for x in range(2*M):
                v=2*(path(x,r+1)[0]&1)-1
                delta[(-h*x)%(2*M)] += v
                rev[(h*x)%(2*M)] += v
                rev[(-h*x)%(2*M)] -= 2*(path(-x,r+1)[0]&1)-1
            for y,v in enumerate(base):
                delta[(-2*h*y)%(2*M)] -= v
                delta[(4*j-h-2*j*y)%(2*M)] -= v
            assert not any(delta) and not any(rev)
            cases+=1
    print("Fourier recurrence and reflection, exact cases",cases)


def witness(z,n,q,width=300):
    states=[(0,z)]
    for j in range(q):
        opts=[]
        for s,y in states:
            for e in range(1,min(13,n-(q-j)+2-s)):
                u=(y<<e)-1
                if u%3==0 and u%9:
                    opts.append((s+e,u//3))
        if not opts:
            raise ValueError('empty beam')
        opts.sort()
        states=opts[:width]
    s,y=states[0]
    return y<<(n-s)

def sharp(m,z,n,k):
    x=witness(z,n,k)
    print(m,x,end=" ")
    assert path(x,n)==(z,k)
    for t in [n,n+9]:
        y,q=path(x,t)
        assert q==(11*t+19)//20
        assert 3<=y and y**20<=1<<m
        r=m-t
        assert y**20*3**(11*r)>=1<<(20*r)
        assert y**20*3**(11*(r+1))<1<<(20*(r+1))
        b,a,h=y,0,100
        for j in range(1,m+1):
            a+=b&1
            b=T(b)
            h=min(h,20*a-11*j)
        assert h>=1
        print((t,y,q,h),end=" ")
    print()

if __name__ == "__main__":
    frequency_check()
    print("m source (t,z,q,h) (u,w,q,h)")
    sharp(412,1550071,252,139)
    sharp(432,3114743,264,146)
    for x in range(1, 500):
        for n in range(140):
            assert advance(x, n) == path(x, n)
    print("m X minority tie majority F1_count sum_q_minus_m mod0 mod1 mod2 mod3 excess_3_0")
    for m in (8,16,24,28,32,36,40,44,48):
        clock(m)
    print("m max_x Y_m distinct double phase_full witness")
    for m in (48,64,72,80,88,96,100,104,108,112,116,120,124,128,132,136,140):
        cuts(m)

