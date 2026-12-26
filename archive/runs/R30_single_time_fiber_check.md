# R30｜固定晚时刻的同层计数复算

2026-12-02（Asia/Shanghai）。全枚举式 (30.7) 的普通奇半幅源，在固定奇步 (s_k) 仅计目标首次访问且高度不超过 (2^k) 的源。分别用 Syracuse 权值与快捷迭代得到目标及总赋值层。按组计数平方与逐源更新同层有序对比较，包含对角。这里核对有限定义及有限计数，无渐近估计。

~~~powershell
$script = @'
from collections import Counter

def syracuse_target(u, s, cap):
    seen = {u}
    total = 0
    for _ in range(s):
        n = 3 * u + 1
        low_bit = n & -n
        total += low_bit.bit_length() - 1
        u = n // low_bit
        if u in seen:
            return None
        seen.add(u)
    return (u, total) if u <= cap else None

def shortcut_target(u, s, cap):
    seen = {u}
    odd_steps = time = 0
    while odd_steps < s:
        u = (3 * u + 1) // 2 if u % 2 else u // 2
        time += 1
        if u % 2:
            if u in seen:
                return None
            seen.add(u)
            odd_steps += 1
    return (u, time) if u <= cap else None

print(" k  sources  eligible  layers  ordered pairs  peak")
for k in (8, 10, 12, 14, 16):
    cap = 1 << k
    s = 13 * k // 4
    sources = range((cap >> 1) + 1, cap, 2)
    grouped = Counter()
    online = Counter()
    pairs = 0
    for u in sources:
        odd_key = syracuse_target(u, s, cap)
        shortcut_key = shortcut_target(u, s, cap)
        assert odd_key == shortcut_key
        if odd_key is not None:
            grouped[odd_key] += 1
            pairs += 1 + 2 * online[shortcut_key]
            online[shortcut_key] += 1
    assert grouped == online
    assert pairs == sum(n * n for n in grouped.values())
    print(f"{k:2} {len(sources):8} {sum(grouped.values()):9} "
          f"{len(grouped):7} {pairs:14} {max(grouped.values(), default=0):5}")
'@
$script | python -
if ($LASTEXITCODE -ne 0) { throw 'R30 finite count failed' }
~~~

实际输出

~~~text
 k  sources  eligible  layers  ordered pairs  peak
 8       64         4       4              4     1
10      256        52      22            170     6
12     1024       339      51           4387    23
14     4096      1264     152          50880    80
16    16384      4518     370         532894   274
~~~
