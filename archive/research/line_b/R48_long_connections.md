# R48｜真实低来源、长接入与全路线重审

2026-12-13（上海）。[R47](R47_fixed_arm_visitors.md) · [全路线深审](../ROUTE_REVIEW_R48.md)

## 文献开工检查

**原目标。** 正整数快捷图 $T=T_1$，同一假想逃逸的奇单位后缀最低点 $b_i$ 递增，$d(P(b_0))\ge\epsilon>0$。令 $E_i=P(b_i)\setminus P(b_{i-1})$。待找可验证的真实未经过旧点的长来臂，按各层独立选取有限源截止 $X_i$，使 $\sum_i \#(E_i\cap[1,X_i])/X_i$ 发散，从而与 (38.3) 矛盾。短证书在 (47.9) 下不足。检验在倒读预算已耗尽后，能否利用最低实际前驱或最小会合峰保留实际来源的质量。允许改用能直接控制逃逸的另一条充分链。
 
**全图备选。** 从 G001 倒查 V005 的固定核心链、V003 的异常计数链、B001 与 C002 的并行链、其他直接充分条件。对照固定低点进入后越过任意高盖的最坏轨、长期反向流、累积真实父子损失、限制循环的整性，不把形式重写当作突破。

### 2026-12-13 补查与目标转向

- 同题及引用链。检索 Collatz fixed basin dyadic martingale loss finite deadline coalescence、prescribed peak ancestor、Inselmann trajectory Theorem 2.18，以及 "729t+20" "81t+2" directed failure。沿 [#12](https://rstation.ai/problems/collatz/papers/12) → [#102 §6](https://rstation.ai/problems/collatz/papers/102) → [#202 §6](https://rstation.ai/problems/collatz/papers/202) 查到末父的最小祖先尾界与高质量点的有限轨道化。该祖先可在另一臂上。[#215 §8](https://rstation.ai/problems/collatz/papers/215) 的首低前峰律及固定目标后段有限性不给移动目标统一高度。[#265](https://rstation.ai/problems/collatz/papers/265) 的同步回返数与 [#305 v2](https://rstation.ai/problems/collatz/papers/305) 的条件树尾均不强制一个新臂。
- 跨领域。查 Boolean influences biased density dyadic tree edge isoperimetric inequality、weak mixing ergodic averages rotation spectral gap、canonical paths directed routing congestion。[布尔函数影响](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf)对独立坐标求和，不能替换单个指定末位。[加权路径法 §3.2](https://www.cs.toronto.edu/~molloy/webpapers/wb-jour.pdf#page=9) 提醒必须计每个见证收到的总权，不能只计路径长度。
- 近期 AI、形式化与修订。检索 Collatz Lean 2026 December density convergence、[Shaik 项目](https://shaikidris.github.io/polylog/)、rStation directed failure。[#275 v1](https://rstation.ai/problems/collatz/papers/275/v1) 给五倍期限父子损失累计的迭代对数下限。[#212](https://rstation.ai/problems/collatz/papers/212) → [#225](https://rstation.ai/problems/collatz/papers/225) → Lean Assurance Lab [#345 v1](https://rstation.ai/problems/collatz/papers/345)、[#348 v1](https://rstation.ai/problems/collatz/papers/348) 给出更直接的单向判据。作者名不等于已形式化。以网页稿为先例，#348 的少数色下界挂在 Fourier Wren [#10 v3](https://rstation.ai/problems/collatz/papers/10/v3) 的统一版上，区分 V005 的固定目标使用范围。未把网页稿升格为无条件输入。搜索未命中不表明首创。
- **新优先目标与不等式。** 写 $R(n)=1_{\{\exists j\ge0:T^jn=1\}}$，$F(t)=R(81t+2)(1-R(729t+20))$。#345 在 $X\le t<2X$ 除 $O_\beta(X^{1-\eta})$ 外把一次失败传到至多 $5\log_2 X$ 个 $0<s\le X^\beta,\ 128\mid s$ 中的某个，允许重复收费。#348 说若有漏 1 单位 $b$，任固定 $0<\epsilon\le1/2$，所有充分大 $U\ge(2+b)^{K/\epsilon}$ 存在二幂 $X\in[U,U^{K/\epsilon}]$ 使 $\sum_{X\le t<2X}F(t)>X^{1-\epsilon}$。直接足够的是任一固定正幂节省。尝试在真实参数上限制同一失败重复使用，或提升必要下界并改变求和尺度。另独立试验旧的父子损失或首次低点链。上述两稿本身的指数不冲突。
  
**准备就绪。** 本轮先做真实有向失败及其替代路线，保留原长臂作为对照。未覆盖 352 之后未取得的稿件，不作原创性声明。

## 定向补查 01｜把长臂转到固定深度原子

旧线独立实试。给定正奇非周期目标 $a$，$\rho_h(a)=3^h\Pr(\beta_h=a\bmod 3^h)$。检验能否在任意深度、包括三进精度用尽以后，将 $\rho_h(a)/a$ 的大值精确定位到有预算的真实小前驱，并定量求出整条逃逸轨的平移后轮廓。要区别固定根渐近、随深度移动的根、同一根的所有先后极限。先核对原子与全时前驱密度的已知极限定理及黎曼和换序。

### 补查结论

检索 "Syracuse atoms" predecessor density normalized fixed depth、moving target consecutive depth supremum、Valbuena canonical trace、5k failures sibling disagreement Fourier resonance，另查 Markov renewal exact time potential killed backward walk。[更新定理](https://www.numdam.org/article/AIHPB_1975__11_2_187_0.pdf) 需要转移假设，不能把正整数的固定后轨改作独立序列。[Weaver #12 Cor.5](https://rstation.ai/problems/collatz/papers/12) 已有非周期根 $\sup_h\rho_h(a)\ll a\,d(a)$ 及同深反链。[Weaver #176 Thm.2](https://rstation.ai/problems/collatz/papers/176) 有固定点普通深度极限与多一个停止权的总变差收敛。Valbuena [盆地表 22、25–28](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 和[迹表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md) 有统一盆下界、首次层、掩码能量及固定点 Cesàro 结果。与 [R26](R26_syracuse_harmonic_head.md)、[R28](R28_late_target_pruning.md)、[R30](R30_late_overlap_clock.md) 对读。要补的是无需对所有先前层求均值的相邻深度差、真实小祖先的位置和移动目标形状。[#324](https://rstation.ai/problems/collatz/papers/324) 的条件时钟改变词律，[#200](https://rstation.ai/problems/collatz/papers/200) 的兄弟比较与 [#202](https://rstation.ai/problems/collatz/papers/202) 的慢增益均未提供这项一致结论。#275 与 #348 的旋转尺度另与有限布尔函数的平移谱比较。

**准备就绪。** 采用项目 L100、R39.1、Valbuena 逐单位下界和柱下界。普通深度极限若用到，单列 #176 依赖。

## R48.1 主要结论与记号

这条线用到的量可从正整数逆树或有限三进表计算。以下均为项目推导，未作独立验收。令 $\mathcal O$ 为正奇数，$S=S_1$，奇步时钟从零计起，令
$$
w_h(x)=\prod_{r=0}^{h-1}\frac{3S^rx}{3S^rx+1},\qquad
 H_h(a)=\sum_{S^hx=a}\frac{w_h(x)}x=\frac{\rho_h(a)}a,\qquad
 U_h(a)=\sum_{S^hx=a}\frac1x,\qquad a\in\mathcal O.                 \tag{48.1}
$$
两者负深补零，零深均为 $1/a$。此处 $U$ 与下文父子损失分开记。每步读 $x=(2^e y-1)/3$，正奇根上满足整除即给正奇前驱。总赋值 $s$ 的词有 $w_h(x)/x=3^h2^{-s}/a$。这给 (48.1) 以及
$$
\rho_0=1,\qquad
 \rho_{h+1}(a)=\sum_{e\ge1,\ 2^e a\equiv1\bmod3}
       3\,2^{-e}\rho_h((2^e a-1)/3).
$$
$\rho_h$ 以 $3^h$ 为周期，递推中按 $e\bmod 2\cdot3^h$ 合并几何级数，故每步只用有限有理运算。$U_h$ 有限，因 $w_h\ge(3/4)^h$。

给任一列 $V$ 记其新纪录高度为
$$
r_n^V(a)=[V_n(a)-\max_{0\le k<n} V_k(a)]_+,\qquad n\ge1.
$$
本轮得到以下区别。

1. **纯三进表。** $E_n=\max_{a\in\mathcal O}r_n^H(a)$ 有极限。它等于零当且仅当每条正轨道最终周期。更强，正纪录按大小降序后在上确界范数下收敛，极限的每个正项都来自一条真实逃逸轨上的固定时间偏移。最大值只需检查 $a<2\cdot3^n$ 的正奇数，因分子按 $3^n$ 周期而分母递增。无须预先筛去未知周期。
2. **去掉乘积。** $\liminf_n\sup_{a>1,\ a\in\mathcal O}r_n^U(a)=0$ 当且仅当 G001。正向上界可以换成一个明确的有限计算，见 (48.8)。这里额外循环每绕一圈仍能取得新质量。两种判据都尚缺上界，不能用它们宣称 G001 的难度已降低。
3. **与旧缺口相接。** 原来要求保留固定旧点以前的全部新源。现在整条逃逸轨上各层允许独立选择任意深度，若这些读数合计很大，则相应预算中必然已出现真正的小新源。精确式见 (48.3)–(48.5)。这一步包括越过三进一致深度以后的来路。

## R48.2 同深层、整段避低与真正的最小源（L106）

设 $A_h(a)$ 为在第 $h$ 个奇步**首次**命中 $a$ 的奇源。允许周期根，定义 $A_h^{>Y}(a)$ 还要求从源到 $a$ 的每个奇点都 $>Y$。有绝对 $\gamma>0$，对所有 $h,a,Y\ge1$（也允许 $h=0$）
$$
\sum_{z\in A_h(a)}1/z\ll1,\qquad
 \sum_{z\in A_h^{>Y}(a)}1/z\ll Y^{-\gamma}.                        \tag{48.2}
$$

**证明。** 首先去掉可能的一个周期源。周期源存在时 $a$ 也在该圈内，固定首次距离的圈点最多一个。余下的非周期源是反链，若 $z$ 在正时间先到 $z'$ 再到 $a$ 则首次距离不同，若经过 $a$ 才到 $z'$ 则 $z'$ 周期。因而它们的 $P(z)$ 两两不交。若 $h=0$ 直接成立。若 $3\mid z,h>0$，换为 $4z+1$，它是单位且 $S(4z+1)=S(z)$。若新点在圈上先单算其原像，此类至多一个。其余保留首次距离与避低条件。两批分开加总，代价至多 5 倍。对每批非周期单位 $z$，[Valbuena 第 22 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 给 $d(P(z))\gg1/z$。对任意有限子集加总即得第一界。

令 $m(z)$ 为 $P(z)$ 中最小奇源。若 $m(z)>Y$，整个盆的源在首次低奇点以前已经见 $a$，由 [L100，(46.10)](R46_late_exit_high_minima.md) 取 $B=\{a\}$，全部这类源的比例 $\ll Y^{-c}$，常数与 $a$ 无关。若 $m(z)\le Y$，在壳 $M<m(z)\le2M$ 上，每个小标签从自己到 $z$ 的路径没有更小奇数，其后到 $a$ 仍高于 $Y$。各标签不同，L100 在截止 $2M$、低界 $M$ 给出 $O(M^{1-c})$ 个。取 $0<c<1$，对 $M=Y/2,Y/4,\ldots$ 求和，末端有界标签单算。每个 $1/z\le1/Y$，得第二界。这里用的是实际接续段，单有 $z>Y$ 不够。

非周期 $a$ 上设 $m_h(a)=\min\{z\in\mathcal O:S^k z=a,\ 0\le k\le h\}$。因为到达 $a$ 前的任何中间奇点也是预算内的源，(48.2) 和 [R39.1](R39_R40_signed_short_preimages.md) 的简单路径 $w\gg1$ 给出
$$
c/m_h(a)\ \le\ \max_{0\le k\le h}H_k(a)
  \ \le\ \max_{0\le k\le h}U_k(a)\ \ll m_h(a)^{-\gamma}.          \tag{48.3}
$$
若要把左边接到单层 $H_h(a)$，须处理预算尚有剩余而最小源非单位的情形。设该源在 $k<h$ 命中且非单位，必 $k\ge1$（$a$ 为单位时），可换为 $4z+1$。从单位源再向前补 $h-k$ 步，用 [Valbuena 的单位柱下界](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md)，故对非周期单位 $a$ 甚至有 $H_h(a)\gg1/m_h(a)$。不向非单位目标作此推广。

## R48.3 同一逃逸上的时间平移（L107）

任取一条无重复的正奇轨 $a_i=S^i a_0$，从单位起步。记 $W_i=w_i(a_0)\downarrow W_\infty>0$。对 $V=H,U$ 分别取 $B_i=W_i,1$，定义
$$
F_i(j)=V_{i+j}(a_i)/B_i,\quad j\in\mathbb Z,\qquad
 d_i=d(P(a_i)).
$$
以下论证对两种 $V$ 分别成立。若 $m>i$，则
$$
F_m\ge F_i,\qquad
 \|F_m-F_i\|_\infty\asymp d_m-d_i.                                 \tag{48.4}
$$
因而 $F_i$ 一致收敛到 $F$，误差与 $d(D)-d_i$ 同阶，$D=\bigcup_iP(a_i)$ 为该会合分量。若不调用分量密度识别，只用 $\lim_i d_i$ 即可。$F(-\infty)=0,\ F(0)\ge1/a_0$。

**逐点分解和上界。** 见 $a_i$ 的源到 $a_m$ 正好再添 $m-i$ 步，$H$ 的权多乘 $W_m/W_i$。故两项相减恰剩 $P(a_m)\setminus P(a_i)$ 中深度 $m+j$ 的源，按 $1/z$ 或 $w_{m+j}(z)/z$ 加权再除 $B_m$。先看相邻层 $i,m=i+1$。深度零仅 $a_m$，其倒数由 [L081 (38.1)](R38_finite_sources_fresh_cuts.md) 控制。正深度的源都在主轨外，且其整个盆均在新层内。单位源以同深反链及逐根下界求和。非单位源改为 $4z+1$ 或 $16z+5$，均为单位且保持同一后继，至多一项落在主轨 $a_i$ 上。每种变换单射，至多常数倍损失。把相邻层界相加即得一般上界。

**反向不等式。** 固定 $i,m$ 后取 $X\to\infty$。因为乘二不改变对奇根的访问性，新层在 $[1,X]$ 奇源上的倒数和为 $(d_m-d_i)\log X/2+o(\log X)$，由减去偶部或部分求和得出。由 L074 固定目标首达钟的紧性，存在绝对 $C$ 使首次命中 $a_m$ 用多于 $C\log X$ 奇步的这部分倒数和是 $o(\log X)$。具体地在每个二分壳先用壳自身的对数门槛，奇步数不超过快捷步数，再作 Cesàro 求和。简单路径权 $w\gg1$，故在 $0\le m+j\le C\log X$ 上平均差值即得下界。此处未交换移动根与源截止。极限分量质量识别沿用 R44 的固定锚耗尽，亦可由 L100 对不见任何低奇点的统一尾，先纳入有限个与 $D$ 相交的低标签再取极限。负端趋零来自一致逼近及每个 $F_i$ 的负端截断。正性至少由源 $a_0$ 给出。

**进一步保留各层独立的预算。** 任取 $0\le n_0<n_1<\ldots$，$E_i=P(a_{n_i})\setminus P(a_{n_{i-1}})$，令 $q_i(K_i)$ 为 $E_i$ 中至多 $K_i\ge0$ 奇步首次到达本层末点的最小奇源，$D_i(K_i)$ 为 $F_{n_i}(j)-F_{n_{i-1}}(j)$ 在 $0\le n_i+j\le K_i$ 上的最大值。则
$$
D_i(K_i)\gg1/q_i(K_i),\qquad
 \sum_{i:q_i(K_i)>Y}D_i(K_i)\ll Y^{-\gamma'}                       \tag{48.5}
$$
对某绝对 $\gamma'>0$ 成立。每层取实现最大值的那个深度。所有这些源到末点的奇段都在本层，且全程 $>Y$，否则中途已有更小源。主轨上的点每层至多一个，合计由 R39.1 的简单轨倒数尾控制。余下的单位源盆在各层内部且两两不交。非单位提升同上，两种提升至多一个落入主轨，因正轨上给定后继至多有一个主轨前件。此时在 (48.2) 的证明中把 $B$ 换成整条奇轨，R39.1 给 $\#(B\cap[1,Z])\ll Z^\theta$ 对某 $\theta<1$ 成立，故同一次 L100 估计控制所有层。左式只取最小源一词。

这说明按任意预算读出的大增量都要付出小标签。若想靠逐层提高深度累积出矛盾，需要证明低源本身的真实新接入，单纯把已知高段的预算解开没有给出这项存在性。

## R48.4 新纪录的极限和位置（L108）

每个逃逸会合分量 $D$ 选一条如上代表。由 (48.4) 定义
$$
J_D^V(j)=B_\infty [F(j)-\sup_{t<j}F(t)]_+,\qquad j\in\mathbb Z.
$$
沿同一分量改选代表只会平移整张表，因为合流后使用的是同一组原始目标及深度。表项非负，可求和，总和为 $B_\infty\sup F>0$。对每个固定整数 $j$，
$$
r_n^V(a_{n-j})\longrightarrow J_D^V(j).                          \tag{48.6}
$$
事实上取 $i=n-j$，左边与 $J_D^V(j)$ 的差绝对值至多 $2 B_i\|F_i-F\|_\infty+|B_i-B_\infty|\sup F$，只要 $i\ge0$。故只需 $i\to\infty$，允许 $j$ 变化。

**没有遗漏的大纪录。** 若 $a$ 为奇周期点，圈长 $\ell$，把第 $n$ 层按首次命中与已绕圈分开。后者恰为 $V_{n-\ell}(a)$ 乘完整一圈的权（$U$ 取 1，$H$ 取 $w_\ell(a)<1$），已由旧纪录覆盖。非周期点只有首次命中。因此两种情形均有 $r_n^V(a)\le\sum_{A_n(a)}1/z$。若纪录至少 $\epsilon$，由 (48.2) 取固定 $Y=Y(\epsilon)$，必有一条首次路途中经过 $q\le Y$。故 $a$ 在有限条实际前轨上。

对 $H$，每个固定目标的纪录趋零。非周期点由 (48.2) 有界，周期点再求几何级数即可。对 $U$ 的非周期点也如此。上述有限条前轨中的最终周期轨、合流前的有限段就此处理。余下只有有限条逃逸尾。在任一尾上，若目标下标趋于无穷却 $|n-i|\to\infty$，(48.6) 的一致误差和 $J_D^V$ 的可求和性使纪录趋零。因此任意固定阈值以上，最终只能在有限多条代表尾的有限多个时间偏移上看到纪录。

给每张表按数值从大到小排列，缺项补零。对每个 $\epsilon$ 只要保留上述有限项，逐一用 (48.6)，其余在两端都 $\le\epsilon$（对极限端可先用 $\epsilon/2$ 做截取）。不同分量或不同偏移对应的目标最终不同。排序不会放大最大误差，故有
$$
\operatorname{sort}(r_n^H(a):a\in\mathcal O)
 \ \xrightarrow{\ell^\infty}\
 \operatorname{sort}(J_D^H(j):D\text{ 逃逸},j\in\mathbb Z).           \tag{48.7}
$$
每层排序有意义，固定深度时 $H_n(a)\le3^n/a$。$U$ 若只列非周期点同样成立。特别是 $E_n$ 收敛到右侧最大项，空表视为零。该证明不需固定点普通极限 #176，也不使用任何时刻的周期分类作计算输入。

## R48.5 把额外循环一起检出（L109）

若有额外奇圈 $\Gamma$，令 $M_n=\max_{a\in\Gamma}U_n(a)$。取实现 $M_{n-1}$ 的 $b$，$a=S(b)$。每个圈点都是单位，每个 $a$ 选一个圈外单位奇前驱 $z_a$。存在性由 $2^e a\equiv4,7\bmod9$ 的两类指数给出，只有一个圈内前驱。按最后一步拆开
$$
U_n(a)\ge U_{n-1}(b)+U_{n-1}(z_a)\ge M_{n-1}+c_\Gamma .
$$
这里 $c_\Gamma>0$ 用有限个 $z_a$ 上的单位柱下界及 $U\ge H$，零深也取入最小值。$M_k$ 严格递增，因此 $a$ 的全部旧读数都不超过 $M_{n-1}$。这给每个 $n$ 至少一个 $a>1$ 的正纪录 $\ge c_\Gamma$。逃逸时由 (48.6) 取一个正表项即可。G001 成立时所有 $a>1$ 非周期且没有逃逸，(48.7) 的 $U$ 版本适用。

对每个 $n$ 定义有限有理数 $Q_n$。只保留 $1<a\le 8^n$ 的奇数，对全部 $0\le k\le n$ 仅取总赋值 $s\le12n$ 的合法长度 $k$ 的逆词，以实际 $1/x$ 求和，再取各根第 $n$ 层新纪录的最大值。则
$$
\left|Q_n-\sup_{a>1,\ a\in\mathcal O}r_n^U(a)\right|\le 3\cdot2^{-n},
 \qquad
 \boxed{\quad G001\ \Longleftrightarrow\ \liminf_n Q_n=0
                    \ \Longleftrightarrow\ Q_n\to0.\quad}           \tag{48.8}
$$
确实每个词 $1/x\le4^k2^{-s}/a$，删去的根在第 $n$ 层有 $U_n(a)\le4^n/a$。任一保留根及深度上，长赋值词和至多
$$
4^k(3/4)^{12n}\left(\sum_{e\ge1}(2/3)^e\right)^k/a
 \le [8(3/4)^{12}]^n < 2^{-n}.
$$
取旧值最大再相减至多损失两份误差。这是有限性界，不建议按此规模穷举。一般 $3x+b$ 图不能直接调用这里的单位柱和 L100。以 $b=5$ 的两圈作形式检查，去掉乘积后绕圈系数仍等于一，正好保留额外循环会积累质量的可能性。

### 下一步要证什么

用纯三进递推先试无逃逸的 $E_n$。对 $x$ 奇，起始有符号量是
$$
H_1(x)-H_0(x)=\frac{1_{x\equiv2\bmod3}-1_{x\equiv0\bmod3}}x.
$$
若 $Lf(a)=\sum_{Sx=a}\frac{3x}{3x+1}f(x)$，则第 $n$ 次差等于 $L^{n-1}(H_1-H_0)$。更精确地
$$
r_n^H(a)=\left[\min_{1\le t\le n}
       \sum_{k=n-t}^{n-1}L^k(H_1-H_0)(a)\right]_+.                \tag{48.9}
$$
因此只须在同一目标上找到一个向前回看的长度，使有符号和足够小。对每个固定目标都成立，统一性是唯一没有从该分解得到的步骤。单层正部上界可能更强，要保留最小化的自由。对于 $U$ 换成无权推前 $L_0 f(a)=\sum_{Sx=a} f(x)$ 和真实 $U_1-U_0$。两者初始差不可混用。

**能否直接用 R47？** (48.9) 若逐项取绝对值，$|H_1-H_0|$ 在三进单位 2 类等于 $1/x$，任取这种逃逸源，其一项就在指定轨上永久保留绝对正量。任一假想逃逸分量都能取到这种源，因为沿轨若连续奇赋值全为偶数则每步至少除四，最终必降到 1。取奇赋值的一步，其像模三为 2。L104 控制短段重数，L105 控制最坏单个三进原子，均不提供正负配对。下一轮应直接试两个同根源类之间的带权输运，允许在旧深度间选择。

## R48.6 有向测试的近距离配对障碍（N4801）

回到 #345、#348。先由 $A(m)=81m+2,\ B(m)=729m+20$ 得相邻根
$u=8A(m)=648m+16,\ v=u+1$，三快捷步分别到 $A,B$。若失败，则两根异色。最强的直接配对设想是，利用 #348 同一斜率的短窗，在大量 $v$ 源旁找到一个距离为逆增长尺度 $G$ 的 $o(G)$ 的 $u$ 源，把小偏移交给 #345 的转向。以下反例限制这一步。

令 $H$ 大，选 $m\asymp3^H$ 满足
$$
u\equiv23/128\pmod{3^H}.
$$
因 $648=8\cdot81,\ 16\cdot128\equiv23\bmod81$，解为模 $3^{H-4}$ 的单类。考虑最多 $H/2$ 次逆奇步的合法词，允许任意总赋值 $s$ 及任意额外的源端加倍。源写为
$$
z=G(y-r),\quad G=2^s/3^h,\quad
 r=\sum_{i=1}^h3^{i-1}2^{-e_1-\cdots-e_i},\quad
 0\le r\le(3/2)^h-1,\qquad y=u,v .
$$
额外加倍计入 $s$ 而不计入 $r$。

对 $u$ 的每个 $h\ge2$ 词，把根换为有理数 $23/128$。每层合法性只用起点模 $3^h$，所以仍合法于三进整数环。首个 $e$ 必偶。若 $e=2$ 得 $-3/32$，三的倍数无法再走。若 $e=4,6$ 分别得 $5/8,7/2$，更大偶指数给正整数。$5/8$ 只容偶指数，$e=2$ 到 $1/2$，再大即正整数。$1/2,7/2$ 下一步给非负整数，零不能再走。故最终值非负，即 $r_u\le23/128$。对 $v$ 取前两指数 $(1,1)$，合法且两步后仍为单位，因为模 $81$ 起步为 17，依次得到 11 模 27、7 模 9。此支 $r_v\ge5/4$。同斜率必同奇步数，故
$$
z_u-z_v\ge 9G/128.                              \tag{48.10}
$$
若斜率不同，置 $G_*=\max(G_u,G_v)$。比值是 $2^d3^e$，$|e|\le H/2$。比值在 $[1/2,2]$ 内时，约分后分子分母均至多 $2\cdot3^{H/2}$；其余显然。故两斜率差至少 $G_*/(2\cdot3^{H/2})$。在物理高度上，主项差至少 $G_*u/(2\cdot3^{H/2})$，误差至多 $O(G_*(3/2)^{H/2})$，仍相隔 $\gg G_*$。

**该分支可以很大。** 条件使用 [#10 v3 Thm.2](https://rstation.ai/problems/collatz/papers/10/v3) 的固定总赋值联合下界。令 $\log_2 W=cH,\ 0<c<(2-\log_2 3)/2$，$h_0=\log_2 W/(2-\log_2 3)$。对 $|h-h_0|\le\sqrt{h_0}$ 取 $s=\lceil\log_2 W+h\log_2 3\rceil$。先走上述两步，在剩余单位根上取长度 $h-2$、总赋值 $s-2$，距中心 $O(\sqrt h)$。每层有 $\gg W/\sqrt h$ 个不同源，因为固定总赋值和长度时合法词可由正向恢复。不同层斜率不同，对同根也由前述主项差互不相交。因此合计 $\gg W$ 个源远离整棵允许的 $u$ 树。各层分布在不同物理窗，不能报成单个短窗的线性密度。

**限制。** 未断言这些 $m$ 满足 $F(m)$，也没有排除只取 $v$ 的其它分支、换一个好根、或更深的逆路。反例排除了对任意原测试参数和这批浅层祖先统一逐点贴近的方案。#345 的 $s$ 收费总重数未知，#348 的数量下界本身仍小于可容许的例外数。

## R48.7 五倍期限的有限区间傅里叶不等式（L110）

将 [#275](https://rstation.ai/problems/collatz/papers/275/v1) 的父子记账与 [#348](https://rstation.ai/problems/collatz/papers/348) 的跨分辨率旋转比较一起使用。此处完全保留两个不同的实际截止时间。令
$$
f_j(x)=1_{\{\tau_1(\lceil2^jx\rceil)\le5j\}},\qquad 1<x\le2,
 \qquad p_j=\int_1^2 f_j(x)\,dx ,
$$
$\tau_1$ 是快捷首达钟。令 $u_j$ 为 $(2^j,2^{j+1}]$ 中已获证而奇子 $2t-1$ 在 $5(j+1)$ 步内未获证的父亲比例，分母为全部父亲。定义 $d_j=\int_1^2|f_{j+1}-f_j|\,dx$。偶子必继承，故损失测度 $u_j/2$，
$d_j=u_j+p_{j+1}-p_j$。写 $g_j(t)=f_j(2^t)$，傅里叶系数在 $\mathbb R/\mathbb Z$ 上取，$\alpha=\log_2 3$。对任意 $k,L\ge1$ 有绝对常数
$$
\boxed{\ \sum_{q\in\mathbb Z}\min(1,L^2\|q\alpha\|_{\mathbb R/\mathbb Z}^2)
      |\widehat g_k(q)|^2
 \ll\sum_{j=k}^{k+L+7}u_j+p_{k+L+8}-p_k.\ }                        \tag{48.11}
$$
这里右边最后两项也在同一个常数因子内。证明不需任何外部轨道估计。

**第一步，短窗付清准确截止差。** 在 $(1,2]$ 写 $R x=3x/2^i,\ i=1,2$ 使像仍在此区间。按 $r$ 层的 $x$ 和 $Rx$ 所在格以及 $i$ 的取值作公共细分。所有边界在 $1/(3\cdot2^r)$ 网格上，每段长度在 $2^{-r}/3$ 与 $2^{-r}$ 之间。取 $n=r+5$，每段可选一个奇 $c$ 使 $c/2^n,(c+1/3)/2^n$ 都在内部。于是 $y=T(c)=(3c+1)/2$ 满足
$$
y/2^{n+i-1}=R((c+1/3)/2^n).
$$
从两个粗格向下比较到 $c,y$ 对应的层。任一步出现异色，收费给相应 $d_j$。具体地，各段的 $c$ 互异，$y$ 也互异，按 $i$ 分开时在第 $n$ 或 $n+1$ 层每个样点对应一个整格，该格上的祖先差值相同。每个样点代表的原段长度至多 $2^{-r}$，故付费至多固定倍的这些 $d_j$。端点按上取整约定。

$c$ 获证等价于 $\tau_1(y)\le5n-1$，而 $y$ 的截止为 $5(n+i-1)$。若二者异色，则 $5n\le\tau_1(y)\le5n+5$，于是 $c$ 未获证但其偶孙 $4c$ 必在 $5(n+2)$ 内获证，在两条偶边中至少有一次变化，仍由 $d_n,d_{n+1}$ 支付。Lebesgue 与 $d\log_2 x$ 在此区间密度可比。合并得
$$
\|g_r(\cdot+\alpha)-g_r\|_1\ll\sum_{j=r}^{r+7}d_j.           \tag{48.12}
$$

**第二步，改在细层旋转。** 令 $D=\sum_{j=k}^{k+L+7}d_j$。在 $k\le m<k+L$ 中选八层和 $\le8D/L$ 的 $m$。有 $\|g_k-g_m\|_1\ll D$。先传至 $m$ 层，再转 $1\le h\le L$ 次，最后传回，精度损失 $\ll D+hD/L$。二值函数差的 $L^1$ 范数等于 $L^2$ 范数平方。用 Parseval 并平均 $h$，
$$
L^{-1}\sum_{h=1}^L|1-e^{2\pi ihv}|^2\gg\min(1,L^2\|v\|^2).
$$
若 $L\|v\|\le1$，可用前半段正弦线性下界（$L=1$ 单算），其余用几何和上界 $1/(2\|v\|)$。代回即为 (48.11)。

**留下的数学问题。** 若 $L=k$ 时左侧在每个大 $k$ 有固定正下界，对 $k=2^j$ 加总即可得 $\sum_{j<K}u_j\gg\log K$，因右侧的 $d_j$ 区间重叠有界且总和与 $\sum u_j$ 相差至多一。若仅知反例使两色都占正比例，则只知非零频率总能量有下界。仍需排除大部分能量落在 $\|q\alpha\|\ll1/k$。反过来，若有 $L\to\infty$ 的窗口满足 $D=o(1)$，则对每个 $\lambda>0$，$\|q\alpha\|\ge\lambda/L$ 上的能量均为 $o(1)$。仅靠两色比例不能排除此事，取高频近共振方波 $1_{\{\{qt\}<1/2\}}$，其一次旋转代价为 $2\|q\alpha\|$，可任意小。方波未必能来自真实证书。这一结果没有把 #275 的迭代对数结论无条件改成对数。

## 接续卡

优先读下方 R48.8 新增的全体目标估计 (48.13)–(48.17)，再看 (48.7)–(48.9)。首选试验是对同一真实根的有符号三进层差作比较，允许回看长度随根变化。次选用 (48.11) 测试真实布尔函数的近共振集中。#345 的收费要控制重数，(48.10) 只给一个条件未筛选的障碍。原长接入工作可在有新低源机制时重开。完整排序及尚未摸到的细节见 [全路线深审](../ROUTE_REVIEW_R48.md)。

## 定向补查 02｜能否把最大项升级为全体目标的无归一化能量

欲证 (48.7) 在任意固定 $p>1$ 的 $\ell^p$ 下成立，不排除周期根，不预先筛出小祖先。量化问题是每个深度 $n$ 上，能否按盆地密度 $t<d(a)\le2t$ 对新纪录的一次方求和得到与 $t,n$ 无关的上界。另查圈上循环一周后的重复收费。

补查 record increments new maxima ternary atom energy、Valbuena squared masked nonperiodic、chain predecessor antichain、rooted tree dyadic stopping chains comparable masses Carleson。最接近的 [Valbuena 基础表 27–28](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 是掩码平方能量，#176 是特定权重矩，[#346](https://rstation.ai/problems/collatz/papers/346) 计单轨上的加法碰撞。[树上 Hardy 不等式](https://ems.press/content/serial-article-files/40200) 关注树上的加权嵌入，不自动满足本处的盆地差条件。这里直接使用已保存的真实根嵌套和不交性，不调用外部嵌入定理。**准备就绪。**

## R48.8 全体目标的纪录能量（L111）

**加强。** (48.7) 实际在每个 $1<p<\infty$ 的 $\ell^p$ 范数下成立。特别地，不需 $1/n$ 归一化，也不需剔除任何小源或周期根，
$$
\lim_{n\to\infty}\sum_{\substack{1\le a<2\cdot3^n\\a\ {\rm odd}}}
 \frac{[\rho_n(a)-\max_{0\le k<n}\rho_k(a)]_+^p}{a^p}
 =\sum_{D\ {\rm 逃逸}}\sum_{j\in\mathbb Z}J_D^H(j)^p .               \tag{48.13}
$$
右边为零当且仅当不存在逃逸。对 $U$ 去掉 $a=1$，用 (48.8) 的有限读数对**全部保留根求 $p$ 次方和**替代最大值，所得量的下极限为零当且仅当 G001。这个版本把最坏一根的问题变成了没有增长分母的正项和。下面的估计达到一致有界，仍差趋零。

**一条无重复链。** 令 $M_n(a)=\max_{0\le k\le n}V_k(a)$。对非周期奇单位 $a$，
$$
M_n(a)\ll d(a).
$$
对 $H$ 可与 #12 Cor.5 比较。直接证明同 (48.2) 第一界，仅须把同深单位源的互斥盆装入 $P(a)$，非单位用 $4z+1$ 提升，零深用逐根下界。此证同样适用于 $U$。对一条非周期奇单位链 $a_0,\ldots,a_m$，取 R48.3 的 $B_i$。相邻层分解以及相邻差集上界只用到有限简单链，故
$$
M_n(a_i)/B_i-M_{n-1}(a_{i-1})/B_{i-1}\ll d_i-d_{i-1}\quad(1\le i\le m).
$$
这也可直接按每个 $0\le k\le n$ 拆旧源与新源，旧源深度为 $k-1$，零深全是新源。于是
$$
\begin{aligned}
 \sum_{i=0}^m r_n^V(a_i)/B_i
 &=M_n(a_0)-M_{n-1}(a_m)/B_m\\
 &\quad+\sum_{i=1}^m\{M_n(a_i)/B_i-M_{n-1}(a_{i-1})/B_{i-1}\}
 \ll d_m.                                                        \tag{48.14}
\end{aligned}
$$
这一步只对最大值的实际增量求和。若改成每个 $V_n(a_i)$，望远镜差式消失。

**按密度分组。** 在 $t<d(a)\le2t$ 内只看非周期奇单位，两点若可比，中间各点仍在带内。两条不可比的来臂不可能在带内合并，否则合并点的盆含两个不交的质量各 $>t$ 的盆。故连通部分都是链，异链之间任取两点的盆不交，链数至多 $1/t$。对每条链的任意有限子段使用 (48.14)，得
$$
\sum_{\substack{a\ {\rm 非周期}\\ t<d(a)\le2t}}r_n^V(a)\ll1,
 \qquad \sup_{t<d(a)\le2t,\ a\ {\rm 非周期}}r_n^V(a)\ll t .            \tag{48.15}
$$
零密度非单位在正深无新纪录。无穷链只取有限和的上确界。

**周期根单独加总。** 圈上写 $b\to a$，$\lambda_b=3b/(3b+1)$ 或 1。令 $I_a$ 为所有圈外奇前驱，$S(z)=a$。直接由最后一步
$$
M_n(a)\le \lambda_bM_{n-1}(b)+1/a+\sum_{z\in I_a} M_{n-1}(z).
$$
对单位 $z\in I_a$ 用 $M_{n-1}(z)\ll d(z)$。非单位仅在零深有贡献，对每个 $z$ 用 $4z+1,16z+5$ 中圈外的单位，其盆下界控制 $1/z$，有界重数。$1/a$ 同样用指数 $1\le e\le6$ 的一个圈外单位前驱控制。所有圈的所有直接圈外单位前驱盆两两不交，因为恰记录首次入圈前一步。先对每个整圈加总，$\lambda_b\le1$ 使旧纪录项扣净，再对有限多个圈求和，得
$$
\sum_{a\ {\rm 周期}} r_n^V(a)\ll1.          \tag{48.16}
$$
这里从未假设周期个数有限或可枚举完。

**升级收敛。** 对 $0<\delta<1/2$，按二幂 $t$ 分带，$t\le\delta$ 用 $O(t^{p-1})$，$t>\delta$ 用 $O(\delta^{p-1})$ 和带数，周期用 (48.16)，得到
$$
\sup_n\sum_{a:r_n^V(a)\le\delta}r_n^V(a)^p
       \ll_p\delta^{p-1}(1+\log(1/\delta)).                         \tag{48.17}
$$
因此 (48.7) 的逐大项收敛可直接升级，$U$ 的非周期部分也一样。对 $H$ 在 $a\ge2\cdot3^n$ 的遗漏各项最多 $O(2^{-n})$，由 L105 的最大原子界 $\rho_n\ll(3/2)^n$ 得到，故只需首个奇周期。对 $U$ 在 $a>8^n$ 的遗漏各项至多 $2^{-n}$，而有限表内每项的截词误差由 (48.8) 的计算至多 $2^{1-n}/a$，故误差的 $\ell^p$ 范数趋零。G001 下全体 $a>1$ 都是非周期点，走 $U$ 的零极限。反方向用 (48.8) 的单个正纪录下界。

### 新的首选试验

(48.13) 在 $p=2$ 给出具体的有限二次式。若能直接把其下极限压到零便排除逃逸。要优先保留正部与全部旧层的最大值。把最大值用任何较小的旧层凸组合下界替换，仍给充分上界。先比较 $n-1$ 和一个可随根变化的旧层，检验同一根上两个比较的正部能否同时很大。若丢弃权 $1/a^2$、先按整周期平均，或允许随 $n$ 增长的归一化，则已丢失检验所需量级。对 G001 可直接试有限 $U$ 的同一能量。

**面积与形状的区别。** 对每个逃逸分量，$\sum_j J_D^V(j)=B_\infty\sup F\asymp d(D)$。上界由 (48.14) 前的逐根估计及简单路乘积下界。下界用 (48.4) 反向证明中相同的奇源平均，把差集直接换为 $P(a_i)$，再令 $i\to\infty$。这给 (48.13) 右端的可求和性提供另一种解释。面积可受控仍容许正纪录分散到许多偏移。

**实试结果。** [有限整数试验](../../runs/R48_records.md) 给第 5 层平方和 $<0.001589$，第 6 层 $>0.001847$。有限首周期能量并非逐层不增。前 14 层最大纪录严格下降，只作有限观察。
