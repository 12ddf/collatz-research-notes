# R47　任意目标集合的前驱比例最多增加多快？

*A sharp exponential bound for Collatz predecessors of arbitrary target sets*

**Abstract.** For every set of positive integers, we bound the largest share of a finite initial interval occupied by starts that reach the set in at most $e$ odd departures. Even departures are unrestricted. The optimal exponential base is $3/2$. A summable bound for the largest fiber at each even count permits a different worst target at each count.

**Keywords**　Collatz map, predecessor sets, parity vectors, uniform counting bounds, sharp exponential rate

[成果目录](README.md) · [仓库首页](../README.md) · [原始工作稿，2026-12-13](../archive/research/line_b/R47_fixed_arm_visitors.md)

本文给出原稿 §R47.2、L104、(47.6)–(47.8) 的完整计数论证。它只用整数区间、二项展开与几何级数。原稿尚待独立审查。同轮三进最大原子 L105 的结论和计算另列于末节。

## 1　两个计数的次序

用快捷映射 $T$，偶数除以 2，奇数取 $(3x+1)/2$。从 $x$ 起走 $t$ 步，记

$$
q_t(x)=\#\{0\le i<t:T^i x\text{ 为奇数}\}.
$$

只在出发时计数，终点本身不计。例如 $3\to5\to8\to4\to2$ 有两次奇出发、两次偶出发。对正整数集 $A$ 与整数 $e\ge0$，定义

$$
P_{\le e}(A)=\{x\ge1:\exists t\ge0,\ T^t x\in A,\ q_t(x)\le e\},
\qquad
\mathcal D(A)=\sup_{X\ge1}\frac{\#(A\cap[1,X])}{X}.
$$

允许零步命中。$P_{\le e}(A)$ 中的源可经过任意多次偶出发。$\mathcal D$ 取遍**所有有限前缀**，即使 $A$ 没有自然密度也有意义。例如 $\mathcal D(\{z\})=1/z$。

**结论 (47.7)。** 令 $\xi=(2/3)^{1/4}$。对所有 $A,e$ 有

$$
\mathcal D(P_{\le e}(A))\ \le\
\frac{24}{1-\xi}\left(\frac32\right)^e\mathcal D(A).
$$

常数较大，实际可与平凡界 1 取较小者。这里的最优性指对所有 $A,e$ 采用同一个常数时，指数底数无法降低。

如果先逐个目标求上界再相加，容易出现 $\sum_{z\in A}1/z$，对于很多集合这个和发散。下面先固定奇、偶两种出发次数，限制此时能用到的目标范围，再在范围中按 $\mathcal D(A)$ 数目标。

## 2　单个目标有多少种来源？

令 $N_{h,d}(z)$ 为恰走 $h+d$ 步到 $z$ 且其中有 $h$ 次奇出发的不同正整数源数。这里 $d$ 是偶出发数。允许提前经过 $z$，也允许重复点。核心引理 (47.6) 为

$$
N_{h,d}(z)\le4(2\xi)^d,\qquad
\sup_{h\ge0}\sum_{d\ge0}2^{-d}\sup_{z\ge1}N_{h,d}(z)
\le\frac4{1-\xi}.
$$

第二式的 $\sup_z$ 在求和号内。每一个 $d$ 都可用不同的终点，而且没有随 $h$ 增长的前因子。

**共同区间。** 对给定源 $y$，将各次奇出发的时刻记作 $0\le i_1<\cdots<i_h<h+d$。按 $2T(x)=3x+1$ 或 $2T(x)=x$ 逐步展开，得到

$$
y=2^{h+d}3^{-h}z-E,\qquad
E=\sum_{a=1}^h 2^{i_a}3^{-a}.
$$

因 $i_a\le d+a-1$，有 $0\le E\le 2^d(1-(2/3)^h)<2^d$。故对固定 $h,d,z$，所有源均在同一个左开右闭、长度为 $2^d$ 的区间内。用这个界直接求和只有 $N_{h,d}\le 2^d$，权 $2^{-d}$ 会被完全抵消。

**把前 $d$ 步作为分界。** 设这 $d$ 步中有 $q$ 次奇出发。注意这段从头开始截取，不一定包含全部 $d$ 次偶出发。

1. 若 $q<d/4$，采用奇偶字计数。一个长度 $d$ 的奇偶字恰好指定一个模 $2^d$ 剩余类。逐位提升即可看出，起点相差 $2^s$ 时，前 $s$ 位相同，第 $s$ 步后的两个像相差 $3^{q_s}$，下一个奇偶位恰好翻转。因此同一个前缀字在共同区间中至多给出一个源。可用的字数至多为

$$
\sum_{q<d/4}\binom dq
\le 3^{d/4}(1+1/3)^d
=\left(\frac4{3^{3/4}}\right)^d\le(2\xi)^d.
$$

2. 若 $q\ge d/4$，直接缩短区间。前 $q$ 个奇位置满足 $i_a\le d-q+a-1$，剩下的位置仍用原界。将几何级数的两段分别求和得

$$
0\le E\le 2^{d-q}+2^d(2/3)^q\le 2(2\xi)^d.
$$

第二类无论取什么 $q$，都共用同一右端 $2^{h+d}3^{-h}z$。容纳的整数总数至多是区间长度加 1，即至多 $3(2\xi)^d$。再乘一次可能的 $q$ 的个数会损失这个论证的简洁性。

两类加起来得到第一式。$d=0$ 时共同区间已足以给出至多一个整数，$h=0$ 时源只能为 $2^dz$。最后对 $d$ 求和，使用 $\xi<1$ 即得第二式。

## 3　对整个集合求界

空集直接成立。若 $\mathcal D(A)\ge(2/3)^e/2$，用左侧至多 1 即可。以下假设相反，于是每个 $z\in A$ 满足

$$
1/z\le\mathcal D(A)<(2/3)^e/2,\qquad z>2(3/2)^e .
$$

若 $y\le X$ 在 $h\le e$ 次奇出发、$d$ 次偶出发后到达 $z$，由共同区间的式子

$$
z\le(3/2)^h(2^{-d}X+1).
$$

上式右侧的常数部分 $(3/2)^h$ 小于 $z/2$。移项后得到 $z\le 2(3/2)^h2^{-d}X$。这个截止小于 1 时没有可选目标。其余情形依定义数目标，再对每个目标用单点界，得到

$$
\begin{aligned}
\frac{\#(P_{\le e}(A)\cap[1,X])}{X}
&\le 2\mathcal D(A)\sum_{h=0}^e(3/2)^h
  \sum_{d\ge0}2^{-d}\sup_{z\ge1}N_{h,d}(z)\\
&\le \frac{24}{1-\xi}\,(3/2)^e\mathcal D(A).
\end{aligned}
$$

这里用了 $\sum_{h=0}^e(3/2)^h\le3(3/2)^e$。一个源可以有多个命中时刻，逐项相加只会高估并集。最后对 $X$ 取上确界。

### 底数为何恰为 $3/2$

令 $y_e=2^{e+1}-1$，连续 $e$ 次都从奇数出发。因为每次 $T(x)+1=(3/2)(x+1)$，终点为 $z_e=2\cdot3^e-1$。例如 $e=3$ 时是 $15\to23\to35\to53$。取 $A_e=\{z_e\}$ 则

$$
\frac{\mathcal D(P_{\le e}(A_e))}{\mathcal D(A_e)}
\ge\frac{2\cdot3^e-1}{2^{e+1}-1}\sim(3/2)^e.
$$

所以统一底数无法降低。反例族的目标随 $e$ 改变，不涉及某个固定集合的渐近增长。

## 4　用在有附加限制的命中问题上

原稿 (47.8) 研究到达一个非周期点 $Y$、同时永不经过某个旧点 $w$ 的起点。以 $A_H$ 表示其中首次到 $Y$ 前至多有 $H$ 次奇出发的起点集，记 $J_H(w,Y)=\mathcal D(A_H)$。

从 $A_{H+e}$ 中任取一个起点。若首次命中耗用 $h>H$ 次奇出发，就截去直到第 $h-H$ 次奇出发完成的前段。余段起点仍永不经过 $w$，并属于 $A_H$。若 $h\le H$ 则不用截断。因此

$$
A_{H+e}\subseteq P_{\le e}(A_H),\qquad
J_{H+e}(w,Y)\le\frac{24}{1-\xi}(3/2)^e J_H(w,Y).
$$

反向包含并无保证，因为任意补上的前段可能经过 $w$。这个估计给出扩大奇步预算的代价，没有证明任何新来源一定出现。

## 5　先例、复算与未决问题

[Valbuena 的原文](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/tao-basin-densities.tex#L1087-L1112)已有固定总赋值的区间估计。[Plasma AI L13735(c)(1)](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/wiki/theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index.md)记录了带 $\operatorname{poly}(h+d)$ 因子的 $2^{0.615d}$ 型重数界，它在 $d$ 方向的指数更小。[同项目的加权逆树章节](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/p04_backward_tree/prescribed_histories.tex)另按总长度研究增长率。这里的比较重点是消除对 $h$ 的前因子、允许在求和内部更换终点，以及对任意集合的有限前缀比例给出最优底数。本文未判定首创权。

**本页 L104 的复算。** 在仓库根运行 `python check.py r47`，对照[本库有限检查](../checks/r47.py)和[预期输出](../expected/r47.txt)。程序对 $1\le z\le512$、$0\le h+d\le12$ 的 46,592 种 $(z,h,d)$ 组合逐层反算真实整数前驱，用纯整数不等式 $3^d N_{h,d}(z)^4\le4^4\,32^d$ 检查 (47.6) 的第一式。它没有检验无穷和、任意集合或底数最优性，后者的论据在第 2、3 节。

**同轮 L105 的记录另有用途。** [原始复算记录](../archive/runs/R47_checks.md)中的[主程序](../archive/code/exact/r47_syracuse_atom.py)和[交叉检查](../archive/code/exact/r47_crosscheck.py)按不同次序复核三进原子截断，得到 $2^{36}S=100482573737$、$3\cdot2^{36}R=1097135$。$S,R$ 是[另一篇原稿](../archive/reports/MATH_R47_syracuse_largest_atom_v1.md)的截断量。L105 的峰值位置已有[Plasma AI 专章](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/p04_backward_tree/two_largest_classes.tex)给出并进一步加强。这些计算不作为 L104 的依据。

**开放问题。** 保留对全部 $h$ 的一致性，能把 (47.6) 中的 $2\xi$ 降到多少？(47.7) 的最小统一前因子又是多少？两者与本稿已确定的集合扩张底数是不同问题。

[成果目录](README.md) · [仓库首页](../README.md)
