"""R47. Exact integer certificate for the scaled atom at -1. Python 3.11."""
from fractions import Fraction as F

D, H = 36, 50
rho, sigma = F(19, 20), F(7, 8)
assert rho**5 > F(3,4) and sigma**5 > (F(3,5)**5)*6

def certificate(D, H):
    # Reverse first-hit tree for (3u-1)/2.  Cost a-1, skip only 1 -> 1.
    counts = [0]*(D+1)
    edge = [0, 0]
    stack = [(1, 0, 0)]
    while stack:
        u, d, h = stack.pop()
        assert u % 2 == 1 and u >= 1 and (u == 1) == (h == 0)
        counts[d] += 1
        if h >= H-1 or u % 3 == 0:
            continue
        c = 2 if u == 1 else (0 if u % 3 == 1 else 1)
        while d+c <= D:
            v, rem = divmod((u << (c+1))+1, 3)
            assert rem == 0 and v > 1 and (c > 0 or v < u)
            stack.append((v, d+c, h+1))
            c += 2
        assert D+1 <= d+c <= D+2
        edge[d+c-D-1] += 1
    S = sum(F(n, 1 << d) for d,n in enumerate(counts))
    R = F(2*edge[0]+edge[1], 3*(1<<D))
    # All h>=H. Upper bound by number of positive integers, not just odd ones.
    T1 = 5*H*F(3,4)**H
    T2 = F(3,4)**H * rho/(1-rho)
    T3 = sigma**(5*H+1)/(1-sigma)
    U = S + H*F(3,2)*R + T1+T2+T3
    return counts, edge, S, R, T1, T2, T3, U

def show(x):
    scale = 10**12
    return f"[{(x*scale).__floor__()},{(x*scale).__ceil__()}]/10^12"

if __name__ == "__main__":
    counts, edge, S, R, T1, T2, T3, U = certificate(D,H)
    print("D,H",D,H)
    print("counts",counts)
    print("edge",edge)
    print("S,R",S,R)
    for label,value in (("S",S),("75R",75*R),("T1",T1),("T2",T2),("T3",T3),("U",U)):
        print(label,show(value))
    assert F(1462,1000) < S < U < F(1463,1000)
    print("PASS")
