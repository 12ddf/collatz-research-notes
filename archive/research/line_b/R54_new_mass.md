# R54｜门槛附近的新质量

2026-12-24 上海。[R53.7–8](R53_root4_bounds.md) · [T006](../../tasks/T006_predecessor_decay.md) · [F-40](../FAILURE_ARCHIVE.md)。项目发起人要求按数学价值自主选题，汇报时讲清楚进展。

## 接续卡

- [R53](R53_root4_bounds.md) 的增长要求 (53.17) 若收紧为 $O(1/n)$ 误差，准确含义见 (54.6)。它可能附加一个未证的速度要求。先读 (54.2)–(54.4)，区分最终未到与很晚才到。
- 正面进展有 (54.7)、(54.10)–(54.11) 的反链下界，以及 (54.9)、(54.14)–(54.17) 的短源重建和明确常数。后一组中明确数值公式使用 S007 的内部非负包络估计。常数超出可用规模。未得到新的可用密度小数或完整证明。
- 下轮先查 [T006](../../tasks/T006_predecessor_decay.md) 的全分量窗口和标签差。原式的任意慢尾可能性保留。参见 [全图](../ROUTE_REVIEW_R54.md)、[F-41](../FAILURE_ARCHIVE.md) 和 [有限检查](../../runs/R54_mass.md)。

## 文献开工检查

先攻 (53.17) 的定量版。快捷图 $T(2x)=x,\ T(2x+1)=3x+2$，反推根 4 第 $t$ 层，按奇输入数 $k$ 的实际倒数和 $a_{t,k}$。令 $\alpha=\log_2 3,\ u=15t/16-\alpha k,\ \psi(u)=(1-2^{-u/2})_+$，
$g(u)=(\psi(u+15/16)+\psi(u+15/16-\alpha))/2-\psi(u)$，$C_t=\sum_k a_{t,k}\psi(u)$，$S_t=\sum_k a_{t,k}g(u)$。
对固定 $\eta>0$，能否沿无界整数 $n$ 证明
$\sum_{t=n}^{2n-1}S_t\ge\eta(\kappa-C_n)-O(1/n)$，$\kappa=\ln(4/3)/2$？先识别真正贡献的首入后程和源高度，另探有没有无未知常数的一侧下界。保持实际同余、日期与标记。待查。

- 直接检索 Collatz inverse law, fixed target first hit, late first passage and quantitative deadline, occupation mass。对照 [#175](https://rstation.ai/problems/collatz/papers/175) 的终端律及相位，[#275](https://rstation.ai/problems/collatz/papers/275) 的宽期限父子证书和 [#249](https://rstation.ai/problems/collatz/papers/249) 的首上穿。#275 中心附近即使全收敛也有累计损失，这里用宽期限的固定根与真实后程。
- 跨域查 binomial walk moving boundary, delayed renewal mixture, defective renewal and first passages。参考 [Iksanov 受扰随机游走](https://www.math.u-szeged.hu/~kevei/tanitas/irodalom/Iksanov%20Renewal%20Theory%20for%20perturbed%20random%20walks%20and%20similar%20processes.pdf#page=31)、[延迟更新](https://stats.libretexts.org/Bookshelves/Probability_Theory/Probability_Mathematical_Statistics_and_Stochastic_Processes_%28Siegrist%29/15%3A_Renewal_Processes/15.04%3A_Delayed_Renewal_Processes) 的首段思路。必须保留无限后程，不能预设等待时间有限。
- 近期 AI 与形式化查 [#102](https://rstation.ai/problems/collatz/papers/102) 的单一首落点上界、[#12](https://rstation.ai/problems/collatz/papers/12)、[AxiomMath](https://github.com/AxiomMath/CollatzPositiveDensity) 和 [Valbuena](https://github.com/x1xhlol/collatz-two-coordinate-obstruction)。沿用 R53 同日 #433 止的[核对](R53_root4_bounds.md)，补看 [联合通行时间](https://hexagonmath.org/pdf/2612.01860v1)。单个先祖标签的高度矩不直接给其到 1 的日期矩。本轮不据此假定 (53.17)，外部状态不变。**准备就绪。**

## 定向补查 01｜非中央奇数次和延迟

对 $u=O(1)$ 所需奇输入比例 $15/(16\alpha)$，补看 [#420](https://rstation.ai/problems/collatz/papers/420)、[#10](https://rstation.ai/problems/collatz/papers/10)、[#135](https://rstation.ai/problems/collatz/papers/135) 和 [#9](https://rstation.ai/problems/collatz/papers/9/v2)，查 noncentral prescribed parity count, tilted Wirsching bounds, ternary joint atom。中央格的固定比例下界不覆盖线性偏差。另查 delayed renewal kernel、finite hazard 和 [更新过程](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/931ffa0940899c27f34b71ad64fd2bb0_MIT6_262S11_chap04.pdf#page=54) 的日期分布。准备就绪。

## 定向补查 02｜慢尾、总停时与参数的有效性

补查 [Applegate–Lagarias 的长总停时构造](https://arxiv.org/abs/math/0103054)、[Tao 的配对估计](https://arxiv.org/html/1909.03562v7#S7.SS1)、[#355 的 C1331–1332](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement) 和 [#429](https://rstation.ai/problems/collatz/papers/429/v1)。区分存在长路径、在预设宽带有足够多个整数、上界有效常数这三件事。查 regular variation monotone tails, renewal hazards，参见 [Bingham–Goldie–Teugels](https://doi.org/10.1017/CBO9780511721434)。本轮用比值定义并给直接证明。另试将 R53 的未知常数换成有限奇偶字混合表的尾，不把定性混合估计当成已知数值。准备就绪。

## 定向补查 03｜最慢的有限轨道与截断速度

查 polynomial stopping time, average total stopping time, finite orbits, positive moments, survival tail。对照 [平均总停时的近似模型](https://arxiv.org/abs/2402.03276)、[#102](https://rstation.ai/problems/collatz/papers/102)、[验证报告](https://www.antsxvii.org/slides/antsxvii-elsenhans-slides.pdf#page=10)。区分只对实际会到 1 的起点要求统一上界和要求所有起点都在该期限前到 1。以下直接比较入口后程、最慢有限轨道和 (53.17) 的真实增益，不引入新的未验外部定理。准备就绪。

## R54.1 门槛在筛什么

沿用 (52.12)、(52.16) 的 $B=B_{1/4}$ 和自然首入律 $\nu$。在奇点上 $B$ 选取折扣高度 $\log_2 S^j x+j/4$ 在 $j=0$ 达到全局最小的点，从任一起点进入它只需对数步。令 $t_z$ 是标签 $z$ 首达 1 的快捷日期，可为无穷，$j_z$ 是这段的奇输入数（有限时才用）。定义
$$
d_0=1-\alpha/2,\quad \theta=1-\frac{1}{16d_0},\quad
 w_n=\sqrt n\log(2n),\quad
 F(v)=\nu\{v<t_z<\infty\},\quad b=\nu\{t_z=\infty\}=1-d(G).
$$
写 $U_n=\sum_{t\ge n}S_t$，专指本篇的尚余增益。由 (53.3)、(53.6) 的移动门槛版本和 (53.14)，对每个 $P>0$
$$
U_n=\kappa d(G)-C_n+O_P(n^{-P}),\qquad
 \kappa-C_n=\kappa b+U_n+O_P(n^{-P}).                               \tag{54.1}
$$
注意右侧的永久缺口 $\kappa b$ 在第一式中没有出现。

**门槛定位。** 对任意 $P>0$ 有
$$
\boxed{\kappa F(\theta n+w_n)-O_P(n^{-P})\le U_n
             \le \kappa F(\theta n-w_n)+O_P(n^{-P}).}                \tag{54.2}
$$
这里 $\theta$ 约为 0.699。对 $n\le t<2n$ 的新增量，下界用
$\kappa\nu\{\theta n+w_n<t_z\le 2\theta n-w_{2n}\}$，上界用
$\kappa\nu\{\theta n-w_n<t_z\le2\theta n+w_{2n}\}$，两端都允许 $O_P(n^{-P})$。无限后程不会进入这些窗。

**证明。** 将 (52.16) 乘 $\psi(15n/16-\alpha k)$ 后对 $k$ 求和。对一个有限 $t_z$，令 $m=n+2-t_z-v$，来自 $D_l(z,v)$ 的因子是 $m<0$ 时为零，否则为
$$
\mathbb E\psi\big(15n/16-\alpha(j_z+l+\operatorname{Bin}(m,1/2))\big).
$$
括号内的均值为
$d_0(\theta n-t_z)+O(1+\log(2z)+l+v)$，因为 $t_z=\alpha j_z+\log_2 z+O(1)$ 来自 R39.1。由 (51.7) 舍掉 $1+\log(2z)+l+v>n^{1/4}$ 的总绝对误差小于任意负幂。余下若 $t_z\le\theta n-w_n$，则 $m\ge0$，离门槛至少常数乘 $w_n$。二项尾和 $1-\psi(u)=2^{-u/2}$（$u>0$）使因子为 $1+O_P(n^{-P})$。于是这些标签的合计贡献为 $\kappa\sum\nu(z)$ 加任意幂小误差。若 $t_z>\theta n+w_n$，同理为零加任意幂小误差。

中间窗不能把带符号的 $D_l$ 当作概率。按原始正源还原，每个标签贡献介于 0 与 $H_{n+2-t_z}(z)$ 之间。窗内 $n+2-t_z\gg n$，由 (52.12) 的 $\sum_{v,z}(1+v)^P|E_v(z)|<\infty$，即使每个标签选择不同日期，所有 $H$ 与 $\kappa\nu(z)$ 的误差绝对和仍任意幂小。这给出 (54.2)，对相邻两端相减得窗口式。

## R54.2 收敛速度和最慢有限轨道的双向控制

取真实快捷首达时间 $\tau(x)=\inf\{j:T^jx=1\}$，定义
$$
M(t)=\min\{x\ge1:t<\tau(x)<\infty\}.
$$
该量总有定义，$2^k$ 即可保证集合非空。这里只把最终到 1 的起点放进最小值。存在绝对 $c,c_1,c_2,c_3>0$，对充分大的 $t$ 有
$$
\boxed{\frac{c_1}{M(2t)}-O(2^{-c_3 t})\ \le F(t)\le c_2 M(t)^{-c}.}             \tag{54.3}
$$
**上界。** 所有贡献标签均至少为 $M(t)$，用 (50.5) 的标签高度幂尾。

**下界，需处理低点以前耗时太长的情形。** 取 $x=M(2t)$。若 $\log_2 x$ 至多为 $t$ 的充分小固定倍数，先除初始偶段，再走一个完整奇步至奇单位 $y\le 2x$，然后首入 $B$ 于 $z\le y$。此段至多 $C\log_2(2x)$ 快捷步，来自 R50.1，故 $t_z>t$。任一源若访问 $z$，其首入标签必在此前或正是 $z$，因而首入后程也有限且 $>t$。[Valbuena 盆地表第 22 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 给 $F(t)\ge p(z)\gg1/z\gg1/x$。若 $x>2^{c_3t}$，则 $1/x$ 本身指数小，由 (54.3) 中的减项吸收。对所有 $x$ 都保留了真实耗时。

**第一个实质结论。** (54.1)–(54.3) 直接给
$$
\begin{array}{ll}
 U_n=O(n^{-a})\text{ 对某 }a>0
  &\Longleftrightarrow \exists K>0\ \forall x\in G,\ \tau(x)\ll x^K,\\
 U_n=O_A(n^{-A})\text{ 对所有 }A>0
  &\Longleftrightarrow \forall\epsilon>0\ \forall x\in G,\ \tau(x)\ll_\epsilon x^\epsilon .
\end{array}                                                        \tag{54.4}
$$
右边都只量化实际收敛的正整数，允许另有逃逸和额外圈。证明第一行时，若 $\tau(x)\ll x^K$，则 $M(t)\gg t^{1/K}$，故可取 $a=c/K$。反过来取 $n=\lfloor\tau(x)/3\rfloor$（小日期可扩大常数），因 $2(\theta n+w_n)<\tau(x)$，(54.2)–(54.3) 给 $1/x\ll n^{-a}$，即 $\tau(x)\ll x^{1/a}$。任取幂即得第二行。若将左边换为 $\kappa-C_n$ 的相同速率，右边应另加 G001，由 V005 和 (54.1)。

## R54.3 对原定增长目标的准确诊断

称正尾 $F$ 缓慢变化，若每个固定 $a>0$ 都有 $F(at)/F(t)\to1$。令目标 $\mathcal H$ 为存在固定 $\eta>0,C<\infty$ 和无界的 $n$，使
$$
U_n-U_{2n}\ \ge\ \eta(\kappa-C_n)-C/n.                             \tag{54.5}
$$
则有
$$
\boxed{\mathcal H\ \Longleftrightarrow\
 G001\ \text{且 }[F\text{ 最终为零，或 }F\text{ 并不缓慢变化}].}          \tag{54.6}
$$
这给 (53.17) 的额外速率要求定了界，未判定真正的 $F$ 能否缓慢变化。

**证明。** 若 $b>0$，(54.1) 和 $U_n\to0$ 立即排除 (54.5)。以下取 $b=0$。若 $F$ 最终为零，(54.2) 给 $U_n\ll n^{-2}$，已经足够。若 $F$ 最终正且缓慢变化，则 $F(t)\gg_\epsilon t^{-\epsilon}$ 对每个 $\epsilon>0$ 成立（从某点开始逐次加倍再用单调性）。由 (54.2) 和固定倍数夹逼，$U_n\sim\kappa F(\theta n)$，于是 $U_{2n}/U_n\to1$，且 $1/n=o(U_n)$，这与 (54.5) 冲突。

反向假设 (54.5) 对所有 $\eta,C$ 失败。由 (54.1)，取固定 $\eta=1/2$ 和任意大的 $C$ 得 $nU_n\to\infty$，再用任意小的 $\eta$ 得 $U_{2n}/U_n\to1$。正单调 $U_n$ 因此在任意固定倍数下比值趋于 1。对固定 $0<\beta<1/2$，将 (54.2) 用在 $\lfloor(1-\beta)t/\theta\rfloor$ 与 $\lceil(1+\beta)t/\theta\rceil$，用 $w_n=o(n)$ 和 $nU_n\to\infty$，夹出 $\kappa F(t)\sim U_{\lfloor t/\theta\rfloor}$，故 $F$ 缓慢变化。证毕。

**严酷的例外。** 若 G001 成立而原定目标失败，则对每个固定 $K>0$，**每个充分大的** $Y$ 都有 $x\le Y$ 满足 $\tau(x)>Y^K$。事实上 $F(Y^K)\gg Y^{-c/2}$，而 $z>Y$ 的总质量仅 $O(Y^{-c})$。因此例外必须由真实的低标签承担。这里没有宣称 Collatz 一定存在这样的超长轨道。只要在某些无界 $Y$ 上能为全体 $x\le Y$ 给统一多项式截止，即足以消去这个额外困难。

## 定向补查 04｜两条可直接尝试的改进

一是把入口后程窗转成真整数反链的下界，不依赖 #10 的非中央扩展。用 R48 已采用的 [Valbuena 半连续表 Cor. 1.2](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md)。对照 [#195](https://rstation.ai/problems/collatz/papers/195) 的全射线割，其量词不要求指定余程。二是提取可写明的混合常数，查 [ProofAtlas S007](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)、[本地源包核对](../../reports/T003_audit_v2.md) 和 [#429](https://rstation.ai/problems/collatz/papers/429) 的 (3)。区分 V005 终端定理及其内部配对包络；后者必须回到定义，不从无标记傅里叶系数推标记版。准备就绪。

## R54.4 用较小整数的真实反链给新增量作下界

令 $0<\delta<\theta/30$ 固定。取任一有限奇单位集合 $X$，满足 $x\le2^{\delta n}$、任意不同两点不能沿正向奇轨到达对方，且
$$
(\theta+10\delta)n\le\tau(x)\le(2\theta-5\delta)n
                         \quad(x\in X).
$$
则存在绝对 $c_*>0$，使得
$$
\boxed{\sum_{n\le t<2n}S_t\ \ge\ c_*\sum_{x\in X}\frac1x
                                    -O_\delta(1/n).}                \tag{54.7}
$$
这一步给实际下界，右边只取选中的有限成功轨道。尚未证明能选到与 $\kappa-C_n$ 同阶的反链。

**证明。** 取 $L=\lfloor\delta n\rfloor$，记 $U_j(x)=\sum_{S^j y=x,\ y\ {\rm 奇}}1/y$。由 R48 的单位柱下界 $U_j(x)\gg1/x$ 一致于 $j,x$。在 $0\le j\le L,\ x\in X$ 上合计，所有来源不同，因为 $X$ 是反链且各点不在圈上。奇源 $y$ 的首入 $B$ 日期 $i$ 至多 $j+4\log_2 x\le5L+4$。若首入在 $x$ 之后，该点至首入的快捷步数至多 $9\log_2 x$，故 $t_z\ge(\theta+\delta)n$。若首入在 $x$ 之前且 $z\le 2^L$，则 $z$ 到 $x$ 不超过 $2L+\log_2 z\le3L$ 快捷步，故 $t_z\le(2\theta-\delta)n$。两种情形的另一端界由先后次序即得。于是所有这些源都首入于该窗内的标签或 $z>2^L$。

令 $h_i^B(z)$ 为按奇步数的首入倒数和。由 (51.7)、(51.11) 在总赋值上求和得
$\sum_{i,z}|h_i^B(z)-\kappa\nu(z)|\le\sum_{l,v,z}l|D_l(z,v)|<\infty$。
因此
$$
c(L+1)\sum_{x\in X}1/x
 \le (5L+5)\kappa\nu\{(\theta+\delta)n\le t_z\le(2\theta-\delta)n\}
        +O(1).
$$
其中大标签用 (50.5) 收入常数。除以 $L+1$，再用 (54.2) 的窗下界即证。没有把同一后尾的多点当成彼此独立的贡献。

**把选择空间压到任意小的固定幂。** 还可取 $L=\lfloor n^\sigma\rfloor,\ 0<\sigma<1$，用 $x\le 2^L$ 并保留原来的固定比例内窗。此时误差先变为 $O(1/L)$。它不直接等于 $O(1/n)$。下文将用首入公式避开这种损失。

### 直接筛查首入时刻，不付反链平均损失

任取固定 $0<\sigma<1/2,\ v=\lfloor n^\sigma\rfloor$。取全部 $y\le2^{2v}$，首入 $B$ 的快捷日期（含初始偶段）必须恰好为 $v$，且首入点不超过 $2^v$。对区间 $I$，只收此后首达 1 的剩余时间在 $I$ 内的起点，记其倒数和为 $J_n(I)$。按 (52.12) 及 (50.5)，一致于任意区间，
$$
J_n(I)=\kappa\nu\{t_z\in I\}+O_{\sigma,P}(n^{-P}).
$$
因为到 $z$ 走 $v$ 步的源至多为 $2^v z$，没有漏掉允许的来源。故 (54.2) 给
$$
J_n((\theta n+w_n,2\theta n-w_{2n}])-O_{\sigma,P}(n^{-P})
 \le\sum_{n\le t<2n}S_t\le
 J_n((\theta n-w_n,2\theta n+w_{2n}])+O_{\sigma,P}(n^{-P}).          \tag{54.8}
$$
两端全是有限量，检查后程时至多走到右端，不要求决定任何无限轨道。这里已经将指数尺度的原像改成只有 $O(n^\sigma)$ 位的起点。若要消去两端过渡窗的差异，还可走下一节的精确差分法。

## R54.5 任意小正幂的输入位数可以同时恢复整张表

对 $H\ge1$，只枚举 $x\le 4\cdot2^H$ 并向前走到给定截止 $N$。若它在 $t<N$ 到 4 且奇输入数为 $k$，在 $t-\alpha k\le H$ 时才给格 $(t,k)$ 记入
$$
v(x)=\frac{3\,1_{x\equiv2\bmod3}}{2x-1}-\frac1{2x}.
$$
由 $x\le4\cdot2^{t-\alpha k}$，每个保留格的合计等于原 $e_{t,k}$。其余格偏差置零，从第零层 $a_{0,0}=1/4$ 开始按 (53.2) 计算 $\widehat a$。系数可带符号；二项推前在 $\ell^1$ 上收缩，故
$$
\boxed{\sup_{0\le t\le N}\sum_k|a_{t,k}-\widehat a_{t,k}|
       \le\sum_{t-\alpha k>H}|e_{t,k}|\ll_P H^{-P}.}                 \tag{54.9}
$$
这是全部层格的误差保证，不止一格。取 $H=\lceil N^\sigma\rceil$ 对任意固定 $\sigma>0$，可用 $2^{O(N^\sigma)}$ 时间和多项式位精度达到任意固定逆幂的渐近精度。具体可逐项向下取 $2^{-b}$ 网格，舍入次数至多 $4\cdot 2^H+O(N^2)$，取 $b=H+(P+5)\lceil\log_2(N+2)\rceil+10$ 即可使舍入总误差小于 $N^{-P}$。格高比较可用整数幂。源与轨道数值只需 $O(H+N)$ 位。若需固定负幂精度的 $S_t$ 总和或 $\sqrt{\pi N}a_{2N,N}$，预先多取两阶精度即可。下面给一套不隐藏常数的较低阶误差界。

## 定向补查 05｜重轻分解能否消去反链平均的端点损失

核对 [有限树重轻分解](https://cp-algorithms.com/graph/hld.html)、[#195](https://rstation.ai/problems/collatz/papers/195) 和 [#10 Thm 2](https://rstation.ai/problems/collatz/papers/10)。本节所需的是大量小源在一个窄的后程窗内叠加，不是任意割代价的下界。只用有限树中沿轻边计数折半的直接证明，另用已采用的有限单位柱下界。准备就绪。

## R54.6 反链可以放进平方根宽窗，误差降到任意负幂

设 $M\to\infty,\ L=\lfloor\sqrt M\rfloor$。任取有限正奇单位反链 $X$，满足
$$
x\le 2^L,\qquad M\le\tau(x)\le M+L,\qquad
 D(X)=\sum_{x\in X}1/x.
$$
对每个 $A>0$ 有常数 $K_A$ 和绝对 $c>0$ 使
$$
\boxed{\nu\{|t_z-M|\le K_A L\}\ge cD(X)-O_A(L^{-A}).}             \tag{54.10}
$$
同理，对于比 $L$ 更长的日期区间，可将右端点随区间一起平移，只需下端点保持正且远离已知圈。以下给放大过程，处理 (54.7) 中原来损失的 $1/L$。

**步骤一。** 在 $L/2\le j\le L$ 合计 $U_j(x)$，得到至少 $c'LD(X)$ 的不同奇源倒数和。和 (54.7) 一样，首入标签若不超过 $2^L$，其日期位于原窗左延 $9L$、右延 $3L$ 的范围内。这里“日期”指从标签到 1 的后程，首入本身的奇日期 $i\le5L$。将 $i\ge\sqrt L$ 的来源全部按 (51.7) 收费，总量至多
$$
(5L+1)\kappa\nu(\text{扩大窗})+O_A(L^{-A-2}).
$$
首入日期小于 $\sqrt L$ 而 $\log_2 z>\sqrt L$ 的总质量由 (51.11) 的核矩也为 $O_A(L^{-A-2})$。若 $i<\sqrt L$ 但累计赋值 $s>12\sqrt L$，用 (51.11) 先去掉 $v>6\sqrt L$ 的差分尾，余下几何和用 $\mathbb E(3/2)^{G_i}=3^i$ 给指数尾。于是尚未计费的源 $y$ 一定满足 $y\le2^{13\sqrt L}$。只知道 $i$ 小并不足以推出这一点。

**步骤二。** 对上述剩余 $y$，先送到 $p=Sy$，所得不同奇单位组成 $Z$。每个 $p$ 的所有这批前驱倒数和不超过 $6/p$，由 $y=(2^e p-1)/3$ 求和即得。且
$$
p\le 2^{13\sqrt L+1},\qquad
 0\le\tau(p)-\tau(x)\le 2L+13\sqrt L.
$$
后式由 $y$ 到 $x$ 的总赋值至多 $2j+\log_2 y$ 得到。对 $Z$ 至 1 的奇路径并集建有限树，删去 1 自环。每点选含有最多 $Z$ 后代的孩子为重儿子，余边为轻边。对每个 $p\in Z$ 在指数 $1,\ldots,6$ 中选一个轻的奇单位前驱 $w$，因为有两个合法单位选择，至多一条重边。不在原树中的候选按零个后代接入。$w\le64p/3$，到 1 的时间增加至多 6。沿每条轻边，子树内 $Z$ 点数至少减半，最后可能再有一条通向零个点的轻边。按 1 到 $w$ 的轻边数分组，同一组中不可能有祖先关系，因为到每个 $w$ 的最后一条边为轻边。组数 $O(1+\log |Z|)=O(\sqrt L)$。不同 $p$ 对应的 $w$ 互异。

**步骤三。** 若扩大窗的 $\nu$ 质量小于足够小的绝对常数乘 $D(X)$，且 $D(X)\ge L^{-A}$，则剩余倒数和至少为 $c''L D(X)$。步骤二给出新反链 $X'$，满足
$$
D(X')\ge c'''\sqrt L D(X),\qquad
 x'\le 2^L,\qquad M\le\tau(x')\le M+L+3L .
$$
新反链的真实日期下端没有下移，故可重新使用同一 $L$。预先取整数 $q>2A+2$，把 (54.10) 的窗覆盖 $q$ 次扩张和每次首入所需的边缘。若该总窗仍不够重，则每步均可重复，最后倒数和超过常数。但是所有反链的单位盆不交，$p(x)\gg1/x$，故该和有绝对上界。矛盾。$D(X)<L^{-A}$ 可直接吸收。由此证得 (54.10)。这里既未要求同一后程重新服从首次入口律，也未把不同日期上的同一支重复计入。

**落回真实的窄格。** 对任意固定 $B_0>0,\ |n-M/\theta|\le B_0\sqrt M$，取 $k=\lfloor15n/(16\alpha)\rfloor$。则对任意固定 $P>0$
$$
\boxed{S_n\ge c_{P,B_0} M^{-1/2}D(X)-O_{P,B_0}(M^{-P}).}            \tag{54.11}
$$
证明时用 (54.10) 中的 $A>2P+2$，取其标签窗 $E$，并去掉 $\log_2 z>M^{1/4}$ 的标签，质量由 (50.5) 控制。对每个保留标签，令 $m_z=n+2-t_z\asymp M$，有
$$
|k-j_z-m_z/2|\ll_{A,B_0}\sqrt M.
$$
直接用 (52.16) 的有符号式取下界会出错。先固定 $r=\lfloor M^{1/4}\rfloor$，把所有 $v\le r$ 的 $D_l(z,v)$ 在日期 $r$ 合并，再卷积长度 $m_z-r$ 的二项核。所得初始表正是日期 $r$ 首入 $z$ 的**非负**倒数和按奇输入数细分，支撑在 $0,\ldots,r$，逐标签求和为 $H_r(z)$。此恒等式由 (52.16) 的同一生成函数或二项半群直接给出。对 $v>r$ 的遗漏，(51.7) 在全部标签上给 $O_P(M^{-P})$。中心窗内各二项系数概率均 $\gg_{A,B_0}1/\sqrt M$，且 $\sum_{z\in E}H_r(z)=\kappa\nu(E)+O_P(M^{-P})$。最后 $u\in[0,\alpha)$ 上 $g$ 的下界严格正（凸性和 $\rho<1$，零点处直接算）。这即为 (54.11)。

该式说明，若有一个非常小的单位起点在很晚的 $M$ 才到 1，它会强迫相应的约 $\sqrt M$ 个连续日期每一天都有指定分格贡献。它没有给出这种慢起点的存在。扩大 $M$ 换成 (54.7) 的比例窗和 $L=\lfloor\delta n\rfloor$ 时，步骤三若要重复 $q$ 次，应另取 $\delta$ 充分小使总扩张仍落在内窗中。

## R54.7 把未知余项改为明确的上界

这一节调用项目固定证据包中一项更细的非负期望估计。为便于独立审查，分开写出**不依赖它的有限表不等式**和**用该输入估计表尾**。沿用 [R06](../../reports/MATH_R06_weighted_terminal_v1.md) 登记的 S007 原件，未新建 Lean 工程，也没有把 V005 的最终声明直接扩成混合定理。

### 第一步，纯有限表与真实整数壳

写 $g_0(r)=(3\,1_{r\equiv2\ (3)}-1)/2$。每个长 $t$ 的快捷奇偶字 $w$ 含 $p$ 个 1，且 $T^t x=(3^p x+B_w)/2^t$。定义
$$
\epsilon_t=\frac1{3\cdot2^t}\sum_{p=0}^t
 \sum_{c\bmod3^{p+1}}\left|
 \sum_{\substack{w:\#1=p,\ 0\le r<3\\ B_w+3^p r\equiv c\ (3^{p+1})}}
                   g_0(r)\right|.                                  \tag{54.12}
$$
对任意子区间 $[a,b)\subset[2^\ell,2^{\ell+1})$，把整数 $x$ 按 $(p,T^t x)$ 分组。组内对 $g_0(x)$ 求和再取绝对值，合计不超过
$$
(b-a)\epsilon_t+6\cdot2^t.
$$
因为固定 $w,r$ 时，落点 $y$ 在 $(3^p[a,b)+B_w)/2^t$ 内，恰取模 $3^{p+1}$ 的一个剩余类，由 $2^t y\equiv B_w+3^p r$ 确定，整除后逐位反读即为真实路径。区间平移量 $B_w/2^t\le(3/2)^t$ 还可加强为 $<(3/2)^p$，因为每个偶步只降低实偏移。故去平移每字每类至多损失两个边点，再去掉一个不足整周期的尾，至多三个。完整周期数至多 $(b-a)/(3\cdot2^t)$，且 $\sum_r |g_0(r)|=2$。这也适用于每一个实数右端点的前缀区间。

当 $0\le t\le\ell-3$，头 $t$ 步仍 $\ge8$，尚未访问 4。因此按真实到 4 的日期和累计奇数次分格只会将前述组别并合或删去。用 $1/x$ 分部求和，再用
$|v(x)-g_0(x)/x|\le3/(2x^2)$，得此壳对 $e$ 的所有格的绝对值和至多
$$
(\ln2)\epsilon_t+6\cdot2^{t-\ell}+\tfrac32\,2^{-\ell}.       \tag{54.13}
$$
这里的 $v$ 见 R54.5，计算每壳时只取源在该壳的部分。分部求和中，线性前缀的系数为
$(b-a)/b+\int_a^b(x-a)x^{-2}dx=\ln(b/a)$。

**格高转为源高。** 沿一条无重复路径，在壳 $[2^j,2^{j+1})$ 中的点数至多
$j+3\cdot3^{3j/5}+2^j e^{-j/50}$。最后 $j$ 步单列，前面点的 $j$ 步像都互异，若奇出发 $\le 3j/5$，像至多 $2\cdot3^{3j/5}+(3/2)^j$，余者用奇偶字双射及二项尾。由 $3^{3/5}/2<0.97,\ e^{-1/50}<0.981$，整条路径倒数和小于 $2+3/(1-0.97)+1/(1-0.981)<155$，故修正积大于 $e^{-155/3}>2^{-80}$。特别地，若 $h=t-\alpha k>2m+78$，所有来源 $x=4\cdot 2^h w(x)>2^{2m}$。

令 $m\ge3$，对 $\ell\ge2m$ 取 $t=\lfloor\ell/2\rfloor$ 用于 (54.13)，注意这里的 $t$ 是短前缀长度。于是
$$
\begin{split}
 \sum_{j-\alpha k>2m+78}|e_{j,k}|
   &\le R_m^*:=2\ln 2\sum_{t\ge m}\epsilon_t
               +18\cdot 2^{-m}+6\cdot2^{-2m},\\
 \sup_{N\ge n}(C_n-C_N)
   &\le\sum_{j\ge n}(C_j-C_{j+1})_+\le R_m^*
          \qquad(n\ge32m+1248).                                    \tag{54.14}
 \end{split}
$$
这里宁取稍宽的末项。第一式按**整格**选择，绝没有把某个格内可相消的不同源先取绝对值。第二式用 (53.14) 证明中奇前驱的门槛。到这里为止，所有常数已给出，仍须控制纯有限表序列的无穷尾。

### 第二步，S007 的正包络具体用在何处

以下代码位置均相对于原项目的 evidence/2026-11-28_round2/assembled/Erdos1135/。取整数
$$
K=\texttt{explicitRenewalPrimitiveCoefficient}
$$
按 ND/PositiveDensity/ExplicitNumericalPrimitiveDecay.lean 原定义。即 $A=6409,E=2^{170},L=2^{80}$，在 ExplicitCanonicalCase3Parameters.lean 取 $\mathrm{fixed}=\texttt{explicitRenewal_fixed}$ 对此 $E$ 的值，$S_0=2^{34}(\mathrm{fixed.Pmax}+1)$。在 ExplicitCanonicalMonotonicity.lean 取
$C=\texttt{explicitRenewalMonotonicityThreshold}(\mathrm{fixed},S_0,L)$，$K=(32AC)^A$。为使阅读副本可独立确定这个数，按同目录各阈值和 Tao/Renewal 的下一步界展开如下。取
$$
T_*=10A\,2^{3E},\quad R_*=2^E(T_*+3\cdot8195+1)+1,\qquad
 f(q)=q+10\cdot8^{32768}(q+1)^3+1+T_*.
$$
从 $T_*$ 起复合 $f$ 共 $R_*-1$ 次，得到 $V$。设 $P_*=V+1,\ S_0=2^{34}P_*$。则
$$
\begin{split}
 C_1&=(128 A\,2^{3E})^2+2,\\
 C_2&=\max(2(C_1+L^2+1)+4,\,2^{8192A\,2^{3E}},\,2),\\
 C_3&=\max(1,\,2+P_*+V^{10}+(8^{32768}P_*^3)^3+(100S_0)^2,\,
                   (2^{38}A)^2+2^{38}(P_*+65)),\\
 C&=\max(C_1,C_2,C_3).
 \end{split}
$$
仅第一项门槛已含 $2^{3E}$，不可把能定义理解成当前能展开。

反读独立几何赋值 $g_i$，记 $R_i=\sum_{a\le i}g_a,\ D_i=\sum_{a\le i}3^{a-1}2^{-R_a}$。在模 $3^h$ 的本原频率下，每相邻一对固定和，和为 3 时只剩两种等概率相位，对应整数倍 $5,7$ 乘 $3^{2j-2}2^{-R_{2j}}$，取其复平均的模；其余和用 1。各对的这些非负因子相乘即所用包络。**所取输入为其期望 $\le K h^{-6409}$**，而非单个无权傅里叶系数的结论。具体链为：

1. Tao/Fourier/Section7Cancellation.lean 的 taoSection7FThree 和 Section7SourceFThreeQFinite.lean 的 taoSection7SourceFThreeFactor 确定因子。
2. Tao/Fourier/Section7SChiActualQ.lean 的 norm_taoSection7SChi_le_holdExpectation_sourceActualQ 内，第二段将 Pascal 配对源的上述非负乘积期望压到 holdExpectationFull。
3. ND/PositiveDensity/ExplicitCanonicalPrimitiveCoefficient.lean 的 explicitRenewal_primitive_of_monotonicity 内的 hH 和 hK，配合 ExplicitNumericalPrimitiveDecay.lean 的具体参数，给这个正上界。这个取法依赖 S007 内部链，日后独立审查应检查这三处。

因此，给总赋值任意模长 $\le1$ 的标记不改变上界。长 $d$ 字读到精度 $d+1$ 时，把长度 $d+1$ 的包络中前 $2\lfloor d/2\rfloor$ 个字以后都固定为 1，概率至少 $1/4$，新增整对的包络为 1，原有的因子不变。原词末个未配字只贡献单位模相位，故此时本原系数界可取 $4K(d+1)^{-6409}$。

### 第三步，显式的单层提升误差

对 $p\ge2^{16}$ 取 $a=\lceil16\log_2 p\rceil,\ M_0=\lfloor\alpha p\rfloor-2a$。设 $J$ 为 $R_J\ge M_0$ 的第一次。坏前缀指
$$
J>\lfloor0.9p\rfloor,\quad R_J>M_0+a,\quad D_J>2^a
$$
中任一发生，后一、二项只在 $J\le0.9p$ 时看。其总概率至多
$e^{-p/200}+2p^{-15}$。第一项用前 $M_0$ 次公平投掷成功过多的二项上尾，第二项用前 $p$ 个赋值中有一个 $>a$，第三项用 $D_J\le D_p$ 的实数解释及 $\mathbb E D_p=p/3$。

在每个好前缀组 $(J,M=R_J)$ 内，$2^M D_J$ 是不超过 $2^{M_0+2a}<3^{p+1}$ 的整数，不同前缀的值互异（其末次赋值可由去掉最后一项再读二进赋值得到）。因此在模 $3^{p+1}$ 上前缀子测度的傅里叶系数平方和的平方根至多
$$
(3^{p+1}2^{-M})^{1/2}\le\sqrt6\,2^a.
$$
从精度 $p+1$ 投影到 $p$ 再均分提升，所丢掉的只有本原频率。余下 $p-J\ge p/10$ 个字独立且余频率仍为本原，上一段给其带总赋值标记的界 $4K(p/10)^{-6409}$。按 Plancherel 再由二范数到一范数，每组付这两个上界的乘积。合法组数至多 $2p^2$。

为看清和 (54.12) 的关系，反读 $t$ 个快捷位，把前 $p$ 个 1 之前的间距记成几何赋值，最后的零串由 $t-R_p$ 决定。偏移 $B_w/2^t=D_p$，总赋值标记为 $2^{R_p-t}1_{R_p\le t}$，于是每个词的权正是 $2^{-t}$。设其直方图为 $P$，在模 $3^{p+1}$ 上保留，$\Pi P$ 为投影到前 $p$ 位再均分提升。式 (54.12) 中固定 $p$ 的贡献恰为 $\|P-\Pi P\|_1/2$，因为三个 $r$ 正好平移最高位且 $g_0=( -1/2,-1/2,1)$。所以坏前缀仅损失其原概率，全部好前缀贡献至多 $20K\,10^{6409}p^{-6391}$。

令 $m_0=3\cdot2^{16}$。若 $t\ge m_0$，舍去 $p<t/3$ 的二项尾后得
$$
\epsilon_t\le \tfrac23 e^{-t/18}+2t e^{-t/600}
            +4\cdot3^{15}t^{-14}+40K\,10^{6409}3^{6391}t^{-6390}.
$$
定义
$$
D=15!(18^{15}+2\cdot600^{15})+4\cdot3^{15},\qquad
 F_*=40\cdot10^{6409}3^{6391}.
$$
用 $e^{-x}\le15!x^{-15}$、$\ln2<1$ 和积分上界，得到纯有理数表达式
$$
\boxed{R_m=\frac{2D}{13(m-1)^{13}}+
          \frac{2F_*K}{6389(m-1)^{6389}}+18\cdot2^{-m}+6\cdot2^{-2m},
             \quad m\ge m_0.}                                     \tag{54.15}
$$
现在 (54.14) 中的 $R_m^*$ 可换成 $R_m$。特别是
$$
\boxed{\kappa d(G)\ge C_n-R_m\quad(n\ge32m+1248),\qquad
 \sup_{t\le N}\sum_k|a_{t,k}-\widehat a_{t,k}|\le R_m
          \quad(H=2m+78).}                                        \tag{54.16}
$$
在此处明确引用上述 S007 正包络输入。这个公式消去了 R53 的未知常数，**没有消去实际资源瓶颈**。即使最小允许的 $m$ 也对应 $n\ge6292704$，那里 $R_m$ 极大，不能声称已有数值上有用的密度界。

## R54.8 更短的正权样本，不建逆树

可把相同的显式误差移到只跨三倍高度的一段普通起点。设 $Y=2^{2m}$，令
$$
W_Y(x)=
 \begin{cases}
 (2x-Y)/(4x^2),&Y/2\le x\le Y,\\
 (3Y-2x)/(4x^2),&Y<x\le3Y/2,\\
 0,&\text{其余}.
 \end{cases}
$$
若集合 $I$ 的归属沿 $T$ 不变且有自然密度，则
$$
\boxed{\left|\kappa d(I)-\sum_{x\in I} W_Y(x)\right|\le R_m
                      \qquad (m\ge m_0).}                          \tag{54.17}
$$
右端统一于 $I$。例如 $I=G$，任何**已知**在该窗内最终到 1 的名单都给下界，名单外取零不需要判定其他轨道。

**证明。** 写 $f_Y(x)=x^{-1}(1-Y/x)_+$，$P$ 为快捷推前。按自然顺序
$\sum_{x\in I}(Pf_Y-f_Y)(x)=\kappa d(I)$。
因为 $f_Y-1/x$ 绝对可和，其部分由不变性抵消，剩下求至 $R$ 时只需看偶源 $(R,2R]$ 的倒数和减去奇源 $((2R-1)/3,R]$ 的倒数和。偶源密度为 $d(I)/2$（由 $2x\in I\iff x\in I$），奇源同理。取极限得 $(\ln2-\ln(3/2))d(I)/2$。

把奇前驱实位置先取 $2x/3$。精确的平均项和余项为
$$
f_Y(2x)+\tfrac13 f_Y(2x/3)-f_Y(x)=W_Y(x),\qquad
 (1_{x\equiv2(3)}-\tfrac13) f_Y(2x/3)=
   g_0(x)x^{-1}(1-3Y/(2x))_+ .
$$
换回 $(2x-1)/3$ 的修正只在 $x>3Y/2$ 发生，每点至多 $3/x^2$，因 $|f'_Y(u)|\le1/u^2$ 分段成立。余项的权函数绝对值至多 $1/x$，导数绝对值至多 $1/x^2$。用 (54.13) 的前缀分部求和方法，取初始测试 $1_I$ 为短前缀落点的函数，不再需要判断日期。第 $\ell$ 壳的合计误差至多 $(\ln2)\epsilon_{\lfloor\ell/2\rfloor}+6\cdot2^{\lfloor\ell/2\rfloor-\ell}+3\cdot2^{-\ell}$，从 $2m$ 起加总即得。对 $I$ 任意选取都同界，故可同时用于分量并集。这里不能将误差按每个分量各加一次。

**结果有什么用。** (54.17) 在只知道部分起点命运时给一侧，在知道整窗时给两侧。理论上若全部正整数至 $3Y/2$ 都已验证收敛，对 $G^c$ 单独使用可得 $1-d(G)\le R_m/\kappa$。目前这个误差远大于实际验证规模能给出的收益。即使令它随 $Y$ 下降，仍需让被验证的比例跟上，不能从窗口近似本身推得全猜想。
