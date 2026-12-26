# R31｜首次上穿及稀疏改图的有限整数核查

2026-12-02（Asia/Shanghai）。选 R17 允许的入口参数 θ=1/2，接受集为 {1,2,4}。一遍逐快捷步找首次入口与随后第一个奇数上穿，一遍逐 Syracuse 奇步核对三元组。普通半幅低深度的上穿没有正例，另用四个显式真边核对正例。模型核查只覆盖构造的 12 个混合块及 11 个连接，数值结果不作为无限命题的依据。

~~~powershell
$case=@'
from functools import cache
from math import isqrt

def shortcut(x):
    return (3*x + 1)//2 if x % 2 else x//2

@cache
def in_b(x):
    if x in (1, 2, 4):
        return True
    y = x
    for _ in range(max(1, (x.bit_length()-1)//2)):
        y = shortcut(y)
        if y < x:
            return False
    return True

def odd_part(x):
    return x // (x & -x)

def gate_shortcut(u, floor):
    nonrepeat = set()
    entry = None
    s = total = 0
    while u not in nonrepeat:
        nonrepeat.add(u)
        if entry is None and in_b(u):
            entry = odd_part(u)
            if entry > floor:
                return None
        if entry is not None and u % 2 and u > floor:
            return (u, s, total)
        s += u % 2
        total += 1
        u = shortcut(u)
    return None

def gate_syracuse(u, floor):
    seen = set()
    entry_seen = False
    s = total = 0
    while u not in seen:
        seen.add(u)
        if not entry_seen and in_b(u):
            if u > floor:
                return None
            entry_seen = True
        if entry_seen and u > floor:
            return (u, s, total)
        z = 3*u + 1
        factor = z & -z
        total += factor.bit_length() - 1
        s += 1
        a, u = u, z // factor
        if entry_seen and u > floor:
            assert a <= floor and a % 4 == 3 and 2*u == 3*a + 1
    return None

print(' k sources threshold central all_gates central_gates')
for k in (8, 10, 12, 14, 16):
    top = 1 << k
    floor = isqrt(k)
    s = 0
    while 4**(s+1) <= top * 3**(s+1):
        s += 1
    hits = centered = 0
    sources = range(top//2 + 1, top, 2)
    for u in sources:
        result = gate_shortcut(u, floor)
        assert result == gate_syracuse(u, floor)
        if result is not None:
            b, odd_time, _ = result
            assert b > floor and 2*b <= 3*floor + 1 and b % 3 == 2
            hits += 1
            centered += odd_time == s
    print(k, len(sources), floor, s, hits, centered)

for u in (3, 7, 15, 27):
    b = (3*u + 1)//2
    assert gate_shortcut(u, u) == gate_syracuse(u, u) == (b, 1, 1)
print("positive upcross cases:", 4)

def model_block(n, length):
    p = 27**length
    q = 16**length
    offset = 19*(p-q)//11
    mod_y = 3*p
    entry_residue = (offset+2*p) * pow(q, -1, mod_y) % mod_y
    mod_r = 9*mod_y
    wanted = (pow(2, n, mod_r)-3-9*entry_residue) % mod_r
    powers = pow(2, 3, mod_r)
    for r in range(3, 3 + 2*(mod_r//3)):
        if powers == wanted:
            break
        powers = 2*powers % mod_r
    else:
        raise AssertionError('no valuation residue')
    assert (n-r) % 2 == 0 and n > r + 2
    z = ((1 << (n-r))-1) // 3
    y = ((1 << n)-(1 << r)-3)//9
    assert ((3*y+1) >> r) == z and ((3*z+1) & (3*z)) == 0 and z % 2
    assert (q*y-offset) % p == 0
    x = (q*y-offset)//p
    assert x > 1 and x % 6 == 5
    return x, y, z

points = set()
edges = connectors = 0
last_y = None
for n in range(800000, 800012):
    x, y, z = model_block(n, 3)
    if last_y is not None:
        assert x < last_y
        lifted = 4*x
        while 2*lifted < last_y:
            lifted *= 4
        assert 2*lifted >= last_y and lifted <= 2*last_y and lifted % 3 == 2
        connectors += 1
    for r in (1, 1, 2)*3:
        assert x not in points and x > 1 and x % 2
        points.add(x)
        z2 = 3*x+1
        assert (z2 & -z2) == 1 << r
        x = z2 >> r
        edges += 1
    assert x == y and y not in points and z > 1
    points.add(y)
    last_y = y
print('model blocks:', 12, 'true edges:', edges, 'connectors:', connectors,
      'distinct odd states:', len(points))
'@
$case | python -
if ($LASTEXITCODE -ne 0) { throw 'R31 run failed' }
~~~

实际输出

~~~text
 k sources threshold central all_gates central_gates
8 64 2 19 0 0
10 256 3 24 0 0
12 1024 3 28 0 0
14 4096 3 33 0 0
16 16384 4 38 0 0
positive upcross cases: 4
model blocks: 12 true edges: 108 connectors: 11 distinct odd states: 120
~~~
