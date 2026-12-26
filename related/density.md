# A001 到 A002　对数权在哪一步换成普通计数

[对读目录](README.md) · [完整推广证明](collatz-a002-3x-plus-b-basin-density.md) · [A003 的正性和可算性](../open/README.md)

## 先把两个问题拆开

**两边研究的集合完全相同。** 对偶数除以二，对奇数取 $(3x+5)/2$。记 $B_z$ 为最终到过 $z$ 的正整数集合。第一条循环为 $1\to4\to2\to1$，第二条为 $19\to31\to49\to76\to38\to19$。进入循环后一定经过指定点，故 A002 恰好问 $B_1,B_{19}$ 在前 $N$ 个正整数中的比例是否分别有极限。无需假定所有轨道都进入已知循环。

**较早的先例。** 2026 年 11 月 19 日，[Sultanow v3 定理 2](https://www.preprints.org/manuscript/202610.2552/v3) 已把这个结论写成依赖 Allikvere 第 6 节分析正确的条件定理。[v4 §6.1](https://www.preprints.org/manuscript/202610.2552/v4) 保留此前提。其定理 1 给出对数密度。另一篇 [Petojević–Tamura §13.12–13.13](https://arxiv.org/html/2611.39424v1#S13.SS13) 对一般参数应用密度转移时要求 $d_r=1$，这里 $d_5=5$，不能直接套用。

**决定性的对照是 [Plasma AI L14183](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/wiki/theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index.md)。** 在[原稿第 939–979 行](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p01_one_random_start/entrance_rates.tex#L939-L979)取 $c=5$，分别以 $\{1\}$ 和 $\{19\}$ 为目标集，命中标签对应的集合正好是 $B_1,B_{19}$。文中明确给出每个标签的自然密度。[第 1044–1073 行](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p01_one_random_start/entrance_rates.tex#L1044-L1073) 还说明论证适用于有限范围外沿轨不变的集合。这条路没有把 Allikvere 的分析列为假设。对方条目标为 proved、tier 0，按[仓库对核验等级的说明](https://github.com/plasma-ai/collatz#reading-the-corpus)，这是作者自行记录的证明。本次没有对两份证明作全链独立审查。

## 三条不同的路径

1. **对数抽样。** [T004 v1 §§1–4](../archive/reports/T004_density_existence_v1.md) 把 [GGM 命题 3.5](https://arxiv.org/html/2111.06170v2#S3.SS1) 的参数取为 $2,3,5$。对不变标记，沿首降映射仍读到相同标记。比较相邻尺度的奇数对数抽样，累加误差，再把各层的 2 因子放回去，得到 A001。外部命题的傅里叶分析仍作输入。
2. **早期的条件路线。** [R03 的首次穿越报告](../archive/reports/MATH_R03_first_passage_b5_v1.md) 和 [L006 的传输论证](../archive/reports/L006_natural_density_transfer_v1.md) 用于定位普通计数所需的额外输入。单靠乘 2 不变和对数极限不能过关，[N001](n001.md) 可以直接检验这一点。旧 W001–003 条件链保留作比较。
3. **R55 的直接路线。** [L159](../archive/reports/T004_density_existence_v2.md) 在 $3\nmid b$ 下先对有限奇偶字消去一位模三偏差，得到带可积误差的均值递推，再用正权窗和二项平滑回到普通均值。$3\mid b$ 时逐层去因子 3。和公开证明相比，值得比较的是递推之后的收敛论证。[读者稿 §4.5](collatz-a002-3x-plus-b-basin-density.md) 另列整理时补写的一段积分推导。

A002 问的是两个极限是否各自存在。它没有预设两个密度相加为 1。
