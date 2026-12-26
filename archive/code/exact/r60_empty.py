"""R60. Exact finite checks. Run from project root with Python 3."""
from fractions import Fraction
from functools import lru_cache


def minimum_costs():
    costs = [999, 0, 0]
    for depth in range(1, 10):
        m = len(costs)
        new = [999] * (3*m)
        for x in range(1, 3*m):
            if x % 3 == 0:
                continue
            best = 4*depth
            z = x
            for e in range(1, 4*depth+1):
                if e+depth-1 >= best:
                    break
                z = 2*z % (3*m)
                if z % 3 == 1:
                    best = min(best, e+costs[z//3])
            new[x] = best
        assert all(new[x] == 1+new[2*x % (3*m)] for x in range(1, 3*m, 3))
        a = Fraction(sum(new[1::3]), m)
        print("L =", depth, "mean(1 mod 3) =", a)
        costs = new
        yield costs
    assert a == Fraction(352658, 19683)


def check_cost(tables):
    count = 0
    for x in range(1, 2**13+1):
        y, q = x, 0
        for t in range(1, 14):
            if y & 1:
                q += 1
                y = 3*y+1
            y //= 2
            if 2 <= q <= 10:
                table = tables[q-2]
                assert y % 3 and table[y % len(table)] <= t
                count += 1
    print("inverse implications checked =", count)


@lru_cache(None)
def numerator(t, y):
    if t == 0:
        return 1
    h = numerator(t-1, 2*y % (3**(t-1)))
    if y % 3 == 2:
        h += 3*numerator(t-1, (2*y-1)//3)
    return h


def check_output(t):
    weights = [0]*(3**t)
    for x in range(2**t):
        y, q = x, 0
        for _ in range(t):
            if y & 1:
                q += 1
                y = 3*y+1
            y //= 2
        for i in range(y % (3**q), len(weights), 3**q):
            weights[i] += 3**q
    assert all(w == numerator(t, i) for i, w in enumerate(weights))
    assert sum(weights) == 6**t
    print("H depth =", t, "classes =", len(weights), "mean =", Fraction(sum(weights), 6**t))


if __name__ == "__main__":
    check_cost(list(minimum_costs()))
    check_output(9)
