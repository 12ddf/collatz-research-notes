"""R59: finite checks of balanced runs, mixed days and fixed odd moduli."""
from collections import Counter
from fractions import Fraction as Fr
from math import comb


def trace(x, n):
    odd = 0
    for _ in range(n):
        if x & 1:
            x = (3*x+1)//2
            odd += 1
        else:
            x //= 2
    return x, odd


def balanced_runs(n):
    # Scan exactly one period of start positions plus enough wrap-around
    # to finish its last run. A whole period includes both extreme words.
    period = 1 << n
    start, last = 0, trace(0, n)
    lengths = Counter()
    longest = (0, 0, ())
    for x in range(1, 2*period+1):
        key = trace(x, n)
        if key == last:
            continue
        length = x-start
        if start >= period:
            break
        assert length < period
        lengths[length] += 1
        if length > longest[0]:
            longest = length, start, last
        start, last = x, key
    assert sum(l*c for l,c in lengths.items()) == period  # 0 is a singleton
    counts = [sum(max(0, l-d+1)*c for l,c in lengths.items())
              for d in (2, 4, 8, 16, 32)]
    d, x0, (y0,q0) = longest
    assert q0 >= d.bit_length()-1
    # Repeat the winning residue cylinder on two different rows.
    for row in (1, 11):
        for j in range(d):
            assert trace(x0+j+row*period,n) == (y0+row*3**q0,q0)
    print(n, period, d, x0, y0, q0, *counts)


def check_columns(n, g):
    # Columns for the three lifts of 1 mod g. Compare numerators from words
    # with an independent enumeration of the input AP, modulo each output period.
    period = 1 << n
    expected = [Counter() for _ in range(3)]
    direct = [Counter() for _ in range(3)]
    masses = Counter()
    for x in range(period):
        y, q = trace(x, n)
        num = (y << n) - 3**q*x
        masses[q] += 1
        mod = g*3**(q+1)
        inv = pow(period, -1, mod)
        for a in range(3):
            z = (num+3**q*(1+g*a))*inv % mod
            expected[a][q,z] += 1
    assert all(masses[q] == comb(n, q) for q in range(n+1))
    for a in range(3):
        for row in range(period):
            y, q = trace(1+g*a+3*g*row, n)
            direct[a][q, y % (g*3**(q+1))] += 1
    assert expected == direct
    tv = sum((direct[0]-direct[1]).values())
    print("columns",n,g,"TV",Fr(tv,period))


def check_gap():
    # Given low bits, the two lifts provide the same or opposite next parities.
    pairs = 0
    for n in range(1, 10):
        for x in range(1 << n):
            for h in (1, 7, 13):
                y, q = trace(x, n)
                z, p = trace(x+h, n)
                a, b = trace(x+(1 << n), n), trace(x+h+(1 << n), n)
                assert a == (y+3**q,q) and b == (z+3**p,p)
                for w in (0,1):
                    delta = trace(x+h+(w << n),n+1)[1]-trace(x+(w << n),n+1)[1]
                    assert delta == p-q+(1-2*w)*((z & 1)-(y & 1))
                pairs += 1
    print("pairs", pairs)


if __name__ == "__main__":
    print("n period maxD start image q fusedD2 D4 D8 D16 D32")
    for n in (6, 10, 14, 18, 20):
        balanced_runs(n)
    for g in (1, 3, 5, 9, 25):
        check_columns(12, g)
    check_gap()
