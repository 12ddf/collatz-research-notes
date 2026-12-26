# R32｜真实首次上穿的倒读候选核查

2026-12-02（Asia/Shanghai）。取 Y=3^n，固定末端上升边的赋值为 1。分别枚举宽屏障 2^E_i≤2·3^i 和严屏障 2^E_i<3^i 得到候选奇数。另从每个不超过 Y 的奇数出发，以纯整数步走到第一次上穿或第一次重复，记录至少走了 n 步的实际首穿终点。逐门槛检验实际终点全部进入宽筛，并报告严筛之外的数目。有限枚举只核对余数方向和候选定义。

~~~powershell
$case=@'
def candidates(n, relaxed):
    floor = 3**n
    modulus = floor
    top = (3*floor + 1)//2
    output = set()
    budget = [0] + [(3**i * (2 if relaxed else 1)).bit_length() - 1
                    for i in range(1, n+1)]

    def visit(i, total, residue):
        if i == n:
            x = floor + 1 + (residue - floor - 1) % modulus
            while x <= top:
                if x % 2 and x % 3 == 2:
                    output.add(x)
                x += modulus
            return
        limit = 1 if i == 0 else budget[i+1] - total
        for e in range(1, limit + 1):
            r = total + e
            visit(i+1, r, (residue + 3**i * pow(2, -r, modulus)) % modulus)

    visit(0, 0, 0)
    return output

def observed(floor, n):
    output = set()
    for u in range(1, floor+1, 2):
        x = u
        seen = set()
        steps = 0
        while x not in seen and x <= floor:
            seen.add(x)
            y = 3*x + 1
            x = y // (y & -y)
            steps += 1
        if x > floor and steps >= n:
            output.add(x)
    return output

print(' n      Y gate_edges relaxed strict observed strict_exceptions')
for n in (3, 4, 5, 6, 7, 8, 9):
    floor = 3**n
    gate_edges = sum(a % 4 == 3 and (3*a+1)//2 > floor
                     for a in range(1, floor+1, 2))
    relaxed = candidates(n, True)
    strict = candidates(n, False)
    actual = observed(floor, n)
    assert strict <= relaxed and actual <= relaxed
    print(f'{n:2} {floor:6} {gate_edges:10} {len(relaxed):7} '
          f'{len(strict):6} {len(actual):8} {len(actual - strict):17}')
'@
$case | python -
if ($LASTEXITCODE -ne 0) { throw 'R32 run failed' }
~~~

实际输出

~~~text
 n      Y gate_edges relaxed strict observed strict_exceptions
 3     27          3       1      0        0                 0
 4     81          7       3      2        1                 0
 5    243         21       4      1        1                 0
 6    729         61      10      5        3                 0
 7   2187        183      29     14        8                 0
 8   6561        547      66     27       18                 0
 9  19683       1641     161     68       42                 0
~~~
