# R63 短正余数上的真逆字

## 接续卡

2026-12-24 上海。[全图](../ROUTE_REVIEW_R63.md) · [放宽反例](R63_approximate_lifts.md) · [稀疏正权](R63_positive_test.md) · [整数检查](../../runs/R63_short_residues.md) · [F-50](../FAILURE_ARCHIVE.md)。

- 先看 63.6。用两个门槛按奇次数预测三类去向，误判比例趋零，有限规模会误判。再看 (63.12) 和 (63.16) 的同一日读数。
- 上轮 (62.40) 与无逃逸双向等价的证明在 63.1–3，允许任意多个未知周期。没有证明相应上界为零。
- 下一轮先看 63.8 的 (63.23)。非负、无需取最大值、可只数不同整数，仍缺严格的计数节省。附录 B 说明为何近似改动三进位会带来过多伪字。G001、C002 仍开放，全文为工作证明。

## 文献开工检查

2026-12-24 上海。已对 [状态](../../../open/README.md)、[L232–234](../../03_CLAIMS.md)、[T005](../../tasks/T005_effective_mass.md)、[F-15、16、49](../FAILURE_ARCHIVE.md) 与 [R62 全图](../ROUTE_REVIEW_R62.md)。[R62 (62.34)、(62.38)–(62.40)](R62_signed_losses.md) 中 $T(2x)=x,\ T(2x+1)=3x+2,\ k=\lceil11m/20\rceil,\ Z_m=\lfloor m(3/2)^{2k-m}\rfloor$，长 $m$ 字奇位 $0\le a_1<\cdots<a_k<m$，$B_w=\sum 3^{k-i}2^{a_i}$。求无界共同子列使
$$
\max_{3\le z\le Z_m}\frac{\sqrt m\,3^k}{2^m z}
 N_{m,k}(z)=o(1),\qquad N_{m,k}(z)=\#\{w:B_w\equiv2^m z\bmod3^k\}.
$$
先留真末段的整数 $z$ 与实差 $2^m z-B_w$ 分层，检验上式是否还受额外圈影响。并试在同一张表里保留正差，直接攻 (62.34)。尚未排除逃逸或额外圈。

**同题。** 查 Collatz exact valuation Syracuse atoms、maximum inverse multiplicity、Lagarias inverse large deviations 与 valuation cutoffs。[#349](https://rstation.ai/problems/collatz/papers/349) 的有限模 Bellman 证书要求赋值 1 稀少，[#324](https://rstation.ai/problems/collatz/papers/324) 的单边时钟区分中央与小总和，[#146 v1](https://rstation.ai/problems/collatz/papers/146/v1) 的临界二阶结果属全模统计。[#429](https://rstation.ai/problems/collatz/papers/429) 明示例外集合可含逃逸尾，不能当作逐整数上界。对照 [R26](R26_syracuse_harmonic_head.md) 和 [R52](R52_fork_survival.md) 的实际正代表与修正积。

**去题名。** 查 p-adic affine series pointwise mass、exceptional integers、branching random walks local large deviations。比对 [Hare–Vávra](https://ems.press/content/serial-article-files/48830)、[分枝游走大偏差](https://arxiv.org/abs/1708.06540)、[局部大偏差与更新](https://arxiv.org/abs/1807.03575)。这里同一真实正整数的多个逆字不能看作独立分枝，三进尾分布也不能直接用于指定的短正代表。

**近期 AI、Lean、修订。** 查 December 2026 Collatz Syracuse atoms、Valbuena Lean。取得 [盆地形式化对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 的更新覆盖说明、[联合仿射样本的讨论](https://rstation.ai/r/collatz/posts/33)，核对上列平台稿。#434、#435 原页和 growing-deficit 的 raw 地址本次未取得，沿用 [已有来源记录](../../04_SOURCES.md) 并查索引，不将它们作为新前件。未查全，暂不作原创断言。

**采用范围。** 采用 L159、V005、R39.1、L231–234 等工作前件，保留暂态、首次和未删除周期的区别。优先检验以纯计数单独检测逃逸的第一条未证推论。准备就绪。

### 补查一，跨越不同周期的统一控制

查 Collatz cycles continued fractions log 2 log 3、inverse mass repeated arrivals、best approximation second kind、Gaussian lattice sums。对照 [Hercher](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf)、[Sinisalo](https://probleme-syracuse.fr/cargo/Sinisalo_collatz.pdf)、[Cameron 讲义](https://webspace.maths.qmul.ac.uk/p.j.cameron/notes/nt.pdf)、[#430](https://rstation.ai/problems/collatz/papers/430)、[Alick 的有条件 Lean 范围](https://github.com/justinalick/collatz-m-cycles-101-lean)。这里不设最低点数或数值验证前提。检验能否用同一列日期 $m$（可取逼近分母的平方）同时补偿不同未知圈的绕圈折扣与格点重数。另查第一步的折扣版，奇步扣 $3x/(3x+1)$，与 [R25](R25_correction_product_checkpoints.md) 及 [R26](R26_syracuse_harmonic_head.md) 对照。准备就绪。

### 补查二，负代表与全模最大值

查 negative cycle −1、maximal Syracuse atom tilted moments、reversed-carry，回查 [#9 v2](https://rstation.ai/problems/collatz/papers/9/v2)、[#349](https://rstation.ai/problems/collatz/papers/349)、[#354](https://rstation.ai/problems/collatz/papers/354) 及 [R39.2](R39_R40_signed_short_preimages.md)。用负整数固定圈检验将小正代表的计数放宽成全模最大值或全模高矩是否仍可行。区分正负整数，保持完全相同的同余条件。准备就绪。

### 补查三，带符号的末位与倾斜后的负根

查 terminal parity bias weighted harmonic moments、signed discrete flux binomial crossing、biased geometric Syracuse density at 1/3。回到 [Weaver #176](https://rstation.ai/problems/collatz/papers/176) 的三进倒数矩、[R25 式 (8)](R25_correction_product_checkpoints.md)、[#211](https://rstation.ai/problems/collatz/papers/211/v1)、[#354](https://rstation.ai/problems/collatz/papers/354)、[几何律临界熵讨论](https://rstation.ai/r/collatz/posts/67)、[#9](https://rstation.ai/problems/collatz/papers/9)。核查固定日数和奇次、对真实终点用 $2\,1_{z\text{ 奇}}-1$ 取符号时能否给出不需要长窗平均的逃逸通量。另试偏置概率下负根峰值估计。保留真实正整数样本，负根仅作反向检验。准备就绪。

### 补查四，临界奇次与实差幂

查 alternating harmonic discrepancy、fixed total Syracuse Fourier law、Mellin tilt occupation 及 [#176](https://rstation.ai/problems/collatz/papers/176) 的临界倒数指数、[Tao](https://arxiv.org/abs/1909.03562) 的高频工具和 [R25](R25_correction_product_checkpoints.md) 的修正积。问题分别为有符号末位能否保留 $k=m/2+O(\sqrt m)$ 至 $m/\log_2 3+O(1)$ 的极限、把 $(3^k x/(2^m z))^{s_m}$ 乘回真倒数层时未知圈从何种 $s_m$ 开始受到抑制。这里的实数幂权不同于对终点倒数取幂。准备就绪。

## 63.1 把整个计数表还原成绝对可和的一批来源

**L235。** 写 $\gamma=\log_2 3,\ \theta=1-\gamma/2,\ \kappa=\tfrac12\ln(4/3)$。$q_t(x)$ 数 $0\le i<t$ 的奇输入，$b_n(j)=2^{-n}\binom nj$，非法指标取零。对任意 $m,k,z$（$z$ 为正整数）用开头的同余式计数，令
$$
U_{m,k}(z)=3^k2^{-m}N_{m,k}(z)/z,\quad
 W_t(x)=\frac{3^{q_t(x)}x}{2^tT^tx}
       =\prod_{0\le i<t,\ T^ix\ {\rm odd}}\frac{3T^ix}{3T^ix+1},\quad
 g_0(x)=\tfrac12(3\,1_{x\equiv2(3)}-1).
$$
每个合法字在固定 $z$ 有唯一真实正整数前驱，故 $U$ 是把 $1/x$ 乘 $W_m(x)$ 后的真层。令 $W_\infty=\lim_tW_t$。最终周期时取零，逃逸时由 [R39.1](R39_R40_signed_short_preimages.md) 有 $C^{-1}\le W_\infty\le1$。本节允许 1 和 2，限制会另写。

沿起点的**第一步**展开，有
$$
U_{m,k}(z)=b_m(k)/z+
 \sum_{t=0}^{m-1}\ \sum_{T^tx=z}
   \frac{g_0(x)}{x}W_t(x)b_{m-1-t}(k-1-q_t(x)).                       \tag{63.1}
$$
偶前驱在 $x$ 提供 $1/(2x)$，奇前驱经折扣提供 $3\,1_{x\equiv2(3)}/(2x)$，二者与公平二项卷积的差只有奇步那边的 $g_0(x)/x$。在此前循环展开即可。这里允许同一源在不同日回到 $z$。

**先压缩再求绝对值。** 每个二进壳 $2^p\le x<2^{p+1}$ 取 $s=\lfloor p/2\rfloor$。令
$$
f_{p,y,i}=\frac{3^i}{2^s y}
       \sum_{\substack{x\ {\rm 在该壳}\\T^sx=y,\ q_s(x)=i}}g_0(x).
$$
由 [R54 (54.12) 后的部分壳估计](R54_new_mass.md)、[R55 (55.11)](R55_boundary_mass.md)，
$$
\sum_{p\ge P,y,i}|f_{p,y,i}|\le
        \Phi_P=C\exp[-c\ln^2(2+P)].                                  \tag{63.2}
$$
因为每个非空格的 $3^i/(2^sy)\le 2^{-p}$。截去部分壳也有此界。对 $t\ge s$，该格在 (63.1) 的项可直接写成
$$
f_{p,y,i}W_{t-s}(y)\, b_{m-1-t}(k-1-i-q_{t-s}(y))
                     1_{T^{t-s}y=z}.                                 \tag{63.3}
$$
后文简称一格为一个来源。它的初始日期 $s$ 和初始奇次 $i$ 都必须带着。对 $t<s$，给定 $z$ 至多有 $2^t$ 个前驱，故该壳该日绝对费用 $\ll 2^{t-p}$ 乘二项核上界。

**固定偏离中心的日期。** 先取 $k=k_m=\lceil 11m/20\rceil$，$\lambda_0=1-0.55\gamma>0$。任取 $z$，(63.1) 除 (63.3) 中
$$
p\le\lambda_0 m/8,\quad s\le t\le(1-\lambda_0/4)m                \tag{63.4}
$$
的项以外，合计误差为 $O_A(m^{-A})$，任意 $A>0$。首项指数小。$t<s$ 时，若 $p$ 大于显示上限则按 $2^{t-p}$ 求和，否则 $t$ 很小而二项核指数小。$t\ge s$ 时大壳用 (63.2) 乘 $m$，小壳的晚日若核非零，则
$$
W_{t-s}(y)\le 2^{\gamma k-t+s}y
       \le 2^{-\lambda_0m+(m-t)+p+\gamma p/2+O(1)}
$$
指数小。保留项的核满足
$$
\sqrt m\, b_{m-1-t}(k-1-i-q_{t-s}(y))
      \le C\exp[-c(0.05m-d_t)^2/m],\qquad
 d_t=i+q_{t-s}(y)-t/2.                                               \tag{63.5}
$$
这是二项点概率的高斯上界，常数吸收取整误差。上述余项对单目标一致，也适用于 $O(m^A)$ 个目标，但不能据此直接加过指数多个目标。

## 63.2 逃逸分量给出的词数峰有精确系数

**L236。** 对每个逃逸分量 $D$，置
$$
G_D=\sum_{x\in D}\frac{g_0(x)}x W_\infty(x)
       =\sum_{p,y\in D,i}f_{p,y,i}W_\infty(y),\qquad
   C^{-1}\kappa d(D)\le G_D\le\kappa d(D).                            \tag{63.6}
$$
左式按整数递增，右式按壳合并后绝对可和，见 (63.2)。不假定原单源级数绝对可和。令 $G_*=\sup_D G_D$，无逃逸时为 0。写
$$
h(m,z)=m-\gamma k_m+\log_2 z,\quad
 P_m(z)=\sqrt{h(m,z)}\,U_{m,k_m}(z),\quad 3\le z\le Z_m,
$$
只用充分大 $m$。则
$$
\max_{z\ {\rm 暂态}}P_m(z)\ \longrightarrow\
                  \sqrt{2\theta/\pi}\,G_* .                           \tag{63.7}
$$
暂态指不会返回自身，包含以后进入圈的非圈点，空最大值为零。

**证明。** 先固定逃逸源 $a$，令 $z_j=T^ja,\ c_j=q_j(a)$，$r=m-j\ge\epsilon m,\ \epsilon>0$ 固定，且 $j\to\infty$。每个压后来源至多一次到 $z_j$，故 (63.4) 以后的所有大壳在乘 $\sqrt m$ 后的费用为 $O(\Phi_P)$。对固定有限壳，属于同一分量的所有来源最终在 $t=j+u$ 以 $i+q_{t-s}=c_j+v$ 到达，$u,v$ 都是固定整数。可直接对这有限批使用 (63.3) 全日期版。核与 $b_r(k_m-c_j)$ 的误差为 $O_{u,v,\epsilon}(1/m)$，由二项相邻差及一步卷积。沿这一路径 $W_{t-s}(y)\to W_\infty(y)$。因此
$$
U_{m,k_m}(z_j)=G_D b_r(k_m-c_j)+o(m^{-1/2}).                         \tag{63.8}
$$
用 [R62 (62.36)](R62_signed_losses.md) 的对中日 $j\le m/2,\ 2c_j-j=2k_m-m$，有 $z_j\le Z_m,\ h/r\to\theta$。每个真源至此的修正积在 $[1/C,1]$，比较 (62.36) 和 (63.8) 就得到 (63.6) 的两个不等式和 (63.7) 的下界。

反过来，若沿子列有暂态峰大于某个正数，先按 (63.2)、(63.5) 截有限来源。某个固定来源在保留日期到达这些目标。固定暂态目标的贡献趋零，因为每个来源只有一个固定日期，(63.5) 指数小。故可抽出 $z\to\infty$，相应来源必逃逸，$j\le(1-\lambda_0/4)m$ 可由取 $a=y,\ j=t-s$ 保证。应用 (63.8)。偏离中心超过无界倍标准差时归一贡献趋零，中央带有 $h/r\to\theta$，由 $\sqrt r\max b_r\to\sqrt{2/\pi}$ 得匹配上界。

**正信号的宽度。** 对中日取第一次过线 $j_0$。在前 $\lfloor\sqrt m\rfloor$ 日，即 $j_0-\lfloor\sqrt m\rfloor< j\le j_0$，$2c_j-j$ 变化不超过 $\sqrt m$。由 $2c_j-j\le b=2k_m-m,\ c_j\le j$，对 $j\le b$ 用 $3^{c_j}2^{-j}\le(3/2)^b$，对 $j\ge b$ 用 $3^{b/2}(\sqrt3/2)^j\le(3/2)^b$。故这些不同目标也都在所取范围。由 (63.8) 与中心带的局部下界，每个 $P_m(z_j)\gg_D1$。相邻日期的 $\log_2 z_j$ 变化不超过 1。故假想逃逸不能只在一个孤立余数上留下信号。

### 补查五，无折扣的全终点奇偶差和首次出圈

查 Collatz endpoint parity occupation、signed discrete flux binomial first passage、alternating sum over residue representatives 与近期工作。回看 [Weaver #176](https://rstation.ai/problems/collatz/papers/176)、[#429](https://rstation.ai/problems/collatz/papers/429)、[#211](https://rstation.ai/problems/collatz/papers/211/v1) 及 [R62 (62.31)](R62_signed_losses.md)。先对所有 $z\ge3$ 保留 $1/x$ 原权，问终点奇偶差能否在同一格测出 $1-d(G)$。再比较纯计数及小实差支持的总量。实差很小时允许同一条轨道多次经过圈上点，不能把首次算式直接照搬。准备就绪。

## 63.3 不假定额外圈的数目有限

**L237。** 令 $\mathcal C_{\rm per}$ 为经典圈以外所有周期点。取 $\gamma$ 的简单连分数收敛分母 $Q\to\infty$。有
$$
\frac1{Q^2}\sum_{Q^2\le m<2Q^2}
       \max_{z\in\mathcal C_{\rm per}\cap[3,Z_m]}P_m(z)\ \longrightarrow0 .
                                                                    \tag{63.9}
$$
空最大值取 0。因此
$$
\boxed{\quad
 \liminf_m\max_{3\le z\le Z_m}P_m(z)=\sqrt{2\theta/\pi}\,G_*,
 \qquad (62.40)\ \Longleftrightarrow\ \text{无逃逸}.\quad}             \tag{63.10}
$$
(62.40) 的 $o(1)$ 按原约定只要求一个共同子列。充分性用 V005。逆向现已不要求先排圈。未证明无逃逸。

**证明。** 先固定 (63.3) 的一个来源。它至多落入一个圈，若无所考察的周期则没有费用。设额外圈长 $l$，每周奇次 $i_0$，
$$
\omega=i_0-l/2\ge c_0l,\quad c_0=1/\log_2(10/3)-1/2>0,\qquad
 \rho=3^{i_0}/2^l<1 .
$$
沿圈每个整数至少 3，连乘即可。设从来源入圈日开始数周。在第 $a$ 周，(63.3) 的折扣至多 $\rho^a$；同一目标每周只有一个相位。这里 $h\asymp m$。

若 $l\ge Q$，固定目标后 (63.5) 的高斯中心沿各周相差 $\omega\ge c_0 Q$。把高斯上界求和至多常数，与目标无关，故先求和再取最大值亦有相同界。若 $l<Q$，则 $i_0<Q$，连分数的第二类最佳逼近给 $l-\gamma i_0\ge1/(2Q)$，从而 $\rho^a\le e^{-c a/Q}$。也可直接写前一收敛分母 $Q'$，$\|i_0\gamma\|\ge\|Q'\gamma\|>1/(Q'+Q)$。一周内 $d_t$ 相对周首 $d_{\rm start}+a\omega$ 的变化不超过 $Q$，故该周所有可能相位中的最大核乘 $\sqrt m$ 至多
$$
C\exp[-c(0.05m-d_{\rm start}-a\omega)^2/Q^2].
$$
对窗口内的 $m$ 平均，此项一致 $O(1/Q)$。再乘 $\rho^a$ 并求和为 $O(1)$。周首相对真实入圈日定义，不要求来源立即进圈，也不把相位数再乘一次。

对每个**固定**来源，固定圈的 $\rho<1$ 使充分多周以后费用任意小，之前有限个日期由 (63.5) 逐个趋零。以上窗口界乘 $|f_{p,y,i}|$ 绝对可和，故可先截有限来源再放开，得 (63.9)。将最大值按暂态与周期拆分，(63.7) 给另一半。$P_m$ 与 (62.40) 的归一化仅差有界正因子，所以得 (63.10)。单日最大值若要把下极限换成极限，需要另控短圈的入口日期或绕圈放大量。

### 63.3.1 每一天都可用的纯计数版本

**L238。** 取 $s_m=\lfloor\sqrt m\rfloor$，将整张 $P_m(z)$ 按值从大到小排列，不足者补零。无逃逸当且仅当前 $s_m$ 项的均值趋零，亦当且仅当第 $s_m$ 项趋零。正向不需 V005，逆向由 (63.8) 后的宽度和 V005。事实上，固定来源在暂态目标上每个费用 $O(1)$。在一个周期上，每个目标费用 $O(1+\sqrt m/l)$，且至多 $l$ 个这样的目标。故前 $s_m$ 均值的费用一致 $O(1)$，固定最终周期来源的贡献趋零，由 (63.2) 及前 $s_m$ 和的次可加性即得结论。

还有一个只用总数上界、不排序的版本。记
$$
B_m=\sup_{v\in\mathbb R}
       \sum_{\substack{3\le z\le Z_m\\ v\le\log_2 z\le v+\sqrt m}} U_{m,k_m}(z).
 \qquad \text{则}\qquad
       \text{无逃逸}\ \Longleftrightarrow\ \liminf_m B_m=0
                            \ \Longleftrightarrow\ B_m\to0 .         \tag{63.11}
$$
这里省去 $\sqrt m$ 因子。逃逸仍由同一批目标给正下界。证明上界时要重查取和范围。首项的调和和至多 $O(m)b_m(k_m)$，而 $t<s$ 若参与，因 $x\le2^t Z_m$ 和 $p\le\log_2 x$，必有 $t<\log_2 Z_m\le0.07m$ 最终成立，二项核指数小，且 $p\le0.14m$。对 $t\ge s$，同一来源固定日只有一个终点，(63.4) 的大壳及晚日费用不增加。

对剩余给定来源，将 $-\log_2 W_{t-s}(y)$ 分箱为 $[a,a+1)$，$a=0,1,\ldots$。恒等式
$$
\log_2 T^{t-s}y=\log_2 y-\gamma i+s+\gamma d_t-\theta t
                              -\log_2 W_{t-s}(y)
$$
说明在指定窗和箱中，$\gamma d_t-\theta t$ 落在长度 $\sqrt m+1$ 的区间。因此 (63.5) 对 $t$ 的核之和（不乘 $\sqrt m$）为 $O(1)$，由斜率 $\theta/\gamma>0$ 的高斯和给出。乘 $2^{-a}$ 求和仍有界。固定最终周期来源在此窗的贡献趋零，先截有限源再放开即可。这里的结论还可把所取 $\log_2 z$ 窗宽改为任意固定正倍的 $\sqrt m$，下界用覆盖或取较短子段。

### 补查六，末次过线与圈频率

查 last exit odd surplus、ballot theorem ladder heights、Collatz harmonic occupation Laplace transforms，读回 [R50 的未来极小](R50_true_absorption.md)、[#324 的单边时钟](https://rstation.ai/problems/collatz/papers/324)、[#176](https://rstation.ai/problems/collatz/papers/176)、[B. Mallein 的游走估计](https://www.math.univ-toulouse.fr/~bmallein/publications/theseBastienMallein.pdf) 及上面补查四。目标是把交错和改为非负的末次过线测试，并用 $W_m^{h/m}$ 的临界幂读出各额外圈奇次频率。必须检查未来定义能否在有限天内确定。准备就绪。

### 补查七，有限深度伪提升和过线测试的正权

查 inverse residue Bellman finite-memory lifting、p-adic affine path rigidity、首穿越随机边界及 Bernoulli bridge ballot。对照 [#72](https://rstation.ai/problems/collatz/papers/72)、[#349](https://rstation.ai/problems/collatz/papers/349)、[#354](https://rstation.ai/problems/collatz/papers/354)、[Mallein](https://www.math.univ-toulouse.fr/~bmallein/publications/theseBastienMallein.pdf) 与 [F-15、16](../FAILURE_ARCHIVE.md)。检验允许逐步改变一个高三进位时在正起点上的词数是否仍可用。另试正权末点测试是否能准确保留通量。准备就绪。

## 63.4 单日、单格、一次奇偶相减

**L239。** 下面取消最大值。令 $\sigma(u)=1$ 若 $u$ 奇，偶数取 $-1$。$G$ 为到 1 的集合，$d_1=d(G)$，$d_{\rm esc}$ 为全体逃逸源的自然密度。按 L159、R52 的分量分解，分量密度可按分量相加。记 $k_m=\lceil11m/20\rceil$，另取 $k'_m=\lceil m/\gamma\rceil$。定义完全有限的
$$
\mathcal S_{m,k}=\sum_{\substack{1\le x\le 2^m\\q_m(x)=k}}
                             \frac{\sigma(T^m x)}x .
$$
则
$$
\boxed{\quad
 \mathcal S_{m,k_m}\to2\kappa(1-d_1),\qquad
 \mathcal S_{m,k'_m}\to2\kappa d_{\rm esc}.\quad}                     \tag{63.12}
$$
两数之差的极限为 $2\kappa$ 乘全部额外圈盆地的总密度。第一式趋零等价于 G001，第二式趋零等价于无逃逸，用 V005。前 $m$ 日选出奇次数恰好的来源，符号只读**下一位**。没有使用未判定的首达日、周期名单、未来分类或跨日期最大值。

**精确式。** 在 (63.1) 中将 $W_t$ 全部换成 1，$g_0(x)/x$ 换成
$$
g(x)=\frac{3\,1_{x\equiv2(3)}}{2x-1}-\frac1{2x},
$$
左侧就是 $A_{m,k}(z)=\sum_{T^m x=z,q_m(x)=k}1/x$。记
$P_t(x)=\Pr\{{\rm Bin}(m-t,1/2)\ge k-q_t(x)\}$。由公平位的两种取值，
$$
\sigma(T^t x)b_{m-1-t}(k-1-q_t(x))
                    =2(P_{t+1}(x)-P_t(x)).                           \tag{63.13}
$$
在所有正整数终点上乘 $\sigma(z)$ 并加总，望远镜后得
$$
\sum_{x\ge1}\frac{1_{q_m(x)=k}\sigma(T^m x)}x
   =(\ln2)b_m(k)+2\sum_{x\ge1}g(x)\big(1_{q_m(x)\ge k}-P_0\big).
                                                                    \tag{63.14}
$$
所有无穷和按正整数递增。左侧固定 $m$ 位字后是一个模 $2^m$ 的源等差列，输出每次增加奇数 $3^k$，故符号交替，按终点递增和按源递增有相同极限。删去 $x>2^m$ 的总费用至多 $b_m(k)$。右侧在第 $t$ 项固定前 $t$ 位时，终点递增等价于该源列递增。其主项 $g_0(x)/x$ 中的 $g_0$ 按源列以 3 为周期，终点符号以 2 为周期，相乘均值零，余项 $O(x^{-2})$ 可和。故可以先取有限个 $t$ 的有序极限。这个绝对误差只按字数收费一次，不能把原调和级数当成绝对收敛。

**取极限。** 对右侧的 $g$ 和在第 $p$ 壳取 $s=\lfloor p/2\rfloor$。$s\le m$ 时测试由 $(q_s,T^sx)$ 决定，用 R54–55 估绝对值。$s>m$ 时按模 $2^m$ 的字分组，三进最低位沿每组轮转，部分壳的费用 $O(2^{m-p})$。故 $x>2^P$ 的整个有符号尾一致 $\ll\Phi_P$。常数项 $P_0\to0$。固定 $x$ 时，经典源 $q_m=m/2+O_x(1)$，额外圈源 $q_m=\alpha m+O_x(1)$，其中 $11/20<\alpha<1/\gamma$；逃逸源由 R39.1 有 $\gamma q_m-m\to+\infty$。故两个阈值分别选出 $G^c$ 和逃逸。对任一沿 $T$ 不变且有自然密度的集合 $D$，[R61 (61.21)](R61_prefix_cutoff.md) 的调和消去给 $\sum_{x\in D}g(x)=\kappa d(D)$。先固定小源，再放开截断即得 (63.12)。

**何处会误用公平性。** 在 $[1,2^m]$ 上，满足 $q_m=k$ 的点恰有 $\binom mk$ 个。但 $1/x$ 与末位都没有平均在字上。给每个字再取下一个 $2^m$ 的提升，符号全反，分母却变化很大。用公平模型把两个符号直接配成等量的推论正好缺失了 (63.12) 左侧的估计。

### 63.4.1 只用很短的正余数

对 $k=k_m,\ b=2k-m$，取
$$
Z'_m=\lfloor(3/2)^{b+m^{2/3}}\rfloor.
$$
在 (63.12) 第一式也可改为 $\sum_{3\le z\le Z'_m}\sigma(z)A_{m,k}(z)$。具体地，轨道满足
$$
T^t x+1\le (x+1)(3/2)^{2q_t(x)-t}.                                \tag{63.15}
$$
奇步取等号，偶步有 $(u/2+1)/(u+1)\le2/3$ 因 $u\ge2$。在 (63.14) 望远镜**之前**只取 $z>Z'_m$ 的余项。初项用交错调和尾。若 $p\le m^{1/3}$，则 $T^t x>Z'_m$ 迫使 $2q_t-t\ge b+m^{2/3}/2$，二项核一致 $O(e^{-c m^{1/3}})$，乘日期数和这些壳的绝对量仍小。若 $p>m^{1/3}$，则 $t\ge s$ 用压后尾乘 $m$，$t<s$ 在每个 $t$ 位字内按交错和三进周期支付 $O(2^{t-p})$ 的全字合计费用，阈值只截一段。皆为任意负幂小。最后 1、2 的原权单格分别可能有迟到贡献，需检查。到达 1 或 2 后奇偶永远交替，故在无折扣展开中，同一来源进入这两点后的 $P_t$ 总变化按带符号求和等于 $P_m-P_{\rm 入圈}$，其绝对值至多 1。固定源的这项趋零，整壳可按入圈以后的望远镜对 $t\ge s$ 估计，其余仍用 $t<s$ 的界。因此移去的是两个点的**有符号合计**，未假定逐点速度。这里的扩大量为次指数，(63.10) 与 (63.11) 本身仍用原来的 $Z_m$。

## 63.5 同一个 55% 格按起点高度分开周期与逃逸

**L240。** 仍令 $k=k_m,\ X_m=2^m/3^k$。取 $c_m\to\infty,\ \log c_m=o(m)$，或取任一正常数。定义
$$
\mathcal I_m=\{x\ge1:q_m(x)=k,\ T^mx\ge3,\ x\le X_m/c_m\}.
$$
对额外圈 $C$ 写 $d_C$ 为其整个盆地的自然密度，$l_C$ 为圈长，$\alpha_C$ 为一周奇次数除以长度。则
$$
\boxed{\begin{split}
   \sum_{x\in\mathcal I_m}\frac1x
       &\longrightarrow \kappa\sum_{C}\frac{d_C}{\alpha_C-1/2},\\
   \sum_{x\in\mathcal I_m}\frac{\sigma(T^m x)}x
       &\longrightarrow 2\kappa\sum_C d_C,\\
   \sum_{\substack{X_m/c_m<x\le2^m,\ q_m(x)=k\\ T^mx\ge3}}
                       \frac{\sigma(T^m x)}x
       &\longrightarrow 2\kappa d_{\rm esc}.
 \end{split}}                                                       \tag{63.16}
$$
$X_m$ 的比特长度约为 $0.12827m$。第一行是非负质量。第二行与第三行在**同一天、同一个奇次数**用同一权和同一符号，只有源高度不同。无需知道有多少个圈。证明如下。

### 63.5.1 一个周期点的完整逆层

对固定额外圈 $C$ 及其上每一个 $z$，有
$$
A_{m,k_m}(z)\longrightarrow
           \frac{\kappa d_C}{l_C(\alpha_C-1/2)}.                     \tag{63.17}
$$
更精确地，令 $l=l_C,\ i=l\alpha_C,\ \omega=i-l/2,\ \rho=3^i2^{-l}$。以 $a$ 表示第一次到 $z$ 后再绕的完整圈数。真实层恰为 $\sum_{a\ge0} A^*_{m-al,k-ai}(z)$。对
$$
|a-(k-m/2)/\omega|\le K\sqrt m
$$
的中心范围，$n=m-al\asymp_C m,\ j=k-ai=n/2+O_{C,K}(\sqrt n)$。由 [R62 (62.31)](R62_signed_losses.md) 的首次层展开，固定圈点同样有
$$
A^*_{n,j}(z)=\kappa d_C b_n(j)+o_{C,K}(n^{-1/2}).
$$
其初项和回返扣项只差一个固定平移，相消至 $O_C(1/n)$。首次层的 $D^*$ 总和为 $\sum_{x\in P(z)}g(x)=\kappa d_C$，因为 $P(z)$ 是整个分量。晚段 $t>(1-\theta/4)n$ 若核非零，则首次到达的源满足 $\log_2 x\ge t-\gamma j-O(1)>\theta n/2$，故可用 (62.30) 删除。早段用二项最大值再截断即可，恰与 (62.37) 的暂态版区别在回返项。

为核对中心以外的质量，先用 (62.31) 在所有 $a$ 上求和。回返扣项与下一个初项正好抵消，只剩 $b_m(k)/z$。每个 $D^*_{t,j}$ 所乘的核为
$$
\sum_{a\ge0} b_{m-1-t-al}(k-1-j-ai).
$$
此和一致有界。令 $n=m-1-t,\ v=k-1-j-n/2$。对 $al\le n/2$ 用 $C(1+n)^{-1/2}e^{-c(v-a\omega)^2/(1+n)}$ 求和。对余段，若中心 $a_0=v/\omega$ 落在合法区间，令 $R=1+n-la_0$。当 $l|a-a_0|\le R/2$ 时同样用尺度 $\sqrt R$ 的高斯和；其余有 $1+n-la\le3l|a-a_0|$，点概率至多 $C e^{-c l|a-a_0|}$，因 $\omega\ge c_0l$。若中心在外，投影到最近合法实端点后上界只变大。由此 (62.30) 可先截有限源，固定的 $t,j$ 下，核中心距 $(k-m/2)/\omega$ 有界。以 $\sqrt m$ 为尺度的二项局部极限作黎曼和得到总值 $1/\omega$，因为 $n-al$ 在中心窗中等于 $(1-0.05/(\alpha_C-1/2))m+O_{C,K,t}(\sqrt m)$，而每个 $a$ 的中心偏差增加 $\omega$。高斯尾随 $K\to\infty$ 消失。这证明 (63.17)。同一黎曼和对前面的首次层中心窗给出同样的全极限，故实际非负质量在放大中心窗外可任意小。

对中心窗，$a\gg_C m$。首次路径的 $W$ 至多 1，完整绕圈乘 $\rho^a$，因此 $x=X_m z W_m(x)\le X_m z\rho^a\le X_m/c_m$ 最终成立。固定每个圈点的全部极限都在指定小源区间内。

### 63.5.2 统一加过所有未知圈

这一步不能由单点极限直接交换无穷和。记 $R_t(x)=-\log_2 W_t(x)$。简单轨上一致 $R_t\le C_1$，绕任一圈一周亦然，见 R39.1。若 $x\in\mathcal I_m,\ z=T^m x$，则
$$
R_m(x)\ge \log_2 z+\log_2 c_m .
$$
若 $z$ 暂态，则 $z$ 只在一个固定有限范围内。每个这样的点由 (62.35) 给 $o(1)$。若 $z$ 在额外圈，则 $l_C\le\sqrt m$ 或 $\log_2 z\le C_2\sqrt m$，因整条路可以分为一段无重复路及至多 $m/l_C$ 个完整周。$C_2$ 可依赖 $\inf c_m>0$。把满足这两个条件之一的额外圈点全体记作 $E_m$。不要求能事先识别它们。

证明 $\sum_{z\in E_m} A_{m,k}(z)$ 的极限为 (63.16) 第一行右侧。先说明其上界。由一周仿射式，每个圈点 $u=B_w/(2^l-3^i)$。分母是正整数，且 $B_w<2^l3^i$，故 $u<2^l3^i$。因而 $E_m\subset[1,2^{C_3\sqrt m}]$。

使用 (63.1) 的无折扣版本，对所有 $z\in E_m$ 汇总。首项 $O(\sqrt m)b_m(k)$。源满足 $x\le2^{m+C_3\sqrt m}$。在 $p$ 壳取 $s=\lfloor p/200\rfloor$，$t<s$ 的所有费用用 $k-m/2$ 的线性余量给指数小。后面可按 $(q_s,T^sx)$ 消去。令 $\beta=1-0.55\log_2(10/3)>0,\ \delta=\beta/3$。若 $t>(1-\delta)m$ 且核非零，路上一直 $\ge3$，则
$$
x\ge 2^t z/(10/3)^{q_t}\ge 2^{\beta m/2}
$$
最终成立。故全部晚项只涉及高壳，各壳乘 $m$ 后仍任意幂小。

在早段，对每个压后来源，需对入圈以后满足 $T^t x\in E_m$ 的日期合计核。若圈短 $l\le\sqrt m$，则在入圈以后 $q_t-t/2=(\alpha_C-1/2)t+C_x+O(l)$，相位误差至多 $2l$。若圈长，则只取 $\log_2 z\le C_2\sqrt m$ 的日期，有 $R_t\le C_1(1+m/l)=O(\sqrt m)$，故
$$
q_t-t/2=(\theta t-\log_2 x)/\gamma+O(\sqrt m).
$$
两种情形都有统一正斜率，允许截距依赖来源。由 (63.5) 同样的高斯和，核总量 $O(1)$。它由 $(q_s,T^sx)$ 决定，故用 (54.12)–(54.13) 及 (55.11) 后，所有 $p\ge P$ 的总误差 $\ll\Phi_P+o(1)$，不乘圈数。

固定小源若不进入额外圈则无项，若进入固定圈则该圈最终整周都在 $E_m$ 中。把 $q_t=\alpha_C t+O_x(1)$ 代入核，由与 (63.17) 相同的高斯和，按所有日期的极限是 $1/(\alpha_C-1/2)$。按普通分量加总，有符号壳尾在分量上绝对可和，得所需上界。下界取有限多个固定圈用 (63.17)，再放开。因而差集的非负总量趋零。乘模不超过 1 的符号可沿用同一尾界；圈上 $\sigma$ 的平均为 $2\alpha_C-1$，所以有第二式。第三式由 (63.12) 与 63.4.1 去掉 1、2 的论证相减。这一步也解释为什么不应把所有 $x\le X_m/c_m$ 的来源连同 1、2 一起计入非负试验。

### 补查八，能否直接数整数

查 odd parity ratio at logarithmic times、terminal phase and typical passage、parity discrepancy。对照 [#211](https://rstation.ai/problems/collatz/papers/211/v1)、[Paradoxical behavior](https://www.sciencedirect.com/science/article/pii/S0012365X26001913)、[R55 (55.21)–(55.23)](R55_boundary_mass.md)、[R52 (52.5)](R52_fork_survival.md)。拟在两个不同起点上限，直接数 $q_m\ge\lceil0.55m\rceil$ 的普通整数，不用末端符号和 $1/x$，并检查正的稀疏目标表能否只计一次真实整数。固定起点到 1 以后的奇次仍按 $1\leftrightarrow2$ 继续累计。准备就绪。

## 63.6 真正的普通整数计数，两条分界同时分出三种去向

**L241。** 设 $x$ 在 $1,\ldots,2^n$ 上均匀，固定只走 $16n$ 个快捷步，记 $Q=q_{16n}(x)$。门槛取
$$
a_n=\lceil44n/5\rceil,\qquad b_n=\lceil15n/\gamma\rceil .
$$
这里 $b_n$ 不带自变量，表示整数门槛。仅用 $Q$ 预测下列标签，**总误判比例趋零**。
$$
\begin{array}{c|c|c}
 \text{观测}&\text{预测}&\text{所占比例的极限}\\ \hline
 Q<a_n&\text{进入经典圈}&d_1\\
 a_n\le Q<b_n&\text{进入某个额外圈}&\sum_C d_C\\
 Q\ge b_n&\text{逃逸}&d_{\rm esc}
 \end{array}                                                        \tag{63.18}
$$
这比只说三个比例分别收敛多出事件本身的逼近。也可在 $2^{n-1}<x\le2^n$ 计数。$b_n$ 可用 $3^Q\ge2^{15n}$ 精确判定。这里 $16$ 取一个有固定余量的整数，不声称最佳。不能用于对某个具体起点判定逃逸。

**证明。** 固定大整数 $h$。由 [R55 (55.21)](R55_boundary_mass.md)，首次到 $[1,2^h]$ 的日期 $\tau$ 在剔去上极限概率 $O(2^{-ch})$ 后满足
$$
\tau=n/\theta+o(n),\qquad q_\tau=\tau/2+o(n).
$$
具体可取 $n^{2/3}$ 级偏差，在前缀里先删 $x<2^{n-n^{1/3}}$ 再逐壳使用。第二式由首次轨段无重复、R39.1 与
$\log_2 T^\tau x=\log_2 x-\tau+\gamma q_\tau+O(1)$ 得。固定 $h$ 后，入口点只有有限种。若入口最终进入奇次比例 $\alpha$ 的圈，则
$$
\frac{Q}{16n}=\frac12+(\alpha-1/2)\left(1-\frac1{16\theta}\right)+o_h(1).
$$
经典圈给 $1/2$。额外圈给严格介于 $11/20$ 和 $15/(16\gamma)$ 之间的数。下界用 $\alpha\ge1/\log_2(10/3)$，得到大于 $0.552$，上界用 $\alpha<1/\gamma$。上端间隙可随圈而变，先固定 $h$ 才可对有限种入口统一。若入口逃逸，则 $T^{16n}x$ 随 $n$ 趋于无穷，对这有限批逃逸入口一致。整轨无重复，故
$$
\gamma Q-15n=\log_2 T^{16n}x+n-\log_2 x-O(1)
                       \longrightarrow+\infty .
$$
最后放开 $h$。这给误判比例，结合自然密度即得表。没有从有限范围收敛速度推断无穷后的去向。

**同一个 55% 门槛也能单独检测逃逸。** 令 $m\to\infty$，把普通起点上限换成 $\lfloor X_m\rfloor,\ X_m=2^m/3^{k_m}$，则
$$
\frac{\#\{x\le X_m:q_m(x)\ge k_m\}}{\lfloor X_m\rfloor}
                    \to d_{\rm esc}.                               \tag{63.19}
$$
证明只把前式中的 $n$ 换成 $\log_2 X_m=\lambda_0m+O(1)$。任一固定周期对应的极限奇次比例严格小于
$1/2+(1/\gamma-1/2)(1-\lambda_0/\theta)=11/20$。逃逸由 $\gamma(q_m-k_m)=\log_2 T^m x+\log_2(X_m/x)-O(1)\to+\infty$。比例对非整比特上限的推广用顶壳整层支配。

**特别容易误读的地方。** 在 (63.16) 的小起点区间，取恰好 $k_m$ 且以 $1/x$ 加权，主要看见额外圈。在 (63.19) 的相同数量级上限，取至少 $k_m$ 且每个整数同权，主要看见逃逸。前者对指数更小的来源仍敏感，后者对它们的占比不敏感。对没有反例的情形，早期看似会误判的来源归入 $o(1)$，并不需要这个误差有已知的统一生效日期。

## 63.7 从最大值换成一条线性的余数估计

**L242。** 对**原始词数**，取 $M=3^{k_m}$，则
$$
\boxed{\quad
 \frac{M}{2^m}\sum_{z=1}^{M}\frac{(-1)^{z+1} N_{m,k_m}(z)}{z}
  \ \longrightarrow\ 2\sum_{D\ {\rm 逃逸}}G_D .\quad}                \tag{63.20}
$$
同一极限允许只留 $3\le z\le Z'_m$。这是同一固定日表的一次线性读数，未用按模平均收敛。系数和与 $d_{\rm esc}$ 可比但不直接当作 $\kappa d_{\rm esc}$。

**证明。** 在 (63.1) 求终点符号和。左侧把整个正轴缩到一周期的代价至多 $b_m(k_m)$，因为每个剩余类后续提升的符号交替，分母递增且第一项至少 $M$，总字数 $\binom m{k_m}$。首项是 $(\ln 2)b_m(k_m)$。由 (63.13)，给每个压后来源的余下贡献为
$$
2 f_{p,y,i}\sum_{t=s}^{m-1}
               W_{t-s}(y)(P_{t+1}-P_t).
$$
此处 $P_t$ 使用累计奇次 $i+q_{t-s}(y)$。分部求和后括号绝对值至多 1，因为 $0\le P_t\le1$，折扣单调，从 1 开始。对固定来源，任意固定 $t$ 的 $P_t\to0$。故乘折扣下降量的各项合计趋零，末项极限为 $W_\infty(y)$（逃逸时 $P_m=1$，否则折扣趋零）。由 (63.2) 可加总。压缩以前 $t<s$，固定 $t$ 位字内 $g_0(x)\sigma(T^t x)$ 为均值零的 6 周期序列，$W_t(x)/x$ 递减且至多 $2^{-p}$，故总费 $O(2^{t-p})$ 对全部这类 $(p,t)$ 可和，每项极限 0。固定 $m$ 时的有序换和也由这个估计保证。缩到 $Z'_m$ 用 (63.15) 和 63.4.1 的同一尾界，删去 1、2 时在入圈段用折扣分部求和即可。

**再核对算术需求。** 若 $z_w$ 如 (62.38)，剩余 0 取 $M$，令 $P(r)=\sum_w e^{2\pi i r z_w/M}$。一次完整的离散反演给
$$
\sum_{z\ge1}\sigma(z)U_{m,k_m}(z)
     =2^{-m}\sum_{r=0}^{M-1}P(r)\log(1+e^{-2\pi i r/M}).              \tag{63.21}
$$
先在左边乘 $u^z,\ 0<u<1$，按所有字作有限变换并用对数级数，再令 $u\uparrow1$。$M$ 奇，无因子为 0，取主支。零频项为 $b_m(k_m)\ln2$，其余共轭配对。欲排逃逸只须在一个无界子列上使实部和为 $o(2^m)$。这里需要带相位的和，若把每项都换成上界再求和，就可能丢失接近半频处的抵消。未在此使用外部高频估计作为一致逐点结论。

## 63.8 回到不带正负号、没有最大值的纯字数

[附录 B，L243](R63_approximate_lifts.md) 给出本轮尝试上界时遇到的严格障碍。全模负代表 $-1$ 上的真字数已超过 $2^{0.222m}$，而目标区间最宽的比较量只到 $2^{0.1872m+O(\log m)}$。在指定正根 4 上，若只在最多 14 处允许改动高位，改动保留线性个三进位且相对实误差指数小，放宽后的词数也能达到 $2^{0.209m}$。证书见 [整数检查](../../runs/R63_short_residues.md)。两个例子都没有反驳真短正余数上的 (62.40)。

[附录 C，L244](R63_positive_test.md) 给出一个改换日期的非负试验，极限为 $\kappa(1-d_1)$。下面将它进一步改成全整数的稀疏求和。

**L245。** 取 $\eta=11/20,\ d=1/20,\ \lambda=1-\gamma\eta,\ K=\theta/\lambda$，
$$
\begin{split}
 Y_m&=\{3\le z\le 2^{m/20}:\ 20q_j(z)>11j\ (1\le j\le m)\},\\
 n_z&=m-\lfloor\log_2 z/\lambda\rfloor,\quad k_z=\lceil\eta n_z\rceil,\\
 v_m(z)&=\left(\min_{1\le j\le m}(q_j(z)-\eta j)\right)_+ .
 \end{split}
$$
对 $z\in Y_m$，$1/20\le v_m(z)\le9/20$。有限判断只用整数，$\lfloor\log_2 z/\lambda\rfloor$ 也可按 (63.C1) 做整数幂比较。则
$$
\begin{split}
 &\lim_m \sum_{z\in Y_m}K v_m(z)\frac{3^{k_z}}{2^{n_z}z}\,
                          N_{n_z,k_z}(z)
          =\sum_{D\ {\rm 逃逸}}G_D,                                  \tag{63.22}\\
 &\boxed{\qquad \text{无逃逸}\quad\Longleftrightarrow\quad
       \liminf_m 2^{-\lambda m}\sum_{z\in Y_m}N_{n_z,k_z}(z)=0 .\qquad} \tag{63.23}
 \end{split}
$$
若无逃逸，(63.23) 左端的归一计数实际趋零。若有逃逸，其下极限严格为正。另有 $\#(Y_m\cap[1,Z])\ll Z^{H_2(\eta)}$ 和无条件的 $\sum_{z\in Y_m} N_{n_z,k_z}(z)=O(2^{\lambda m})$。$H_2$ 是二元熵。

**证明。** 由 (63.C3)，$3^{k_z}/(2^{n_z}z)\asymp2^{-\lambda m}$。正权有固定上下界，故 (63.22) 推出 (63.23) 与所述大 $O$。稀疏性由 $z$ 所在的 $2^r$ 壳上前 $r$ 位奇次 $>\eta r$，直接用二项字数。给定同一起点 $x$，若在第 $n_z$ 日被计，则 $q_{n_z}(x)-\eta n_z\in[0,1)$。对于两个被计日期 $t<u$，由 $T^t x\in Y_m$，有
$$
(q_u-\eta u)-(q_t-\eta t)\ge1/20 .
$$
同日目标唯一，故同一整数被计至多 20 次。由 $x\le2^{\lambda m+\lambda}$ 也直接得到大 $O$。特别 (63.23) 还可只计不同起点。

证明 (63.22) 时，对各 $z$ 用 (63.1)，在 (63.2) 改取 $s=\lfloor p/200\rfloor$。只涉及 $x\le2^{1.05m}$。早于 $s$ 的日期及首项费用都指数小，理由同 (63.C5)–(63.C7)。在压后来源 $y,i,s$ 上写
$$
z_t=T^{t-s}y,\quad Q_t=i+q_{t-s}(y),\quad
    E_t=K(Q_t-\eta t),\quad R_t=-\log_2 W_{t-s}(y).
$$
当 $t\ge s$ 时有精确关系
$$
Q_t-t/2+(d/\lambda)\log_2 z_t
       = E_t+(d/\lambda)(\log_2 y+s-\gamma i+R_t).
$$
每个选中日期的区间 $[E_t,E_t+K v_m(z_t))$ 互不交叠，因为 $u-t\le m$ 的未来增量已覆盖全部后选日期。再把区间整体平移 $(d/\lambda)(\log_2 y+s-\gamma i+R_t)$，它们仍然不交，因 $R_t$ 单调。二项核的中心偏差恰为 $dm$ 减这个平移后左端点再加 $O(1)$。从而在 $t\le n_{z_t}-m/100$ 上加权核总和一致有界，且中心 $A\sqrt m$ 以外的费用 $O(e^{-cA^2})$，由 (63.C6) 的区间积分。更晚日期若核非零，$x\ge 2^{m/100}$ 由 (63.C3) 后的晚日估计，故可按整格用 (63.2) 乘 $m$ 删除。

固定压后来源，若进入圈，则 $W_{t-s}(y)\to0$，每个固定日的核又指数小，故净贡献趋零。若逃逸，则 $R_t\to R_\infty<\infty$，$E_t\to+\infty$。对中心任意固定倍标准差窗，把平移先换成极限常数。取每个水平最后一个不高于它的日期，区间覆盖的论证与 (63.C4)、(63.C8) 相同。明确地，$E_t\ge K(1/\gamma-\eta)t-O_{s,y,i}(1)$，斜率超过 $d$，故中心窗里最后的日期小于 $m$。中心所对应的 $z_t$ 有 $\log_2 z_t\le0.041m+O_{s,y,i,A}(\sqrt m)$ 且
$n_{z_t}-t=(\lambda/\theta)m+O_{s,y,i,A}(\sqrt m)$，由 $\log_2 z_t=\gamma Q_t-t+O_{s,y,i}(1)$ 代入 (63.C8)。所以没有漏掉中心水平。每段区间长度有统一上界，归一化后用二项局部极限作黎曼和，中心窗放开得积分 1。换回真实平移只差 $o(1)$，因为中心日期趋于无穷，平移差一致趋零，单格核的归一中心也仅改变 $o(1)$。固定来源的折扣趋于 $W_\infty(y)$。最后用 (63.2) 的绝对尾放开截断，得 (63.22)。

**余下的估计。** (63.23) 对所有目标作一次非负求和，允许少数峰很高，避免了全模峰值反例。它仍需要超过常数倍的节省。前述稀疏性只管目标的个数，并没有管这些真实余数能收到多少逆字。这是下一轮保留的缺口。
