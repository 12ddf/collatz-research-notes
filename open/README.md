# 截至 R70，哪些问题仍然开放

[首页](../README.md) · [主攻问题的逐步定义](collatz-r70-open-problems.md) · [最后一次路线复盘 §五](../archive/research/ROUTE_REVIEW_R70.md) · [续写](../continuation/README.md)

以下是项目在 R70 结束时仍然没证明的命题，并附整理时找到的外部进展。某个问题在本库开放，不能据此断定文献中也无人解决。原始编号与精确依赖见[命题台账](../archive/03_CLAIMS.md)。

## 先分清全称命题的两种反例

**G001** 要求每个正整数都在有限步后到 1。若一条未到 1 的轨道无穷次回到某个有限集合，它就重复了一项，此后落入额外周期。若没有这种集合，轨道趋向无穷。因此只排除逃逸时，还要单独处理 **C002**。

| 目标 | 目前的入口 | 还缺什么 |
|---|---|---|
| G001 同时覆盖两类反例 | [R70 (70.32)](collatz-r70-open-problems.md) | 用真实段首剩余权作分母，证明合并或首达贡献的低幂和发散 |
| A004 经典收敛集 $G$ 的对数密度为 1 | [T005](../archive/tasks/T005_effective_mass.md) · [R12 的单时刻检验](../archive/reports/MATH_R12_sharp_clock_snapshot_v1.md) | 在台账所列等价条件下也可证明自然密度为 1。再用 V005 排除每一个固定反例的正密度前驱 |
| A005 更强的例外计数 | [H002](../archive/reports/T006_predecessor_decay_v1.md) | 证明 $\#([1,X]\setminus G)=o(X^{0.84})$，这与 V003 的固定非三倍目标前驱下界矛盾。V003 阈值可依赖目标 |
| A006 到达已验证核心 | [R09 L024](../archive/reports/MATH_R09_return_and_clock_v1.md) | 固定已知收敛的核心，对每个 $r$ 找 $c_r$，使超过 $c_r\log X$ 才入核心的对数质量上极限至多 $2^{-r}$。首次下降本身不够 |
| B001 只排逃逸 | [T006](../archive/tasks/T006_predecessor_decay.md) | 若 $u(a)$ 表示前驱集上对数密度，证明在所有非周期 $a\ge A$ 上的上确界随 $A\to\infty$ 趋零，或找反例。与 V005 合用只排逃逸 |
| C002 额外正周期 | [T007](../archive/tasks/T007_cycle_arithmetic.md) | 排除所有非平凡的合法最小周期字。有限枚举和增长估计各自只覆盖受限范围 |

另有两个范围更窄的问题。[B002](../archive/reports/T006_predecessor_decay_v1.md) 要求存在统一的 $C,\eta>0$ 使每个非周期目标都满足 $u(a)\le Ca^{-\eta}$，强于 B001。若经典收敛集有正上对数密度，L005 排除了 $\eta>1$。对 [C001 的周期字判据](../archive/tasks/T007_cycle_arithmetic.md)，还应逐项核查循环旋转、精确赋值和最小周期的约束。

### 仍可独立研究的三个入口

- [R69 筛选](../results/collatz-r69-ternary-fractional-moments.md) 取 $r=19/40$ 和 $j=\lfloor\sqrt n\rfloor$，能否证明筛后表的下极限为零？这条路只排逃逸。
- [R66 (66.22)](../results/collatz-r66-minimum-phase-mass.md) 能否沿无界子列找到所需数量的**不同格**，每个格有达到指定倒数权门槛的真实前驱？只确认格子非空不够。
- [R65 (65.A2)](../related/clocks.md) 对指定普通前缀和第 $2m$ 日，奇数比例的下极限能否不超过一半？长期不变标记的均值没有提供这个日期的信息。

## A003　参数 5 的两个吸引域各有多大

[A002](../related/collatz-a002-3x-plus-b-basin-density.md) 给出自然密度存在。A003 另要求严格正性，并对两条循环各给可复核的上下界 $\ell_r\le d\le u_r$，满足 $u_r-\ell_r\to0$。当前[参数 5 实验](../archive/reports/T008_reproduce_3x5_v1.md) 不能控制所有未分类的整数。

[Plasma AI L14213 式 (1)](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/wiki/theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index.md#L90-L123) 取 $c=5$、$z=1,19$ 分别计算，令 $d=e=0$。由于 $5,1,19$ 各自与 6 互素，定理给出 $(X/2,3X/4)$ 内至少常数倍 $X/(z+5)$ 个起点到达 $z$。若这份[证明第 1 节](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/wiki/theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_proof.md#L22-L110)及依赖成立，两个吸引域就都有正的下自然密度，与 L14183 合用即得两个极限都严格为正。这是本次比对推得的结论。A003 另要求可核查、宽度趋于零的上下界，上述推论只处理其中的正性。

## 证据上的未完工作

[V005 的原核验范围](../archive/reports/T003_audit_v2.md) 包括源码身份与若干关键调用，完整分析与本地形式化构建仍待核对。它说每个固定的非三倍正目标有正下自然密度的前驱。若存在反例，可以沿反例轨道选取这种目标，其所有前驱也都是反例。这解释了它在 H001 中的位置。[R70 主判据](collatz-r70-open-problems.md) 不需要它。

[旧分支复盘 §三](../archive/research/ROUTE_REVIEW_R70.md) 按 T001–T010 和失败编号记录了其他重开条件。每次重开请同时检查[后续更正](../CORRECTIONS.md)。
