# R29｜晚到共同目标的精确核查

2026-12-02（Asia/Shanghai）。工作区根目录以 PowerShell 和 Python 3.11 运行。核对 [R29 式 (29.3)](../research/line_b/R29_late_route_geometry.md) 的两个有限求和次序。深度为 $k=8,10,12$，计入全部规定奇数源和首次命中的目标。

第一遍用 Syracuse 奇数步枚举实际目标，并逐步用有理数乘 $3x/(3x+1)$，按目标累加 $w_s(u)/u$。第二遍用 shortcut $T$ 枚举奇数位置，若奇步序号为 $s$、shortcut 时间为 $t$、当前目标为 $b$，则用 $3^s/(2^t b)$ 得到同一权重。逐对比较源的目标集合，计入有序源对和对角项。所有单项先乘 $2^{9k}b$，比较在每个目标上用整数进行。末列从精确有理数转换为小数显示。此运行核对有限恒等式及用到的四个常数不等式。

~~~powershell
$ErrorActionPreference='Stop'
$check=@'
from collections import defaultdict
from fractions import Fraction

def target_columns(sources, cap, first, last, scale):
    totals = defaultdict(int)
    hits = 0
    for u in sources:
        x = u
        seen = {u}
        weight = Fraction(1, u)
        for s in range(1, last + 1):
            weight *= Fraction(3 * x, 3 * x + 1)
            step = 3 * x + 1
            x = step // (step & -step)
            if x in seen:
                break
            seen.add(x)
            if s >= first and x <= cap:
                numerator, remainder = divmod(scale * x * weight.numerator,
                                             weight.denominator)
                assert not remainder
                totals[x] += numerator
                hits += 1
    return totals, hits

def source_row(u, cap, first, last, scale):
    x = u
    seen = {u}
    row = {}
    t = s = 0
    while s < last:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        t += 1
        if x % 2 == 0:
            continue
        s += 1
        if x in seen:
            break
        seen.add(x)
        if s >= first and x <= cap:
            numerator, remainder = divmod(scale * 3 ** s, 1 << t)
            assert not remainder
            row[x] = numerator
    return row

def source_pairs(rows):
    totals = defaultdict(int)
    overlapping_pairs = 0
    for left in rows:
        for right in rows:
            shared = left.keys() & right.keys()
            if shared:
                overlapping_pairs += 1
            for b in shared:
                totals[b] += left[b] * right[b]
    return totals, overlapping_pairs

# The two height bounds, plateau width and cap-growth condition, respectively.
assert 4 * 3 ** 5 < 4 ** 5
assert 9 * 3 ** 2 > 5 * 4 ** 2
assert 10 ** 2 * 3 < 9 ** 2 * 4
assert 3 ** 3 < 2 ** 5

print("k  sources  targets  hits  ordered pairs with overlap  second moment")
for k in [8, 10, 12]:
    cap = 1 << k
    low = (9 ** k + 5 ** k - 1) // 5 ** k
    sources = list(range(low | 1, cap + 1, 2))
    first, last = 3 * k + 1, 7 * k // 2
    scale = 1 << (9 * k)

    columns, hits = target_columns(sources, cap, first, last, scale)
    rows = [source_row(u, cap, first, last, scale) for u in sources]
    assert hits == sum(map(len, rows))
    pair_numerators, pair_count = source_pairs([row for row in rows if row])
    column_squares = {b: numerator ** 2 for b, numerator in columns.items()}
    assert column_squares == pair_numerators

    moment = sum(Fraction(numerator, b ** 2 * k ** 3 * scale ** 2)
                 for b, numerator in pair_numerators.items())
    print(f"{k:2d} {len(sources):8d} {len(columns):8d} {hits:5d}"
          f" {pair_count:27d} {float(moment):14.10f}")
'@
$check | python -
if ($LASTEXITCODE -ne 0) { throw 'R29 exact verification failed' }
~~~

实际输出

~~~text
k  sources  targets  hits  ordered pairs with overlap  second moment
 8       73        6    18                          30   0.0000035687
10      333       29   321                        3736   0.0000130666
12     1470       71  2807                       96399   0.0000301378
~~~
