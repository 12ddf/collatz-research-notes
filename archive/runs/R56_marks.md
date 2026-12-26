# R56 有限检验

2026-12-24 上海。项目根运行 `python code/exact/r56_marks.py`，退出码 0。[程序](../code/exact/r56_marks.py) · [推导](../research/line_b/R56_marked_sources.md)。

- visits 逐源正向得到停段访问表，再按仿射字求解真实二进输入类重建。检查全部 $y$ 的来源日期重数，第四次幂为各点重数四次方之和。
- short 取 $k=14$，上冲与竞争两边都只走至 14 步。逐源计数和按目标反向的最小来源逐点相同。min 与 unit-min 分别为所有正源与不被 3 整除源中最小者恰在成功名单内的末点数。small 对应 $2,4,8,16$ 的缩比。有限截止不能确认不限时最小性。
- 111100 检查 (56.10) 的六位字、真交点和前段分离。最后给出小例子。$40191$ 经过十步到 $257519$，$171679$ 经过一步就到同一点。两路在此之前没有共同点，其后首次达到相对 $171679$ 的八倍乘数时在 $1466657$。这里只验证真实交汇，未用这些数的最终归宿。

```text
visits 6 pairs 92 targets 63 max 4 fourth 908
visits 9 pairs 866 targets 502 max 7 fourth 26738
visits 12 pairs 7509 targets 4101 max 9 fourth 337815
short 14 2 14 successes 2048 targets 2048 min 1085 unit-min 722 small [606, 137, 27, 6]
short 14 4 14 successes 712 targets 659 min 384 unit-min 256 small [185, 40, 8, 1]
short 14 8 14 successes 318 targets 293 min 172 unit-min 112 small [74, 17, 3, 0]
111100 checked 2048 instances
fork k 18 z 40191 xp 203471 u 171679 meet 257519 target 1466657
z-arm 40191 60287 90431 135647 203471 305207 457811 686717 1030076 515038 257519
```
