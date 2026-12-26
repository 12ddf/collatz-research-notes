# R63 整数检查

2026-12-24 上海。[主文](../research/line_b/R63_short_residues.md) · [附录 B](../research/line_b/R63_approximate_lifts.md) · [原表脚本](../code/exact/r63_short_residues.py) · [块证书](../code/exact/r63_blocks.py)。在项目根目录，Python 标准库，整数与有理数。

```powershell
python code/exact/r63_short_residues.py
python code/exact/r63_blocks.py
```

```text
63.1 and unweighted propagation: z=1..32, m=0..16, all k OK
63.13: m=1..11, x=1..2^m, t=0..m-1 OK
63.10 input: exact short-table matches for even m=6..20 [2, 2, 2, 3, 4, 5, 6, 13]
63.18: n / count by observed bin (no eventual labels)
6 56 8 0
8 256 0 0
10 1021 3 0
12 4092 4 0
14 16349 35 0
16 65378 158 0
63.23: m / number of selected targets only
100 2
160 0
220 0
280 0
modulus = 6561 unit rows = 4374
least minimizing residue = 2023
floor(1000000 * minimum) = 1067349
minimum > 1, verified using integers
rational exponent comparisons OK
```

- 逐真实逆边生成表，再正向读回。核对 (63.1) 有无折扣两种传播和 (63.13) 过线恒等式。两种构表对 $m=6,8,\ldots,20$ 的短余数逐格一致。
- (63.18) 三列是按单日奇次数的**预测**，不能当作三类反例数。取 $n=16$，另将落在后两栏的 158 个起点逐个跑到 1，全部到达。第一个是 6171，第 256 日的累计奇次是 142，终点 2，首次到 1 是第 165 日。这 158 个点的最大首次日是 214。补充运行如下。
- (63.23) 只计目标名单的长度，未生成这些大日期的全体逆字。有限空表不能证明有无界多个空表。
- 块证书验证 (63.B2) 中所有 4374 个单位类，不取浮点下界。它与主文的一般极限验证分开。

```python
import sys
sys.path.insert(0,'code/exact')
import r63_short_residues as a
exc=[]
for x in range(1,65537):
    y,q=a.step(x,256)
    if q>=141:
        z=x
        for t in range(1001):
            if z==1: break
            z=a.T(z)
        assert z==1
        exc.append((x,q,y,t))
print(len(exc),max(t for x,q,y,t in exc),exc[0])
```

```text
158 214 (6171, 142, 2, 165)
```
