# R62 有限整数检查

2026-12-24 上海。[脚本](../code/exact/r62_losses.py) · [对应的工作证明](../research/line_b/R62_signed_losses.md)。在项目根目录运行。只用 Python 标准库。没有用浮点阈值作判定。

```powershell
python code/exact/r62_losses.py
```

```text
62.3: M=8 n=8 r=1..60 exact OK
62.31: z=1..40 n=0..18 all q incl. first returns OK
62.7.2: extra = 0 excluded d = 1..14 next sign negative; certified rational bounds
62.7.2: extra = 1 excluded d = 1..20 next sign negative; certified rational bounds
m k Z #words max(N/z) L
6 4 13 2 1/10 729/832
8 5 18 2 1/8 1701/2048
10 6 22 2 1/8 6561/8192
12 7 27 3 1/20 72171/81920
14 8 31 4 1/13 282123/327680
16 9 36 5 1/10 1121931/1310720
18 10 40 6 1/10 2302911/2621440
20 11 45 13 1/8 6908733/8388608
```

- (62.3) 取 $x\le256$ 的固定表，先推前 8 日，再逐日对照入圈、两臂损失与按同日入口分组的正负小者。测试 60 个时限。
- (62.31) 用真实两臂反算出全层，再逐源正向检验是否重复命中。对 1、2 的回返校正也进入逐格等式。
- 网格熵在自然对数下比较，差为 $d\ln3/2-\sum_i 2^{-n}\binom ni\ln\binom ni$，其中 $n=d$ 或 $d-1$。把对数自变量约到 $[1,2]$，对 $\operatorname{atanh}$ 用 12 项与正尾的几何上界。通过的有限有理数比较即为 62.7.2 所用端点与其前所有正整数的证书。
- 最后八行分别是日期、奇次、目标上限、保留字总数、最大 $N_m(z)/z$、最小正差比 $L_m$。先枚举位置集，再从 (62.38) 的整数源上限独立正推，要求全部 $(z,x)$ 对相同，并核对 (62.39) 证明中的双边夹界。

这些规模不能检验一般极限，也未测试假想的非经典分量。
