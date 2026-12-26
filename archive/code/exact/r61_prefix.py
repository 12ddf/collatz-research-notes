"""Exact shortcut calculation for (61.27) and (61.30), no orbit assumption."""
from collections import defaultdict
from fractions import Fraction as F


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def g(x):
    return (F(3, 2*x-1) if x % 3 == 2 else F(0))-F(1, 2*x)


def push(d):
    r = defaultdict(F)
    for x, z in d.items():
        r[step(x)] += z
    return r


def norm(d):
    return sum((abs(w) for x, w in d.items() if x >= 3), F(0))


def loss_test():
    print("v   E_v         to_4        other_cancel   next_shell   next_E")
    current = defaultdict(F, {x:g(x) for x in (1, 2)})
    for x in range(3, 5):
        current[x] = g(x)
    for _ in range(2):
        current = push(current)
    for v in range(2, 14):
        hit = abs(current.get(4, F(0)))
        cancel = F(0)
        for y, u in current.items():
            if y >= 3 and y % 2:
                w = current.get(3*y+1, F(0))
                if w*u < 0:
                    cancel += 2*min(abs(u), abs(w))
        frozen = push(current)
        assert norm(current)-norm(frozen) == hit+cancel
        new = defaultdict(F)
        for x in range(2**v+1, 2**(v+1)+1):
            y = x
            for _ in range(v+1):
                y = step(y)
            new[y] += g(x)
        updated = frozen.copy()
        for x, z in new.items():
            updated[x] += z
        assert abs(norm(updated)-norm(frozen)) <= norm(new)
        vals = norm(current), hit, cancel, norm(new), norm(updated)
        print(f"{v:2d}", *(f"{float(a):.9f}" for a in vals))
        current = updated


def inverse_table(y, depth):
    nodes = [y]
    out = []
    for _ in range(depth+1):
        out.append(sum((F(1, x) for x in nodes), F(0)))
        nodes = ([2*x for x in nodes]
                 + [(2*x-1)//3 for x in nodes if x % 3 == 2])
    return out


def check_triangle():
    tests = 0
    for y in range(1, 19):
        table = inverse_table(y, 12)
        for v in range(1, 5):
            for h in range(1, v+1):
                total = F(0)
                for i in range(2*h+1):
                    weight = F(h-abs(i-h), h)
                    total += weight*(table[v+i+1]-table[v+i]) if weight else 0
                assert total == (sum(table[v+h+1:v+2*h+1])-sum(table[v+1:v+h+1]))/h
                tests += 1
    print("exact triangular identities =", tests)


if __name__ == "__main__":
    loss_test()
    check_triangle()

