"""R58. Deterministic finite identities only. Python 3, standard library."""
from fractions import Fraction as Fr
from array import array


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def direct(x):
    branch = 0
    for t in range(10001):
        if x in (5, 16):
            branch = x
        if x == 1:
            return t, branch
        x = step(x)
    raise RuntimeError("unclassified input")


def table(k):
    top = 1 << k
    hit = array("I", [0]) * (top+1)
    branch = bytearray(top+1)
    for x in range(1, top+1):
        if x <= 16:
            hit[x], branch[x] = direct(x)
        else:
            y = step(x)
            t = 1
            while y >= x:
                y = step(y)
                t += 1
                if t > 10000:
                    raise RuntimeError("unclassified input")
            hit[x], branch[x] = t+hit[y], branch[y]
        if x > 8:
            assert branch[x] in (5, 16) and hit[x] >= 4
        if x <= 512 or x % 257 == 0:
            assert direct(x) == (hit[x], branch[x])
    return hit, branch


def energies(table, k):
    n = len(table)
    ones = sum(table)
    assert n == 1 << (k-1)
    rows = []
    for i in range(k-1):
        w = 1 << i
        a, b = table[0::2], table[1::2]
        rows.append(Fr(sum((x-y)**2 for x, y in zip(a, b)), 2*w*n))
        table = [x+y for x, y in zip(a, b)]
    assert sum(rows) == Fr(ones*(n-ones), n*n)
    assert table == [ones]
    return rows


def likelihood(s):
    # A_s means no balanced meeting of x and x+1 up to s.
    # Signs are fair binary digits. Before each digit choose b=+/-1/8
    # from the known prefix. Z=product (1+2*b*sign).
    count = weighted = squared = tilted = norm = norm2 = 0
    for x in range(1 << s):
        y, z = x, x+1
        gap, w, w2 = 0, 1, 1
        for i in range(s):
            sign = 1 if (x >> i) & 1 else -1
            direction = 1 if gap <= 0 else -1
            w *= 4 + direction*sign
            w2 *= 17 + 8*direction*sign
            gap += (z & 1) - (y & 1)
            y, z = step(y), step(z)
        assert w*w == w2
        norm += w
        norm2 += w2
        if y != z or gap:
            count += 1
            weighted += w
            squared += w*w
            tilted += w2
    assert norm == 8**s and norm2 == 34**s
    assert squared == tilted and weighted**2 <= count*squared
    print("s", s, "surviving", count, "P", Fr(count, 2**s),
          "Q", Fr(weighted, norm), "E[Z^2; A_s]", Fr(squared, 32**s))


def main():
    h, b = table(20)
    print("k  size  P5  P16  tau1<=5k  min_joint_hits_in_blocks  middle5/total5")
    for k in (8, 12, 16, 20):
        lo = (1 << (k-1)) + 1
        hi = (1 << k) + 1
        a = [int(c == 5) for c in b[lo:hi]]
        d = [int(c == 16) for c in b[lo:hi]]
        g = [int(t <= 5*k) for t in h[lo:hi]]
        assert all(x+y == 1 for x,y in zip(a,d))
        e = energies(a, k)
        assert e == energies(d, k)
        energies(g, k)
        w = 1 << (k//2)
        mn = min(sum(g[i:i+w]) for i in range(0, len(g), w))
        print(k, len(a), sum(a), sum(d), sum(g), mn,
              sum(e[k//4:3*k//4]) / sum(e))
    likelihood(12)


if __name__ == "__main__":
    main()
