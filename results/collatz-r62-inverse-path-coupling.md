# R62　把一条无限逆路径和同一串公平位放在一起

*A bounded-discrepancy coupling for a density-weighted infinite Collatz inverse path*

**Abstract.** Fix a nonperiodic target whose predecessor set has positive natural density. Weight inverse branches by predecessor density. The draft couples this infinite path to one sequence of independent fair bits with almost surely bounded discrepancy in cumulative odd counts. For each sufficiently large fixed block length, the coupling eventually matches all block-end totals and one prescribed bit per block. An entropy comparison rules out such exact agreement for several small block lengths.

**Keywords**　Collatz inverse tree, natural density, strong coupling, total variation, entropy, invariance principle

[成果目录](README.md) · [仓库首页](../README.md) · [完整工作稿 §§62.6–7，L227–229，2026-12-24](../archive/research/line_b/R62_signed_losses.md) · [单个位的收缩估计](collatz-r55-ternary-digit-transition.md)

**工作证明，待独立复核。** 本文给出证明链与各步应核查的估计。核心困难是让同一串公平位同时适用于无穷多个时刻。单独在每个时刻找到一次好的配对，不能保证这些配对能拼成同一个随机过程。

## 1　逆路径怎样抽样

偶数用 $T(x)=x/2$，奇数用 $T(x)=(3x+1)/2$。令

$$
P(y)=\{x\ge1:\exists t\ge0,\ T^t x=y\},\qquad
p(y)=\lim_{N\to\infty}\frac{\#(P(y)\cap[1,N])}{N}.
$$

固定正整数 $z$，要求其前驱密度 $p(z)>0$，并且任何 $i>0$ 都有 $T^i z\ne z$。后一个条件称为暂态，允许 $z$ 将来进入别的循环。例如 $z=4$ 可用，$1,2$ 不可用。这里使用固定目标的密度存在定理，见文末依赖说明。

从 $X_0=z$ 出发倒着选点，始终要求 $T(X_{s+1})=X_s$。若当前点是 $y$，对每个直接前驱 $u$ 以 $p(u)/p(y)$ 的概率选择它。$y$ 总有偶前驱 $2y$，当 $y\equiv2\bmod3$ 时还可有奇前驱 $(2y-1)/3$。暂态点的每个前驱也是暂态点。除了 $y$ 本身，$P(y)$ 按到达前最后一处前驱分成互不相交的集合，故这些概率之和为 1。零密度分支不会被选中。

记 $R_s(z)=\{x:T^s x=z\}$。逐步概率相消给出

$$
\Pr(X_s=x)=p(x)/p(z),\qquad x\in R_s(z).
$$

这是对一条无限路径的相容抽样。以 $z=4$ 为例，第一步只能到 8，下一步才在 16 与 5 之间分支。即使只有一个选择也要照常计一步。

## 2　结论与量词

令 $I_i=\mathbf 1_{\{X_i\text{ 为奇数}\}}$，$Q_s=\sum_{i=1}^s I_i$。另取边缘分布为独立公平位的序列 $J_i$，令 $B_s=\sum_{i=1}^s J_i$。置 $\gamma=\log_2 3$ 和 $\theta=1-\gamma/2$。

原稿 (62.25) 断言，存在绝对整数 $d_0$。对每个固定 $d\ge d_0$，预先选定每段同一相对位置 $1\le e\le d$，可把上述两个过程放在同一概率空间上，使得几乎必然

$$
Q_{jd}=B_{jd},\qquad I_{(j-1)d+e}=J_{(j-1)d+e}
\quad\text{对所有充分大的 }j,
$$

并且

$$
\sup_{s\ge0}|Q_s-B_s|<\infty,\qquad
\sup_{s\ge0}\left|\log_2 X_s-\log_2 z-s+\gamma B_s\right|<\infty .
$$

这里 $J_i$ 彼此独立，整串 $J$ 与路径 $X$ 通常有关。配对可以依赖所选的 $z,d,e$，也可以使用未来的信息。允许出现随机的有限前段，未给出全程误差上界的有限期望。尤其不能把结论理解为所有逆路径的奇偶序列都像独立抛币。

**一个后果。** 设 $Y_N(s/N)=(\log_2 X_s-\theta s)/((\gamma/2)\sqrt N)$，在相邻点间线性插值。由公平位的函数型中心极限定理，$Y_N$ 在 $[0,1]$ 上弱收敛到标准布朗运动。负号只把布朗运动取反。同样，由独立位的迭代对数律，

$$
\limsup_{s\to\infty}\frac{\log_2 X_s-\theta s}
 {(\gamma/2)\sqrt{2s\ln\ln s}}=1,\qquad
\liminf_{s\to\infty}\frac{\log_2 X_s-\theta s}
 {(\gamma/2)\sqrt{2s\ln\ln s}}=-1
$$

几乎必然成立。两个结论都只涉及上面给定的逆路径分布。

## 3　先把无穷问题写成一个有限表估计

对 $j\ge1$ 记 $Z_j=(Q_{jd},I_{(j-1)d+e})$，公平位一侧的记录为 $Z_j^*$。记 $\mathcal L$ 为分布，$\operatorname{TV}$ 是两概率表绝对差之和的一半。原稿 (62.16) 的关键是

$$
\lim_{k\to\infty}\ \sup_{l\ge k}
\operatorname{TV}\left(
\mathcal L(Q_{kd},Z_{k+1},\ldots,Z_l),
\mathcal L(B_{kd},Z_{k+1}^*,\ldots,Z_l^*)\right)=0 .
$$

第一项只读到第 $kd$ 步的总奇次。此后每段都读准确累计数和指定的一位。上确界允许末端 $l$ 任意远。这比逐个固定窗口收敛多了一项关键要求。下面解释如何得到与 $l$ 无关的界。

### 第一步　从倒数加权的远层恢复抽样律

设 $\kappa=\tfrac12\ln(4/3)$，$b_s(j)=2^{-s}\binom sj$，$q_s(x)$ 计正向前 $s$ 次出发中的奇数次数。把 $R_s(z)$ 中满足 $q_s(x)=j$ 的点分别按 $1/x$ 和 $g(x)$ 加总，记作 $A_{s,j}$ 与 $D_{s,j}$，其中

$$
g(x)=\frac{3\mathbf 1_{\{x\equiv2\bmod3\}}}{2x-1}-\frac1{2x}.
$$

$g$ 是直接前驱倒数和减去本点倒数。把偶前驱和奇前驱的贡献拆开，迭代得到

$$
A_{s,j}=\frac{b_s(j)}z+
\sum_{r<s}\sum_i D_{r,i}\,b_{s-1-r}(j-1-i).
$$

原稿 (62.17) 的两个输入是 $\sum_{s,j}|D_{s,j}|<\infty$ 和 $\sum_{s,j}D_{s,j}=\kappa p(z)-1/z$。绝对值放在**同一日期和奇次汇总之后**。前者用 [R54 (54.12)–(54.13)](../archive/research/line_b/R54_new_mass.md) 和 [R55 (55.11)](../archive/research/line_b/R55_boundary_mass.md) 的分壳误差。足够大的起点在前半个二进位长内不能命中固定根，随后是否命中、何时命中及奇次数都可由此时的位置和已有奇次判定。后者用 [R61 §61.6、(61.15) 的调和求和](../archive/research/line_b/R61_prefix_cutoff.md)，其中 $T^{-1}P(z)=P(z)\setminus\{z\}$ 正好给出扣项 $1/z$。

二项分布对固定步数和固定位置的平移在总变差下渐近不变。先截取有限个 $(r,i)$，再放开截断，得到

$$
\sum_j|A_{s,j}-\kappa p(z)b_s(j)|\longrightarrow0.
$$

暂态保证这些路径无重复。[R39.1 的简单路径倒数界](../archive/research/line_b/R39_R40_signed_short_preimages.md)控制逐步相乘的修正因子，给出原稿 (62.18)

$$
\log_2 x=\log_2 z+s-\gamma q_s(x)+O(1),\qquad x\in R_s(z).
$$

取 $\delta=1/50<\theta$，在 $R_s(z)$ 上只保留 $x\ge2^{\delta s}$，各点赋权 $1/(\kappa p(z)x)$，记作 $\rho_s$。由二项集中性，删去的总量趋零。此时 $\rho_s$ 总质量趋于 1，但先不归一化。

固定 $N$ 和 $u\in R_N(z)$。从远层 $L$ 投影到 $u$ 的未截断质量为 $\sum_j A_{L-N,j}(u)/(\kappa p(z))$，趋于 $p(u)/p(z)$。每个固定 $N$ 只有有限多个 $u$，删去低处仍有同一极限。因此 $\rho_L$ 在任意固定近根路径段上的极限正是第 1 节的抽样律。这里不需要对移动目标一致收敛。

### 第二步　保留很多段的读数，仍能消去一个三进位

对长 $h$ 的公平字 $w$ 写 $2^h T^h x=3^Qx+C_w$。把每段与这段字的交集上的奇次及指定位置的位一起记作 $\mathbf J$，允许首尾不满一段。它决定总奇次 $Q$，比特熵至多 $(h/d+2)\log_2(2d+2)$。

沿用 [R55 §3](collatz-r55-ternary-digit-transition.md) 的单个位平移比较，这次给定 $\mathbf J$，比较 $C_w$ 和 $C_w+3^{Q+p}$ 模 $3^{Q+p+1}$ 的总变差并平均，记作 $\eta_{p,h}$。只计 $Q+p<\lfloor h/\gamma\rfloor$ 的部分为 $c_{p,h}$。因 $Q,C_w$ 可恢复字，且整数商的熵为 $O(\ln(2h))$，条件熵链式法则与 Pinsker 不等式给出 (62.19)

$$
\sum_{p\ge0}c_{p,h}^2
\ll \ln(2h)+(h/d+2)\ln(2d+2).
$$

对长 $16U$ 的字，在 $[U/2,U]$ 内选 $d$ 的倍数 $r$，先完整读出前 $r$ 位，再比较中间 $15U$ 位。所有这样的切点给中段留下同一个分段相位。中段起始深度为 $p+j$，其中 $j$ 是前段奇次。对 $r$ 平均，$j$ 的混合概率 $\pi_j=\operatorname{avg}_r b_r(j)$ 在 $U\gg d^2$ 时满足 $\max_j\pi_j\ll1/U$。原因是各二项分布中心间距为 $d/2$，用二项单点高斯上界求和即可。若只取一个切点，单点界通常只有 $O(U^{-1/2})$。

当 $p\le U$，超出中段精度的概率指数小，因为 $9<15/\gamma$。对其余部分用 Cauchy 不等式和 $\sum_j\pi_j^2\le\max_j\pi_j$，得 (62.20)

$$
\max_{p\le U}\eta_{p,16U}
\ll e^{-cU}+\sqrt{\ln(2U)/U+\ln(2d+2)/d}.
$$

先固定足够大的 $d$，再取足够大的 $U$，可使右侧连同隐含常数至多 $17^{-16}$。证明没有给出实用的最小间距。

### 第三步　把收缩变成可累加的整数误差

在真路径前 $a_0=\lfloor\delta s/3\rfloor$ 步，取 $U_0=\lceil4\sqrt s\rceil$、$U_i=17^iU_0$，依次放入长度 $16U_i$ 的段。能容纳 $\tfrac12\log_{17}s+O(1)$ 段。起始深度不超过 $U_0$ 时，进入第 $i$ 段的深度不超过 $U_i$。在相同读数、相同低位类内重新匹配正负质量，依 [R55 (55.6)](../archive/research/line_b/R55_boundary_mass.md) 的乘法论证，每位费用为 $O(s^{-8})$。

设 $\lambda=(\mathbf J_s(x),T^{a_0}x)$，其中 $\mathbf J_s$ 记录全段。逐位替换模 $3^u$ 的指定余数，再按字将完整周期与区间端点分开。对每个 $2^k$ 壳，按 $1/x$ 加权后的误差为 $O_d(us^{-8}+3^u2^{a_0-k})$。共有 $O_z(s)$ 个壳，且 $k\ge\delta s-O(1)$。因此当 $0\le u\le4\sqrt s$ 时，原稿 (62.21) 给出

$$
\sup_{b\bmod3^u}
\sum_\lambda\left|
\sum_{\substack{x\in R_s(z),\ x\ge 2^{\delta s}\\
(\mathbf J_s(x),T^{a_0}x)=\lambda}}
\frac{3^u\mathbf 1_{\{x\equiv b\bmod3^u\}}-1}{x}
\right|\ll_{z,d}s^{-6}.
$$

这里同时控制整张读数表的误差，所以不再乘一次可能的读数种类数。

### 第四步　只累计缺少的质量

从第 $s+a$ 层剥去正向前 $a$ 步，其中 $\sqrt s/4\le a\le3\sqrt s$。对一个含 $q$ 次奇出发的公平头字 $w$，余段的起点 $y$ 要满足

$$
2^ay\equiv C_w\bmod3^q,\qquad x=(2^ay-C_w)/3^q.
$$

只用 $a-\gamma q\ge(\theta+\delta)a/2$ 的字，丢弃的公平概率为 $O(e^{-ca})$。因 $y\ge2^{\delta s}$，保留的 $x$ 为正并通过新层高度截止，且 $1/x=(1+O(e^{-cs}))3^q2^{-a}/y$。第三步恰可消掉模 $3^q$ 的同余限制。收费带有 $2^{-a}$，故对所有字相加仍为 $O_{z,d}(s^{-6})$。

令 $\nu$ 为独立公平头字与 $\rho_s$ 余段拼成的读数表，$\xi$ 为真实 $\rho_{s+a}$ 的读数表。保留的真前驱只构成后者的一部分，所以得到 (62.23) 的**单侧**界

$$
\Delta(\nu,\xi):=\sum_\lambda(\nu(\lambda)-\xi(\lambda))_+
\ll_{z,d}s^{-6}+e^{-c\sqrt s}.
$$

$\Delta$ 满足三角不等式，合并格子或与同一概率分布取积均不增加它。从远层向下剥至 $m=kd$，各次剩余长度互异，费用总和 $O_{z,d}(m^{-5})$。在近根的 $m$ 步只读总奇次，第一步给出额外误差 $\epsilon_z(m)=\sum_j|\rho_m\{q_m=j\}-b_m(j)|=o(1)$。无须在每次剥离时累加一个未知速度的归一化误差。

固定 $m$ 和要观察的末端 $ld$，再令远层 $L\to\infty$。第一步恢复真正概率分布，两侧总质量相同以后，$\Delta$ 就是总变差。最终上界为 $\epsilon_z(m)+O_{z,d}(m^{-5})$，与 $l$ 无关。这就是 (62.24)，也是第 3 节开头的有限表估计。

## 4　从所有有限表得到同一个耦合

固定最远段 $l$。随 $k$ 增大，记录 $(Q_{kd},Z_{k+1},\ldots,Z_l)$ 所定义的分割越来越粗。先在最细分割的同名格中配对两侧较小的质量。把未配对部分上送到父格，再做同样的事，直到全部配完。在任一层，每个格中配好的总量恰是两侧在该格的较小质量。这就同时实现了各个起始段的一致概率。

将有限路径按原条件律续至无穷，令 $l$ 沿对角子列趋于无穷，使所有有限路径事件的配对概率收敛。每一层可选路径有限，极限保持两边原有分布。对任意 $k$，从第 $kd$ 步起直至任意有限末端的全部读数同时相等，概率至少为 $1-\epsilon_z(kd)-O_{z,d}((kd)^{-5})$。先让末端趋于无穷，再令 $k\to\infty$，得到几乎必然最终同时一致。

相邻网格点之间，两串位的累计增量之差至多 $d$。此前有限段取最大值，即得全程有界误差。再用 (62.18) 得到对数高度的结论。

## 5　为什么不能把每一位都配平

记 $H$ 为比特熵。公平位一侧每段只读总数时熵为 $H(b_d)$，再读一个预定位置时为 $1+H(b_{d-1})$，记相应值为 $h_d$。若 $h_d>d\theta$，从距根 $o(N)$ 步后至 $N$ 的所有完整段，真表与公平表的总变差趋于 1。

理由是对任意 $\epsilon>0$，真侧以趋于 1 的概率满足 $X_N\le2^{(\theta+\epsilon)N}$。这是已得到的大间距耦合的推论。一个 $X_N$ 按真映射向前走就决定全字，因此典型真读数至多这么多种。公平侧各段独立，对负对数概率应用大数定律，当 $h_d/d>\theta+\epsilon$ 时，任意这么多种输出的总概率趋零。若有小间距的最终一致耦合，取距根 $\lfloor\sqrt N\rfloor$ 步之后的完整段即矛盾。

原稿 §62.7.2、L229 的有理数比较排除了只读段总数时 $1\le d\le14$，以及另读一位时 $1\le d\le20$。**15 和 21 只是这个障碍不再排除的首个整数。** 最小可行间距仍未知。该障碍针对最终精确一致的要求，不能用来否定单纯的累计数有界误差。

## 6　先例、依赖与核查

[Weaver #12 §10](https://rstation.ai/problems/collatz/papers/12)、[Valbuena 的盆地结果第 31 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)和 [Plasma AI 的逆向读路定理](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/front_matter/introduction.tex#L656-L687)提供逆路径抽样及渐近背景。还可对照[有限逆层的分段读数与权重](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/p04_backward_tree/prescribed_histories.tex)及 [Völlering 的最大一致耦合](https://arxiv.org/abs/1608.01511)。比较时应同时固定抽样方式、是否预设末端，以及是否要求同一耦合在所有晚段上成立。这里不判定首创权。

本稿使用 [R55 §55.9、L159 的密度存在](../archive/reports/T004_density_existence_v2.md)、第 3 节列出的项目估计及其依赖。$p(z)>0$ 是明列的前提。根 4 的例子可参照[固定目标的正下密度结果](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)。固定根的极限不能直接换成随日期远移的根，原稿 §62.8 专门讨论这一区别。文中的抽样也无法从任意给定起点判断它必到 1。

在仓库根运行 `python check.py r62`。见[脚本](../archive/code/exact/r62_losses.py)和[复算记录](../archive/runs/R62_losses.md)。与本页直接相关的是小间距排除，程序用有理数上下界核验对数和式的符号。其余检查覆盖 (62.3) 的 60 个期限、(62.31) 的 $z=1,\ldots,40$ 和 $n=0,\ldots,18$，以及原稿末节若干有限表。它们不能验证无限耦合的存在性。

**值得复查的问题。** 第三步在保留全部分段读数时，端点误差能否继续按整张表估计？第四步中先投影再取极限的次序能否支持某种移动根族？能否在不牺牲最终一致性的情况下给出实际可用的 $d_0$？

[成果目录](README.md) · [仓库首页](../README.md)
