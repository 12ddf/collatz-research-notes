# R67 实三整数取样的下界

> R68 补记。上轮检索漏认了直接先例。[Weaver 讨论 23](https://rstation.ai/r/collatz/posts/23)、[#15 v2](https://rstation.ai/problems/collatz/papers/15/v2)、[#174 v1](https://rstation.ai/problems/collatz/papers/174/v1) 已有非最小赋值超对数下界及更强的定量结论。[#176 v1 §5](https://rstation.ai/problems/collatz/papers/176) 已有偏置三进二次矩的逃逸判别、首段屏障分析以及同一验证条件下更小的数值上界。下文保留本地证明与原始计算，不将重合部分视作首创。详见 [R68 开工检查](R68_sparse_growth.md) 与 [全图](../ROUTE_REVIEW_R68.md)。

## 接续卡

2026-12-24 上海。[全图](../ROUTE_REVIEW_R67.md) · [右窗](R67_diagonal.md) · [稀日期](R67_cells.md) · [整数运算](../../runs/R67_integer_trace.md) · [F-54](../FAILURE_ARCHIVE.md)。

优先读 **§67.9–12**，只需 §67.3 的 $S,e,\mathcal O$ 记号及 R39.1。§67.11 的 (67.18) 用子空间定理限制任意固定个多除 2 位置，(67.21) 已排去最大增长边缘。未证明 (67.17) 在其余日期趋零。它只判逃逸，另须排非经典周期。§67.1–4 接 R66 频率路线，§67.5–8 是独立可算的余量界，(67.12) 单列外部条件。工作证明，未独立复核。

## 文献开工检查

2026-12-24 上海。已回读 [状态](../../../open/README.md) · [L267–275](../../03_CLAIMS.md) · [接续卡](R66_positive_parity.md) · [F-53](../FAILURE_ARCHIVE.md) · [T005](../../tasks/T005_effective_mass.md)。临界奇偶、逆层形状及实部检验均未见正侧所需的符号上界。先攻 [R66 附录 F (66.F9)](R66_freq.md)，保留原映射 $T(2x)=x,\ T(2x+1)=3x+2$，到 1 仍继续。实三联合级数、核和深度按 (66.F6)。令 $D\to\infty,\ n=3D$。目标为
$$
\limsup_D \frac1D\sum_{d=1}^D M_{d,3D}\ \ge 1 .
$$
固定整数的格点取样，不能先平均过三进平移。考查单个深度的下界或跨深度的和。另核对 (66.22) 阈值带能否直接保留真实供给、(65.A2) 是否有不通过全密度的估计。

**直接与等价名称。** 查 Collatz integer trace、real ternary diagonal law、average valuation、Fourier one sided、Syracuse stationary。重看 [#353 v1 C1353](https://rstation.ai/problems/collatz/papers/353) 对频率链反演及单层奇步回读的原式，[#9](https://rstation.ai/problems/collatz/papers/9) 的三进正则性和 [#19](https://rstation.ai/problems/collatz/papers/19) 的实三联合投影与整数纤维。限制在越来越薄的实三对角处，不能直接借用典型三进整数的结论。

**邻域。** 查 self affine perpetuity stationary measure periodic sampling、one sided Tauberian lower bounds nonnegative coefficients、Markov renewal。[环面上的随机游走](https://www.math.tau.ac.il/~barakw/papers/DGW2.pdf) 的典型轨道与[维纳–池原型定理](https://www.sciencedirect.com/science/article/pii/S0723086924000379) 所需的边界条件均不能从正权本身得到。保留确切的整数条件和对角，不作独立替换。

**近期 AI、Lean 与修订。** 查 2026 December Collatz Lean inverse positivity、Plasma AI、rStation stationary。[Valbuena 对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 的前驱正性及盆地声明沿原范围。[Plasma AI 稿件入口](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/main.tex) 有修正恢复，分章仍未能读取。#434、435、#353 完整附件未获。本轮先用 L260、L263、L272–273 的工作输入，不以新增平台稿作前件，不判断首创。准备就绪。

### 补查一，点值、全局尾部与取样权

要把 (66.F6) 中的 $\pi$ 写成逐点取样，需在所有实数控制 (66.F1) 解除日期截断的极限，并检验正整数权的总量与尾部。检索 Collatz real perpetuity C1334 stationary law bounded density quadratic tail、density nonarithmetic renewal、implicit renewal。[#353 C1353 的 (1)、(3) 与其后 smoothing 段](https://rstation.ai/problems/collatz/papers/353) 已含奇整数权和引用的二次尾界，#334 题名另有所指。未获 C1334 原文。[#429](https://rstation.ai/problems/collatz/papers/429) 的前驱密度尾与这里实密度的尾是不同对象。[Kevei 的 Kesten–Goldie 定理说明](https://mediatum.ub.tum.de/doc/1290427/1290427.pdf) 提供积分尾背景，点值须另证。下面独立从 L260、L263、L272 出发，特别检查二进有限展开点。准备就绪。

## 67.1 解除日期截断

用 [R66 附录 F](R66_freq.md) 的 $L_{q,t}$、$h_q^u$、$f$ 及 (66.F2)。所有函数在非正轴延零，使用指定点值。设 $u$ 为光滑紧支于 $(0,\infty)$ 的概率密度，
$$
Lu(y)=\tfrac13\sum_{s\ge1}u((2^s y-1)/3),\qquad H_q=L^q u=\sum_{t\ge q} L_{q,t}u.
$$
后式按非负项直接展开。我们证明
$$
\boxed{\ \|H_q-f\|_\infty\ll_u e^{-c\log^2(2+q)},\qquad f=Lf\ \text{逐点}.\ } \tag{67.1}
$$
$f$ 有界，趋于正无穷远时趋零，除可能在二进有限展开点外处处连续。这里的一致收敛专指未截断的 $H_q$。

**步骤 1，实际能贡献的日期数。** 固定 $M>0$。一个字若有
$$
y=\sum_{i=1}^q3^{i-1}2^{-s_i}+3^q 2^{-s_q}x,\qquad
 0\le x\le M,\quad 0=s_0<s_1<\cdots<s_q=t ,
$$
则对每个 $i$，减去前 $i-1$ 项的余数在
$[2^{-s_i},2^{b-s_i})$，可取同一个正整数 $b=O_M(1+q)$，因几何和的粗界 $(1+M)3^q$ 足够。取 $y$ 的二进展开，二义时用终止版。若 $s_i-s_{i-1}>b$，因已减去部分是 $2^{-s_{i-1}}$ 的整倍数，小数位 $s_{i-1}+1,\ldots,s_i-b$ 全零，而最后 $b$ 位内至少有一个 1。短间隔本身只有至多 $b$ 位。故前 $t$ 位共至多 $qb$ 个 1，且 $t$ 在 0 或某个前 $qb$ 个 1 的位置往后 $qb$ 位以内（取最后一次长间隔）。因此对每个 $y$ 至多有 $(1+qb)^2$ 个候选日期，独立于 $y$ 的分母或无限零串长度。这里不要求日期的最大值一致有界。

**步骤 2，求和与一致极限。** 每个日期中的 $B=2^t\sum_i3^{i-1}2^{-s_i}$ 互异，故 $L_{q,t}$ 取样点在间距 $3^{-q}$ 的格上。由步骤 1，(66.F2) 对紧支于 $[0,M]$ 的零积分有界变差函数可对所有日期取绝对值后求和，损失至多多项式。又 $\|H_q\|_\infty\ll_u (1+q)^4$，由单日格点数直接得。

令 $m=3q+C_u$，常数选得使
$$
Lu-u=v_m-2^{-m}u+w_m,\qquad
 w_m=\sum_{s>m} L_{1,s}u,\qquad \int v_m=0 .
$$
$v_m$ 一致紧支，变差与一范数之和 $O_u(1+q)$。$w_m$ 支于 $[0,3^{-q}/2]$，且一致有界，因为非零项须 $1\le 2^s y\le1+3\sup\operatorname{supp}u$。每个日期至多一个格点落入该短区间，故 $\|L^q w_m\|_\infty\ll_u(1+q)^4 3^{-q}$。三项合并，$\|H_{q+1}-H_q\|_\infty\ll_u e^{-c\log^2(2+q)}$。缩小 $c$ 可保留同形尾和界。得到一致有界极限 $F$。各 $H_q$ 向右有界支撑，故 $F(y)\to0$ 当 $y\to\infty$。

**步骤 3，辨认点值。** 对固定 $q$，若 $y>0$ 非二进有限展开点，则邻域内所有日期一致有界。否则选趋于该点且末日期无界的字，子列上第一次发散日期前的各日期均固定，剩余实和趋零，迫使 $y$ 为有限和。故 $H_q$ 在这样的 $y$ 连续，一致极限亦然。

还须核对 $F=f$ 在每一点成立。固定 $y>0$，日期 $t>q^3$ 时存在间隔 $s_{i+1}-s_i>q^2$，$0\le i<q$。对大 $q$ 有
$$
0<y-\sum_{j\le i}3^{j-1}2^{-s_j}<2^{-s_i}.
$$
每个 $s_i$ 至多对应一个这样的前缀，因为右侧步长格上只有一个可能的前缀值，又有 $B$ 互异。$i\ge1$ 时将余量看成 $3^i 2^{-s_i}x'$，其中 $0<x'<1$，步骤 1 对前缀给出 $O((1+i)^4)$ 个候选日期。对每个固定 $i$，日期集合有限，余量严格正，故当 $q\to\infty$ 时无法再满足余量上界 $O_u(3^q2^{-s_i-q^2})$。$i=0$ 同理。每一前缀的全部续字按步骤 2 至多贡献 $3^{-i}\sup_j\|H_j\|_\infty$。用 $\sum_i(1+i)^4 3^{-i}<\infty$ 得 $H_q(y)-h_q^u(y)\to0$。这辨认了 (66.F1) 的指定版本，含全部例外点。

**步骤 4，逐点方程。** 向右支撑上端 $H_q$ 至多为 $(3/2)^q(1+\sup\operatorname{supp}u)$。对固定 $y>0$，$LH_q(y)$ 只需 $s\le m_q=C_y+2q$，在该范围换 $H_q$ 为 $F$ 的总误差趋零。取极限即 $LF(y)=F(y)$。又由 L272，$F=f=p$ 几乎处处且 $f$ 在正紧区间有严格正下界。证毕。

**整数点的补强。** 步骤 3 排除的坐标实际只能是 0 或一个非空前缀。非空前缀分子 $B$ 为奇数，既约分母为 $2^t\ge2$。所以在 $\mathbb Z[1/3]$ 的每个正点，特别在每个正整数，$f$ 都连续。还有一致估计
$$
\sup_{a\in\mathbb N_{>0},\ |z|\le 2^{-L}}
      |f(a+z)-f(a)|\ \ll e^{-c\log^2(2+L)}.                         \tag{67.1a}
$$
取 $q=\lfloor L^{1/3}\rfloor$。若 $s_{i-1}< L-1$，则前缀与 $a$ 至少差 $2^{-s_{i-1}}$，包括空前缀。因此步骤 1 中各间隔至多 $b+1$，归纳得 $t\le q(b+1)<L/2$ 对大 $L$ 成立。逐日对 $u$ 用导数上界和每点 $O_u(3^q)$ 个格点，$H_q$ 的变动至多 $O_u(L2^{-L/2})$。再用 (67.1)。

### 补查二，点态精确常数

对上面的 $f$ 求 $y\to\infty$ 时 $y^2 f(y)$ 的逐点极限。查 nonlattice key renewal theorem ladder heights overshoot。用[关键更新定理 Theorem 1.8](https://parimal.ece.iisc.ac.in/courses/spqt/2022/lecture-12.pdf) 的有限均值、非格、直接黎曼可积版本。为免对不连续的 $f$ 假设高阶平滑，以下先对有限次下降记录的截尾律应用，再证极限避开所有例外点。准备就绪。

## 67.2 点态二次尾与常数

令 $C_*=(\ln(27/16))^{-1}$。有
$$
\boxed{\quad \lim_{y\to\infty} y^2 f(y)=C_*,\qquad
             f(y)\asymp (1+y)^{-2}\quad (y>0).\quad}               \tag{67.2}
$$

**步骤 1，改权并精确停时。** 令独立的 $s_i\ge1$ 服从 $p_s=3\cdot4^{-s}$。从 $Z_0=Y_0=y>1$ 起，置 $a_s=2^s/3$，
$$
Z_i=a_{s_i}Z_{i-1},\qquad Y_i=a_{s_i}Y_{i-1}-1/3,\qquad
 \tau=\min\{i\ge1:Z_i\le B\},\qquad
 \sigma=\min\{i\ge1:Y_i/Z_i\le1/2\},
$$
其中 $y>B>\max(4,2\sup\operatorname{supp}u)$。本节 $Z_i$ 为正实数，与联合律的 $Z$ 区分。因 $\mathbb E\ln a_s=(4/3)\ln2-\ln3<0$，$\tau$ 有限几乎必然。设 $\rho=\tau\wedge\sigma$。比值满足
$$
Y_i/Z_i=1-\tfrac13\sum_{j=1}^i 1/Z_j .
$$
对 $1\le i\le \rho$，$Z_i>2B/3,\ Y_i/Z_i>1/2-1/(2B)>1/4$。由 $p_s a_s^2=1/3$，$Z_i^2 f(Y_i)$ 为非负鞅。以下先给出有界停时所需的一致主控，不能单用非负性断言期望不丢失。

**步骤 2，先证上界。** 有常数 $K$ 使 $\sup_{q,y>0}y^2 H_q(y)\le K$。取 $g(y)=(y+3)^{-2}$ 于正半轴，余处为零。对大 $y$ 有
$$
Lg(y)=3\sum_{s\ge1}(2^s y+8)^{-2}
       =y^{-2}-\tfrac{48}7 y^{-3}+O(y^{-4})<g(y).
$$
展开余项一致可和。由 §67.1 的一致有界性，小 $y$ 上所有 $H_q$ 均受固定倍的 $g$ 控制，$H_0=u$ 也满足全局控制，所以大 $y$ 上按 $q$ 归纳即得。传至 $f$，上述鞅停在 $\rho$ 后一致有界于 $16K$，从而
$$
y^2 f(y)=\mathbb E[Z_\rho^2 f(Y_\rho)].           \tag{67.3}
$$
若仅用 $\tau$，上述有界性论证不能控制 $Y/Z$ 过小的路径。

**步骤 3，下降记录。** 在 $\ln(Z_i/y)$ 每次创新低时分段。各段独立同分布，记一段的下降量为 $H$，长度为 $N$，仿射常数为 $D$，即在此段 $Y_{\rm end}=e^{-H}Y_{\rm start}-D$。于是
$$
0<H\le h=\ln(3/2),\quad 0<D\le N/3,\quad \mathbb E N<\infty .
$$
段内每次减去的 $1/3$ 到段尾被乘上至多 1，给出第二式。取充分小 $\lambda>0$，$\mathbb E a_s^\lambda<1$，以指数矩界首段尚未下降的概率即可。$H$ 含正概率的 $\ln(3/2)$ 和 $\ln(9/8)$，分别来自 $s=(1),(2,1)$，比值无理，故非算术。置 $\mu=\mathbb EH$，$b=\ln(y/B)>0$，$T_j=\sum_{i=1}^jH_i$，$T_0=0$，$J=\min\{j:T_j\ge b\}$。则
$$
O=T_J-b,\quad Z_\tau=Be^{-O},\qquad
 Q=Z_\tau-Y_\tau=\sum_{r=0}^{J-1}D_{J-r}\exp[-(T_J-T_{J-r})].
$$
更新测度 $U=\sum_{j\ge0}\mathcal L(T_j)$ 在任意长 $h$ 的闭区间上质量一致有界。按首次进入分解后只需 $U([0,h])<\infty$，后者可用 $\mathbb E e^{-H}<1$。固定末尾 $r+1$ 段，条件 $T_{J-1}<b\le T_J$ 限制这些段之前的更新点在一个长度 $H_J\le h$ 的区间。对起始段号求和，再对这 $r+1$ 段平均，得第 $r$ 项期望 $\ll (\mathbb E D)(\mathbb E e^{-H})^r$，缺项置零。于是 $\mathbb EQ\ll1$，且截在末 $m$ 段的余项在一阶均值上一致趋零。特别
$$
\Pr(\sigma\le\tau)=\Pr(Q\ge Z_\tau/2)\ll B^{-1}.
$$

**步骤 4，固定 $B$ 的极限。** 当 $b\to\infty$，按从末到初的顺序，末 $m$ 段与 $O$ 的联合极限是以下概率律。先抽 $m$ 个独立段 $(H'_r,D'_r)_{0\le r<m}$，按 $H'_0/\mu$ 加权，再给 $O'$ 取 $[0,H'_0]$ 上的均匀分布。事实上固定这 $m$ 段，更新点 $t$ 需使 $0\le t+\sum_{r<m}H'_r-b<H'_0$。对有界连续测试，关于 $b-t$ 的函数有紧支、分段连续，上述关键更新定理给出这一段积分除以 $\mu$，区间一致界允许再平均。固定 $m$ 时 $b>mh$ 已保证段数足够。结合步骤 3 的余项界即得
$$
(O,Q)\ \Rightarrow\
 \left(O',\ Q'=\sum_{r\ge0}D'_r e^{-\sum_{i<r}H'_i}\right)
$$
用同一加权的无穷段律。给定整个段序列，$Q'$ 固定，$O'$ 有连续分布。故 $Be^{-O'}-Q'$ 避开 $f$ 的所有可能不连续点，$Q'=Be^{-O'}/2$ 亦为零概率。

在 (67.3) 中去掉 $\sigma\le\tau$ 的贡献仅损失 $O(K/B)$。余下恰为
$$
\mathbb E\!\left[B^2e^{-2O} f(Be^{-O}-Q)\,1_{\{Q<Be^{-O}/2\}}\right].
$$
对固定 $B$ 这个期望有极限，由有界性和刚证的连续点性质。于是 $y^2 f(y)$ 在无穷远的上、下极限相差 $O(K/B)$。令 $B\to\infty$，得存在性。

**步骤 5，辨认常数。** 记极限为 $C$。实级数 $R$ 满足 $R\overset{\rm law}=A R'+I$，$R'$ 为独立副本，$(A,I)=(1/2,0),(3/2,1/2)$ 各半。对 $0<s<1$ 由上界知矩有限，
$$
(1-\mathbb EA^s)\mathbb ER^s
     =\mathbb E[(AR'+I)^s-(AR')^s]\ \longrightarrow\ 1/4 .
$$
右端差值受 $I^s\le1$ 控制。左边 $(1-s)\mathbb ER^s\to C$ 由尾积分的密度比较直接给出，而 $(1-\mathbb EA^s)/(1-s)\to (3/4)\ln3-\ln2$。故 $C=C_*$。由 L272 的紧区间下界及 $f(y)=f(2y)$ 对 $0<y<1/2$（从 $Lf=f$ 抽首项）得全局双侧界。证毕。

## 67.3 网格权的精确式

沿用 [R65 §65.3](R65_critical_sign.md) 与 (66.F6–9)。$\mathcal O$ 为正奇数，$\operatorname{odd}(a)$ 为去掉全部 2 因子的奇核。对 $x\in\mathcal O$，置 $e(x)=\nu_2(3x+1)$，$Sx=(3x+1)/2^{e(x)}$。则
$$
\boxed{\quad \pi(a)=\tfrac23 f((2a-1)/3),\qquad
 (\operatorname{odd}_\#\pi)(x)=2f(x),\qquad
 \sum_{x\in\mathcal O} f(x)=1/2.\quad}                             \tag{67.4}
$$
**证明。** R65 的 $\pi/2$ 为网格 $3^{-k}\mathbb N_{>0}$ 上先取奇输入、再按 $J_k$ 推前的极限。将每个格点 $z$ 的质量 $\alpha_k(z)$ 换成 $3^{-k}u(z)$，全体格点的绝对误差和至多 $\|p-u\|_1+3^{-k}\operatorname{Var}(u)$。固定 $a$，其奇前驱为 $y=(2a-1)/3$。如 (66.F4) 倒读，此次是双射。对 $k\ge2$，到 $a$ 的第 $k$ 个奇输入以前，起点奇，恰有 $k-1$ 个奇输入，最后抵达 $y$。任一这样的字又因从 $y$ 反推到 $3^{-k}\mathbb Z$ 后各步的奇偶由模 2 确定而确实实现。来源由首次输入和终止奇次唯一，故换权后该点的质量恰为 $H_{k-1}(y)/3$。先令 $k\to\infty$，再用光滑正轴紧支概率密度在一范数下逼近 $p$，得首式。对 $a=2^j x$ 求和，由 (67.1) 得第二式。总质量给第三式。

因此 $\pi(a)\sim3C_*/(2a^2)$，且
$$
2\sum_{x\in\mathcal O,\ x>X}f(x)\sim C_*/X .
$$
注意这里的权按取样点大小衰减，和前驱的自然密度是两种量。按 $v_d(a)=e(S^{d-1}\operatorname{odd}(a))$，(66.F6) 可在同一总误差下用
$\sum_{x\in\mathcal O} f(x)e(S^{d-1}x)$ 代替 $M_{d,n}$。

### 补查三，从窗口回到平均下界

保留 [附录 F](R67_diagonal.md) 的单侧偏移，检验有限已知区间 $[1,B)\subset G$ 能把 (66.F9) 的未知余量压到什么量级，特别要求起点之后的每个输入仍在区间外。查 Terras stopping time parity vectors、Collatz power saving witnesses、finite exception budget、ballot theorem positive walk。[#345](https://rstation.ai/problems/collatz/papers/345) 处理定向蕴含，[#223](https://rstation.ai/problems/collatz/papers/223) 有双边带首次离开，[#226](https://rstation.ai/problems/collatz/papers/226) 为特定斜率下的区间段界。[Caravenna](https://arxiv.org/abs/math/0406182) 为正向随机游走局部极限的邻近结果。以下只对前 $\lfloor\log_2 B\rfloor$ 日用模 2 字，手证所需单侧计数。[Barina 项目](https://pcbarina.fit.vutbr.cz/) 查询时自报已验证至超过 $2^{71}$，本轮有限算例单列条件，不把网页记录当作已经独立复核的输入。准备就绪。

### 补查四，改尾律与相对窗口

[#426 Lemma 1.2](https://rstation.ai/problems/collatz/papers/426) 已给无平移系数存活的 $n^{-3/2}\rho^n$ 阶。这里需随起点区间变化的下障碍及倒平方加总。另查 Collatz C1353 terminal real seed、Stieltjes transform、weighted integer orbit、Syracuse Dirichlet pressure。对照 [#353 (3)](https://rstation.ai/problems/collatz/papers/353) 的尾密度替换位置和 [Tao 的 Syracuse 随机级数](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1008CC2DF91AF87F66D190C5E01C907F/S2050508622000087a.pdf)。允许保留同一字，仅将第 $d$ 个 1 后的独立实尾换成可积的显式概率律，同时令窗口宽度与被测整数成比例。检验能否对此新量得到所有深度同时成立的上界及严格单调性。它不再是平稳实边际。准备就绪。

## 67.4 平均值离 1 多远

设 $\gamma=\log_2 3,\quad m=\sum_{x\in\mathcal O\setminus G} f(x)$，
$\mathcal M_D=D^{-1}\sum_{d=1}^D M_{d,3D}$。[附录 F (67.F3)](R67_diagonal.md) 给出 $m$ 的非负窗口公式，固定右偏移版单独读出逃逸。下面把两个检验连起来。若已知 $[1,B)\subset G,\ B\ge3$，则
$$
\boxed{\
 (2-\log_2(3+1/B))m
 \le\liminf_D(1-\mathcal M_D)\le
 \limsup_D(1-\mathcal M_D)\le m .\ }                               \tag{67.5}
$$
无额外已知范围时可取 $B=3$。对 $x\in G$ 平均奇间距趋 2；对其他奇数，前 $D$ 段间距和在 $D$ 和 $D\log_2(3+1/B)+\log_2 x$ 之间，因每个奇输入都至少 $B$，末点至少 1。由 (67.2)、(67.4) 及 (66.F6) 得证。不要求逃逸轨存在指数增长率。

还有一个分解。令 $E$ 为逃逸集，$x_i=S^ix$。对每个非经典周期盆地中的 $x$，记 $\lambda_x$ 为该周期上 $\log_2(1+1/(3y))$ 的平均。由 R39.1 的简单轨乘积与各周期上的有限平均，
$$
1-\mathcal M_D=(2-\gamma)m
 -\sum_{x\in\mathcal O\setminus(G\cup E)} f(x)\lambda_x
 +\sum_{x\in E} f(x)\frac{\log_2 x_D}{D}+o(1).
$$
这由间距总和的乘积式逐点取极限，留住逃逸终点项即可，$\log_2 x_D\le\log_2(x+1)+D\log_2(3/2)$。周期作负修正，逃逸末点作正修正，两者均无法消去 (67.5) 的严格损失。

## 67.5 用相对窗口得到一致的深度误差

这里改用可精算的独立实尾。保持前 $d$ 个 1 的几何字与三进坐标不变，将实坐标中此后独立的 $R'$ 换成具有概率密度 $1_{z\ge1}z^{-2}$ 的变量，所得记为 $R_d^\circ$。这项改动只用于此节。为区别于网格概率，圆周率写作 $\pi_{\rm c}$，令 $W=\pi_{\rm c}^2/8$。对 $t>0,\ a=t(3/4)^d$，定义
$$
F_d(t)=\frac{3^d}{a}
   \sum_{y\in\mathcal O}\frac1y
    \Pr(Z\equiv y\bmod3^d,\ y<R_d^\circ<y(1+a)).
$$
即允许右移量与目标大小成比例。置
$$
P_d(x)=\prod_{i=0}^{d-1}\frac{3x_i+1}{4x_i},\qquad
 P_\infty(x)=\lim_{d\to\infty}P_d(x).
$$
有
$$
\boxed{\quad F_d(t)=\sum_{x\in\mathcal O}\frac{x^{-2}}{1+tP_d(x)}
        \ \nearrow\ F(t)=\sum_{x\in\mathcal O}\frac{x^{-2}}{1+tP_\infty(x)},
 \quad 0\le F(t)-F_d(t)\le W\min(1,t(5/6)^d).\quad}                 \tag{67.6}
$$
这里 $d=0$ 取空字。实际用 (67.F1) 的反读，$A_d=2^{\sum_{i<d} e(x_i)}/3^d$，令 $y=x_d$。每个 $x$ 恰贡献
$$
\int_0^1\frac{ds}{(x+ay A_d s)^2}
   =\frac1{x(x+ay A_d)}=\frac{x^{-2}}{1+tP_d(x)} .
$$
反读的自变量至少 1，密度的下截点不产生误差。比例因子逐步在 $[3/4,1]$，且当 $x_i\ne1$ 时至多 $5/6$。若已经进入 1，余因子恒为 1；未进入则 $P_d\le(5/6)^d$。这给出对所有起点同时成立的误差，无需任何总停止时间假设。

特别对 $Q=\sum_{x\in\mathcal O\setminus G}x^{-2}$ 有
$$
F(t)\downarrow Q\quad(t\to\infty),\qquad
        Q\le F_d(t)+Wt(5/6)^d .                                      \tag{67.7}
$$
$Q=0$ 等价 G001。即使取 $t=(11/10)^d$，右边仍收敛到 $Q$。由 (67.2) 有 $m\asymp Q$。若已知区间至 $B$，可精确用
$m\le K_B Q,\ K_B=\sup_{x\in\mathcal O,\ x\ge B}x^2 f(x)\to C_*$。此处没有对某个给定的有限 $B$ 用极限常数替换 $K_B$。

**使用范围。** 对给定 $d,t$，奇整数和截到 $X$ 只漏至多 $1/X$。所以允许使用任意选定的 $t$ 并有明确的有限误差。深度方向的一致收敛已经解决，$t$ 方向尚不能证明极限为零。在新式中，$P_d$ 是前 $d$ 段真实输入的乘积，已知 $F_d(t)\to0$ 对每个固定 $d$ 当 $t\to\infty$，直接交换极限正是缺口。

### 补查五，一整周期之外

欲将有效余量压过 $H_2(\log_3 2)$ 的计数指数，查 tilted parity biased Fourier starting residue、uniform interval compression、Collatz first passage translated intervals。[#191](https://rstation.ai/problems/collatz/papers/191) 的常规例外规模不适配本处。重查 [Weaver #28 v3，§8.3 的 (R16)–(R19)](https://rstation.ai/problems/collatz/papers/28)，已有延长日历的原起点计数及其上游 (R4)。[联合剩余类稿](https://hexagonmath.org/pdf/2612.07147v1) 未取到全文。先确立无需 #28 的显式界与第一段的严格限制，再单列按 (R4) 可得的幂改进。准备就绪。

## 67.6 给出有限上界，并找出它能走到哪里

以下不依赖 R55、R58、R65 或平稳密度。设整数 $b\ge2,\ B=2^b$，暂只问正奇数轨道能否保持在 $B$ 以上。设 $j\ge0,\ n=b+j$，定义 $N_{b,j}$ 为长度 $n$ 首位 1 的二进字数，要求每个 $1\le i\le n$ 时前 $i$ 位有 $q_i$ 个 1，且
$$
2^{j+1}(3B+1)^{q_i}>2^i B^{q_i}.                  \tag{67.8}
$$
设 $V_B$ 为对所有奇 $x\ge B$ 取 $x^{-2}$ 的和，只留 $T^i x\ge B$ 对 $0\le i\le\lfloor\log_2 x\rfloor$ 成立者。则
$$
V_B\le\sum_{j\ge0}4^{-b-j}N_{b,j}
       \le U_{b,J}:=\sum_{0\le j\le J}4^{-b-j}N_{b,j}
                     +2^{-b-J-1}\qquad(J\ge0).                    \tag{67.9}
$$
若 $[1,B)\subset G$，则 $Q\le V_B$。事实上在 $[2^n,2^{n+1})$ 有
$B\le T^i x\le x 2^{-i}(3+1/B)^{q_i}$，给出严格条件。长 $n$ 的输入奇偶字逐一对应模 $2^n$ 的剩余类，因每次多读一位，两个提升在下一位给相反的奇偶。每个首位 1 的字恰对应该区间一个奇数。末尾粗估用 $N_{b,j}\le 2^{n-1}$。以 $i,q_i$ 为状态，帕斯卡递推后逐日删去不达标项即可，无需枚举整层。

[实际整数输出](../../runs/R67_integer_trace.md) 给出
$$
\boxed{\quad [1,2^{71})\subset G
 \ \Longrightarrow\ Q\le U_{71,64}<5.246564\cdot10^{-24}<2^{-77}.\quad} \tag{67.10}
$$
所用验证范围为外部计算条件。全体未验奇数的裸倒平方和约为 $2^{-72}$。此界针对 $Q$，不把它报成反例的自然密度上界，也不把 $K_{2^{71}}$ 当作已数值估出。由 (67.5) 可得 $\liminf_D\mathcal M_D\ge1-K_B U_{b,J}$。

**无条件的阶及限制。** 写 $p=1/\gamma,\ h=H_2(p),\ \eta=1-h=0.05004447\ldots$，此处 $H_2$ 为二元熵。则
$$
V_B\ \asymp\ \sum_{j\ge0}4^{-b-j}N_{b,j}\
                  \asymp\ B^{-1-\eta} b^{-3/2}.                    \tag{67.11}
$$
这是只检查到首个完整二进周期的量，**下界不转给 $Q$**。

**上界。** 当 $j>b$，用 (67.9) 的粗尾即可。其余 $n\le2b$，(67.8) 蕴涵 $H_i=\gamma q_i-i\ge-j-2$，因 $2b\log_2(1+1/(3B))<1$。在参数 $p$ 的独立位下 $H_i$ 为中心有界增量游走。设 $z=p/(1-p)>1,\ \kappa=\log_2 z/\gamma<1$。每个字的概率倒数为 $2^{hn-\kappa H_n}$。

对任意 $a,r\ge0$，这条游走有
$$
\Pr(\min_{i\le n}H_i\ge-a,\ H_n+a\in[r,r+1))
            \ll(1+a)(1+r)(1+n)^{-3/2}.
$$
给出短证。长度 $l$ 的存活概率为 $O((1+a)/\sqrt{l})$。当 $a<\sqrt l$，在 $(-a-1,\sqrt l)$ 首次退出，以上下端超越量均有界、线性鞅及平方减去方差乘时长的鞅，分别得从上端退出概率 $\ll(1+a)/\sqrt l$，平均退出时长 $\ll(1+a)\sqrt l$。后者可先在有限时刻截断，用有界停后位置得有限期望再令截断趋无穷。按是否在 $l$ 前退出和 Markov 界即得，$a$ 大时用 1。相反增量同理。将 $n$ 三等分，首段付存活，末段倒序取负付障碍 $r+1$ 下的存活，中段条件于两端后以二项最大原子 $O(n^{-1/2})$ 付长 1 的目标区间。得证。

取 $a=j+2$ 并按整数 $r\ge0$ 求和，即得
$N_{b,j}\ll (j+3)n^{-3/2}2^{hn+\kappa j}$。
乘 $4^{-n}$ 后 $j$ 的公比 $2^{h+\kappa-2}<1$，得上界。

**下界。** 在 $j=0$ 取恰有 $\lceil pb\rceil$ 个 1 的字。总增量为正，每个循环移位类至少有一个把最小前缀放在起点的排列，所有部分和非负，故首位为 1。不同合格字至少 $\binom b{\lceil pb\rceil}/b\gg 2^{hb}b^{-3/2}$。相应的每个真实 $x$ 都有 $T^i x\ge x$ 直到 $b$，每个权至少 $4^{-b-1}$。这证明了 (67.11)，也排除了把前 $b$ 日的精确取整再算细就能改变指数的想法。

## 67.7 超出首段的条件改进和一致上界

**条件延长。** 若接受 [#28 v3 §7.11 的实起点版本 (R4)](https://rstation.ai/problems/collatz/papers/28)，存在固定 $\delta,\epsilon>0$，把 $V_B$ 的截止改为
$l=n+\lfloor\delta n\rfloor$，相应的 $V_B^+$ 满足
$$
V_B^+\ll B^{-1-\eta-\epsilon}.                      \tag{67.12}
$$
这部分单列为条件结论，无外部有效常数。这里只需 (R4) 在三进精度为零时，对参数 $p$ 的 $r$ 个几何间距，规范起点除以总日期对应的 2 幂后落入给定长 $2^{-v}$ 的区间，概率 $\ll r2^{-dv}$；$h<d<1$ 固定，$v/r$ 在某个 $(0,c_d)$ 内的固定紧区间。

证明沿 #28 (R18)–(R19)，处理障碍随壳层的变动，不能直接把 (R17) 的固定 $H$ 当作增长量。取小的固定 $\xi>0$。在 $j\le\xi b$，生存到 $l$ 保证总奇次 $r\ge p(l-j-2)$，因 $l\log_2(1+1/(3B))<1$ 对大 $B$ 成立。取 $v=l-n$，$\delta$ 足够小使 $v/r$ 一致落在上述带中，例如下端 $\delta/3$、上端 $2\delta/p$，可取 $\xi<1/4$。首位奇，故这 $r$ 段包含最后一个奇输入后的全部除法，长度之和恰是 $l$。对大 $n$，$x<2^l$，规范起点即 $x$，其归一化位置 $x/2^l$ 属于长 $2^{-v}$ 的单一区间。固定 $r$ 时每字概率倒数为 $2^{hl}z^{-(r-pl)}$，去掉总长度限制后用 (R4) 上界。按 $r$ 几何求和得原起点数至多
$C l\,2^{hn-(d-h)v+\kappa(j+2)}$。乘 $4^{-n}$ 后可和。$j>\xi b$ 仍仅数前 $n$ 日，(67.11) 证明中的几何尾已给固定幂节省。合并并吸收 $l$ 得 (67.12)。这里既不把 (R4) 当作正式已核输入，也未把它外推到近乎无限精度。

**回到有限 $t$。** 假定 $[1,B)\subset G$，$L_B$ 为该区间各整数的奇核到 1 所需奇步数的最大值。则每个 $J\ge0$ 都有
$$
\sup_d F_d(t)=F(t)\le U_{b,J}
       +\frac{W}{1+t(3/4)^{b+J+L_B}} .                            \tag{67.13}
$$
因为被筛掉的整数在 $b+J$ 个快捷步内进入已知区间，其奇核再走至多 $L_B$ 段即可，故 $P_\infty\ge(3/4)^{b+J+L_B}$。最远尾和已计入 $U$。对每个固定 $b$，可先送 $t$ 趋无穷，免去知道 $L_B$ 的数值；但无权再送已知范围 $B$ 趋无穷。即使采用 (67.12)，这点也不改变。

## 67.8 停点与下个检验

(67.5) 的方向缺口现在被夹在一份有明确双侧常数的正质量之间，(67.6)–(67.7) 进一步给出可从有限和估计的 $Q$。一个最小反例 $b_0$ 必奇，给 $Q\ge b_0^{-2}$，而只靠 $B$ 以下已知收敛和一段筛法，能保证的上界还大得多。尤其 (67.11) 的下界本身就超过这个量级（取 $B$ 与 $b_0$ 同阶）。这解释了 (67.10) 虽小仍无排除力。

下一项值得测试的是保留同一条奇偶字的**跨高度重复观察**。若只对无界的一列 $b$ 证明所有 $B\le x<2B$ 的奇数最终低于 $B$，可以排逃逸（看最后一次从下方越过 $B$），却仍可能漏掉低处的未知圈。更适宜从 (67.F3) 的固定偏移先排逃逸，考察同一轨的多个终点在实条件下的三进权，另行用移动偏移检查非经典周期。只用两项边际会撞上 (67.F5)。另有 [附录 A](R67_cells.md) 的不同机制，允许在大源区选任意给定剩余类，须证明稀日期证据覆盖足够多不同格。

### 补查六，单一大目标和有限日期

查 escape first crossing sublinear stopping horizon、joint passage time、Weaver 249、28。[#249](https://rstation.ai/problems/collatz/papers/249) 及[首达日稿](https://hexagonmath.org/pdf/2612.01860v1) 的采样与下述单个目标不同。试在移动根上用与 $y$ 等长的大区间，保留三进标签，日期限制仅用 [R39.1](R39_R40_signed_short_preimages.md)。准备就绪。

### 补查七，实数远尾与偏置三进律

查 tilted ternary Syracuse measure、inverse square、geometric 3/4、maximal cylinder escape。回读 [Weaver #135](https://rstation.ai/problems/collatz/papers/135) 的一般几何参数与临界熵，[#9 v2](https://rstation.ai/problems/collatz/papers/9) 在公平参数给三进正则性。将实区间推至 $[Ly,2Ly]$ 再用 (67.2)，检验是否只需同一字改权后的一项三进边际。参数 $3/4$ 不能套用公平边际的结论。准备就绪。

## 67.9 逃逸单独归到一项三进分布

本节结论的整数证明不需要前面的平稳密度估计。先记统一的改权。对 $\sigma>1$，令
$$
\Pr(g=s)=(2^\sigma-1)2^{-\sigma s},\qquad
 Z^{(\sigma)}=\sum_{j\ge1}3^{j-1}2^{-(g_1+\cdots+g_j)}\quad\text{于 }\mathbb Z_3,
$$
各间距独立。记 $\nu_{\sigma,d}(y)=\Pr(Z^{(\sigma)}\equiv y\bmod3^d)$。写
$$
D_d(x)=\prod_{i<d}\left(1+\frac1{3x_i}\right),\qquad
 L_d(y;\sigma)=\frac{1}{y^\sigma}
           \left(\frac{3^\sigma}{2^\sigma-1}\right)^d\nu_{\sigma,d}(y),
 \quad y\in\mathcal O .
$$
此处 $D_d=(4/3)^dP_d$。有严格等式
$$
\boxed{\quad L_d(y;\sigma)
        =\sum_{x\in\mathcal O:\ S^d x=y}(xD_d(x))^{-\sigma} .\quad} \tag{67.14}
$$
**证明。** 逐层从 $y$ 反推 $(2^s y-1)/3$。三进条件等价于前 $d$ 层都整除，每次所得必为正奇数，且前驱的奇步间距恰为 $s$。固定正奇目标，每个合法字与一个真实来源一一对应，包含途中经过 1 的情形。令 $t=\sum g_i$，每个字在左边贡献 $y^{-\sigma}(3^d/2^t)^\sigma$，而 $2^t y=3^d xD_d(x)$。证毕。

令 $\mathcal L_d(\sigma)=\sum_{y\in\mathcal O} L_d(y;\sigma)$，则
$$
\begin{split}
 \mathcal L_d-\mathcal L_{d+1}
   &=\sum_{y\in\mathcal O}
       [1-(1+1/(3y))^{-\sigma}]L_d(y;\sigma)\ge0,\\
 \mathcal L_d(\sigma)&\downarrow
       \sum_{x\in E}(xD_\infty(x))^{-\sigma},\\
 E=\varnothing&\quad\Longleftrightarrow\quad
      \lim_{d\to\infty} 3^d
       \sum_{y\in\mathcal O}\frac{\nu_{2,d}(y)}{y^2}=0 .
 \end{split}                                                       \tag{67.15}
$$
事实上每个最终周期项的 $D_d$ 都趋无穷；不入周期的轨道无重复，由 R39.1 其 $D_\infty$ 有绝对上界。对可和的 $x^{-\sigma}$ 用支配收敛即可。每个固定 $y$ 上 $L_d(y;\sigma)\to0$ **无条件**，因逃逸项最终离开，周期项衰减。故所有困难都在移动目标。此判据不检测任何额外周期。

**与真实联合律的关系。** $\sigma=2$ 恰给 §67.2 的 $3\cdot4^{-s}$。对 $L\to\infty$ 有一致于 $d,y$ 的相对估计
$$
\frac{2L\,3^d}{C_*y}
   \Pr(Z\equiv y\bmod3^d,\ Ly<R<2Ly)
       =(1+o(1))L_d(y;2).                                         \tag{67.16}
$$
左侧用最初公平的同字实三律。按 (67.F1) 保留单个 $y$，左侧为
$(2L/C_*)\sum_{S^d x=y}\int_{L-1}^{2L-1}f(x+s xD_d(x))\,ds$。
自变量至少 $L$。由 (67.2)，单项除去 $1+o(1)$ 后为
$$
\frac{2L^2 x^{-2}}{(1+(L-1)D_d(x))(1+(2L-1)D_d(x))}
       =(1+O(1/L))(xD_d(x))^{-2}.
$$
相对误差在所有正项上统一，空和时两端都为零。这解释了为何 (67.F5) 没有排掉这个办法。远尾的精确同字权带来另一项三进分布，只知道原来的两项边际无法替换它。

## 67.10 只查一个壳里的最大值

设 $B=2^b$，记 $\nu_d=\nu_{2,d}$。固定任意 $\beta$ 严格介于 R39.1 的计数指数和 1 之间。令
$$
\Lambda_B=\max_{\substack{B\le y<3B/2,\ y\in\mathcal O\\
                  b\le d\le\lfloor B^\beta\rfloor}}
             \frac{3^d\nu_d(y)}{y^2}.
$$
则
$$
\boxed{\qquad E=\varnothing\ \Longleftrightarrow\
                    \liminf_{b\to\infty}\Lambda_{2^b}=0 .\qquad}     \tag{67.17}
$$
无逃逸时由 (67.15) 的单调性甚至有 $\Lambda_B\le\mathcal L_b(2)\to0$。反向若某固定 $x$ 逃逸，令 $d$ 是 $x_d\ge B$ 的首次时刻。由 $Sx+1\le3(x+1)/2$，$d\ge b$ 对大 $b$ 成立，前一奇输入至多 $B-1$，从而 $B\le x_d<3B/2$。之前所有奇输入互异且在 $B$ 以下，R39.1 的逐层计数总和为 $O((1+b)B^\theta)$，其中 $\theta<\beta$。因此 $d\le B^\beta$，而 (67.14) 在此处至少有 $(xD_\infty(x))^{-2}>0$。这给每个充分大壳一个固定高峰。可明确用 R39.1 的切点 $3/5$，相应指数 $\max((3/5)\log_2 3,H_2(3/5))<0.98$，故可取 $\beta=0.98$。

**均值为何还不够。** 对每个 $d$，(67.15) 只给 $\mathcal L_d(2)\le W$。即使对 $d$ 先取最大再对壳内 $y$ 平均，也有无条件上界 $O(B^{\beta-1})$。若保留峰值 $\ge c>0$ 的日期和目标对，其数至多 $W B^\beta/c$，仍允许每壳一对。不能把平均界冒充最大值界。

**一个可直接算的递推。** $\nu_0(y)=1$，设 $m_d=2\cdot3^{d-1}$。由 $2^{m_d}\equiv1\bmod3^d$ 可将间距按周期折回，
$$
\nu_d(y)=\frac{3}{1-4^{-m_d}}
 \sum_{\substack{1\le s\le m_d\\2^s y\equiv1\bmod3}}
    4^{-s}\nu_{d-1}((2^s y-1)/3).
$$
精度虽有限，所需表长指数增长。下一轮优先试 (67.17) 的上界，保留三个限制，即正奇整数、实际大小和指定日期带。仅证明每个固定三进柱衰减没有解决这项任务。

### 补查八，最大增长边界的真实奇步段

目标改成先从 (67.17) 排除 $y\ge(3/2)^d/d^A$ 的整片区域，$A>0$ 任意固定。查 Collatz consecutive odd runs logarithmic lower bound、Subspace Theorem、maximum growth、稀疏二三幂。[#205](https://rstation.ai/problems/collatz/papers/205) 有额外相位约束，[#187](https://rstation.ai/problems/collatz/papers/187) 以长不下降者抽样，[#22 v4](https://rstation.ai/problems/collatz/papers/22) 对周期作稀疏差分并提及 Luca 的对数界，[#157](https://rstation.ai/problems/collatz/papers/157) 处理不同奇状态的乘法集合。未独立定位 Luca 原文。这里要任意正整数的真实有限段，不要求无重复，允许非最小赋值任意大。输入为 Schlickewei 的多处子空间定理，参照 [Evertse 讲义](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) 的定理条目及[数域版文献](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)，讲义链接仅取到索引节选。下文明确写出所用的有理数域形式。准备就绪。

## 67.11 有限奇步段的稀疏限制

**断言一。** 对任意整数 $K\ge0$ 与 $0<\epsilon<1$ 有常数 $C_{K,\epsilon}$。对每个正奇输入 $x$ 的前 $d$ 个奇步，记
$$
r_i=e(x_i)-1,\qquad R_j=\sum_{0\le i<j}r_i,\qquad
 k_d(x)=\#\{0\le i<d:r_i>0\}.
$$
则
$$
k_d(x)\le K\quad\Longrightarrow\quad
      (1-\epsilon)d\le\log_2(x+1)+C_{K,\epsilon}.                  \tag{67.18}
$$
这里限制的是多除 2 的位置个数，不限制每个位置多除几次。$x=2^d-1$ 的前 $d-1$ 步都只有一次除 2，故主项系数不能一致改好。

**步骤 1，先把减法改成同号加法。** 直接计算
$$
2^{1+r_i}(x_{i+1}+1)=3(x_i+1)+2(2^{r_i}-1).
$$
迭代给出
$$
2^{d+R_d}(x_d+1)=X_0+\sum_{i:r_i>0}X_{i+1},\quad
 X_0=3^d(x+1),\quad
 X_{i+1}=2^{i+1+R_i}3^{d-1-i}(2^{r_i}-1).                         \tag{67.19}
$$
各坐标严格正。另由每次 $3x_i+1\le4x_i$ 得 $d+R_d\le 2d+\log_2 x$。若 $\log_2(x+1)<(1-\epsilon)d$，所有坐标的最大值至多 $2^{6d}$，且首坐标至少 $3^d$。

**步骤 2，子空间定理与例外空间的消去。** 所用定理为，对 $n\ge2$，在 $\infty,2,3$ 各取固定 $n$ 个线性无关的有理线性型。使三处全部型值的归一化绝对值之积小于 $\|\mathbf X\|_\infty^{-\delta}$ 的非零整数向量都落在有限个真有理子空间中，$\delta>0$ 固定，$|p|_p=1/p$。若从本原版出发，除去公因数时三处乘积不增，右侧只变大，故可用。只在这里调用外部的子空间定理。

反设有 $d\to\infty$ 的反例列，满足 $\log_2(x+1)<(1-\epsilon)d$。固定坐标数后，余坐标按出现顺序重编号。以下更强的形式允许删去若干非首坐标，保持首坐标及固定正有理系数 $b_j$，要求
$$
\left|\sum_j b_j X_j\right|_2\le 2^{-d-R_d}.
$$
初始全部 $b_j=1$。无穷处和 3 处均取坐标型，2 处把首坐标型换成此和，仍独立。全部乘积至多
$$
2^{-d-R_d}\,(x+1)
       \prod_{i:\, X_{i+1}\ {\rm retained}}(2^{r_i}-1)
       \ \le\ 2^{-d}(x+1)< 2^{-\epsilon d}.
$$
首坐标的 $3^d$ 在 3 处消掉，余坐标的 2 和 3 幂也分别消掉。即便个别 $r_i$ 很大，所有余因子总共也只用掉 $2^{R_d}$。坐标数至少 2 时取 $\delta=\epsilon/7$，可在无穷子列上固定一个非零有理关系 $\sum_j c_j X_j=0$。

因坐标全正，$c_j$ 必兼有两号。若 $c_0>0$，取 $\lambda=\min_{c_j<0} b_j/(-c_j)>0$；若 $c_0\le0$，可用同样的取法先将 $c$ 整体换号，使 $c_0\ge0$（$c_0=0$ 不必换）。用 $b_j+\lambda c_j$ 替换系数。型值完全不变，首系数仍正，其他系数非负且至少一个变零。删零后重新应用上述论证，至多 $K$ 次只剩首坐标。这时
$\nu_2(b_0)+\log_2(x+1)\ge d+R_d$，和假设矛盾。故对给定 $K,\epsilon$ 这样的 $d$ 有界，得 (67.18)。没有从落在若干真子空间直接跳到无解。

## 67.12 排去最大增长边缘

**断言二。** 对每个固定 $N>0$，一致于 $x\in\mathcal O,\ x\le d^N$，
$$
k_d(x)/\log(2+d)\longrightarrow\infty .          \tag{67.20}
$$
将奇步段按每遇到第 $K$ 个 $r_i>0$ 就切开，末段可不足 $K$ 个。段数 $m\le k_d/K+1$。取 $\epsilon=1/2$，一段起点的对数高度为 $u=\log_2(x_{\rm start}+1)$，则长度 $\le2u+C_K$。下一段起点高度至多
$u+\log_2(3/2)(2u+C_K)$，因 $Sx+1\le(3/2)(x+1)$。取与 $K$ 无关的倍数 3，平移高度一个依赖 $K$ 的常数，即得逐段至多三倍。求和得
$$
d\le C'_K(1+\log_2(x+1))\,3^{k_d/K+1}.
$$
先固定任意 $K\ge1$ 后令 $d$ 增长，得 $k_d/\ln d$ 的下极限至少 $K/\ln3$。再令 $K\to\infty$，证毕。不需要任何对 $K$ 一致的子空间定理常数。

每个 $r_i>0$ 的位置满足
$$
x_{i+1}+1\le(3x_i+5)/4\le x_i+1 .
$$
故总有 $x_d+1\le (x+1)(3/2)^{d-k_d(x)}$。由 (67.20)，对任意固定 $A,N>0$，当 $d$ 充分大，所有 $x\le d^N$ 都有
$$
S^d x < (3/2)^d d^{-A}.
$$
代回 (67.14)，只留 $x>d^N$，得到真正的最大值估计
$$
\boxed{\qquad
 \sup_{y\in\mathcal O,\ y\ge (3/2)^d d^{-A}}
       \frac{3^d\nu_d(y)}{y^2}\ \ll_{A,N} d^{-N}
       \qquad(A,N>0\ \text{固定}).\qquad}                          \tag{67.21}
$$
甚至在此区域对所有奇目标求和也有同一界，因为每个来源只有一个终点。这个证明不依赖 R58、L260、#28、已知验证范围或无周期假设。阈值随 $A,N$ 可能很大，未给数值。

**实际缩小的范围。** 在 (67.17) 可对任意一个固定 $A>0$ 删去 $(3/2)^d\le B d^A$ 的全部日期，不会删去逃逸所迫使的峰。也就是说，固定起点若逃逸，越过大高度 $B$ 所需奇步数超过 $\log_{3/2}B$ 的部分，除以 $\ln\ln B$ 趋于无穷。当前不能删掉 $d$ 比 $\log_{3/2}B$ 多固定比例的区域，更不能排除缓慢逃逸。(67.18) 允许任意固定 $K$，不能把 $K$ 取成给定的增长函数而忽略常数。下一步先试能否保留 (67.19) 的正坐标结构，同时控制增长的非最小赋值位置数。
