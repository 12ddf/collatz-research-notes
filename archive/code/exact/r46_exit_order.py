"""Finite checks of R46 (46.5) and the segment covering in (46.11)."""
from collections import Counter
from itertools import accumulate


def step(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def trace(n):
    out = [n]
    while n > 1:
        n = step(n)
        out.append(n)
        assert len(out) < 3000, "finite check exceeded its horizon"
    return out


def check_lists(x, paths):
    # A tree is labelled by the vertex immediately before the first exit.
    roots, dates = [None], [None]
    for p in paths[1:x+1]:
        t = next((i for i, n in enumerate(p) if n > x), None)
        roots.append(None if t is None else p[t-1])
        dates.append(t)
    pop = Counter(w for w in roots if w is not None)
    count = late_nonzero = 0
    for h in sorted({1, 3, 7, 16, x // 4, x // 2, x}):
        low = [None] + [next(i for i, n in enumerate(p) if n <= h)
                        for p in paths[1:x+1]]
        for j in (0, 1, 3, 5, 8, 11):
            early, low_pop = Counter(), Counter()
            late = 0
            for n in range(1, x + 1):
                t = dates[n]
                if t is not None and t <= j:
                    early[roots[n]] += 1
                    continue
                late += int(t is not None and t < low[n])
                u = paths[n][low[n]]
                if roots[u] is not None:
                    low_pop[roots[u]] += 1
            assert max(early.values(), default=0) <= (1 << j) - 1
            late_nonzero += int(late > 0)
            for s in (1, 2, 4, 8, 16, 32, 128, x):
                # Max absolute discrepancy over ALL lists is the larger
                # of the total positive and the total negative discrepancy.
                diff = [v - low_pop[w] for w, v in pop.items() if v >= s]
                sup = max(sum(max(0, z) for z in diff), sum(max(0, -z) for z in diff))
                assert sup * s <= x * (1 << j) + late * s
                count += 1
    return count, late_nonzero


def check_segments(paths):
    # Test every odd position before the low hit as a potential B-visit.
    bad = skipped = visits = cases = 0
    for n in range(3, len(paths), 2):
        p = paths[n]
        first_min = list(accumulate(p, min))
        K = (n - 1).bit_length()
        for h in (1, 5, 13, 32, 95, 256, 1023):
            if n <= h:
                continue
            cases += 1
            end = next(i for i, v in enumerate(p) if v & 1 and v <= h)
            owned = set()
            hit_bad = False
            for k in range(K, 0, -1):
                r = 1 << k
                if r <= h:
                    break
                i = next(t for t, v in enumerate(p) if v & 1 and v <= r)
                if p[i] <= r // 2:
                    skipped += 1
                    continue
                assert i <= K * (K + 1) and 2 * first_min[i] > r
                block = [p[i]]
                for _ in range(k):
                    block.append(step(block[-1]))
                # d=1/2, peak cap r^(5/4). Compare exact powers.
                if 2 * block[-1] > r or max(block)**4 > r**5:
                    hit_bad = True
                    bad += 1
                    break
                nxt = next(t for t, v in enumerate(p) if v & 1 and 2*v <= r)
                assert i < nxt <= i + 2*k
                for t in range(i, min(nxt, end)):
                    if p[t] & 1:
                        assert t not in owned and t <= K * (K+1)
                        assert 2*first_min[t] > r and p[t]**4 <= r**5
                        owned.add(t)
                        visits += 1
            # If a bad entry occurs its record alone suffices.
            if hit_bad:
                continue
            assert owned == {t for t in range(end) if p[t] & 1}
    return cases, skipped, bad, visits


if __name__ == "__main__":
    caps = (31, 64, 127, 257, 1000, 2048, 4095, 8192, 16384)
    paths = [[]] + [trace(n) for n in range(1, max(caps)+1)]
    counts = [check_lists(x, paths) for x in caps]
    print("caps, list-parameter checks, (X,H,J) with late exit:",
          len(caps), *map(sum, zip(*counts)))
    print("source-threshold pairs, skipped levels, first bad entries, assigned odd visits:",
          *check_segments(paths))
