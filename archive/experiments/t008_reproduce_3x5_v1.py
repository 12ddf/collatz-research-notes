"""Two exact classifiers; no prespecified cycles. Python standard library only."""
import argparse
import array
import collections
import hashlib
import json
from pathlib import Path
import platform
import sys
import time
import zlib


def canonical(values):
    i = values.index(min(values))
    return tuple(values[i:] + values[:i])


def classify_shortcut(limit, step_cap):
    # All integers; each step is exactly T_5, no odd compression.
    cache, cycles = {}, {}
    labels = array.array('H', [0]) * limit
    stats = dict(executed_steps=0, max_explored_path=0, max_observed_integer=1)
    for start in range(1, limit):
        path, positions, n = [], {}, start
        while n not in cache and n not in positions and len(path) < step_cap:
            positions[n] = len(path)
            path.append(n)
            stats['max_observed_integer'] = max(stats['max_observed_integer'], n)
            n = n // 2 if n % 2 == 0 else (3 * n + 5) // 2
            stats['executed_steps'] += 1
        stats['max_observed_integer'] = max(stats['max_observed_integer'], n)
        stats['max_explored_path'] = max(stats['max_explored_path'], len(path))
        if n in cache:
            tag = cache[n]
        elif n in positions:
            whole = canonical(path[positions[n]:])
            odd = canonical([x for x in whole if x % 2])
            tag = min(odd)
            assert tag not in cycles or cycles[tag]['odd'] == list(odd)
            cycles[tag] = dict(odd=list(odd), shortcut=list(whole))
        else:
            # Unknowns are retained with label zero, never called divergent.
            continue
        for x in path:
            cache[x] = tag
        labels[start] = tag
    stats['cache_entries'] = len(cache)
    return labels, cycles, stats


def classify_syracuse(limit, step_cap):
    # Only odd nodes; remove the complete power of two in one step.
    memo, cycles = {}, {}
    labels = array.array('H', [0]) * limit
    stats = dict(executed_odd_steps=0, max_explored_odd_path=0,
                 max_observed_integer=1)
    for start in range(1, limit):
        n = start
        while not n & 1:
            n >>= 1
        route, seen = [], {}
        while n not in memo and n not in seen and len(route) < step_cap:
            seen[n] = len(route)
            route.append(n)
            x = 3 * n + 5
            stats['max_observed_integer'] = max(stats['max_observed_integer'], x)
            v = (x & -x).bit_length() - 1
            n = x >> v
            stats['executed_odd_steps'] += 1
        stats['max_explored_odd_path'] = max(stats['max_explored_odd_path'], len(route))
        if n in memo:
            tag = memo[n]
        elif n in seen:
            cyc = canonical(route[seen[n]:])
            tag = min(cyc)
            assert tag not in cycles or cycles[tag] == list(cyc)
            cycles[tag] = list(cyc)
        else:
            continue
        for x in route:
            memo[x] = tag
        labels[start] = tag
    stats['cache_entries'] = len(memo)
    return labels, cycles, stats


def certificate(odd, shortcut):
    valuations = []
    for i, n in enumerate(odd):
        x = 3 * n + 5
        r = (x & -x).bit_length() - 1
        assert x >> r == odd[(i + 1) % len(odd)]
        valuations.append(r)
    for i, n in enumerate(shortcut):
        assert (n // 2 if n % 2 == 0 else (3 * n + 5) // 2) == shortcut[(i + 1) % len(shortcut)]
    assert len(set(odd)) == len(odd)
    assert len(set(shortcut)) == len(shortcut)
    return dict(odd=odd, shortcut=shortcut, valuations=valuations,
                minimal_odd_period=len(odd), minimal_shortcut_period=len(shortcut))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=1_000_000)
    parser.add_argument('--step-cap', type=int, default=1_000_000)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    t0 = time.perf_counter()
    left, c1, s1 = classify_shortcut(args.limit, args.step_cap)
    t1 = time.perf_counter()
    right, c2, s2 = classify_syracuse(args.limit, args.step_cap)
    t2 = time.perf_counter()
    mismatch_count = sum(a != b for a, b in zip(left[1:], right[1:]))
    assert mismatch_count == 0
    assert {k: v['odd'] for k, v in c1.items()} == c2
    certs = {tag: certificate(v['odd'], v['shortcut']) for tag, v in c1.items()}
    raw = array.array('H', left[1:])
    assert raw.itemsize == 2
    if sys.byteorder != 'little':
        raw.byteswap()
    blob = raw.tobytes()
    (args.out / 'labels_uint16le.zlib').write_bytes(zlib.compress(blob, 9))
    counts = dict(sorted(collections.Counter(left[1:]).items()))
    expected = {1: 140991, 5: 199999, 19: 496421, 23: 92970, 187: 32530, 347: 37088}
    windows = []
    for lo in range(1, args.limit, 100_000):
        hi = min(lo + 100_000, args.limit)
        windows.append(dict(lo_inclusive=lo, hi_exclusive=hi,
                            counts=dict(sorted(collections.Counter(left[lo:hi]).items()))))
    result = dict(schema='collatz-t008-v1', parameter_b=5, start_lo=1,
                  start_hi_exclusive=args.limit, total_starts=args.limit - 1,
                  per_new_path_step_cap=args.step_cap, height_cap=None,
                  integer_arithmetic='Python arbitrary precision',
                  memory_policy='unbounded memo dictionaries; no imposed cap; cache sizes recorded',
                  counts=counts, unknown_count=counts.get(0, 0),
                  pointwise_mismatch_count=mismatch_count,
                  matches_user_counts=(counts == expected if args.limit == 1_000_000 else None),
                  cycles=certs, shortcut_stats=s1, syracuse_stats=s2,
                  shortcut_seconds=t1-t0, syracuse_seconds=t2-t1,
                  labels_encoding='zlib of uint16 little endian, one label per start in increasing order; 0=unknown',
                  labels_uncompressed_sha256=hashlib.sha256(blob).hexdigest(),
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  python=sys.version, platform=platform.platform(),
                  argv=sys.argv, disjoint_windows=windows,
                  limits='Finite classification only; explored-path lengths with memoization are not total hitting times; observed heights depend on map and are not complete orbit maxima.')
    (args.out / 'result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k: result[k] for k in ['total_starts','counts','unknown_count','pointwise_mismatch_count','matches_user_counts','shortcut_seconds','syracuse_seconds','labels_uncompressed_sha256']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
