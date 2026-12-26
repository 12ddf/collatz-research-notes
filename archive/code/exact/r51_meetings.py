"""Integer shortcut counts for R51 (51.20), (51.28), without the return mask.
Run from project root with python code/exact/r51_meetings.py
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import sqrt

def T(x):
    return (3*x+1)//2 if x & 1 else x//2

def run(n, H=100):
    X, m = 1 << n, 5*n

    @lru_cache(None)
    def stays(b, t):
        if b <= 2:
            return False
        return stays(T(b), t-1) if t else True

    # Counts for the complete interval. Only 1 and 2 can be dropped forever.
    w = dict.fromkeys(range(3, X+1), 1)
    first = Counter()
    for j in range(m):
        nxt = {}
        for a, size in w.items():
            b = T(a)
            if b <= 2:
                continue
            if a & 1:
                even_arm = w.get(2*b, 0)
                if even_arm and stays(b, m-j-1):
                    assert b % 3 == 2 and a == (2*b-1)//3
                    first[b] += 2*size*even_arm
            nxt[b] = nxt.get(b, 0)+size
        w = nxt
    total = sum(w.values())
    second = sum(v*v for v in w.values())
    assert second == total+sum(first.values())
    if n <= 8:
        paths = {}
        for x in range(1, X+1):
            p = [x]
            for _ in range(m):
                p.append(T(p[-1]))
            if p[-1] > 2:
                paths[x] = p
        assert Counter(p[-1] for p in paths.values()) == w
        brute = Counter()
        for x, y in combinations(paths, 2):
            a, b = paths[x], paths[y]
            if a[-1] == b[-1]:
                brute[next(r for r, s in zip(a, b) if r == s)] += 2
        assert brute == first
    peak = max(w.values(), default=0)
    high = sum(v for b,v in first.items() if b>H)
    return (n, X, total, peak, second, high,
            f"{sqrt(n)*peak/X:.6f}", f"{sqrt(n)*second/(X*X):.6f}")

if __name__ == "__main__":
    print("N 2^N surviving max_count pair_count offdiag_first_gt100 sqrtN_M sqrtN_P")
    for n in [*range(1, 9), 10, 12, 14, 16, 18, 20]:
        print(*run(n))
    print("OK: forward and fork counts agree. Direct pair check passed for N=1..8.")
