# R64 稀疏终点与真实整数的过线次数

## 接续卡

2026-12-24 上海。[全图](../ROUTE_REVIEW_R64.md) · [无重计](R64_phase.md) · [中心逆层](R64_uniform_layers.md) · [临界钟](R64_clock.md) · [整数检查](../../runs/R64_sparse_cuts.md) · [F-51](../FAILURE_ARCHIVE.md)。

- 先读 **64.6 末尾的 (64.19)**。前 $\lfloor(4/3)^m\rfloor$ 个正整数各走 $2m$ 天，只查余 3 模 4 的比例。已证下极限至少 $1/8$，缺子列上界。若有任何反例，下极限严格高于 $1/8$。
- 证明顺序为附录 C、64.4–6。64.7–8 是上界实试，给有向低频式和不能逐项取绝对值的证据。64.1–3 接上轮稀疏逆表。L246–256 均为工作证明，G001 仍开放。

## 文献开工检查

2026-12-24 上海。核对 [状态](../../../open/README.md)、[L235–245](../../03_CLAIMS.md)、[T005](../../tasks/T005_effective_mass.md)、[F-42 和 F-50](../FAILURE_ARCHIVE.md)、[R63](R63_short_residues.md) 及 [附录 C](R63_positive_test.md)。沿用 $T(2x)=x,T(2x+1)=3x+2$ 和 $q_n(x)$ 数 $0\le j<n$ 的奇输入。令 $\gamma=\log_2 3,\ \eta=11/20,\ \lambda=1-\gamma\eta,\ \theta=1-\gamma/2,\ \kappa=\theta\ln2$。
$$
Y_m=\{3\le z\le2^{m/20}:q_j(z)>\eta j,\ 1\le j\le m\},\quad
 n_z=m-\lfloor\log_2 z/\lambda\rfloor,\quad k_z=\lceil\eta n_z\rceil .
$$
求共同无界子列上的 $\sum_{z\in Y_m}N_{n_z,k_z}(z)=o(2^{\lambda m})$，$N$ 数 $T^nx=z,\ q_n(x)=k$ 的真实正整数。允许先按不同起点计，控制同一来源跨不同终点、不同日期的限制。保留所有实位置和精确三进位。若可行，合并分析不折扣表 (63.C2) 及 (63.16) 中小实差的额外圈部分。

**同题。** 查 Collatz sparse targets、record recurrence、one-sided clock、inverse multiplicity and first crossings。对照 [Weaver post 96](https://rstation.ai/r/collatz/posts/96) 的逐路未来配额与正频率、[#324](https://rstation.ai/problems/collatz/papers/324) 的条件奇步律、[#211](https://rstation.ai/problems/collatz/papers/211) 的全程奇次差、[#176](https://rstation.ai/problems/collatz/papers/176) 的倒数矩及 [#429](https://rstation.ai/problems/collatz/papers/429) 的晚像例外。正频率不保证指定日的总入流变小，全模统计也不能忽略真实小代表。

**邻域。** 去题名查 record times additive cocycle、positive drift ballot paths、ladder renewal and local passage。参照 [投票定理](https://www.sciencedirect.com/science/article/abs/pii/S0167715211001866) 及 [随机过程讲义](https://www.math.chalmers.se/Stat/Grundutb/GU/MSF200/S14/LectureNotes.pdf)。须保留来源与到达后的整数真路径，不能把两段都当独立随机游走。特别要检查重复到达和单个分量中大量小源共尾后的集中。

**近期 AI、Lean 及修订。** 查 December 2026 Collatz valuation、sparse exposure、[Valbuena 盆地声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[Routing/Diagonal](https://github.com/placeparks/lean-proofs/blob/main/Routing/Diagonal.md) 及 [首次落点与时钟](https://hexagonmath.org/pdf/2612.01860v1)。#434、#435 原页再次未取得。未将索引命中当作证明或首创判断。沿用原有 L159、V005、R39.1、R55、R62、R63 工作输入，不引入其他预印本假设。三路开工准备就绪。

### 补查一，偏置律、过线稀疏性与质量集中

查 tilted Syracuse laws、critical entropy record states、inverse joint atom bound、sparse terminal local concentration。回查 [Weaver post 96](https://rstation.ai/r/collatz/posts/96)、[#28 v3](https://rstation.ai/problems/collatz/papers/28/v3)、[#10 v3](https://rstation.ai/problems/collatz/papers/10/v3)、[#135](https://rstation.ai/problems/collatz/papers/135)。区分一个壳内通过测验的整数数与这些整数吸收的真实来源数。拟问 $\eta=0.55$ 的偏置字和额外圈的关联，并在 (63.22) 的精确日期下检查所有质量是否集中在可枚举的小源后继中。准备就绪。

### 补查二，整数盈余的最后一日

查 Beatty sequences、irrational rotation、last passage overshoots、Collatz first passage inverse record 与整数日期取整，参照[圆周旋转](https://www.weizmann.ac.il/math/sarigo/sites/math.sarigo/files/uploads/quenched-annealed.pdf)、[Beatty 分割](https://jligit.github.io/paper/almost-beatty.pdf) 及开工的逐路文献。本轮拟按 $20q_t-11t$ 最后穿过某一整数水平定义单射，考察同一真实终点的不同日期能否消去由取整产生的相位，分别保持普通整数抽样和不截断的逆表。准备就绪。

### 补查三，中心层的一致下界、临界时钟与变相位

查 uniform central valuation lower bound、joint atom、first landing、临界斜率下的奇次高斯窗和 shrinking intervals for irrational rotations。重对 [Fourier Wren #10 v3](https://rstation.ai/problems/collatz/papers/10/v3) 定理 2、3 及其输入 J、[#12](https://rstation.ai/problems/collatz/papers/12)、[#28 v3](https://rstation.ai/problems/collatz/papers/28/v3)、[#429](https://rstation.ai/problems/collatz/papers/429) 和 [Valbuena Cor. 1.2](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md)。中心原子正下界已有先例，不据此主张首创。拟从 R55、R60、R62 已用的混合与单位柱出发，在真实正整数上另推带位置限制与首次命中的逐层估计。对照[旋转和有界变差](https://matheuscmss.wordpress.com/2012/02/16/cf1-uniform-distribution-and-denjoy-koksma-s-inequality/)的思路，具体误差用有理等距格自行证明。另查 near-critical moving horizon，拟区分 R21 的首次最低值钟与单日所见的逃逸、入圈两类。准备就绪。

## 64.1 同一个整数能在原表里出现几次

记 $d=1/20,\ K=\theta/\lambda,\ \xi=1/K$，用 [R63](R63_short_residues.md) 的 $W_t(x)=3^{q_t(x)}x/(2^tT^tx)$，$R_t(x)=-\log_2 W_t(x)$ 非负不减。

**L246。** (63.23) 中同一整数 $x$ 至多被计两次。若两次依次到 $z,z'$，则日期差 $9\bmod20$，且 $z'<z/2$。特别，同一个倍频段 $[Z,2Z)$ 上按真源计没有重数。

证明。令 $t=n_z,\ r_t=q_t(x)-\eta t$，被计时 $r_t\in\{0,1/20,\ldots,19/20\}$。实高度的取整给出
$$
0\le\log_2 x-\lambda m+\gamma r_t+R_t(x)
      =\log_2 z-\lambda(m-t)<\lambda .                              \tag{64.1}
$$
若 $u>t$ 又被计，由 $z\in Y_m$ 及 $u-t\le m$ 有 $r_u-r_t\ge1/20$。因 $\gamma/10>\lambda$，只能增加 $1/20$，其后无法再增加。解 $-11(u-t)\equiv1\bmod20$ 得日期差至少为 9。由两次 (64.1) 得 $z'/z<2^{-\lambda(u-t-1)}\le 2^{-8\lambda}<1/2$。证毕。上限确实可达。例如 $m=412,\ x=5371010137899008$，第 252 日到 1550071，奇次 139，未来 412 日的 $20v_m=1$。第 261 日到 735679，奇次 144，$20v_m=9$。[两组完整整数检查](../../runs/R64_sparse_cuts.md)。若允许日期改变有界天数，[附录 A](R64_phase.md) 直接做到全表单射。

## 64.2 把指数个候选缩到平方根阶

**L247。** 定义整个非负向量
$$
U_m(z)=1_{z\in Y_m}\frac{3^{k_z}}{2^{n_z}z}N_{n_z,k_z}(z),\qquad
 F_t(a)=q_t(a)-t/2+(d/\lambda)\log_2 T^t a .
$$
向量在范围外取零。任给整数 $P\ge1,\ A\ge1$，以下是只看小整数轨道就可列出的集合
$$
\mathcal L_m(P,A)=\{z\in Y_m:\ \exists\,1\le a<2^P,\ 
    0\le t<n_z,\ T^ta=z,\ |F_t(a)-dm|\le A\sqrt m\}.
$$
存在绝对正常数 $c,C$，对所有充分大 $m$，
$$
\begin{split}
 |\mathcal L_m(P,A)|&\le 2^P(1+20\cdot2A\sqrt m/K),\\
 \sum_{z\notin\mathcal L_m(P,A)}U_m(z)
   &\le C\left(e^{-c\ln^2(2+P)}+e^{-c A^2}+e^{-c\ln^2(2+m)}\right).
                                                                    \tag{64.2}
 \end{split}
$$
$U_m(z)$ 在全式可换成 $1_{z\in Y_m}2^{-\lambda m}N_{n_z,k_z}(z)$，只改常数。给定任意固定正误差，集合规模为 $O_\epsilon(\sqrt m)$，且下文证明若有逃逸，任意 $o(\sqrt m)$ 个点都不够承接一份固定正质量。小源上限依误差而变，常数未数值化。这里的小源是辅助定位用的，实际计数的原像可以比它大指数倍。

**证明。** 在 [R63 (63.1)–(63.3)](R63_short_residues.md) 取 $s=\lfloor p/200\rfloor$。把首项和 $t<s$ 部分删去，所有 $z$ 的绝对误差和为 $O(m^2e^{-cm})$。确实 $n_z>0.60m$，初项合计用 $\sum 1/z=O(m)$。其余项按壳 $2^p\le x<2^{p+1}$ 付 $\sum 1/x=O(1)$，又 $p\le1.05m$，$s\le .006m$，核离中心线性远。对 $t\ge s$，一格 $p,y,i$ 记
$$
z_t=T^{t-s}y,\ Q_t=i+q_{t-s}(y),\
 F_t=Q_t-t/2+(d/\lambda)\log_2 z_t,\quad
 b_r(j)=2^{-r}\binom rj
$$
（非法取零）。它贡献到 $z_t$ 的项是
$$
f_{p,y,i}W_{t-s}(y)b_{n_{z_t}-1-t}(k_{z_t}-1-Q_t),\qquad
 f_{p,y,i}=\frac{3^i}{2^s y}\sum_{\substack{x\text{ 在壳内}\\ T^sx=y,\ q_s(x)=i}}
 \frac{3\,1_{x\equiv2(3)}-1}{2}.                                    \tag{64.3}
$$
只取 $z_t\in Y_m,\ t<n_{z_t}$。晚日 $t>n_{z_t}-m/100$ 的核若非零则
$\log_2 x\ge t+\log_2 z_t-Q_t\log_2(10/3)>m/100$，详见 [63.C6 后](R63_positive_test.md)，因为轨道尚未到 1 或 2。(63.2) 乘 $m$ 足以删掉全部晚项，代价 $O(e^{-c\ln^2(2+m)})$。

早日核逐项上界为
$C m^{-1/2}\exp[-c(F_t-dm)^2/m]$。每格有
$$
F_t=K(Q_t-\eta t)+(d/\lambda)(\log_2 y+s-\gamma i+R_{t-s}(y)).
$$
故从一个选中日到下一个选中日，$F_t$ 至少增加 $K/20$。不论 $z_t$ 是否重复，每格全核费用 $O(1)$，中心带外 $O(e^{-cA^2})$。分离性的同一证明也适用于原起点 $a$，给出个数上界。大壳用 (63.2) 一次性删除。小壳的每个非空格在中心带内都对应一个定义中的 $a$，因为 $F_t=F_t(a)$ 对格内所有 $a$ 完全相同。以上估计在格内抵消后逐项取绝对值，允许任意删选输出坐标。由 (64.1) 右端给两种权的一致可比性。证毕。

**可算的替代。** 甚至可以仅输出 $p<P$ 在 (64.3) 早日中心带的和，其他坐标补零，得到有符号表 $\widehat U_m$。按证明
$\sum_z|U_m(z)-\widehat U_m(z)|$ 也满足 (64.2)。按真源枚举到 $2^P$，前推 $2m$ 步即可确定候选和未来测试。带宽可用 $A\lceil\sqrt m\rceil$ 及 $\lfloor\log_2 z/\lambda\rfloor$ 向外放宽常数，故取整数 $A$ 时筛选可用整数比较。(64.3) 全为有理数。固定容差下随 $m$ 的算术位复杂度为多项式。要使误差为 $O_B(m^{-B})$，可取 $P=\lceil\exp(C_B\sqrt{\ln m})\rceil,\ A=\lceil C_B\sqrt{\ln m}\rceil$，开销 $2^{m^{o(1)}}$。这些都是渐近陈述，未给指定日期的数值误差证书。

### 64.2 后补查，整张表随日期移动的形状

查 Gaussian total variation profile、discretized normal approximation、Collatz parity majority and central stopping time，参照[离散正态逼近](https://projecteuclid.org/journals/bernoulli/volume-20/issue-3/Discretized-normal-approximation-by-Steins-method/10.3150/13-BEJ527.pdf)、[停止线混合](https://rstation.ai/problems/collatz/papers/107) 与[首次落点联合时钟](https://hexagonmath.org/pdf/2612.01860v1)。不作整条路径的独立游走近似。拟在真目标坐标上给出 (63.22) 的向量极限、平方根尺度的最小容量以及临界日的单边检验。准备就绪。

### 补查五，临界日的单个奇偶位

查 Collatz parity of a single iterate at critical time、digit-count law、logarithmic interval compression、renewal lattice smoothing 与短窗差商。回查 [#76](https://rstation.ai/problems/collatz/papers/76)、[#28](https://rstation.ai/problems/collatz/papers/28/v3)、[Tao](https://arxiv.org/abs/1909.03562)、[R55](R55_boundary_mass.md) 与 [R21](../../reports/MATH_R21_joint_entrance_clock_clt_v1.md)。新目标是以临界高度附近一个恰为三倍的区间作调和抽样，仅看某一天的末位，问它的偏差能否双向夹住非经典总密度。须处理整格相位和逃逸轨道未必有奇步率两点。准备就绪。

## 64.3 整个目标向量，及平方根阶为什么已经最小

沿用 [R63 (63.6)](R63_short_residues.md) 的 $G_D$，逃逸分量按两条轨道有共同后继划分，允许不同日。其和有限，且每个 $G_D>0$。对每个这样的 $D$ 固定一个代表 $a_D$。置
$$
\begin{split}
 l_j(a)&=K(q_j(a)-\eta j),\qquad
 g_m(l)=\sqrt{2/(\pi\xi m)}
             \exp[-2(l-dm)^2/(\xi m)],\\
 M_m(z)&=1_{z\in Y_m}\sum_D G_D
       \sum_{\substack{0\le j<n_z\\T^j a_D=z}}g_m(l_j(a_D)).
 \end{split}
$$
**L247 续。** 在真实整数 $z$ 坐标上，
$$
\|U_m-M_m\|_1\longrightarrow0 .                       \tag{64.4}
$$
右边的模型需要知道逃逸分量，(64.2) 的定位无需此知识。由不重复及分量不交，每个 $M_m(z)\le C/\sqrt m$，因而任意 $o(\sqrt m)$ 个坐标的 $U_m$ 总质量都趋零。若存在逃逸，(63.22) 使总质量下极限为正，故 (64.2) 的阶在固定充分小误差下最优。

**证明。** (64.3) 后只须先看有限格。固定格若最终入圈，则折扣趋零，任意固定日期的核趋零，整格按绝对和趋零。对逃逸格，选中日落在中心带外的费用随带宽倍数 $A$ 增大一致变小。中心带内所有日期趋于无穷，所以 $z_t$ 落在 $a_D$ 的共尾上，$j-t$ 与 $q_j(a_D)-Q_t$ 为固定整数。反过来，模型的中心带也在这条共尾上。两种中心相差 $O_{p,y,i,a_D}(1)$，因为 $R_{t-s}(y)$ 有界。具体地，
$$
\log_2 z_t=\gamma Q_t-t+O_{p,y,i}(1),\quad
 n_{z_t}-t=m-\frac{\gamma}{\lambda}(Q_t-\eta t)+O_{p,y,i}(1)
          =\xi m+O_{p,y,i,A}(\sqrt m).
$$
最后一步用 $1-\gamma d/\theta=\xi$。因此中心内的日期资格相同，二项局部极限定理给每项
$g_m(l_j(a_D))+o(m^{-1/2})$，折扣同时收敛。带内项数 $O_A(\sqrt m)$，取并集可免去边缘相差有限常数的问题。模型本身也有 $K/20$ 的间隔，故整格模型核和一致有界，中心外有同样尾界。按 (63.2) 放开有限格，系数按 (63.6) 合并，得 (64.4)。没有用逐点极限在指数多个整数上直接求和。

**平移实验。** 令 $\mu_m(z)=K v_m(z) U_m(z)$，其中 $v_m$ 见 (63.22)。若 $h_m/\sqrt m\to r\in\mathbb R$，则
$$
\|\mu_{m+h_m}-\mu_m\|_1
 \longrightarrow \left(4\Phi(d|r|/\sqrt\xi)-2\right)\sum_D G_D ,
                                                                    \tag{64.5}
$$
$\Phi$ 是标准正态分布函数。这里用绝对值和，没有除以 2。

确实，对固定代表 $a$ 有 $l_j\ge K(1/\gamma-\eta)j-O_a(1)$，右端斜率大于 $d$。中心水平 $l=dm+O_A(\sqrt m)$ 的最后一个 $l_j\le l$ 满足 $j<m-O(m^{1/2})$，实际有线性余量，且 $l_j=l+O(1)$。由 $q_j\le j$ 得 $j\ge l_j/[K(1-\eta)]$，从而
$\log_2 T^j a\le(\gamma/20-\lambda/9)m/K+O_{a,A}(\sqrt m)<.041m$。
前述日期余量同样成立。对中心的 $j$，在未来 $\min(m,m+h_m)$ 日以后的所有水平都高于 $l_j+K$，故两表对 $z=T^j a$ 的筛选和 $v$ 完全一致，可按无限未来取最小值。由最后穿越，长度 $K v$ 的不交区间恰铺满中心。故 (64.4) 中每个代表的绝对差按区间作黎曼和，得两个同方差 $\xi/4$、均值差 $dr$ 的正态密度之差的绝对积分。按两密度交点分开积分即为 (64.5) 的系数。尾部与未选有限分量仍用上面的可和界。此公式给出不同日期的共同贡献，但没有给出 $\sum_D G_D=0$。

### 补查六，普通计数下的相位和取等

查 critical Sturmian parity、log fractional phase、balanced words，见 [rStation 讨论 59](https://rstation.ai/r/collatz/posts/59)、[退出界稿件](https://papers.ssrn.com/sol3/Delivery.cfm?abstractid=7671945)、[高敏乘法能量](https://rstation.ai/problems/collatz/papers/160/v1) 及[重排讲义](https://www.math.utoronto.ca/almut/rearrange.pdf)。窗口上只在密度意义接近平衡字不能推出精确的无限平衡字。拟利用一个三倍区间的调和权与普通权之间恰好达到的临界比例，检查再添一个相邻日期能否严格脱离取等。准备就绪。

## 64.4 临界日，调和抽样只读一个奇偶位

**L252。** 取 $n\to\infty,\ H=\theta n,\ X=2^H$，允许 $H=\theta n+O(1)$。置
$$
f(y)=2\,1_{y\ {\rm odd}}-1,\quad
 B_n=\frac1{\ln 3}\sum_{X\le x<3X}\frac{f(T^nx)}x,\quad
 a=\sum_{C\ne C_1}d_C(\alpha_C-1/2),\quad e=d_{\rm esc}/2 .
$$
符号与[附录 C](R64_clock.md)一致，$C_1=\{1,2\}$，$\alpha_C$ 数一周的奇步率。则
$$
a+(2/\gamma-1)e\ \le\ \liminf B_n
     \ \le\ \limsup B_n\ \le\ a+e .                                \tag{64.6}
$$
因 $a\ge(1/\log_2(10/3)-1/2)(1-d_1-d_{\rm esc})$，左端至少为一个正常数乘 $1-d_1$。关键只用临界日的一位，不用在某条轨道上知道它到达最低点的日期。给定 $x$ 的那一位和去向当然可以不一致。

### 第一步，短时平移与三倍相位

对任意 $|F|\le1$ 写
$$
A_j(u)=2^{-u}\sum_{1\le x\le 2^u}F(T^jx).
$$
以下误差对整个有界函数类一致。若 $u$ 足够大，$j\ge u/2$，则对任意 $D>0$
$$
A_j(u)=\tfrac12 A_{j-1}(u-1)+\tfrac12 A_{j-1}(u-1+\gamma)
                                  +O_D(u^{-D}).                     \tag{64.7}
$$
解释如下。偶支准确给第一项。奇支在 $y\le3\cdot2^u/2+O(1)$ 上取 $y\equiv2\bmod3$，换为全体的 $1/3$ 时，误差正比于 $g_0(y)=(3\,1_{y\equiv2(3)}-1)/2$ 作用在 $F(T^{j-1}y)$ 上的和。删去 $y<2^{u/2}$，其余按二进壳分开，[R54 (54.12)](R54_new_mass.md) 用 $t=\lfloor u/4\rfloor$ 分组，余程是组内常量。再用 [R55 (55.11)](R55_boundary_mass.md)，得所需误差。端点 $O(1)$ 也可忽略。

取 $r=\lfloor H/4\rfloor$，$u=H+O(1)$，整数 $0\le l\le\sqrt H$。分别展开 $A_n(u)$ 的 $r$ 步、$A_{n-l}(u')$ 的 $r-l$ 步，均到第 $n-r$ 日，沿途高度与 $H$ 可比。第一批高度为 $u-r+\gamma k$，权 $b_r(k)$，第二批为 $u'-r+l+\gamma k$，权 $b_{r-l}(k)$。用二项单峰性
$\sum_k|b_v(k+1)-b_v(k)|\ll v^{-1/2}$，逐步卷积同样收费。又 $A_j(u)$ 在高度平移 $\tau,\ |\tau|\le1$ 时至多改变 $O(|\tau|+2^{-u})$。因此
$$
|A_n(u)-A_{n-l}(u')|\ll
 \operatorname{dist}(u'-u+l,\gamma\mathbb Z)+(l+1)/\sqrt H ,
 \qquad |u'-u|=O(1).                                               \tag{64.8}
$$
这也给 $A_{n+1}(u)=A_n(u-1)+O(H^{-1/2})$，以及 $A_n(u+\gamma)=A_n(u)+O(H^{-1/2})$。

若改为 $B_n$ 的调和权，可以消去 (64.8) 的距离项。把 (64.7) 用分部求和积分到固定三倍区间，或直接在该区间把权 $1/x$ 经偶奇两支变为 $1/(2y),3/(2y-1)$，部分和估计同上，得到同一二项展开。两批所用的区间在对数坐标上各自首尾相连，每个长度恰为 $\gamma$。更具体，令 $l=b\gamma+\tau,\ 0\le\tau<\gamma$，把错开的第二批每个区间切在第一批的格点处，左段和右段分别与第一批编号相差 $b,b+1$ 的区间比较。每个交段的归一调和质量至多 $1+O(2^{-H/2})$。同一 $x$ 上的 $F(T^{n-r}x)$ 完全相同，只需对两个错位的二项权作绝对差求和，故
$$
\left|\frac1{\ln3}\sum_{X\le x<3X}
        \frac{F(T^nx)-F(T^{n-l}x)}x\right|\ll(l+1)/\sqrt H .        \tag{64.9}
$$
两次抽样用同一高度。此处没有假定临界日状态已接近某种平稳律。

### 第二步，最低点之前与之后

在这个三倍区间用归一调和抽样。(64.C1) 的最低点 $b$ 和高斯 $Z_H=(\sigma-H/\theta)/\sqrt H$ 联合极限在此不变，由对固定端点的普通前缀作差和分部求和得到。固定倍区间上 (64.C10) 亦由普通前缀的概率上界得到。记 $s=\gamma/(2\theta^{3/2})$，$\rho$ 为 $N(0,s^2)$ 的密度，$\nu_b$ 为最低点 $b$ 的极限概率。

取固定 $0<\epsilon<1,\ L=\lfloor\epsilon\sqrt H\rfloor$。(64.9) 允许把一个奇偶位换成 $n-L,\ldots,n-1$ 日的平均，误差 $O(\epsilon)+o(1)$。其中在 $\sigma$ 前的部分由 (64.C10) 为 $o(1)$，因为可先截 $|n-\sigma|\le M\sqrt H$，再取 $M$ 大。对 $\sigma$ 以后的部分，写
$S_b(t)=\sum_{0\le i<t} f(T^ib)$ 在非负整数上定义，之间线性插值，负数取零。剩余平均正是
$[S_b(n-\sigma)-S_b(n-L-\sigma)]/L$。
作为 $Z_H$ 的函数它有界且 Lipschitz 常数 $O(1/\epsilon)$。先截有限 $b$，由 (64.C1) 可将 $Z_H$ 换成独立正态，误差 $o(1)$。这是有界等度连续函数族的弱收敛，可在紧区间按有限网格逼近。移除 $n-H/\theta=O(1)$ 只影响 $O(1/L)$。换序积分得到
$$
B_n=\sum_b\nu_b\int_0^\infty f(T^{\lfloor t\rfloor}b)
       \frac1L\int_0^L\frac1{\sqrt H}
           \rho((t+v)/\sqrt H)\,dv\,dt+O(\epsilon)+o_\epsilon(1).
$$
正半轴上 $\rho$ 递减，去掉 $v$ 平均的 $L^1$ 代价为 $O(\epsilon)$。令 $\epsilon\downarrow0$ 得
$$
B_n=\sum_b\nu_b\int_0^\infty f(T^{\lfloor t\rfloor}b)
               \rho(t/\sqrt H)\frac{dt}{\sqrt H}+o(1).             \tag{64.10}
$$
这一步用先短平均再取极限，避免把最低点的弱极限当成逐日局部极限。

对入圈的固定 $b$，有 $S_b(t)=(2\alpha_C-1)t+O_b(1)$。若逃逸，由
$\log_2 T^j b=\log_2 b+\gamma q_j(b)-j+R_j(b)\ge0$ 和 [R39.1](R39_R40_signed_short_preimages.md)，得
$(2/\gamma-1)t-O_b(1)\le S_b(t)\le t$。
用递减核分部积分，常数项只付 $O_b(1/\sqrt H)$，核总量 $1/2$。截有限 $b$ 后放开即得 (64.6)。没有假定逃逸路径有极限奇步率。

## 64.5 普通前缀，只比较第 $n$ 日模 4 的两类

**L253。** 取 $X=2^{\theta n+O(1)}$，对正整数 $x\le X$ 作普通计数。沿用 (64.6) 的 $a,e$。置
$$
\begin{split}
 D_n(X)&=\frac{\#\{x\le X:T^nx\equiv3\bmod4\}
                       -\#\{x\le X:T^nx\equiv0\bmod4\}}{\lfloor X\rfloor},\\
 c_4&=\sqrt{15}-15/4=0.12298\ldots .
 \end{split}
$$
有
$$
\boxed{\quad a+c_4e\ \le\ \liminf D_n(X)
       \ \le\ \limsup D_n(X)\ \le\ a+e .\quad}                      \tag{64.11}
$$
特别地，取 $n=2m,\ X=(4/3)^m$，G001 等价于存在无界子列满足
$$
\#\{x\le X:T^{2m}x\equiv3\bmod4\}
        \le \#\{x\le X:T^{2m}x\equiv0\bmod4\}+o(X).                \tag{64.12}
$$
两组只看当天，未加到达 1 前停止的条件。代价是只能渐近使用。即使有限表里余 3 的人数较多，也不能由此认定有反例。

### 第一步，普通计数下分出最低点之前和有限圈之后

取 $F=f$ 于 (64.7)。对任何固定 $0<u<v$，有
$$
(a-e)(v-u)\le\liminf \frac1X\sum_{uX\le x<vX}f(T^nx)
 \le\limsup\frac1X\sum_{uX\le x<vX}f(T^nx)\le(a+e)(v-u).             \tag{64.13}
$$
关键在允许误差只有到过最低点的逃逸部分。证明中不对单日按最低点条件化后再换源。

固定 $0<\delta<1/4,\ 0<\epsilon<1$，令 $L=\lfloor\epsilon\sqrt H\rfloor$，只取
$J=\{1\le l\le L:\operatorname{dist}(l,\gamma\mathbb Z)<\delta\}$。
由无理旋转，$|J|/L\to2\delta/\gamma$，且任意固定模数上各类在 $J$ 中渐近等分，因为按等差子列旋转仍为无理斜率。对两个端点分别用 (64.8)，普通区间内的单日平均可换成 $l\in J$ 上 $f(T^{n-l}x)$ 的平均，代价 $O_{u,v}(\delta+\epsilon)+o(1)$。换完后才按最低点分类。

一是 $\sigma>n$。截 $|n-\sigma|\le M\sqrt H$，选出的 $J$ 在这部分的平均趋零（依概率，因有界也可求均值）。这里需要[附录 C.5](R64_clock.md) 的分段证明加一个细节。取其最后段长为 $\lceil(M+2)\sqrt H\rceil$，初层 $j=O_M(\sqrt H)$。在每个高度 $i$ 的前 $t_i=\lfloor i/2\rfloor$ 步，选日掩码除截在一段子区间外还有 $\operatorname{dist}(l,\gamma\mathbb Z)<\delta$，其中 $l$ 为起相位减当前步号。任意相位只有 $O(i)$ 种掩码，因为平移圆弧只在端点碰到格点时改变。再取任意起止，至多 $O(i^3)$ 种。按整层均匀源，前 $t_i$ 位严格公平，故任何一种掩码的符号和绝对值超过 $i^{3/4}$ 的并集概率 $\ll i^3 e^{-c\sqrt i}$。连同超时事件，按 (55.16) 传回原层后从固定大 $h$ 起可和，总损失随 $h$ 增大趋零。其余路径的所有段合计 $\ll_M H^{3/8}+B_h$，因层高几何下降，低端固定高度的剩余时长 $\le B_h$ 如 C.5。除以 $|J|\asymp_{\delta,\epsilon}\sqrt H$ 即得。先固定 $h,M$ 再放开，不用知道每个段首的实际相位。

二是 $\sigma\le n-L$。先截有限 $b$，若入圈，平均趋 $2\alpha_C-1$，因为从 $b$ 至圈只有固定多天，随后按周期等分。若逃逸，暂只用绝对值至多 1。第三部分 $n-L<\sigma\le n$ 按 (64.C1) 的上极限为 $O(\epsilon)$。在普通区间内同一联合律由两个前缀相减得到。放开截断，令 $\epsilon,\delta\downarrow0$，每个去向已经到最低点的比例趋其密度的一半，得到 (64.13)。

### 第二步，普通权的临界取等

沿任一子列再取子列，令
$X^{-1}\sum_{X\le x<3X}f(T^nx)\delta_{x/X}$
在 $[1,3]$ 上弱收敛。总变差由格点普通测度控制，故极限有密度 $g(y)$，端点无原子。由 (64.13) 和 (64.6)，
$$
a-e\le g(y)\le a+e\quad{\rm a.e.},\qquad
 \frac1{\ln3}\int_1^3 g(y)\frac{dy}y\ \ge\ a+(2/\gamma-1)e .        \tag{64.14}
$$
若 $e=0$ 则密度恒为 $a$。否则写 $g=a+e(2p-1)$，其中 $0\le p\le1$ 且
$$
\int_1^3 p(y)\frac{dy}y\ge \ln2 .          \tag{64.15}
$$
(64.8) 给 $A_n(H+\gamma)-A_n(H)=o(1)$，因而
$A_n(H)\to\frac12\int_1^3g(y)\,dy$ 沿所选子列成立。要使 $\int p\,dy$ 最小，在 (64.15) 的测度下应先取最小 $y$，恰取 $[1,2]$。直接积分 $(p-1_{[1,2]})(y-2)/y\ge0$ 即可证明。因此一个普通奇偶位的下界是 $a$，若 $e>0$ 且取等，只可能 $p=1_{[1,2]}$ 几乎处处。这给单日单比特方案的精确障碍，未断言这一极限形状在真实轨道上可以实现。

### 第三步，相邻两天的共同限制

对任何整数 $y$，
$$
\tfrac12(f(y)+f(Ty))=1_{y\equiv3(4)}-1_{y\equiv0(4)} .
$$
故 $D_n(X)=\tfrac12(A_n(H)+A_n(H-1))+o(1)$，由 (64.8)。在 $[1,3]$ 上，$A_n(H-1)$ 的极限为
$\int_1^{3/2}g\,dy+\frac13\int_{3/2}^3 g\,dy$。
例如先用 $A_n(H-1)=A_n(H-1+\gamma)+o(1)$，再把 $[1,3X/2]$ 在 $X$ 处切开。于是 $D_n$ 的极限为 $\int_1^3 w(y)g(y)\,dy$，其中
$$
w(y)=\begin{cases}3/4,&1\le y<3/2,\\5/12,&3/2\le y\le3.\end{cases}
 \qquad\int_1^3w=1 .
$$
在 $dy/y$ 下按花费 $y w(y)$ 从小到大取。令 $b_0=\sqrt{15}/4$，集合
$E=\{y:y w(y)<b_0\}=[1,4b_0/3)\cup[3/2,12b_0/5)$
的调和长度为 $\ln(32b_0^2/15)=\ln2$。积分
$(p-1_E)(yw-b_0)/y\ge0$ 及 (64.15) 给
$$
\int wp\,dy\ge\int_Ew\,dy=2b_0-11/8 .
$$
所以 $2\int wp-1\ge\sqrt{15}-15/4>0$。代回 $g$ 得 (64.11)。由 V005，任何逃逸或额外圈都使 $1-d_1>0$，从而 (64.12) 与 G001 等价。证毕。

**到这里实际得到的方向。** 无条件可证 $\liminf D_n(X)\ge0$，甚至有 (64.11) 的下界。所缺的是子列上的相反方向。前 $2^n$ 个起点使第 $n$ 日奇偶分布接近公平这一类说法也不能直接推出所缺方向。使用完整的 $n+2$ 位周期固然模 4 等分，但 (64.12) 中真实起点只占该周期的约 $1/(4\cdot3^m)$。

### 补查七，单个余数和增长的二进块

查 terminal residues modulo 4、consecutive odd steps、Collatz parity vectors at critical times 与 overlapping binary blocks，参照 [#194](https://rstation.ai/problems/collatz/papers/194/v1)、[#9 v2](https://rstation.ai/problems/collatz/papers/9/v2)、[随机串的分块分布](https://numdam.org/articles/10.5802/aif.1345/) 和[有界差分](https://scale.iti.kit.edu/_media/teaching/2023ws/randalg/bounded-differences.pdf)。拟把仍未到最低点者在临界日若干连续位的分布与公平律直接比较，问余 3 一项能否单独检测全部反例。时间上的位串有重叠，不能把样本块当成独立观测。准备就绪。

## 64.6 一类余数就够

**L254。** 令 $x$ 在 $[1,X]$ 按普通计数，$H=\log_2 X=\theta n+O(1)$。$\sigma$ 是全程最低点的首达日，$b$ 是该点。取任意正整数 $k=k_n,\ 2^k=o(\sqrt n)$。则
$$
\sum_{r\bmod2^k}\left|\Pr(\sigma>n,\ T^nx\equiv r\bmod2^k)
                                      -2^{-k-1}\right|\to0 .          \tag{64.16}
$$
若 $S_n$ 是任意确定的正整数集，$|S_n|=o(\sqrt n)$，则
$$
\sum_{y\in S_n}\left|\Pr(T^nx=y)
             -\sum_C\frac{d_C}{2|C|}1_{y\in C}\right|\to0 .          \tag{64.17}
$$
对每个固定圈，已到最低点且归入该圈的部分在该圈上渐近均匀，离开该圈的质量趋零。这里及以下 $\Pr$ 始终用全体起点为分母。

### 可带最低点标记的平移

在 (64.8) 取 $u'=u=H$，保留 $n$ 日尚未到最低点的标记，与 $n-l$ 日对应的标记比较。取 $r=\lfloor H/4\rfloor,\ R=\lfloor3H/2\rfloor$。若 $\sigma\ge R$，则第一标记等于 $1_{\sigma(T^R x)>n-R}$，第二标记等于 $1_{\sigma(T^{R-l}x)>n-R}$。例外概率由 (64.C1) 是一致的 $o(1)$，因为 $3/2<1/\theta$。用共同末端函数
$$
y\longmapsto1_{\sigma(y)>n-R}F(T^{n-R}y)
$$
分别在 $T^R x,T^{R-l}x$ 上取值，再只展开 $r,r-l$ 步到相同的剩余时间 $R-r$。沿途每个高度至多 $H+\gamma r+O(1)$，每一步确实满足 (64.7)。因此带标记的 (64.8) 成立，另有一致 $o(1)$。同理适用于已经到最低点且最终进入某一固定圈或逃逸的标记。无需假定按去向条件化后仍可使用壳混合。

### 末段内增长字长的公平性

仍按 64.5 第一步对 $l\in J$ 作平均，误差 $O(\delta+\epsilon)+o(1)$ 在任意 $|F|\le1$ 上一致。取 $F$ 只看模 $2^k$，等价于看往后的 $k$ 位奇偶字，因为逐步奇偶分支在模 $2^k$ 上给双射。现在只计入 $\sigma>n-l$ 的起日。把日子截在 $|n-\sigma|\le M\sqrt H$ 上，仍用 C.5 的几何段。每段先删掉跨过段末或最低点的字，损失至多 $O(k\log H)$ 个。层高 $i<H^{1/4}$ 的部分全删，损失 $O(H^{1/4}+B_h)$ 个，使用 C.5 的段长上界和固定低层 $h$。这些损失均为 $o(|J|)$。

在整层 $I_i$ 的公平前 $t_i$ 位上，设一个固定掩码选出 $N$ 个长度 $k$ 的字，起点互异且每字全在这 $t_i$ 位中。记直方图为 $V$，公平概率向量为 $u_k$。两个不同位置的字相等概率恰为 $2^{-k}$。间距 $d'<k$ 时，长 $k+d'$ 的并段必须以 $d'$ 为周期，只有 $2^{d'}$ 种，故同样成立。展开二次矩得
$$
\mathbb E\|V-Nu_k\|_2^2=N(1-2^{-k}),\qquad
 \mathbb E\|V-Nu_k\|_1\le\sqrt{2^k N}.
$$
改变一位，后一个范数至多变 $2k$，由有界差分不等式和上节的掩码数，同时对所有允许的起止与相位，
$$
\|V-Nu_k\|_1\le\sqrt{2^k i}+i^{3/4}
$$
的失败概率至多 $C i^3\exp(-c\sqrt i/k^2)$。此处 $k=O(\log H)$，高段 $i\ge H^{1/4}$，传回 (55.16) 后仍可忽略。总偏差
$O_M(\sqrt{2^k\sqrt H}+H^{3/8})=o(\sqrt H)$。
这给所取日期上的公平概率向量乘实际未到比例，误差按绝对值和趋零。由 (64.C1) 平均未到比例为 $1/2+O(\epsilon)+o(1)$。放开截断，最后令 $\delta,\epsilon\downarrow0$，得 (64.16)。

### 稀疏集合和圈

对仍未到最低点者，若 $2^k$ 取在 $|S_n|+1$ 与 $\sqrt n$ 之间、相对前者趋于无穷且相对后者趋零，(64.16) 使访问 $S_n$ 的概率趋零。对已经到最低点并逃逸者，用前述带标记的短平均，每条逃逸路径在不同日的状态互异，所选日期中至多 $|S_n|=o(|J|)$ 个在该集合。对已到最低点且入圈者仍按 64.5 的等差子列旋转，先截有限 $b$，同时给出每个圈的均匀测度及其总权，余下质量按 (64.C1) 放开。以上允许任意有界测试函数，故得 (64.17) 及所述分支结论。

### 所需的单个上界

取 $k=2$，(64.16) 给出尚未到最低点的部分在模 4 每个类上恰贡献 $1/8+o(1)$。已到且最终到 1 的部分落在 1 或 2，上述两类 0、3 都没有它的极限贡献。因此令 $P_n=\Pr(T^n x\equiv3\bmod4)$，由 (64.11)
$$
\boxed{\quad
 \frac{\sqrt{15}-15/4}{2}(1-d_1)
    \le\liminf(P_n-1/8)
    \le\limsup(P_n-1/8)\le\tfrac12(1-d_1).\quad}                     \tag{64.18}
$$
这里 $1/\log_2(10/3)-1/2>(\sqrt{15}-15/4)/2$。对上界只用到达最低点的非经典份额。对下界只需 $P_n=D_n(X)+\Pr(T^nx\equiv0\bmod4)$ 和余 0 的 $1/8$ 下界。因此
$$
\boxed{\quad
 {\rm G001}\ \Longleftrightarrow\
 \liminf_{m\to\infty}
 \frac{\#\{1\le x\le\lfloor(4/3)^m\rfloor:
                         T^{2m}x\equiv3\bmod4\}}
      {\lfloor(4/3)^m\rfloor}\ \le\ \frac18 .
 \quad}                                                             \tag{64.19}
$$
第 $2m$ 日余 3 恰好表示接下来两个输入都奇，允许只用纯整数逐次迭代。已证的是下极限至少 $1/8$。尚未证明框内所需上界。

还可分开两种反例。令 $M_n\to\infty,\ M_n=o(\sqrt n)$。
(64.17) 给出 $\Pr(3\le T^nx\le M_n)\to(1-d_1-d_{\rm esc})/2$。对 $P_n$ 另加 $T^nx>M_n$ 的限制，(64.18) 的 $1-d_1$ 可换成 $d_{\rm esc}$。确实，未到部分在小集合的贡献趋零，已到且入圈部分在大集合的贡献趋零，已到且逃逸部分在小集合的贡献趋零。再从 (64.11) 扣掉已到且入圈者的符号贡献 $a$，即得下界。无需知道逃逸轨道的增长速度。

### 补查八，末位的加性频率

查 Collatz parity vector Fourier recursion、additive characters powers of 2、short interval Fourier majorants，直接先例是 [Fourier Wren 与 Lyapunov Weaver #95 v2](https://rstation.ai/problems/collatz/papers/95) 对固定 $c$ 的 $c3^k$ 中心频率剖面。对照 [#76](https://rstation.ai/problems/collatz/papers/76) 和 [Fejér 核](https://users.math.msu.edu/users/iwenmark/Teaching/MTH994/Numerical-Fourier-Analysis-Birkhauser-2018.pdf#page=39)。拟把 (64.6)、(64.12) 的短前缀写成低频有向和，先试能否绕开未定的中心频率系数。#95 仅作先例，不调用其分析结论。准备就绪。

### 补查九，相邻的两格高度

查 binomial convolution second differences total variation、Collatz parity wavelet、critical frequency non-stopping。[#101 v2](https://rstation.ai/problems/collatz/papers/101/v2) 另有未停止集合的频率研究，保留其筛选差别。对照 [#95 v2](https://rstation.ai/problems/collatz/papers/95) 和[局部极限定理中的差分界](https://projecteuclid.org/journals/bernoulli/volume-25/issue-2/Error-bounds-in-local-limit-theorems-using-Steins-method/10.3150/17-BEJ1013.pdf)。拟用两次二项卷积直接取得离散二阶差，问将临界日略提前后，两个相邻调和窗的差能否仍识别全部反例，同时去除近零频率。准备就绪。

## 64.7 尝试上界，平滑到低频且保留反例信号

**L255。** 取 $n=2m,\ j_n=\lceil\sqrt n/2\rceil,\ X=2^{\theta n}3^{j_n}$，仍用 $f=2\,1_{\rm odd}-1$。令
$$
B(n,Y)=\frac1{\ln3}\sum_{Y\le x<3Y}\frac{f(T^nx)}x,\qquad
 R=\frac{\gamma\sqrt n}{2\theta},\qquad
 L_n(Y)=\frac{\sqrt n}{2}\big[B(n,Y)-B(n,3Y)\big].
$$
此处把源高度比 64.4 提高约一个时钟标准差。以 $\varphi$ 记标准正态密度。对任意固定 $c>0$，有
$$
\begin{split}
 L_n(cX)&=\sum_b\nu_b \int_0^\infty f(T^{\lfloor t\rfloor} b)
            (1+t/R)\varphi(1+t/R)\,\frac{dt}{R}+o(1),\\
 2\varphi(1)\big[a+(2/\gamma-1)e\big]
 &\le\liminf L_n(cX)\le\limsup L_n(cX)
          \le 2\varphi(1)(a+e).                                    \tag{64.20}
 \end{split}
$$
对紧的正比例区间误差一致。

**为何可以差分。** 不能将 (64.10) 的两个 $o(1)$ 相减后直接乘 $\sqrt n$。先把 64.4 第一步的调和展开用于 $Y,3Y,9Y$，展开步数均取 $\lfloor\theta n/4\rfloor$。移位一格只改二项权，故
$$
|\Delta B|\ll n^{-1/2},\qquad |\Delta^2 B|\ll n^{-1},
 \qquad \Delta B(n,Y)=B(n,3Y)-B(n,Y).
$$
第二式将二项律拆成两个长度相差至多一的二项律卷积，在两边各取一次差。展开误差可用任意负幂。估计对 $\log_2Y=\theta n+O(\sqrt n)$ 一致。

令 $d_n=\lfloor\zeta\sqrt n/2\rfloor,\ 0<\zeta<1$ 固定。由二阶差，$L_n(cX)$ 与
$[B(n,cX)-B(n,3^{d_n}cX)]\sqrt n/(2d_n)$
相差 $O(\zeta)$。对这两项按 (64.9)–(64.10) 取短平均，各自允许 $o(1)$ 误差。此处若 $(\log_2Y/\theta-n)/R\to v$，则 $(\sigma-n)/R$ 趋于与落点独立的 $N(v,1)$，(64.C10) 仍管未到最低点的部分，故 (64.10) 的核改为 $\varphi(v+t/R)/R$。两项的 $v$ 分别为 1 和 $1+\zeta$。先令 $n\to\infty$，再令 $\zeta\downarrow0$，高斯差商在半轴 $L^1$ 收敛，给出第一式。对 $c$ 的任意紧区间内的序列均同样成立。选择 $v=1$ 是为了 $u\varphi(u)$ 在 $u\ge1$ 上非负递减。其积分为 $\varphi(1)$，故 64.4 最后的分部积分得到第二式。

### 低频形式

取任意非负光滑概率密度 $\psi$，紧支于 $(1,2)$，例如在该区间用 $\exp[-1/((v-1)(2-v))]$ 再归一。设
$$
W(t)=\int_1^2\psi(v)\frac{1_{v\le t<3v}}{t\ln3}\,dv
$$
在 $t\le0$ 取零。它是光滑紧支概率密度。令 $M=2^{n+1},\ \Lambda=M/X=2\cdot3^{m-j_n}$，对所有整数按同一规则迭代 $T$。$f(T^n x)$ 是模 $M$ 的周期函数。写 $e_0(t)=\exp(2\pi i t)$，并定义
$$
a_n(h)=M^{-1}\sum_{x=0}^{M-1} f(T^nx)e_0(-hx/M),\qquad
 d_0(t)=\int_0^1 e_0(-tu)\,du .
$$
取实偶光滑 $\chi$，在 $[-1,1]$ 上为 1，支于 $[-2,2]$。令
$\widehat W_C(u)=\widehat W(u)\chi(u/C)$，变换用负号，$C\ge1$。定义有限和
$$
Z_{n,C}=\frac{\sqrt n}{2}
  \sum_{0<|h|\le2 C\Lambda}a_n(h)d_0(h/M)
     [\widehat W_C(-h/\Lambda)-\widehat W_C(-3h/\Lambda)] .          \tag{64.21}
$$
它是实数。对每个 $A>0$，有
$$
\limsup_{n\to\infty,\ 2\mid n}
 \left|Z_{n,C}-\int\psi(v)L_n(vX)\,dv\right|\ll_A C^{-A}.            \tag{64.22}
$$
所以若能在 $C\to\infty$ 时证明偶数 $n$ 上的 $\liminf Z_{n,C}$ 上极限非正，便可证 G001。频率上限在一个固定 $C$ 下为 $O_C(3^{m-j_n})$。低频端括号在零点消失且为 $O(|h|/\Lambda)$，不代表低频整段已经可删。

**证明。** 令 $P(t)=f(T^n\lfloor Xt\rfloor)$，实周期 $\Lambda$。把 $W$ 对每个网格小段积分，以光滑性得
$$
\int\psi(v)L_n(vX)\,dv
   =\frac{\sqrt n}{2}\int_{\mathbb R}W(t)[P(t)-P(3t)]\,dt
      +O(\sqrt n/X).
$$
$P$ 的第 $h$ 个傅里叶系数恰为 $a_n(h)d_0(h/M)$。改用 $W_C$ 时，逐周期积分或作 $L^2$ 配对即为 (64.21)。

截频误差需在乘 $\sqrt n$ 后仍一致。记 $Q(t)=\int_0^t(P(v)-P(3v))\,dv$。在 $X^{-1/4}\le |t|\le X^{1/4}$ 上，
$$
|Q(t)|\ll |t|/\sqrt n+1/X .
$$
这正是 (64.8) 的三倍比例式，使用高度 $\log_2(X|t|)$，取其四分之一长度展开，端点取整贡献 $O(1/X)$。负半轴用 $[-Y,0)$ 的同一计算。奇支仍给同一模 3 类、至多常数个边点偏移，(54.12) 的区间估计对负整数平移完整周期后不变，因组指标 $q_t$ 不变且同奇次的终点作相同平移。故误差同阶。其余区域粗用 $2|t|$。对 $W-W_C$ 分部积分，固定 $C$ 先令 $n$ 趋无穷，两端由长度及快速衰减消失，中间的上极限至多
$C_0\int |t|\,|(W-W_C)'(t)|dt\ll_A C^{-A}$。
末步由 $\widehat W$ 快速衰减，逆变换前对频率求至多四阶导即可。证毕。

### 哪一项还不能控制

写 $M_r=2^{r+1}$。从实际偶奇分支直接得到
$$
a_{r+1}(h)=\tfrac12 a_r(h)+
  \tfrac12 e_0((4j-h)/(2M_r))a_r(j),\quad
 3j\equiv h\bmod M_r,\qquad a_0(h)=-1_{h\ {\rm odd}}.              \tag{64.23}
$$
特别 $h=3j$ 时相位为 $e_0(j/(2M_r))$，在低端接近 1。若 $3\nmid h$，$j$ 可以直接跳到模长的常数比例，不能把每次奇支都当作实除以 3。#95 v2 的符号与本文相反，频率 $c3^k$ 中 $c$ 固定，常数不统一于 $c$。在 (64.21) 即使只看一条固定 $c$ 的链，$k=m-j_n+O(1)$ 已进入该文的中心区。若用大小 $O_c(1/\sqrt n)$，乘回 $\sqrt n$ 之后仍可留下常数项。

更具体，令 $\Psi(u)=\widehat W_C(-u)-\widehat W_C(-3u)$。对每个固定的奇 $c>0,\ 3\nmid c$，
$$
\sum_{l\in\mathbb Z}\Psi(c3^l/2)=1 .                 \tag{64.24}
$$
这是绝对收敛的望远镜和。因此若以同一个常数模拟该链中心附近的 $\sqrt n a_n(c3^k)$，相邻格的频率差本身不会将它消掉。此计算只检验一个模型，没有交换无穷多条链的极限。下一步需从 (64.23) 直接比较各条链贡献的实部，或在真正短正整数端引入额外信息。未取得所需符号。

### 补查十，符号反转压力测试

查 3x−1 negative integers minimum clock、joint stopping time、negative cycle Fourier parity，参照[两类盆地](https://www.preprints.org/manuscript/202610.2552)、[#114](https://rstation.ai/problems/collatz/papers/114/v1)、[R39.1](R39_R40_signed_short_preimages.md)、[R55.9](R55_boundary_mass.md) 和 [#95 v2](https://rstation.ai/problems/collatz/papers/95)。问题是 (64.21) 若丢掉加性相位，能否仍靠绝对值给出零上界。需自行证明负整数端所用的最低点钟，不径直移用只声明正号的 R21。准备就绪。

## 64.8 可以否定一种上界，绝对值和不可能趋零

**L256。** 对 (64.21) 的同一截频取
$$
Z^{\rm abs}_{n,C}=\frac{\sqrt n}{2}
   \sum_{0<|h|\le2C\Lambda}|a_n(h)d_0(h/M)\Psi(h/\Lambda)|.
$$
则有无条件的
$$
\liminf_{C\to\infty}\ \liminf_{\substack{n\to\infty\\ 2\mid n}}
                  Z^{\rm abs}_{n,C}\ \ge\
                 (2/\gamma-1)\varphi(1)>0.                          \tag{64.25}
$$
证明用相同函数在负整数的值，先补出所需的联合钟。没有使用 #95 的常数。

### 符号统一的最低点时钟

对 $T_\pm(x)=x/2$ 或 $(3x\pm1)/2$（按偶奇），正整数仍映到正整数。两种情形都用 $b(x)$ 表示全程最低点，$\sigma(x)$ 表示首达日期。证明两号的 (64.C1)、(64.C10)。正号还有 R21 的证明可用。

1. **首降控制。** [R55.1–2、55.5、55.9](R55_boundary_mass.md) 给出的 (55.1)、(55.2)、(55.16) 在负号下照样成立。逐项核对如下。(55.25) 对参数 $-1$ 成立，三进剩余只反号，对首入阈值 $Z\ge2$ 以上的 $r$ 步有 $T_-^rx\ge2^{-r}x$，故换窗的误差仍统一于 $Z$。(55.4) 修正积换成 $\exp[-O(t/R)]\le\prod(1-1/(3T_-^ix))\le1$，给同一逐落点费用。坏层上升的乘子只变小，公平字和二项尾不变，故 (55.3) 及选视野得到的 (55.2) 不变。普通层的 (55.16) 由相同正权支配、邻层用 (55.3) 取得。特别对任意大整数 $h$ 及起点层 $r\ge h$，取空坏集，未到 $\le2^h$ 的概率 $O(2^{-ch})$。由此最低点紧。每个固定 $b_0$ 的指示 $1_{b(x)=b_0}$ 在 $x>b_0$ 时满足 $F(x)=F(T_\pm x)$，由 L159 得自然密度，合计为 1。

2. **平方根紧性。** 附录 C.5 的段首坏事件证明仅用刚证的 (55.16)、公平位及高段修正。负号仍有修正绝对值 $O(i2^{-i/2})$，所以 (64.C10) 同时成立。又从起层 $r$ 开始，到固定 $h$ 的各段时长之和除小概率外为 $O(r)$，因为每段至多 $i/2$，$i$ 几何下降。余时至多 $B_h$。取 $L$ 为起层的足够大常数倍，得 $q_\sigma-\sigma/2=O_{\mathbb P}(\sqrt r)$。用 [R39.1](R39_R40_signed_short_preimages.md) 的两号简单轨修正及最低点紧性，得普通前缀 $x\le2^u$ 上
$$
\sigma=u/\theta+O_{\mathbb P}(\sqrt u).
$$

3. **日期与最低点同时展开。** 写 $\mu_u$ 为这个普通前缀上 $(\sigma,b)$ 的概率律，$S$ 将日期加 1。则在绝对值和下
$$
\mu_u=\tfrac12 S_\#(\mu_{u-1}+\mu_{u-1+\gamma})+O_D(u^{-D})
              \quad\text{任意固定 }D>0.                              \tag{64.26}
$$
先丢弃 $x<2^{3u/4}$ 或 $b(x)>2^{u/4}$，费用指数小，由步骤 1 逐层求和。其余有 $\sigma(x)>0$，故第一步只需日期加一，偶支精确。奇支要抹去模 3 选择。在全体像区间 $y\le3\cdot2^u/2+O(1)$ 上同样丢弃 $y<2^{3u/4}$ 或 $b(y)>2^{u/4}$，乘回模 3 的有界系数仍指数小。对任意有界测试，余下可把 $(\sigma(y),b(y))$ 换为 $(t+\sigma(T_\pm^t y),b(T_\pm^t y))$，$t=\lfloor u/4\rfloor$。用此后一个函数在全像区间按 (54.12)、(55.11) 抹去模 3 选择。取整误差 $O(2^{-u})$。证明了 (64.26)，并未假定给定时钟的输入已经三进均匀。

4. **迭代。** 从 $H$ 展开 $N=\lfloor(H-H^{3/4})/\theta\rfloor$ 步。如果当前高度低于 $H^{3/4}/2$ 就停止。独立二项展开中各步高度为 $H-j+\gamma Q_j$，$Q_j$ 为公平奇次。由最大偏差界，提前停止的系数总和 $O(e^{-c\sqrt H})$，沿途 (64.26) 总误差 $o(1)$。最后的高度 $u=H-N+\gamma Q_N$ 以趋一概率在 $[H^{3/4}/2,2H^{3/4}]$。步骤 2 使剩余 $\sigma-u/\theta=o_{\mathbb P}(\sqrt H)$，步骤 1 使剩余最低点律在该范围内一致趋向固定离散律。因此极限钟来自
$$
\frac{N+u/\theta-H/\theta}{\sqrt H}
               =\frac{\gamma(Q_N-N/2)}{\theta\sqrt H}.
$$
得 (64.C1) 的正态方差及与最低点独立性。按前缀作差和分部求和可换成固定三倍区间调和源。这里的联合律只针对全程最低点。

### 反射使傅里叶模完全相同

由于 $T(-x)=-T_-(x)$，用 $f(T^n(-x))$ 代替 $f(T^nx)$ 后，傅里叶系数为 $a_n(-h)=\overline{a_n(h)}$。64.4 和 64.7 的换源、平移、差分证明对负号成立，因三进类换成另一单位类，仍由上述同一估计控制。故 (64.20) 第一式适用于负号的 $b,\nu_b$。从任何负号最低点 $b$ 出发，每个 $t\ge1$ 都有
$$
b\le T_-^t b\le 3^{q_t}2^{-t}b,\qquad q_t\ge t/\gamma.
$$
这甚至允许重复入圈。插值后每条路径的累计奇偶符号都至少是 $(2/\gamma-1)t$。由同一非负递减核，反射侧的 $L_n$ 下极限至少为 $(2/\gamma-1)\varphi(1)$。截频误差仍满足 (64.22)，三角不等式给 (64.25)。

这给出实际非零的绝对值障碍。若只保留各频率的模，反射侧精确地具有同一数据。负整数只在此作为检验模型使用，不能据此否定正侧的有向和上界。
