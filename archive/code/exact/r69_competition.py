"""Finite checks for R69. Only Python integers and Fraction are used."""
from fractions import Fraction as F
from itertools import product


def log_bounds(x, terms=28):
    # ln x = 2 atanh((x-1)/(x+1)), x >= 1. Geometric tail bound.
    assert x >= 1
    z = (x - 1) / (x + 1)
    lo = sum(2*z**(2*j+1)/(2*j+1) for j in range(terms))
    return lo, lo+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))


def entropy_tests():
    a, A = log_bounds(F(3))
    b, B = log_bounds(F(2))
    d, D = 2*b, 2*B
    pl, pu = F(609089767,10**9), F(609089769,10**9)
    for p, sign in [(pl, 1), (pu, -1)]:
        l, u = log_bounds(1/p)
        v, w = log_bounds(1/(1-p))
        if sign == 1:
            assert l+(1/p-1)*v>A
        else:
            assert u+(1/p-1)*w<a
    tl, tu = log_bounds(1/(1-pl))[0]/D, log_bounds(1/(1-pu))[1]/d
    rl, ru = pl*a/D, pu*A/d
    assert F(19,40)<rl<ru<F(49,100)<tl<tu<1
    assert 3*rl>2*tu
    assert 20*(1-ru/tl)>2 and 20*rl*(1/tu-1)>2
    # Binary entropy decreases above 1/2.
    q = F(63092975,10**8)
    assert F(1,2)<q<b/A
    hq = (q*log_bounds(1/q)[1]+(1-q)*log_bounds(1/(1-q))[1])/b
    assert hq<F(949956,10**6)
    for name, l, u in [('p',pl,pu),('t',tl,tu),('r',rl,ru),
                       ('alpha',rl/tu,ru/tl),('3alpha/2',3*rl/(2*tu),3*ru/(2*tl))]:
        print(f'{name}: {int(l*10**8)} < 10^8 * value < {int(u*10**8)+1}')
    print('h < 949956/1000000. Both exponential tails have power > 2.')


def step(z):
    t = 3*z+1
    s = (t & -t).bit_length()-1
    return t >> s, s


def ingress():
    count = 0
    for n in range(8):
        m = 3**n
        for b in range(1, 2*m, 2):
            seen = set()
            for k in range(1, 257):
                z = b+2*m*k
                y, e = step(z)
                if y < 6*m:
                    j = k.bit_length()-1
                    assert e>j and j not in seen
                    assert (3*b+1+6*m*k) % 2**(j+1)==0
                    seen.add(j)
                    count += 1
    print('Checked exterior-to-interior edges:',count)


def cylinders():
    count = 0
    for n in range(1,7):
        pairs = set()
        for word in product(range(1,6), repeat=n):
            c, e, y = 0, 0, 0
            for i, s in enumerate(word):
                c, e = c*2**s+3**i, e+s
            for s in reversed(word):
                y = (3*y+1)*pow(2**s, -1, 3**n) % (3**n)
            assert (2**e*y-c) % 3**n==0
            assert (e,c) not in pairs
            pairs.add((e,c))
            z = y if y%2 else y+3**n
            u=z
            for s in word:
                assert (2**s*u-1)%3==0
                u=(2**s*u-1)//3
            assert 2**e*z == 3**n*u+c and u>0 and u%2
            count+=1
    print('Checked exact words, residues and positive integer lifts:',count)


def first_entries():
    # All finite test orbits close. Proved by explicit repetition within limit.
    def path(a):
        pos, route = {}, []
        while a not in pos:
            assert len(route)<1000
            pos[a] = len(route)
            route.append(a)
            a = step(a)[0]
        return route, a
    paths = {a:path(a) for a in range(1,2049,2)}
    samples = 0
    for a in (1,3,7,27,97,871):
        ray=set(paths[a][0])
        for h in (8,32,128,512):
            for u,(p,cycle) in paths.items():
                m=next((i for i,v in enumerate(p) if v in ray),None)
                if m is None or m==0:
                    continue
                z=p[m-1]
                assert z not in ray and step(z)[0] in ray
                if min(p[:m])>h:
                    v=u
                    while v>h:
                        v=v//2 if v%2==0 else (3*v+1)//2
                    assert v//(v&-v) in ray
                    samples+=1
    print('Checked first landings following high prefixes:',samples)



def filtered_table():
    # Inner sums in (69.24) for all retained intermediate representatives,
    # with all real sources below a fixed bound. Compare a direct sum.
    counts=0
    for n in range(1, 14):
        paths=[]
        for x in range(1, 513, 2):
            points=[x]
            costs=[F(1,x*x)]
            for _ in range(n):
                v=points[-1]
                points.append(step(v)[0])
                costs.append(costs[-1]*F(3*v,3*v+1)**2)
            paths.append((points,costs))
        previous={}
        for j in range(n+1):
            table={}
            direct={}
            for points, costs in paths:
                v=points[j]
                if v<2*3**j:
                    table[v]=table.get(v,0)+costs[j]
                    y=points[n]
                    direct[y]=direct.get(y,0)+costs[n]
                else:
                    assert points[0]+1 >= 2*2**j
            for i in range(j,n):
                temp={}
                for v,mass in table.items():
                    y=step(v)[0]
                    assert y<2*3**(i+1)
                    temp[y]=temp.get(y,0)+mass*F(3*v,3*v+1)**2
                table=temp
            assert table==direct
            assert all(direct.get(y,0)>=w for y,w in previous.items())
            previous=direct
            counts+=1
    print('Checked finite-source (n,j) tables:',counts)


if __name__ == '__main__':
    entropy_tests()
    ingress()
    cylinders()
    first_entries()
    filtered_table()

