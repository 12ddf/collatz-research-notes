# R46 有限次序检查

2026-12-12。工作区根目录，Python 3.11，开启断言。对应 [R46.4、R46.6](../research/line_b/R46_late_exit_high_minima.md) 和[脚本](../code/exact/r46_exit_order.py)。

```powershell
python -X utf8 code/exact/r46_exit_order.py
```

退出码 0，输出为

```text
caps, list-parameter checks, (X,H,J) with late exit: 9 2928 244
source-threshold pairs, skipped levels, first bad entries, assigned odd visits: 56629 102086 43456 208049
```

1. 从 1 到 16384 分别取快捷轨至 1。对脚本内九个整数盖及各组低门槛、时刻、树规模门槛，比较真实出盖标签与首个低点在同一盖下的标签。对每棵合格退出树取来源数之差，合计正差与合计负差绝对值的较大者就是遍历任意子名单的最大绝对差。用整数乘法检验 (46.5)。
2. 奇源逐例检查，以稀疏指数 1/2 对应的峰门槛四次方作精确比较。发生首次坏入口时核对其时钟和前史。没有坏入口时，将所有早于低奇点的奇点时刻都作为潜在访问，逐个核对重叠、遗漏、端点和前史范围。跳层次数包含相同起点在不同低门槛下的记录。
3. 本次只检验这里的有限组合与路径次序，未据此估计幂次常数或推断无限结论。
