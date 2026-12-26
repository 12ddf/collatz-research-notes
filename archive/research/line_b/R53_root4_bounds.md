# R53｜根 4 逆像的独立估计

2026-12-24 上海。前件 [R52.5–6](R52_fork_survival.md)、[T006](../../tasks/T006_predecessor_decay.md)、[F-39](../FAILURE_ARCHIVE.md)。项目发起人提出既然根 1 和根 4 只差已知圈，$A_n\to\kappa d(G)$ 的归一化本身是否推进了全猜想。

## 接续卡

先读 (53.1)、(53.3)、(53.13)–(53.14) 和 (53.10)。1 与 4 去掉已知圈只差两步，R52 的阈值与 $d(G)=1$ 仍是同一缺口。本轮把每层按奇出发次数保留，证明高处实际二分偏差的全部幂矩可和，从而构造 $C_n\le A_n$。它和 $A_n$ 同极限，且未来总下降量小于任意固定的 $n$ 负幂（充分大 $n$）。**没有给出有效起点或到上限的距离**。另有 (53.11) 的短层预测及 (53.16) 的未截断下降筛查。固定有界二次矩的逐组策略已排除。

[路线判断](../ROUTE_REVIEW_R53.md) · [有限读数](../../runs/R53_transport.md) · [F-40](../FAILURE_ARCHIVE.md) · [下轮目标](../../tasks/T006_predecessor_decay.md)。G001 未解决。

## 文献开工检查

**待证。** 快捷图 $T(2k)=k,\ T(2k+1)=3k+2$。取 $A_n=\sum_{T^nx=4}x^{-1}$、$\kappa=\frac12\ln(4/3)$。对任意 $\epsilon>0$ 选固定末段 $s$，先试沿无界 $m$ 得 (52.17) 的截尾权重下界 $\kappa-\epsilon$，同余仍用全部 $2m$ 位。再试直接控制 $A_n$ 的下行偏差。特别检查能否从已知数据独立于未知 $d(G)$ 得定量界、何时只能恢复旧等价。区分第一到达 1 和指定日期在 1。文献待查。

**直接同题。** 复查 [#10 v1 Thm 2](https://rstation.ai/problems/collatz/papers/10/v1) 及其[讨论](https://rstation.ai/r/collatz/posts/19)，按其输入 J，三进单位联合原子在中央赋值有未数值化的一致正下界。[#19](https://rstation.ai/problems/collatz/papers/19) 的完整仿射律与固定剩余类区分，不能换平均。[#429 v1](https://rstation.ai/problems/collatz/papers/429/v1) (3)–(4) 有针对性的整壳符号估计及定点逆层缺额表达，(2) 排除晚像。下文应标明与它的交叉处。以上均按预印本看待。
    
**跨域。** 查 affine random walk pointwise stationary density, harmonic function, signed series, uniform integrability, renewal on oriented tree。比对 [树仿射群上的更新定理](https://sbroffer.perso.math.cnrs.fr/articoli/ren-tree.pdf)、[鞅与停时](https://mathweb.ucsd.edu/~bdriver/285_S2016/Lecture%20Notes/285notes.pdf#page=142) 与 [#195](https://rstation.ai/problems/collatz/papers/195) 的逆图割。独立步长或任意割不能直接用于指定根一整代。

**近期稿与形式化。** 查询 Collatz canonical integer trace, basin natural density Lean, joint atoms，复查 [Valbuena 覆盖表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[目录](https://rstation.ai/problems/collatz/papers) 与前轮 28 项。固定点正性、入口尾和密度存在沿用前件。未见把缺额压至零的外部证明。此次新增复查以 #429 的 (3)–(4) 和 #10 的原子下界为重点。**准备就绪。**

**更新。** [#10 v3](https://rstation.ai/problems/collatz/papers/10) 保留 Thm 2，撤去有效性主张。12 月 24 日上海，[目录从 434 起](https://rstation.ai/api/v1/problems/collatz/papers?view=abstracts&from_number=434&sort=new&limit=100) 返回空。对照 [#176](https://rstation.ai/problems/collatz/papers/176/v1) 的折扣位置律、[有效性讨论](https://rstation.ai/r/collatz/posts/25) 和本项目 [R49 (49.20)](R49_signed_depth.md)。奇步首次到 1 的层极限早已有同族结论。R52 改为快捷深度及中央奇数次。其归一化不会自行给出缺失的密度下界。

## R53.1 先分开 1、4、首次和重复

记 $R_n=\{x:T^nx=4\}$，$Q_n=\sum_{T^nx=1}1/x$，$F_n=\sum_{\tau_1(x)=n}1/x$，首达允许日期零。快捷圈 $1\to2\to1$，另有 $4\to2$。因此
$$
F_0=1,\quad F_1=1/2,\quad F_{n+2}=A_n,\qquad
 Q_{n+2}-Q_n=A_n\quad(n\ge0).                                      \tag{53.1}
$$
去掉闭圈重复时，两棵树只差前两级。若保留一切指定日到 1 的来源，则
$Q_n/n\to\kappa d(G)/2$，会线性增长。4 的作用只有切掉回路并直接使用普通逆像。由 $A_n\to\kappa d(G)$ 改写成 $\limsup A_n\ge\kappa$ 确实仍要证明 $d(G)=1$，$\kappa=\frac12\ln(4/3)=0.1438410362\ldots$ 是同一个数。与旧的 (49.20) 相比，换根、换记号、写小数一律不算减少缺口。

## 定向补查 01｜保留奇步数检验高处误差

**新检验。** 对 $a_{n,k}=A_{n,k}$，问从第 $n$ 层只拿高处的一部分，能否给**每个** $N\ge n$ 的 $A_N$ 作下界，误差只随所取高度下降，统一于所有日期。查 joint affine parity transform, marked binomial transport, moving boundary, Duhamel 和 [非齐次方程的叠加公式](https://arrow.utias.utoronto.ca/~myano/papers/yano_esc384_notes_f2021.pdf#page=174)，对照 #429 (3) 的未标记推前和 [#19](https://rstation.ai/problems/collatz/papers/19)。原来的时间和式没有保留每个格点 $k$。利用 (52.16) 的绝对矩，分开奇步数并检验真实 $T$ 逆树上的转移偏差。另试逐柱归一化下界能否达到阈值，特别查大原子的作用。准备就绪。

## R53.2 分开每层的奇出发次数后，全部高处偏差仍然可和

取 $a_{n,k}=\sum_{x\in R_n,\ k_n(x)=k}1/x$，$k_n$ 为头 $n$ 步的奇输入次数，非法下标置零。在格点 $(n,k)$ 记
$$
h=n-\alpha k,\quad\alpha=\log_2 3,\quad
 b_{n,k}=\sum_{\substack{x\in R_n,\ k_n(x)=k\\x\equiv2\bmod3}}\frac3{2x-1},
 \quad e_{n,k}=b_{n,k}-a_{n,k}/2 .
$$
其中 $b$ 是真实奇前驱的质量。偶前驱的质量恰为 $a_{n,k}/2$。所以
$$
a_{n+1,k}=\tfrac12(a_{n,k}+a_{n,k-1})+e_{n,k-1}.                 \tag{53.2}
$$
非空格内 $x=4\cdot2^h w(x)$，由 R39.1，$c_*\le w(x)\le1$。由此 $h$ 与 $\log_2 x$ 只差有界量。这里把每一格的实际有符号偏差先加完再取绝对值，绝不对每个整数分别取绝对值。

**结论。** 对每个固定 $P>0$，
$$
\boxed{\sum_{n\ge0}\sum_k(1+|n-\alpha k|)^P |e_{n,k}|<\infty.}       \tag{53.3}
$$
**证明。** 在 (52.16) 对第 $n+1$ 层奇数次 $k+1$ 作 (53.2) 的差。每个正长度二项核均与前一层精确抵消，长度零的仅余
$$
e_{n,k}=\sum_{\substack{z:t_z<\infty,\ l,u\ge0\\
            t_z+u=n+3,\ j_z+l=k+1}}D_l(z,u).                         \tag{53.4}
$$
这里 $t_z,j_z$ 是首入标签 $z$ 走至 1 的快捷步数、奇输入数，$D_l$ 用 $C=B_{1/4}$。每个非零核项最多落入一格。由简单路径的修正积，
$$
n-\alpha k = \log_2 z +u-\alpha l+O(1).
$$
对 (53.4) 内取三角不等式，用 (51.7) 的矩即得。全程没有估计从 $z$ 到 1 要多久，没有预设所有 $z$ 都能到 1。此处保留的 $\sum_k|\cdot|$ 比仅对整层的有符号和取绝对值更强。

## R53.3 一层给全体未来层的下界

令 $H\ge1$ 为对数高度，$\psi_H(h)=(1-2^{H-h})_+$，计算有限读数
$$
B_n(H)=\sum_k\psi_H(n-\alpha k)a_{n,k}.
$$
对整数 $H$，权重就是 $(1-2^{H-n}3^k)_+$，没有对数取整误差。则对每个 $P>0$ 有
$$
\boxed{\sum_{n\ge0}(B_n(H)-B_{n+1}(H))_+\le C_P H^{-P},\qquad
       A_N\ge B_n(H)-C_P H^{-P}\quad (N\ge n).}                    \tag{53.5}
$$
所有日期共用同一常数，且此式未用 $d_1$ 或 $A_n$ 极限值。没有计算 $C_P$，所以尚不能代进某个有限层给出小数证书。

**证明。** 反推一步时 $h$ 在偶边变为 $h+1$，在奇边变为 $h+1-\alpha$。按各半取权，$2^{-h}$ 的两个新值平均恰等于原值，因为 $(1/2+3/2)/2=1$。取正部为凸函数，故
$$
g_H(h)=\tfrac12\{\psi_H(h+1)+\psi_H(h+1-\alpha)\}-\psi_H(h)\ge0 .
$$
从 (53.2) 精确得到
$$
B_{n+1}(H)-B_n(H)
   =\sum_k g_H(h)a_{n,k}+\sum_k\psi_H(h+1-\alpha)e_{n,k}.           \tag{53.6}
$$
负项只能来自 $h>H+\alpha-1$ 的格，按 (53.3) 对全部日期一次性求和，得 (53.5)。特别地，若只看 $h\ge 2H$ 的格，那么所有未来层都保留至少这些格当前质量的 $1-2^{-H}$ 倍再减同一误差。这比知道 $A_n$ 有极限多给了一个可以在第 $n$ 层计算的下界项以及误差的高度尺度。

**更一般的用法。** 在 (53.6) 的第一项只在 $H-1<h<H+\alpha-1$ 非零。因此用不同日期的同一高度窄带给后续层计费不会重复。对任意有限日期集 $I\subset[0,N-1]$ 有
$$
A_N\ \ge\ \sum_{n\in I,k}g_H(n-\alpha k)a_{n,k}-C_P H^{-P}.        \tag{53.7}
$$
注意该式里要用 $g_H$，若直接取所有日期的 $\psi_H a$ 相加，会把多代相同的已保留质量重复收取。固定 $H$ 时，$\min R_N\to\infty$ 及 $A_N=O(1)$ 给 $A_N-B_N(H)\to0$。令 $N\to\infty$ 得到全期窄带总量与 $\kappa d_1$ 相差 $O_P(H^{-P})$。这最后一个等价表述本身没有增加下界。

## 定向补查 02｜固定末段的逐组下界能否逼近正确总量

查 prescribed initial ternary class、3-adic source mixing、canonical trace critical second moment、inverse generation sampling。比对 [Tao §7.1](https://arxiv.org/html/1909.03562v7#S7.SS1)、[Weaver–Wren #48 v2](https://rstation.ai/problems/collatz/papers/48/v2)、[Lean Assurance Lab #355 附件 C1326、C1331、C1332](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement) 和 [#427 附件 C1333](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement)。C1333 已允许线性多额外三进位。只需固定额外位数，下面由 P2101 给短证明以去掉预印本依赖。另查 [#9](https://rstation.ai/problems/collatz/papers/9)、[#146](https://rstation.ai/problems/collatz/papers/146)、[#429](https://rstation.ai/problems/collatz/papers/429) 的二阶矩和尾。要分开 Haar 样本、普通整数壳和根 4 一整代的倒数抽样。验算有限二次矩的逐组证书会漏掉多少。准备就绪。

## R53.4 固定三进类在逆树一整层上等分

对每个固定 $q=3^J$ 和余数 $r$，有
$$
\sum_{\substack{x\in R_s\\ x\equiv r\bmod q}}\frac1x
           =\frac{A_s}q+o_{s\to\infty}(1).                         \tag{53.8}
$$
不能只用盆地普通源等分，因为此处限制了准确日期。

**只多读固定 $J$ 个三进位。** 用 [P2101](../../reports/MATH_R21_joint_entrance_clock_clt_v1.md) 的 $D_j=\sum_{i\le j}3^{i-1}2^{-R_i}$ 和总赋值 $R_j$（本段 $R_i$ 仅指几何和）。将 $D_j$ 读到模 $3^{j+J}$，对任意模至多 1 的 $v(R_j)$ 标记，测度与其投影到模 $3^j$ 后均分提升的 $\ell^1$ 差为 $O_{P,J}(j^{-P})$。

逐层补 $d=1,\ldots,J$ 位。先证模 $3^{j+d}$ 的本原频率估计。取前 $2\lfloor j/2\rfloor$ 个赋值配对，未配单项条件固定。把 Tao 非负包络估计用在长 $j+d$ 的配对和上，限制前述配对之后的全部赋值为 1，此事件概率至少 $2^{-J-1}$。早期配对包络只依赖截至当时的配对和，后加的每对因和为 2 只有一个取法，包络为 1。于是原有配对的非负包络期望至多损失 $2^{J+1}$，仍任意幂小。标记条件下固定，未配单项相位模为 1，不涉及把原词最后一个字强行改掉。再按 P2101 的单层证明，以 $h=j+d$ 选总赋值首过 $h\log_2 3-C_P\log_2 h$ 的前缀。好前缀长度 $K\le\gamma h$，其中 $\alpha/2<\gamma<1$。整数分子互异且小于 $3^h$，前缀能量仍为多项式。余下 $j-K\gg h$ 个字与精度 $h-K$ 相差同一个 $d$，用刚证的本原界和 P2101 的 Plancherel 求和即得。该论证没有把损失 $2^{J+1}$ 当作对线性 $J$ 仍有用的界。

**回到整数源。** 在二进壳 $[2^k,2^{k+1})$ 任取子区间，只看奇源 $x$。若可能到 4，$s\ge k-2$。走 $j=\lfloor k/10\rfloor$ 个完整奇步，保留总赋值 $u$ 及落点 $y$。舍弃 $u>k/2$ 的源，代价 $O(2^{(1-c)k})$，因为头 $\lfloor k/2\rfloor$ 快捷步的奇出发数此时至多 $j$，用奇偶字双射。其余每个反读赋值词对应
$$
y=3^j2^{-u}x+D_j,\qquad
 y\equiv D_j+3^j2^{-u}r\pmod {3^jq},\qquad y\ {\rm 奇}.
$$
映射为一一对应，逆读逐步整除且保留奇性。从实区间去掉平移 $0<D_j\le (3/2)^j$ 和不足一个完整周期的两端，每词每类代价 $O(1)$，合计 $O_q(2^{k/2})$。固定 $u$，各词概率均为 $2^{-u}$。每个完整周期内，对指定 $r$ 与平均类之差，应用上述带标记 $1_{R_j=u}$ 的估计（平移高位，平均类使高位均匀）。周期数至多 $O(2^{k-u})$，故恢复词数的 $2^u$ 被消去。对 $u$ 求和，允许额外损失一个 $k$，最终对 $(u,y)$ 的计数总变差为 $O_{P,q}(2^k k^{-P})$。以 $T^{s-u}y=4$ 作有界测试，再在源端分部求和得倒数误差 $O_{P,q}(k^{-P})$。一般源 $2^i x$ 按初始偶段 $i\le k/2$ 求和，余数乘 $2^{-i}\bmod q$ 且倒数带权 $2^{-i}$，其余 $i$ 的代价 $O(2^{-k/2})$。最后用 $\min R_s\to\infty$ 求壳尾即得 (53.8)。

## R53.5 有界二次矩的逐组办法一定损失固定质量

**被检验的办法。** 固定末尾 $s$，以 $y\in R_s$ 标最后 $s$ 步。先令中央层参数 $m\to\infty$。按 (52.19) 的柱证明，若用精确倒数权，该组在 $L_m$ 中极限为 $\kappa p(y)$，$p(y)$ 为曾到 $y$ 的自然密度。只用末尾修正时组极限至多此值。故即使把可用的逐组上限放宽至
$$
G(y)=\kappa y p(y),
$$
凡逐组给下界 $0\le h_s(y)\le G(y)$ 后按 $1/y$ 求和的方法，总损失至少要面对
$$
\Delta_s=\kappa d_1-\sum_{y\in R_s}h_s(y)/y
          =\sum_{y\in R_s}(G(y)-h_s(y))/y,\qquad
 M_s=\sum_{y\in R_s}h_s(y)^2/y.                                      \tag{53.9}
$$
等式使用同一层各盆互不相交且只漏有限个更早的源。以下结论不要求 $h_s$ 是周期表，允许逐点知道任意多的外部资料。

**结论。** 存在 $c_0>0$，对每个固定整数 $j\ge0$ 有
$$
\boxed{\liminf_{s\to\infty}
       (M_s+2^{j+1}c_0\Delta_s)
             \ \ge\ c_0^2\kappa d_1(2/3+j/3).}                       \tag{53.10}
$$
特别地，若 $M_s$ 一致有界，即使沿子列也不能把损失做成零。若 $\Delta_s\to0$，则 $M_s\to\infty$。对 $M_s\le M$ 的层取固定 $j$ 使右侧超过 $M+1$，即得损失的显式形式 $2^{-j-1}/c_0$ 的下极限界。常数依赖项目原采纳的单位下界，未作数值化。

**证明。** 取 $u=1_{3\nmid y}$，
$$
\mathcal L f(y)=\tfrac12 f(2y)+\tfrac32 1_{y\equiv2\bmod3} f((2y-1)/3),
 \quad H_0=u,\quad H_{j+1}=\max(u,\mathcal L H_j).
$$
固定周期函数按三进整数解释。对根 4 及其后代，所有点皆非周期，故
$$
G(y)=\tfrac12G(2y)+\tfrac{3y}{2y-1}1_{y\equiv2\bmod3}G((2y-1)/3)
       \ge \mathcal L G(y).
$$
[Valbuena 第 22 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 沿用 R36 中的统一单位下界 $G\ge c_0u$，只取 $c_0=3\kappa/(128K_{\rm seed})$ 即可。由此 $G\ge c_0H_j$ 对所有 $j$ 成立，且 $H_j\le2^j$、周期整除 $3^{j+1}$。

在完整周期上以 $\mathbb E$ 表示均匀平均。平方两项的对角贡献分别为原平方矩的 $1/4$ 与 $3/4$。交叉项在 $y\equiv2,8\bmod9$ 时两个输入均为单位，故
$$
\mathbb E H_{j+1}^2\ge\mathbb E(\mathcal L H_j)^2
 \ge\mathbb E H_j^2+\tfrac32\cdot\tfrac29
 =\mathbb E H_j^2+\tfrac13.
$$
逐点有 $h_s^2+2^{j+1}c_0(G-h_s)\ge c_0^2 H_j^2$。除以 $y$ 相加，先固定 $j$ 用 (53.8)，再用 $A_s\to\kappa d_1>0$，便得 (53.10)。

**和早期平方矩障碍的区别。** 此处直接限制在去掉已知圈后、会走到 4 的同一代真实整数。即使逐组估计允许在不同末段上取不同系数，哪怕系数本身无界，只要二次矩有统一上界，仍会输。结论不涉及只证一整组之和的下界、允许不同组之间有超额和不足的比较，或随 $m$ 联动而未逐柱成立的估计。

**只排有界系数还有简证。** 若只需排除 $h_s\le B$，可不假设 (53.8) 的高精度部分。由 $A_{s+1}-A_s\to0$ 和 $\min R_s\to\infty$，
$\sum_{y\in R_s,\ y\equiv2(3)}1/y\to\kappa d_1/3$。
取 $j$ 使 $c_0(3/2)^j>B+1$。任一 $x\equiv-1\bmod3^{j+1}$ 可反走 $j$ 个奇前驱且末点为单位，所以 $G(x)\ge c_0(3/2)^j$。令 $L=2\cdot3^{j+1}$，对 $y\in R_{s-L}$ 的单位点，选 $0\le i<L$ 使 $2^i\equiv2^L y+3\bmod3^{j+2}$（2 在这里为原根，由 $v_3(4^{3^b}-1)=b+1$ 即得）。则
$x=(2^L y-2^i)/3$ 是恰一个奇步的 $L$ 步真实前驱，属于该高值类，且 $1/x\ge3\cdot 2^{-L}/y$。不同 $y$ 所给 $x$ 不同。故 $\liminf_s\Delta_s\ge 2^{-L}\kappa d_1$。这也验证了高值没有被选取根 4 的操作自动删光。

## 定向补查 03｜中央层可否用显著短的层预估

问第 $2m$ 层的 $L_m$ 是否能由第 $r\ll m$ 层的完整奇输入数表估计，误差在临界尺度仍小。检索 inverse tree central atom, reciprocal first visits, binomial heat kernel and moving boundary，对照 [#10](https://rstation.ai/problems/collatz/papers/10)、[#355 的 C1345](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement) 与 [随机游走估计](https://math.uchicago.edu/~lawler/srwbook10.pdf#page=26)。以下要比较的两张表都是**固定整数根 4 的实际逆像表**。只用 (53.3) 和普通二项式尾，准备就绪。

## R53.6 从约平方根深度预估平衡层，并给未来层下界

令 $b_t(i)=2^{-t}\binom ti$，非法下标为零，区别于 (53.2) 的双下标 $b_{n,k}$。记 $d_0=1-\alpha/2>0,\ \lambda=d_0/2$。令
$$
P_{m,r}=\sqrt{\pi m}
       \sum_{\substack{k\\ r-\alpha k\ge \lambda r}}a_{r,k}\,b_{2m-r}(m-k).
$$
对每个 $D>0$，取充分大的 $C(D)$，则一致于
$C(D)\sqrt{m\log(2m)}\le r\le m$ 有
$$
\boxed{L_m=P_{m,r}+O_D(m^{-D}),\qquad
 \inf_{N\ge r} A_N\ge
  \frac{1-2^{-\lambda r/2}}{\sqrt{\pi m}\,\max_i b_{2m-r}(i)}
             L_m-O_D(m^{-D}).}                                    \tag{53.11}
$$
第二个主因子为 $(1-2^{-\lambda r/2})\sqrt{1-r/(2m)}(1+O(1/m))$。取 $r=\lceil\sqrt m\log(2m)\rceil$，第一个估计对每个 $D$ 最终成立，第二个主因子趋于 1。特别是为了近似单一平衡层，可以只反读到约平方根深度，且计算时不使用未知密度。结论针对归一化计数的渐近误差，未提供小 $m$ 的有效舍入阈值。

**证明。** 迭代 (53.2)，精确得到
$$
\frac{L_m}{\sqrt{\pi m}}=\sum_k a_{r,k} b_{2m-r}(m-k)
       +\sum_{t=r}^{2m-1}\sum_k e_{t,k}\, b_{2m-t-1}(m-k-1).         \tag{53.12}
$$
第一项被舍去的格有 $k-r/2>\xi r$，其中 $\xi=d_0/(2\alpha)>0$。第二项在 $t-\alpha k<\lambda t$ 时也有 $k-t/2>\xi t$。对应二项概率点离其均值至少 $\xi r$，由二项尾均至多 $\exp(-\xi^2 r^2/m)$，长度零时该点不可行。用 $A_r\le A_0+\sum|e_{t,k}|$ 与 (53.3)，这两批误差合计
$O(\sqrt m\exp(-\xi^2r^2/m))$。第二项余下全部格在 $t-\alpha k\ge\lambda r$，(53.3) 给归一化误差 $O_P(\sqrt m\,r^{-P})$。取 $C(D)$ 使 $\xi^2 C(D)^2>D+1$，再取 $P>2D+2$，第一式得证。在第一项的保留格，(53.5) 的 $H=\lambda r/2$ 给
$$
A_N\ge(1-2^{-\lambda r/2})\sum_{r-\alpha k\ge\lambda r}a_{r,k}
       -O_P(r^{-P})\qquad(N\ge r).
$$
对预测公式中的二项概率取最大值即得第二式。证明中没有使用 $d(G)=1$ 或未知极限与有限层之间的收敛速率。

**实质与限制。** (53.11) 的方向是由较短表估计较长平衡层，及由平衡层给所有未来整层作下界。不能将前者的核换成最大值来给平衡层作下界。若 $k-r/2$ 偏高远超 $\sqrt m$，该格贡献可忽略。真正要补的估计变为控制已有质量有多少落在有用的 $k$ 窗内，以及更早各层是否已经积累足量。这个缺口直接关系到原来的单层下界。

## 定向补查 04｜门槛随层数升高

查 weighted inverse layer moving cutoff 和 [Lundberg 指数界](https://people.math.ethz.ch/~embrecht/ftp/embfrefur.pdf#page=11)。这里的平均核有常数正漂移，实际偏差在 (53.3) 下收费。尝试将固定高度误差换成单层编号的函数，并且保留全部极限质量。没有假设真逆树各分支独立。准备就绪。

## R53.7 直接算一层，控制此后所有整层的最低值

取完全明确的数
$$
\boxed{C_n=\sum_{k=0}^n a_{n,k}
          \left(1-\sqrt{3^k\,2^{-15n/16}}\right)_+.}                 \tag{53.13}
$$
则
$$
\boxed{\begin{aligned}
 &C_n\longrightarrow\kappa d(G),\\
 &\sum_{n\ge1} n^P(C_n-C_{n+1})_+<\infty\qquad (P>0),\\
 &\inf_{N\ge n} A_N\ \ge\ \inf_{N\ge n} C_N
                    \ \ge\ C_n-o_P(n^{-P})\qquad(P>0).
 \end{aligned}}                                                     \tag{53.14}
$$
这给了 $A_n$ 一个不需预知收敛速度的单侧估计。例如对每个固定 $P>0$，$C_n-n^{-P}$ 最终严格递增，最终不超过 $\kappa d(G)$。没有给出这个「最终」的可计算起点。该结论也没有给出 $\kappa d(G)-C_n$ 的同阶上界。

**证明。** 在格点 $(n,k)$ 令 $u=h-n/16$，权重为 $\psi(u)=(1-2^{-u/2})_+$。反推一步后 $u$ 的两个增量为 $15/16$ 和 $15/16-\alpha$。先不取正部，指数项的平均倍率为
$$
\rho=2^{-15/32}\frac{1+\sqrt3}{2}<1.
$$
如需纯有理检查，$\sqrt3<7/4$ 且 $11^{32}<2^{15}8^{32}$。故取正部后两个新权的平均至少为旧权。由 (53.2)
$$
(C_n-C_{n+1})_+\le
     \sum_{k:\, n-\alpha k>n/16}|e_{n,k}|.
$$
因为只在奇前驱处加入偏差，而其 $u$ 比原处低。(53.3) 直接给所有幂矩。对 $n$ 以后的负增量作尾和就得最后一式。取矩阶 $P+1$ 再与 $n^{-P}-(n+1)^{-P}$ 比较可证修正后的严格递增。

还要证明该门槛没有删掉极限质量。用 (53.2) 展开，$a_{n,\cdot}$ 是质量 $A_0$ 的长度 $n$ 二项核，加上各个时刻 $t<n$ 质量 $e_{t,k}$ 的长度 $n-t-1$ 二项核，位置平移 $k+1$。对每个固定起点，二项分布的最终位置除以 $n$ 依概率趋于 $1/2$，所以 $u/n\to1-\alpha/2-1/16>0$，权重趋于 1。由 (53.3) 有总绝对质量上界，可先截成有限项后取极限，得 $A_n-C_n\to0$。再用 (52.11) 即可。这里 (52.11) 只认出极限值，控制未来下降量的证明独立于它。

**一次实际冲击及仍缺的量。** 用 $\psi$ 对应的非负增益 $g(u)=\{\psi(u+15/16)+\psi(u+15/16-\alpha)\}/2-\psi(u)$。当 $u\ge\alpha-15/16$ 时恰为 $(1-\rho)2^{-u/2}$，当前层远在门槛以上的质量几乎不给后期新增量。任取 $\varepsilon>0$，选择 $L$ 足够大，每一层 $u\ge L$ 的增益至多 $\varepsilon A_n$。更强地，对 $u\ge L$ 的所有层，$\sum_n\sum_{u\ge L}a_{n,k}g(u)\to0$，因为 (53.14)、(53.3) 及望远镜相消已给非负增益总和有限。由此把已有高质量反复算成新质量的尝试失败。若要用本式推至上限，需要对间歇到达门槛附近的**新**质量给合计下界，或另从全体已到 4 的高源给 $C_n$ 下界。仅有亏损任意幂小并不强迫极限达到 $\kappa$。

## R53.8 不截断时也能预先定位可能的大幅下降

另记 $D_n^*=\sup_{M\ge n}(A_n-A_M)\ge0$。存在固定 $p\in(0,1)$ 使
$$
\sum_{n\ge0}\bigl(|A_{n+1}-A_n|^p+(D_n^*)^p\bigr)<\infty .          \tag{53.15}
$$
它不保证逐日的下降速率。与 (53.14) 不同，这里保留所有低点。

**证明。** 回到 (52.12) 的 $E_v(z)=H_v(z)-H_{v-1}(z)$。对每个 $a>0$ 有某个 $\eta>0$ 使 $\sum_{z,v} z^\eta(1+v)^a |E_v(z)|<\infty$。确实，首入 $B_{1/4}$ 的标签 $>Y$ 要么在首个 $\le Y$ 奇点之前已见此集合，要么没有低奇点。因为从任一低奇点重新起算的折扣最小标签不会更高。由 L100，此事件在每个普通前缀内的比例为 $O(Y^{-c})$。日期 $v$ 落在 $Y<z\le2Y$ 的源至多高 $2^{v+1}Y$，分壳得到
$$
\sum_{Y<z\le2Y}H_v(z)\ll (1+v+\log Y)Y^{-c}.
$$
在 $v\le Y^{c/(4(a+2))}$ 用 $|E_v|\le H_v+H_{v-1}$，其余用 (52.12) 足够高的日期矩，各得 $O_a(Y^{-c/2})$ 的加权壳界。于是固定 $\eta=c/4$ 可用于任意固定 $a$。取 $p$ 接近 1，令 $\eta p/(1-p)>1$，再取足够大 $a$。Hölder 给 $\sum_{v,z}(1+v)|E_v(z)|^p<\infty$。

由 (52.13)，每个增量对差分最多出现一次。对 $D_n^*$，在 $n$ 时尚未贡献的标签到了 $M$ 时贡献非负，直接舍弃即可。对已贡献的标签，仅日期 $v>n+2-t_z\ge0$ 的增量可能促成下降，故每个 $E_v(z)$ 至多对 $v$ 个 $n$ 计费。用非负数和的 $p$ 次方次可加性即证。

**可筛查的例外日。** 固定 $Y,L\ge2$，对 $z\in B_{1/4}\cap[1,Y]$ 只需走到日期 $n+2$。若没有一个标签的首达 1 日期满足 $n+2-L<t_z\le n+2$，则
$$
D_n^*\ll_P L^{-P}+Y^{-\eta}.                                      \tag{53.16}
$$
甚至对所有通过此筛查的 $n$ 左边加总仍有同一个界。仍按每项至多拖欠 $v$ 次计费，用上段带权矩即可。若 $Y=N,\ L=\lceil N^\delta\rceil$，由 (50.3) 取 $a_0<1$ 使 $B_{1/4}$ 点数为 $O(N^{a_0})$，再取 $0<\delta<1-a_0$，则 $[N,2N]$ 内至多 $O(N^{a_0+\delta})$ 个日期不通过。未命中 1 的标签不需另判真伪。

## 接续和反例检查

[第 0–46 层的有理包围](../../runs/R53_transport.md) 已否定「去掉误差后每一层 $C_n$ 都是下界」，$C_{12}>\kappa$ 而 $C_{46}<0.098$。近似中央层使用小参数也可能偏高数倍。没有计算 (53.3) 的常数，不能从任何一个目前算出的 $C_n$ 宣称可靠的极限数值。

下轮先检验能否**压低缺失的新质量**。记 $S_n=\sum_k g(n-\alpha k-n/16)a_{n,k}\ge0$。若能找固定 $\eta>0$ 和无界 $n$，使
$$
\sum_{t=n}^{2n-1}S_t\ge \eta(\kappa-C_n)-o(1),                       \tag{53.17}
$$
则左边是可和非负量的尾，必趋零，遂得 G001。这是待攻充分条件，若右端仍允许任意 $o(1)$，逻辑上仍等价于原目标，不能把此重述算作进展。实际检验要争取给出独立来源，例如 $O(1/n)$ 误差下的明确转移或可验证的新流入。先查门槛 $u=O(1)$ 的真实偏高奇数次，沿同一日期比较邻近词组，避免把远处已保存的质量重新收费。若只能用 (53.14) 自身或 $d(G)=1$ 作前提，则降级，转试跨末段的合计下界。受 (53.10) 限制，逐柱下界必须检查二次矩代价。
