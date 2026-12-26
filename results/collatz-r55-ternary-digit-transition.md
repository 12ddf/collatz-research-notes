# R55　一个三进位的痕迹何时消失？

*A Gaussian transition for distinguishing one ternary digit of a Collatz parity word*

**Abstract.** Retain the odd count of a fair binary word and the affine numerator modulo a power of three. We compare two input classes differing at one ternary digit. Their total variation distance is a binomial tail up to an error uniform in the initial digit depth. This gives a Gaussian transition on the square-root scale and an iterated contraction estimate away from the transition.

**Keywords**　Collatz map, ternary digits, total variation, parity words, entropy, Gaussian transition

[成果目录](README.md) · [仓库首页](../README.md) · [原稿 §§55.3–4，L154，2026-12-24](../archive/research/line_b/R55_boundary_mass.md) · [应用于逆路径](collatz-r62-inverse-path-coupling.md)

**工作证明，待独立复核。** 这里的概率来自有限个等可能的奇偶字。我们想知道，已经给定总奇步数，再看输出的若干低位，能在多大程度上区分两个相差一位的输入。这个问题在有限概率空间中就能提出，无需给无穷轨道指定概率律。

## 1　观察了什么

记 $T(x)=x/2$（偶数），$T(x)=(3x+1)/2$（奇数）。长 $s$ 的奇偶字 $w$ 顺次记录出发点的奇偶，奇为 1。若其中 $Q$ 个 1 出现在 $0\le b_1<\cdots<b_Q<s$，定义

$$
B_w=\sum_{i=1}^{Q}3^{Q-i}2^{b_i},\qquad
2^sT^s x=3^Q x+B_w
$$

其中等式用于真正产生该字的起点。每个长 $s$ 的字恰好对应一个模 $2^s$ 剩余类。取 $2^s$ 个字等概率，相当于起点遍历完整的二进周期；若还要固定起点的三进余数，可用中国剩余定理同时实现。

令 $p\ge0$ 为整数，三进位从 0 数起。取两个模 $3^{p+1}$ 的输入，相差 $3^p$。给定 $Q=q$，分子之差为 $3^{q+p}$，所以只需比较模 $3^{q+p+1}$ 的两个分布。乘上 $2^{-s}$ 是同一余数空间的置换，不改变距离。

记 $\operatorname{TV}(\mu,\nu)=\tfrac12\sum_x|\mu(x)-\nu(x)|$，$\mathcal L$ 表示分布。原稿 (55.5) 定义

$$
\begin{aligned}
a_{q,p}
&=\operatorname{TV}\left(
 \mathcal L(B_w\bmod 3^{q+p+1}\mid Q=q),
 \mathcal L((B_w+3^{q+p})\bmod 3^{q+p+1}\mid Q=q)
 \right),\\
\eta_{p,s}&=\sum_{q=0}^s 2^{-s}\binom sq a_{q,p}.
\end{aligned}
$$

$Q$ 本身保留在输出中，故按 $q$ 分层后才平均距离。若 $\eta=0$，两个输出分布完全相同；若 $\eta=1$，从输出总能辨认输入。等先验下，最优猜中概率为 $(1+\eta)/2$。

例如 $s=3,\ p=0$ 时，$Q=1$ 的三个分子为 $1,2,4$。模 9 加 3 后为 $4,5,7$，共同点只有 4，这一层距离为 $2/3$。其他层距离为 1，故总距离是 $1-(3/8)(1/3)=7/8$。

## 2　临界位置与曲线

令 $\gamma=\log_2 3$，$Q_s\sim\operatorname{Bin}(s,1/2)$。原稿 (55.10) 给出对**全部整数 $p\ge0$ 一致**的估计

$$
\eta_{p,s}=\Pr\{Q_s+p\ge s/\gamma\}
 +O\left(s^{-1/6}(\log s)^{1/3}\right).
$$

典型的 $Q_s$ 约为 $s/2$，一个二进字总共只有 $s$ 比特，约合 $s/\gamma$ 个三进位。这解释了临界深度 $(1/\gamma-1/2)s\approx0.13093s$。更精确地，若

$$
p=(1/\gamma-1/2)s+v\sqrt{s}+o(\sqrt{s}),
$$

则 $\eta_{p,s}\to\Phi(2v)$，其中 $\Phi$ 是标准正态分布函数。因二项标准差为 $\sqrt{s}/2$，参数是 $2v$。在临界位置极限为 $1/2$，向深处增加一个 $\sqrt{s}$ 后约为 $0.977$。这是渐近值，并非短字的精确概率。

## 3　为什么能控制指定的一位

### 3.1　续接后的距离可以相乘

在模 $3^{p+1}$ 的有符号质量表中，假定每个模 $3^p$ 的剩余类内正负总量相等。每一类只有三个提升，可以将正量与负量两两匹配。对其中一对，差为 $\pm3^p$，续接长 $s$ 的字后，差升到 $\pm3^{p+Q}$。若前面已有长 $t$ 的字，新分子为 $3^Q c+2^t B_w$。乘以二的单位的逆只会改变最高一位平移的方向，两个方向的总变差相同。

因此，保留 $Q$ 后，每对的剩余绝对质量至多为原来的 $\eta_{p,s}$ 倍。新表在每个低位类内仍然零和，可以再匹配一次。保留两段各自的奇次再丢弃分段信息，距离只会减小，于是有 (55.6)

$$
\eta_{p,s+u}\le\eta_{p,s}\max_{0\le j\le s}\eta_{p+j,u}.
$$

特别地，固定 $p$ 时该距离随字长不增。这个乘法步骤将在后面把一次收缩变成任意负幂精度。

### 3.2　低三进位的总熵亏损

本节的熵用比特。给定 $Q$，从 $B_w$ 可以恢复全部奇位置。若 $Q>0$，$\nu_2(B_w)=b_1$，减去 $3^{Q-1}2^{b_1}$ 后依次恢复其余位置。因此

$$
H(B_w\mid Q)=s-H(Q),\qquad \mathbb E B_w=2^s s/4.
$$

期望式由仿射递推得到，下一步平均斜率为 1，平均平移为 $1/4$。令 $n=\lfloor s/\gamma\rfloor$，写 $B_w=3^n J+C$，$0\le C<3^n$。由于 $\mathbb E J\le3s/4$，用同均值非负几何分布的最大熵性质，得到

$$
n\gamma-H(C\mid Q)\le
L_s:=\log_2(s+1)+\log_2\big(\mathrm e(1+3s/4)\big).
$$

逐位从低到高使用条件熵链式法则。给定更低位后，当前位循环平移的距离至多是当前位到均匀分布距离的两倍。由 Pinsker 不等式，前一个距离的平方至多是该位熵亏损乘 $2\ln 2$。对低位条件和 $q$ 用 Jensen 不等式，固定 $q$ 时每个位置 $q+p<n$ 只计一次。得到 (55.7)

$$
\sum_{p\ge0}
\left(\sum_{q:q+p<n}\Pr(Q=q)a_{q,p}\right)^2
\le 2\ln 2\,L_s .
$$

这个平方和只给许多位置的整体控制。若直接指定某一位，全部亏损仍可能集中在那里。

### 3.3　改变切点，把指定位置变成一段位置

取整数 $0\le K\le r<s$。对每个 $0\le k\le K$，先读到第 $k$ 个 1，$k=0$ 时什么都不读。若 $r$ 步内仍读不到，就按距离上界 1 计费。成功时保留已读的具体前缀，后续公平位仍然独立，待比较的深度变成 $p+k$。余长至少为 $s-r$，由单调性可统一使用这个长度。

将上述 $K+1$ 个上界平均。对超过信息范围的位用二项尾概率，对其余位用第 3.2 节的平方和及 Cauchy 不等式。结果为 (55.8)

$$
\eta_{p,s}\le \Pr(Q_r<K)
+\Pr\{Q_{s-r}+p+K\ge\lfloor(s-r)/\gamma\rfloor\}
+\sqrt{\frac{2\ln2\,L_{s-r}}{K+1}}.
$$

### 3.4　反向界来自不相交的区间

若 $q+p\ge s/\gamma+u$，$u>0$，则 $3^{q+p}\ge2^s3^u$。保留 $B_w<2^s3^u$ 的部分，原值位于模数圆周的前三分之一，平移后在第二个三分之一，两部分支集不交。两侧各扣除一次丢失质量，用 Markov 不等式和上述期望式得到 (55.9)

$$
\eta_{p,s}\ge \Pr\{Q_s+p\ge s/\gamma+u\}-\frac{s}{2\cdot3^u}.
$$

最后取 $r=\lceil(s\log s)^{1/3}\rceil$，$K=\lfloor r/3\rfloor$，$u=2\log_3 s$。第一个失败概率指数小。将 $Q_s$ 拆成 $Q_{s-r}$ 与独立的 $Q'_r$，两种门槛相差至多 $O(r+\log s)$。二项分布最大单点概率为 $O(s^{-1/2})$，移动门槛的误差和平方和项都不超过第 2 节所列误差。此处各估计都不依赖 $p$。

## 4　离开临界窗后能做什么

原稿 §55.4 将 (55.8) 用在 $s=16t,\ r=\lfloor3t/2\rfloor,\ K=\lfloor2t/3\rfloor$，得到对 $t\ge32768$ 的具体界

$$
\max_{p\le t}\eta_{p,16t}
\le 2e^{-t/200}+\sqrt{3\ln 2\,(2\log_2 t+10)/t}\le1/19.
$$

一段开始时若深度不超过 $t$，读完后最多升到 $17t$。在尺度 $t,17t,17^2t,\ldots$ 上重复，收缩系数可逐段相乘。对任意固定 $0<a<1$，从 $t=\max(32768,\lceil s^a\rceil)$ 起步，可容纳与 $\log s$ 同阶的段数。因此保留 $Q$，将 $B_w\bmod3^{Q+p}$ 中最高 $p\le s^a$ 位逐位独立均匀重抽，分布绝对差之和为 $O_{a,D}(s^{-D})$，任意固定 $D>0$ 都成立。逐位代价的总和至多为 $2\sum_{i<p}\eta_{i,s}$。

**回到整数。** 对正实区间 $I$，$|F|\le1$ 且 $F(y)=F(T^s y)$ 对区间中的整数成立，原稿 (55.12) 给出

$$
\left|3^p\sum_{\substack{y\in I\\y\equiv b\bmod3^p}}F(y)
-\sum_{y\in I}F(y)\right|
\ll_{a,D}|I|s^{-D}+O(3^p2^s).
$$

按字和奇次数分组，给定输入余数后，输出在模 $3^{Q+p}$ 的一个类中等距排列。完整周期用刚才的分布比较，每字截去两端至多损失常数个点。第一项没有额外的 $3^p$，第二项则要求区间足够长才有意义。这个区别正是 [R62](collatz-r62-inverse-path-coupling.md) 把有限字估计用于真实逆路径时要处理的。

## 5　先例、范围与复算

[Weaver–Wren #48](https://rstation.ai/problems/collatz/papers/48)、[Plasma AI 三进位章节](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p07_machinery/ternary_digits.tex)和 [#427 附件 C1333](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement)提供相邻的混合与精度背景。本文重点是指定平移、保留奇次数时的临界曲线及对 $p$ 一致的误差。以上推导使用有限熵不等式、二项尾界和中心极限定理，无须假定其他混合工作稿成立。$\eta_{p,s}$ 给出同一低位类中成对比较的最坏情况，不能据此下界每条真实轨道的信息保留量。

同轮 [§55.9、L159](../archive/reports/T004_density_existence_v2.md) 用模三偏差、正权窗和尺度平均证明一族映射的自然均值存在。参数 5 的两个指定吸引域另有 [Plasma AI 的公开证明](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p01_one_random_start/entrance_rates.tex#L939-L1073)。推广到全体正奇参数的比较和证明方法见 [A002 专项核读](../related/collatz-a002-3x-plus-b-basin-density.md)。自然密度存在与本页的单个位临界曲线分别评估，本文不主张首创权。

在仓库根运行 `python check.py r55`。见[程序](../archive/code/exact/r55_boundary.py)和[输出](../archive/runs/R55_boundary.md)。在 $0\le s\le12$、$p=0,1,2$ 时，仿射字枚举和实际整数推进给出的距离一致。$s=12$ 的三项依次为 $1383/4096,\ 777/1024,\ 3733/4096$。程序还用有理数核查原稿 (55.11) 后的递推常数和 §55.6 的有限样例。它没有枚举 $t=790939860992$ 对应的整窗，也没有检验渐近误差的最优阶。

**开放问题。** 临界窗中 $s^{-1/6}(\log s)^{1/3}$ 的误差能否改进？若同时保留多个位置或分段计数，哪些观测仍有同一高斯曲线？[R62 §§62.6–7](../archive/research/line_b/R62_signed_losses.md)只在留有余量的情形给出分段收缩。

[成果目录](README.md) · [仓库首页](../README.md)
