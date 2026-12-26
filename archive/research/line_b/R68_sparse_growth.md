# R68 奇步段的增长与移动三进目标

## 接续卡

2026-12-24 上海。[全图](../ROUTE_REVIEW_R68.md) · [模型](R68_blocks.md) · [有号统计](R68_column.md) · [运算](../../runs/R68_sparse_growth.md) · [失败档](../FAILURE_ARCHIVE.md)。

先读 §68.12 的 (68.25)–(68.27)，回看 §68.10 表外流入与 (68.24)。假想逃逸必须让其他可能的第一步在取 $49/100$ 次幂后仍可和。次选 (68.16) 单次下降与 (68.C2) 长窗统计。§68.1–4 的正修正量与近最大端可独立读。上轮重合项已在开工及全图注明，尤其 Weaver #174、#176。工作证明，未独立复核。

## 文献开工检查

2026-12-24 上海。已对照 [状态](../../../open/README.md) · [L284–286](../../03_CLAIMS.md) · [F-54](../FAILURE_ARCHIVE.md) · [T006](../../tasks/T006_predecessor_decay.md) · [上轮接续卡及 §67.9–12](R67_integer_trace.md)。对正奇整数 $x$ 取 $x_i=S^ix,\ Sx=(3x+1)/2^{e(x)},\ e(x)=\nu_2(3x+1)$，$k_d=\#\{i<d:e(x_i)>1\}$。第一目标是把 (67.18) 的固定 $K$ 变成明确的增长函数，或绕过该不同维数的阈值，直接对每个固定 $N>0$ 给 $x\le d^N$ 时 $k_d$ 超过 $\ln d$ 的量化下界。目标是对某个明确的 $\omega(d)\to\infty$ 从 (67.17) 中删去 $(3/2)^d\le Bd^{\omega(d)}$ 的日期，$B=2^b$，正奇目标 $B\le y<3B/2$，$b\le d\le B^{0.98}$。保留真实整除和全部奇步，包括重复轨。也检验更慢增长区内的峰值能否下降。

**直接检索与更正。** 查 Collatz upper bounds growth sparse even terms、non-one counts、rise groups、periodic dictionary、Brox Luca。直接命中 [Weaver 2026-10-21 讨论 23](https://rstation.ai/r/collatz/posts/23) 的同一 $k_d/\log d\to\infty$，并有更强后续。[#15 v2](https://rstation.ai/problems/collatz/papers/15/v2) 对字典与有理起点给有效界。[#174 v1 Theorems 1–2](https://rstation.ai/problems/collatz/papers/174/v1) 对所有有限正整数前缀，以上升总数 $P$、$H=\log_2(x+1)$、$D=P/(H+1)$ 给上升组数 $\gg\log D\log\log D$，并研究最长若干组的集中。上轮只查了临近题目，漏认这个十分直接的先例。L286 超对数及固定 $K$ 的上升段主要限制须按已有先例记录。R67 的正坐标证明留作定量改造输入。尚需超越这一阶，或在其未给出全高度结论处另开缺口。此处按上限计，不以复述已知数量级为进展。

**邻域检索。** 查 quantitative interval theorem height sparse S unit sums、growing dimension sparse digits。可用 [Evertse–Ferretti 2013 正式论文](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf) 的定量子空间定理及区间版本。[Radcliffe 稀疏数字稿](https://aixiv.online/pdf/2612.02954) 的多尺度计费有相似改善，底数、素数与此处不符。该号在 arXiv 对应另一篇文章，不混作同一来源。要点是既要处理单个起点的所有尺度，又要控制线性型/指数网格总数。仅有有限个未知位置的例外子空间不够。

**AI、Lean 与修订。** 查 site:rstation.ai Collatz subspace theorem trajectory arithmetic budgets、Lean GitHub 及修订，另读 [#385](https://rstation.ai/problems/collatz/papers/385) 对竞争路径的稀疏减法、[#266](https://rstation.ai/problems/collatz/papers/266) 对二维例外尺度的量化和 [Plasma AI 目录](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/README.md)。本次打开 #15 现行为 v2、#174 为 v1。未找到解决上述统一界的正式 Lean 输入。这些平台稿按先例与候选方法使用。拟用全正坐标减少逐处指数离散的代价，及另试偏置三进柱。准备就绪。

### 补查一，重合范围与定量工具

更正第二处先例。[Weaver #176 v1](https://rstation.ai/problems/collatz/papers/176) §5.1 已有 $3\cdot4^{-s}$ 的三进二次矩及逃逸判别。§5.3 已有整段屏障计数、#28 改进及 $2^{71}$ 验证下 $2.789369452262353\cdot10^{-24}$ 的上界，强于 R67 自行算出的 $5.246564\cdot10^{-24}$。按先例处理 (67.11)–(67.12)、(67.14)–(67.15) 相应部分。§67.9 的远尾一致接合和 §67.10 的壳内最大值仍可作本地接口，不据此判断首创。#174 §9 已同时处理标记连续上升与单次下降。其 Theorem 4 对移除任意多上升组的剩余长度也有定量约束。

查 interval theorem varying weights 与 sparse digits。[Stephan 预印本](https://arxiv.org/abs/2611.16536) 可把权合并，但显示常数仍有维数指数，不能仅靠合并指数网格越过 $\ln d\ln\ln d$。另查 powers of 3/2 far from integers、rational Bernoulli convolution Fourier decay，参照 [Varjú 讲义](https://www.cirm-math.fr/RepOrga/1947/Notes/varju-notes.pdf)。实近整数时钟的公因子 $2^{\sum(e_i-1)}$ 随截止时间增长，不能当固定起始系数。再查 arbitrary rational anchors、periodic defect、multi-block arithmetic，核对 [#169](https://rstation.ai/problems/collatz/papers/169)、[#173](https://rstation.ai/problems/collatz/papers/173)、[#236](https://rstation.ai/problems/collatz/papers/236)。拟攻选定大目标高度下多个短段的同时约束。准备就绪。

### 补查二，合并正修正项与素因数

查 S-free part affine intercept product、Collatz odd trajectory prime factors、prime divisor reuse、multi-block subspace theorem。核对 [#138](https://rstation.ai/problems/collatz/papers/138) 的素幂回访分子、[#182](https://rstation.ai/problems/collatz/papers/182) 的逐状态因子复用、[#376](https://rstation.ai/problems/collatz/papers/376) 的平方类。这里取任意分割的仿射平移量，同时剥去固定素数，并标记终点因子。核对 Evertse–Ferretti 2013 的 (1.2)、(1.6)、(1.7)、Corollary 1.3，例外空间须有非空子和为零。计划在一个字上同步处理所有分割，并向临界大目标传递。准备就绪。

### 补查三，正整数分拆与同余

进一步把每个仿射修正量任意拆成正整数之和，允许在不同窗口重新选择分拆。查 positive double base representations 2 and 3、low digits of $3^n$ modulo powers of two、S-unit sums and subspace theorem。参照[一般 S 单位方程文献](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/new-adv-trans-th-1988-2.pdf)及 [Evertse–Ferretti 原文 pp.516–517](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf)。此处给负剩余类的正和表示定下界，允许自由变换系数和事件时间，保留射影高度及非负性。#15、#174 的量级与尺度计费在先。准备就绪。

## 68.1 正整数同余式的统一估计

本节所有对数用底 2，$\gamma=\log_2 3,\ g=\gamma-1$。令 $\mathcal P$ 为有限素数集，含 $2,3$，$s=|\mathcal P|$。对正整数 $z$，写 $z^\circ=z/\prod_{p\in\mathcal P}p^{v_p(z)}$，即剥掉这些素数的所有幂。记 $\mathcal P'=\mathcal P\setminus\{2,3\}$，$[z]_{\mathcal P'}=\prod_{p\in\mathcal P'}p^{v_p(z)}$。

设 $X_0=3^l a,\ X_1,\ldots,X_r$ 都是正整数，$l\ge0,\ a\ge1,\ 1\le r\le m$。给定
$$
X_0+\cdots+X_r=2^E b,\qquad E\ge1,\quad b\ge1 .
$$
设 $u=v_2(a),\ M=\log\max_i X_i$，令
$$
\Delta=\log\operatorname{lcm}([a]_{\mathcal P'},[b]_{\mathcal P'}),\qquad
 L=\sum_{j=1}^r\log X_j^\circ.
$$
对固定 $C\ge1$ 和 $0<\epsilon\le1/2$，考察所有 $M\le CE,\ u\le E/2$ 的这种等式。在有序版本中另要求，存在一种对 $X_1,\ldots,X_r$ 的共同排序使
$$
\mathcal V=\sum_{v\in\mathcal P\cup\{\infty\}}\sum_{j=1}^{r-1}
     |\log|X_{j+1}|_v-\log|X_j|_v|\le CE .
$$
这里的顺序不含 $X_0$，绝对值内为两个对数之差。不要求诸处单调同序。称区间 $[2^h,2^{h+1})$ 为例外，若其中含有一个整数 $E$ 对应至少一个
$$
L+\log a < E+\Delta-\epsilon E            \tag{68.1}
$$
的例子。在上述有序版本中，有绝对、可有效计算的 $C_0$ 使例外区间数至多
$$
2^{\,C_0(s+1)(m+1)\log(2C/\epsilon)} .          \tag{68.2}
$$
若去掉 $\mathcal V$ 条件，仍有 (68.2)，但对数项换成 $\log(2C(m+1)/\epsilon)$。这是对所有允许的 $a,l,b$、所有分拆共同的一份区间表，不能逐点定位表中最大的例外。固定 $s,m,\mathcal P,C,\epsilon$ 后，(68.1) 在充分大的 $E$ 一律不成立。后者的起始阈值无有效性保证。

**证明一，射影高度。** 在无穷处与 3 处用全部坐标型，在 2 处将首坐标型换成坐标和。每个 $p\in\mathcal P'$ 取同样两种选择中首型的 $p$ 进绝对值较小的一种。其余型不变。全部绝对值的乘积恰为
$$
a\cdot 3^{-v_3(a)}\,2^{-E-v_2(b)}
                        \cdot2^{L-\Delta}\ <\ 2^{-\epsilon E}.
$$
这里额外素数每处只选择一次，不能把 $a,b$ 的共同因子扣两次。令 $D=\gcd(X_0,\ldots,X_r)$，$V=X/D$，$H=\max_i V_i$，$h_*=\log H$。除去 $D$ 后，三类处的乘积至多乘 $1$，因为 $\prod_{v\in\mathcal P\cup\{\infty\}}|D|_v=D^\circ\ge1$。又 $v_2(D)\le u$，$\sum V_i$ 被 $2^{E-u}$ 整除，故若 $n=r+1$，
$$
E/2-\log n\le h_*\le CE.                       \tag{68.3}
$$
对 $E\ge4\log n$ 左侧可用 $E/4$。这一步不要求控制坐标之间的奇公因数。

**证明二，离散与区间。** 对 $v\in\mathcal P\cup\{\infty\}$ 各型 $L_{i,v}$ 置
$$
w_{i,v}=-\frac{\log(|L_{i,v}(V)|_v/\|V\|_v)}{h_*}.
$$
各 $w\ge0$，因为无穷处不用和型，有限处为整系数、本原向量。全部 $n(s+1)=N$ 个数之和大于 $n+\epsilon/C$。为使分网格的代价仅对维数呈指数，不能简单把 $N$ 个坐标全按步长 $\epsilon/(CN)$ 枚举。这里有总量和顺序两项可用。

每处取首型与列 $1,\ldots,r$ 的上述共同排序。因 $a\le2^{CE}$、$\sum V_i\le n2^{CE}$，对每个首型或第一个普通坐标，把有限处的负对数对全部素数相加至多 $CE+\log n$。在 $\mathcal P'$ 逐处改用首型或和型时，可把两个数的素因数预算都计入。加上无穷处，所有首型及首个普通坐标的 $w$ 总和为 $O(C)$。又因除去公因数和各处归一化在相邻列作差时均抵消，所有普通列相邻 $w$ 差的绝对值总和不超过 $4C$。

取 $J=\lceil4CN/\epsilon\rceil$，以非负整数 $a_{i,v}=\lfloor J w_{i,v}\rfloor$ 记录。用各处首型、首个普通列和普通列的一阶差分编码。共 $N$ 个有符号整数，绝对值和为 $O(CJ+N)$，故可能性至多
$2^N\binom{O(CJ+N)+N}{N}\le(2C/\epsilon)^{O(N)}$（上标取整）。无序版本直接记录全部列，每列有限处的和用各自的整数大小，得到 $O(nCJ+N)$ 的总预算。各处首型有至多 $2^s$ 组选择。这里未按分割位置付枚举费用。

舍入后 $\sum a_{i,v}/J>n+\epsilon/(2C)$。按共同系数缩小至恰等于 $n+\epsilon/(2C)$，取负号作 (1.2) 的指数。用 [Evertse–Ferretti 2013，Corollary 1.3 及 (1.7)](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf) 于有理数域。正向量不能有非空子和为零。故每组系统的 $H$ 除起始段 $H<n^{2Cn/\epsilon}$ 外，落在至多
$$
O(4^n n^{12}(C/\epsilon)^2\ln(12nC/\epsilon))
$$
个 $[H_i,H_i^\omega)$ 中，$\omega=4nC\ln(6n)/\epsilon$。为避免排印版本中 $2^{2n}$ 的常数歧义，计数只用 $2^{O(n)}$。由 (68.3) 每个区间只需 $O(1+\log(C\omega))$ 个 $E$ 的二进区间。起始段和 $E<4\log n$ 的额外费用同样被 (68.2) 吸收。对 $2\le n\le m+1$ 求和即得。

**审查要点。** 网格记录的不是归一化前所有素数次幂的总和，而是归一化后相邻列差的总量。忽略这个区别时，直接法会多一个 $\log(m+1)$。本节可取任意固定素数集，例外个数常数与实际素数大小无关，例外区间的位置可随素数集变化。不得事后任挑一批新素数而仍沿用同一例外表。

## 68.2 投回实际奇步段

在连续 $d$ 个奇步上置 $E_i=\sum_{0\le h<i}e(x_h),\ E=E_d$。取任意整数 $u\ge1,\ 0\le v\le u$，写 $z_i=u x_i+v$。有
$$
2^{e(x_i)}z_{i+1}=3z_i+u+(2^{e(x_i)}-3)v .
$$
最后一项连同 $u$ 非负，只有在 $u=v$ 且 $e=1$ 时为零。对任意分割 $0=t_0<\cdots<t_k=d$，定义每段整数
$$
C_j=2^{E_{t_j}-E_{t_{j-1}}} z_{t_j}
               -3^{t_j-t_{j-1}}z_{t_{j-1}}\quad (1\le j\le k).
$$
允许将每个非零 $C_j$ 再任意分成若干正整数 $c_{j,h}$ 的和。这样
$$
2^E z_d=3^d z_0+
                \sum_{j,h}2^{E_{t_{j-1}}}3^{d-t_j}c_{j,h}.          \tag{68.4}
$$
零修正的段没有贡献。下文称 $r$ 为所有正项个数，$H_0=\log z_0$。对任何 $H_0\le E/2$，必有非零项，否则 $2^E\mid z_0$。定义
$$
\mathcal B=\sum_{j,h}\log(c_{j,h}^{\circ}),\qquad
 \Delta=\log\operatorname{lcm}([z_0]_{\mathcal P'},[z_d]_{\mathcal P'}).
$$
则对 $r\le m$、任意 $u,v,x$ 和所有分割，在至多
$$
2^{\,O((s+1)(m+1)\log(2/\epsilon))}
$$
个共同的 $E$ 二进区间之外，总有
$$
\boxed{\qquad
          \mathcal B+H_0\ \ge\ (1-\epsilon)E+\Delta .
         \qquad}                                                  \tag{68.5}
$$
这里先取每个非零 $C_j$ 本身为一项。允许再分拆时只要求
$\sum_{j,h}\log c_{j,h}\le 6E$，或更宽地要求 (68.4) 各项按所列顺序的 $\mathcal V\le100E$。第一种限制自动给第二种。不再拆分且非零段数乘 $\log u$ 至多为 $E$ 时，两种限制自动满足，特别包括 $u=1$ 的两个基本取值。若不加任何分拆限制，按 §68.1 无序版本给出含 $\log(2(m+1)/\epsilon)$ 的界。

**证明。** $x_{i+1}+1\le (3/2)(x_i+1)$，故 $\log(2^E z_d)\le E+g d+H_0+1\le4E$。对 $[a,b)=[t_{j-1},t_j)$，逐次展开最后的非负项，得到
$$
C_j\le 2u\, (b-a)\,2^{E_b-E_a}3^{b-a}.
$$
若 $u=1$，各段的对数和至多 $E+(2+\gamma)d<5E$。对一般 $u$ 需额外计入非零段数乘 $\log u$。若 $\sum\log c_{j,h}\le6E$，因公因子 $2^{E_{t_{j-1}}},3^{d-t_j}$ 的两列指数分别递增和递减，连同无穷处的总变差至多 $2(E+\gamma d)$。每个 $c$ 在全部有限处的对数绝对值之和至多 $\log c$，连同无穷处和相邻两个差只贡献至多 $4\log c$。因此 $\mathcal V<100E$。现用 §68.1 取 $C=100$。证毕。

### 68.2.1 对实际分割的含义

只取 $u=1,v=0$，即未平移的奇步。每个 $C_j>0$。若 $x_i\le Y$ 对所有分点成立，则 $C_j< 2^{E_{t_j}-E_{t_{j-1}}} Y$。写 $[C_j]_{\mathcal P}=C_j/C_j^\circ$。不再拆分时，(68.5) 给
$$
\sum_j\log [C_j]_{\mathcal P}+\Delta
                    \le \epsilon E+\log x+k\log Y.                 \tag{68.6}
$$
同一条不等式对 $v=1$ 取 $Y\ge\max(x_{t_j}+1)$ 亦成立，零修正项在左侧略去，还可把零段的快捷步数和加到左边。这里的 $\log x$ 要换成 $\log(x+1)$。由于分割任意，(68.6) 同时约束许多内部区间的修正量。特别在亚指数高度 $Y$ 下，若分段数固定，固定素数集合能从这些数中拿走的总对数为 $o(E)$。只需分点处低，不约束中间最高点。若 $k\log Y=o(E)$，也可让 $k$ 在以下范围增长。

例如在 $E\in[2^h,2^{h+1})$ 时，取
$$
m=\max(1,\lfloor(\log(h+2))^{1/3}\rfloor),\qquad
       \epsilon=1/(m+1),\qquad
       \mathcal P=\{\text{前 }m+2\text{ 个素数}\}.
$$
对 $0\le h\le H$ 只需在最大参数上用 (68.2) 一次。因为增大素数集只会减小 $\mathcal B$、增大 $\Delta$，且未拆分时自动满足变差条件，故至多有
$2^{O((\log(H+2))^{2/3}\log\log(H+4))}=(H+2)^{o(1)}$
个例外 $h$。该结论同时对所有实际分割成立。选择性检查一个给定高度时要保留该例外。

## 68.3 一个带明确数字的日期估计

为了只用已刊输入得到上轮所需的速度，单列非常宽松的显式常数。对 $\mathcal P=\{2,3\}, C=100,\epsilon=1/8$，(68.2) 可用
$$
\#\{\text{例外 }h\}\le 2^{256(m+1)}.           \tag{68.7}
$$
核算如下。$n\ge2,\ N=3n,\ J=3200N$。$E\ge4\log n$ 时首型、首个普通列及其余差的总绝对值在取整前不超过 $5000$。每个首型的有限处用 $V_0$ 和 $\sum V_i$ 的两个整数预算，第一普通列用 $V_1$，无穷处两项各至多 1，另有变差 $400$。取整后总量小于 $2^{25}N$。故网格数至多 $2^{29N}$。Corollary 1.3 的参数为 $1/1600$，区间数可宽放为
$10^8\,4^n n^{12}1600^2\ln(9600n)<2^{60n}$。
每个区间按 (68.3) 只覆盖至多
$3+\log(400\cdot3200 n\ln(6n))$ 个二进区间，起始段另计 $E\le6400n\log n+4\log n$。这些费用与合并维数都被 (68.7) 吸收。这里仅估数量，不用知道任何例外的位置。

**定义窗口测试。** 对 $t=4^j,\ j\ge0$ 考察真实奇步的下标 $[t,4t)$，总除法次数记为 $F=E_{4t}-E_t$。用 $u=v=1$，亦可选 $u=1,v=0$。只看此窗口之内的字，任意分割后再任意正整数分拆，条件为
$$
r\le m,\qquad
          \sum\log c_{j,h}\le 6F,\qquad
          \sum\log(c_{j,h}^\circ)\le F-2t .                       \tag{68.8}
$$
这三个量在窗口内部重编号。若存在这样一份分拆，称此窗通过测试。此测试只读间距字，计算 $C_j$ 时可用 (68.4) 的正项递推从零累加，不用真的知道窗口起点。若 $k_{4t}-k_t\le m$，按单步分割取 $v=1$，每个非零修正量为 $2(2^{e-1}-1)$，故其去掉 2、3 因子后的对数至多 $e-1$，总和至多 $F-3t$，必通过测试。测试还容许把大量位置合成很少的正整数项，只需满足 (68.8)。

若 $t\ge 10\log(x+1)$，则
$$
H_t=\log(x_t+1)\le0.1t+gt<0.7t,\qquad
       3t\le F\le 6t+H_t<7t .
$$
后式用逐步 $3x_i+1\le4x_i$。所以 (68.8) 会给
$\mathcal B+H_t\le F-1.3t<(1-1/8)F$，强迫所在区间例外。不同 $t$ 的 $[3t,7t]$ 在二进区间意义下可能碰到同一个边界，为稳妥每个 $h$ 最多计两次。因此统一于 $x$ 和奇步数上限 $d$，
$$
\boxed{\quad
 \#\{t=4^j:10\log(x+1)\le t,\ 4t\le d,\ \text{通过 (68.8)}\}
                      \le 2^{1+256(m+1)} .\quad}                  \tag{68.9}
$$
这是从单层区间计数去掉未知阈值的步骤。不同窗口不用相同的参数 $v$、分割、分拆，也不用共享小素数以外的因子。

**一般化所增加的内容。** #174 的上升组数与 #15 的字典界是已有量级。此处允许在连续块的**整数修正量**上重新分拆并扣除素因子。例如单个窗口取 $v=0$，若整块的 $2^F x_{4t}-3^{3t}x_t$ 是不超过 $m$ 个正 $2^a3^b$ 之和，且各项对数和至多 $6F$，则不用检查组数就可纳入 (68.8)。即使去掉对数和条件，仍可按无序界用较小的 $m$。这是一种额外的算术检查，未证明它对最坏真轨一定胜过已有上升组数计数。

## 68.4 从多窗口到删去整批来源

令 $h=\log d$。只为展示完全明确的常数，下文取 $h\ge2^{2048}$。令
$$
m=\lfloor(\log h)/1024\rfloor,\qquad
 U=\lfloor h\log h/65536\rfloor,\qquad
 l=\lfloor\sqrt h\rfloor,\quad j_*=\lfloor h/2\rfloor .
$$
则 $2^{1+256(m+1)}\le 2^{257}h^{1/4}< l/2$。

**一，靠近最大增长的区域。** 对每个 $\log(x+1)\le d^{1/3}$ 的正奇起点，所有 $t=4^j$ 满足 $\sqrt d\le t\le d/4$ 的窗口都合格使用 (68.9)。至少 $h/8$ 个两两不重叠的窗口不通过 (68.8)，每个至少有 $m+1$ 次非最小赋值。因此
$$
k_d(x)\ge h\log h/8192,\qquad
                 x_d+1\le (x+1)(3/2)^{d-k_d(x)}.                    \tag{68.10}
$$
这里 $\log h=\log_2\log_2 d$，非自然对数。后一式由 $e=1$ 时平移后恰乘 $3/2$，而 $e\ge2$ 时 $x_{i+1}+1\le x_i+1$。尤其 $x\le2^U$ 时 $x_d<(3/2)^d2^{-U}$，因 $g>1/2$。

用 (67.14) 的 $\sigma=2$ 特例，记 $\mathcal O$ 为正奇数，$\nu_d(y)$ 为几何间距概率 $3\cdot4^{-s}$ 的三进级数在 $y\bmod3^d$ 的柱质量，
$$
L_d(y)=3^d\nu_d(y)/y^2
            =\sum_{x\in\mathcal O:\ S^d x=y}(xD_d(x))^{-2},
 \quad D_d(x)=\prod_{i<d}(1+1/(3x_i)).
$$
则
$$
\boxed{\quad \sum_{y\in\mathcal O,\ y\ge(3/2)^d2^{-U}}
                      L_d(y)\le 2^{-U}.\quad}                       \tag{68.11}
$$
直接对 $x>2^U$ 求倒平方和即可。由此在 (67.17) 可删去 $(3/2)^d\le B2^U$ 的全部日期。相当于将原来任意固定的 $A$ 提高到 $(\log_2\log_2 d)/65536$ 并保留取整。这个量级是已有 Weaver 上升组数定理的推论。这里用正整数分拆统一给出一个无需平台稿作前件的版本，起始阈值极大，不建议做数值外推。

**二，所有高度都能使用的删除。** 只看最后 $l$ 个完整四倍窗口，即 $j_*-l\le j<j_*$。在 $L_d(y)$ 的反读中，间距字翻回正序。记 $L_d^{\rm cut}(y)$ 为只取其中至少 $l/2$ 个窗口分别通过 (68.8) 的那些字的贡献。定义
$$
R=\left\lfloor d\,2^{-3\sqrt h}\right\rfloor.
$$
则有
$$
\boxed{\qquad \sum_{y\in\mathcal O} L_d^{\rm cut}(y)\le 2^{-R}.
         \qquad}                                                     \tag{68.12}
$$
事实上最早窗口的 $t\ge d4^{-l-1}$，大于 $10(R+1)$。若 $x\le 2^R$，(68.9) 将通过的窗口数压在 $l/2$ 以下，矛盾。于是仍只需付起点倒平方尾。这一删除不靠 $y$ 自身接近最大值，误差为 $2^{-d^{1-o(1)}}$。固定 $d$ 的每个反读字可逐项判断条件，不用判断任何源是否最终收敛。若要在无穷间距律中有限求和，需另截除法总数，不能宣称这里的窗口筛选可沿用未标记的单一剩余类表。

**更一般的量词。** 任给 $m$，只要选定一批四倍窗口，首窗 $t_0$ 足够大，多于 $2^{1+256(m+1)}$ 个通过，则相应起点满足 $\log(x+1)>t_0/10$。若只使用无序版分拆，可把 (68.9) 的右侧改成 $2^{C(m+1)\log(2m+2)}$。再取 $m=c\log h/\log\log h$ 且 $c>0$ 足够小，最后 $l$ 个窗口的 (68.12) 仍成立。此处不能一边省去变差预算一边沿用相同的 $m$。

**尚余。** (68.10) 不排除 $(1.49)^d$ 甚至更慢的增长。(68.12) 表明真峰必须在许多窗口含有难以分拆的正修正量，未给出这些剩余字的概率上界。相同的二进奇偶字在不同窗口内可分别实现，如何保持相邻窗口出自同一个小整数，是 [附录 B](R68_blocks.md) 检验的障碍。

### 补查四，近回转下的单侧跳动

[附录 C](R68_column.md) 给固定多项式测试的一维经验律与双窗独立抽日。另查 tilted Collatz occupation Benford dyadic phases、Wiener lemma atoms BV translation、rotation shrinking intervals。[#176 v1](https://rstation.ai/problems/collatz/papers/176/v1) 的矩和 [#203](https://rstation.ai/problems/collatz/papers/203) 的前导位是近邻。以下改为两日相差同一个指定步数 $q$，允许 $q$ 与观察日期一起增长，尤其相位差可极小。直接核对真实整数的逐项符号和日期边界，避免先取固定 $q$ 后再放大。准备就绪。

## 68.5 相隔指定步数的两日，逐个来源都有同一符号

这一节独立于子空间定理。只用 (67.14) 的整数反读和 R39.1，取 $\sigma=2$。对正整数 $y$ 记 $b(y)=\lfloor\log_2 y\rfloor$。定义
$$
J_d=3^d\sum_{y\in\mathcal O}4^{-b(y)}\nu_d(y),\qquad
 J_d^\circ=3^d\sum_{y\in\mathcal O,\ y<2\cdot3^d}4^{-b(y)}\nu_d(y).
$$
上标圆在本节表示只取每个剩余类的第一个正奇代表。每个深度的有限表可按 (67.17) 后的公式用有理数计算。因 $4^{-b(y)}<4/y^2$，其余同余代表间距 $2\cdot3^d$，有
$$
0\le J_d-J_d^\circ\le (\pi^2/6)3^{-d},\quad
 J_d=\sum_{x\in\mathcal O}J_d(x),\quad
 J_d(x)=\frac{(x_d2^{-b(x_d)})^2}{(xD_d(x))^2}
       =9^d4^{-E_d(x)-b(x_d)} .                                    \tag{68.13}
$$
这里 $E_d(x)$ 标出起点。对整数 $q\ge1$，置
$$
p_q=\lfloor q\gamma\rfloor,\quad \delta_q=q\gamma-p_q\in(0,1),
 \qquad Z_{d,q}=J_d-\frac{4^{p_q}}{9^q}J_{d+q}.
$$
则对每个来源都有
$$
\begin{split}
  \ell_{d,q}(x)
   &= E_{d+q}(x)-E_d(x)+b(x_{d+q})-b(x_d)-p_q\\
   &=\left\lfloor\{\log x_d\}+\delta_q+
                     \log\frac{D_{d+q}(x)}{D_d(x)}\right\rfloor\ge0,\\
  Z_{d,q}(x)&=J_d(x)(1-4^{-\ell_{d,q}(x)}),\qquad
                    Z_{d,q}=\sum_x Z_{d,q}(x)\ge0 .                 \tag{68.14}
 \end{split}
$$
直接使用 $2^{E_d(x)} x_d=3^d xD_d(x)$ 与 $D_{d+q}\ge D_d$ 即得。单个来源在这两日的归一化差值要么为零，要么至少等于首日权的四分之三。没有对同一天的不同来源假设独立。有限表 $J_d^\circ$ 的差可有截尾误差，不能声称完全同号。

**一次完整绕行。** 任取 $a\ge0,\ q\ge1$，令
$$
m_q=\lceil1/\delta_q\rceil,\qquad d_i=a+iq,\quad 0\le i\le m_q.
$$
对每个 $x$，$\sum_{i<m_q}\ell_{d_i,q}(x)$ 恰是
$$
\left\lfloor\{\log x_a\}+m_q\delta_q+
                         \log(D_{d_{m_q}}(x)/D_a(x))\right\rfloor
        \ \ge\ 1.
$$
若 $x$ 逃逸，则 $D_\infty(x)<\infty$。因此对**每一组**这样的日期，必有
$$
\boxed{\quad
    \max_{0\le i<m_q} Z_{a+iq,q}
          \ \ge\ \frac{3}{4(xD_\infty(x))^2}>0 .
       \quad}                                                      \tag{68.15}
$$
反向，若没有逃逸，(68.13) 按 $4/x^2$ 支配收敛得 $J_d\to0$，上式左边随 $a\to\infty$ 一致于 $q$ 趋零。

取任何 $a_j\to\infty$ 和任何满足 $\delta_{q_j}\to0$ 的整数列，后者由无理旋转可取。因 $0\le J_d\le \pi^2/2$ 且 $4^{p_q}/9^q=4^{-\delta_q}$，可以同时去掉尺度因子和截尾：
$$
\boxed{
   \text{无逃逸}\ \Longleftrightarrow\
   \liminf_{j\to\infty}\ \max_{0\le i<m_{q_j}}
   \big(J^\circ_{a_j+iq_j}-J^\circ_{a_j+(i+1)q_j}\big)=0 .}        \tag{68.16}
$$
改变的最大值至多差 $O(\delta_{q_j}+3^{-a_j})$，不乘 $m_{q_j}$。甚至只用任一列上述日期组即可。每次两日的差值下界为 $-O(\delta_q+3^{-a})$，故取绝对值亦可。若有逃逸，组中某一次实降幅在所有充分晚的组内均大于同一个正常数。这一点比有号平均更适合查离散递推的变化。

## 68.6 降幅可集中到多稀

在 (68.15) 中每个固定 $x$，按发生正降幅的日期次序编号 $j=0,1,\ldots$。由 (68.14)
$$
J_{a+iq}(x)=4^{i\delta_q-\sum_{v<i}\ell_{a+vq,q}(x)} J_a(x).
$$
因 $i\delta_q<1$ 对 $i<m_q$ 成立，第 $j$ 个正降幅至多 $4^{1-j}J_a(x)$。这也适用于最终入圈者和任意长的日期组，故
$$
\sum_{i<m_q} Z_{a+iq,q}(x)\le(16/3)J_a(x).
$$
令 $Z_{(k)}$ 为这一组降幅由大到小第 $k$ 项，缺项置零。则一致于 $a,q$ 有
$$
Z_{(k)}\ll k^{-2}.                               \tag{68.17}
$$
事实上任取 $0<v\le1$，有
$$
\#\{i: Z_{a+iq,q}\ge v\}
 \le\sum_x\sum_{j\ge0}\min(1,16\cdot4^{-j}x^{-2}/v)
 \ll v^{-1/2}\sum_{j\ge0}2^{-j}.
$$
这里使用 $\min(1,\cdot)$ 对非负数的次可加性，以及把整数按 $x$ 是否超过 $4\cdot2^{-j}/\sqrt v$ 分开。对较大 $v$ 直接用有界总和。这个估计解释了为什么只在一组里看大部分日期会失去信号。

**反向检验。** 若有逃逸，每个来源第一次跳动前的权不减，所以
$$
\tfrac34 J_a\le\sum_{i<m_q}Z_{a+iq,q}\le\tfrac{16}3 J_a
$$
实际上无条件成立。对 $m_q\to\infty$，$m_q^{-1}\sum_i Z_{a+iq,q}\to0$ 亦无条件成立。由 (68.17) 取任意 $K$ 可得总和 $\le K\max_i Z_{a+iq,q}+O(1/K)$，说明用全部降幅的总和也回到正矩。新的目标是对适当步数下各相邻样本之间**最大的单次下降**给趋零界。尚未证明这一点。

### 补查五，合并同日同点与平方根

查 Hellinger affinity、tilted Syracuse law square root moment、synchronized merger。对照 [#176](https://rstation.ai/problems/collatz/papers/176)、[#197](https://rstation.ai/problems/collatz/papers/197/v1)、[#422](https://rstation.ai/problems/collatz/papers/422) 及[讨论 194](https://rstation.ai/r/collatz/posts/194)。普通倒平方矩按源可和，先对目标总权开平方就失去逐源可和性。拟改用有限奇步的真实共同终点压缩。与附录 C.6 的合并相位区分，只有在指定奇步数时已经同点才合并。准备就绪。

## 68.7 两种有限时间的合流计数

设 $N_a(X)=\#\{S^a x:x\in\mathcal O,\ x\le X\}$。需要的两个范围如下，$h_0=H_2(1/\gamma)$，$H_2$ 为二元熵。
$$
\begin{aligned}
 N_a(X)&\ll X^{0.993} &&(2\le X\le 2^{3a}),\\
 N_a(X)&\ll_\theta X^\theta &&(X\ge2,\ h_0<\theta<1,\
                                  a\ge C_\theta\log X).
 \end{aligned}                                                       \tag{68.18}
$$
**证明。** 走 $m\le a$ 个快捷步，奇次为 $j$，终点为 $z$。它们一起确定 $S^a x$，因为从 $z$ 去掉所有二因子恰得 $S^j x$。对 $1/2<r<1/\gamma$ 分两支。$j>rm$ 时由奇偶剩余类给至多
$(1+X/2^m)2^{H_2(r)m}$ 个来源。其余时
$z\le 3^{rm}(X/2^m+1)$，因为平移量由全部奇步相邻放在最后时最大，至多 $(3/2)^j$。第一式取 $r=3/5,\ m=\lfloor(\log X)/3\rfloor$，第二支按 $m+1$ 种奇次和所有可用 $z$ 计数。两支指数为
$1-(1-H_2(3/5))/3<0.991$ 与 $1-(1-3\gamma/5)/3<0.984$，对数费用可吸收。

第二式取合适的固定 $r<1/\gamma$ 使 $H_2(r)<\theta$。取 $m=\lceil\log X\rceil$，第二支改用
$(m+1)N_{a-m}(C X^{r\gamma})$，因为 $N_a$ 随日期不增。选 $C_\theta>2/(1-r\gamma)$，对大 $X$ 仍有 $a-m\ge C_\theta\log(C X^{r\gamma})$。以 $X$ 强归纳，右侧第二支为归纳常数乘 $O((1+\log X)X^{r\gamma\theta})$，可吸收。小 $X$ 用平凡界启动。本证使用 [#28](https://rstation.ai/problems/collatz/papers/28) 同类的基本分支计数，不调用其幂改进。

## 68.8 全部降幅的平方根一致可和

对任意 $h_0<\theta<1$，(68.17) 可以增强为
$$
Z_{(k)}\ll_\theta k^{-1-1/\theta},\qquad
      \sup_{a,q}\sum_{i<m_q} \sqrt{Z_{a+iq,q}}<\infty.              \tag{68.19}
$$
**证明。** 给 $0<v<1/2$，先取 $h_0<\theta'<\theta$。暂时扔掉前 $\lceil C_{\theta'}\log X\rceil$ 个观察日期。其余日期若存在，首个保留日已有至少这么多奇步。把 $x\le X$ 按此日终点合为 $O_{\theta'}(X^{\theta'})$ 组。组内从此以后的 $\ell$ 完全相同，故 §68.6 中每跳一次乘至多四分之一的累计估计对整组仍可用，首权至多 $\pi^2/2$。每组对 $\sum_i\min(1,Z_i/v)$ 至多贡献 $O(1+\log(1/v))$。对 $x>X$ 只用总降幅 $O(1/X)$。从而超过 $v$ 的日期数至多
$$
C_{\theta'}\bigl(1+\log X+X^{\theta'}\log(2/v)+1/(Xv)\bigr).
$$
取 $X=v^{-1/(1+\theta')}$，对数费用用 $\theta-\theta'$ 吸收，得 $O_\theta(v^{-\theta/(1+\theta)})$。反解并用有界总量得 (68.19)。真实跳动早期也可能发生，舍去的日期数已单独支付。

特别在 (68.16) 的条件下，
$$
\text{无逃逸}\ \Longleftrightarrow\
     \liminf_j \sum_{i<m_{q_j}} \sqrt{Z_{a_j+iq_j,q_j}}=0 .
$$
前向先截最大的 $K$ 项，用 $J_a\to0$ 并由 (68.19) 一致控制其余项，反向用 (68.15)。使用有限代表时，以 $Z^\circ$ 表示把 (68.14) 的两项 $J$ 换成 $J^\circ$ 后的差，取 $\sqrt{(Z^\circ)_+}$ 与原根号的总误差至多 $O(3^{-a/2})$，由逐日几何和得出。根号和内不能随便去掉 $4^{-\delta_q}$ 系数。

## 68.9 一个带精确极限的平方根和

取全部正奇最小代表，定义
$$
A_d=\sum_{y\in\mathcal O,\ y<2\cdot3^d}
                  \frac{\sqrt{3^d\nu_d(y)}}{y}.
$$
在逃逸起点上设 $x\sim x'$ 当且仅当某个 $j\ge0$ 满足 $S^j x=S^j x'$。这里要求两边同一个 $j$。则
$$
\boxed{\qquad
     \lim_{d\to\infty} A_d
       =\sum_{\mathcal C\in E_{\rm esc}/\sim}
          \left(\sum_{x\in\mathcal C}(xD_\infty(x))^{-2}\right)^{1/2}
               <\infty .\qquad}                                  \tag{68.20}
$$
其中 $E_{\rm esc}$ 为所有逃逸的正奇起点。该极限等于零当且仅当无逃逸。此次开平方发生在同一目标各来源相加之后，不能把各源的倒数当作可和上界。对每个 $d$ 若无限保留所有同余代表，左侧反而发散，因至少有一个柱质量严格正。

**证明一，统一尾界。** 先对每个目标把反读来源截为 $x\le X$，所得为 $A_{d,X}$。对 $L\ge1$ 的一个来源区间 $L<x\le2L$，其贡献的开方前总量 $\le 1/\lfloor L\rfloor$。由 (68.18) 第一式及代表总数，相关目标数至多 $O(L^{0.993})$。当 $2L>2^{3d}$ 时直接用 $3^d\ll L^{\gamma/3}$ 即可。故由平方根的次可加性与 Cauchy 不等式，
$$
0\le A_d-A_{d,X}\ll X^{-0.0035}                 \tag{68.21}
$$
对 $X\ge2$ 及所有 $d$ 一致，按二倍区间求和即可。

**证明二，固定有限来源。** 对每个 $x\le X$，充分大 $d$ 时 $x_d<2\cdot3^d$。该有限集上的同日同点关系只可能合并而不会拆开，因此终于不再改变。入圈者的权趋零，逃逸者的权趋到内和中的数。逐项得有限集公式，再用 (68.21) 和非负单调收敛放开 $X$。证毕。

**改进尾界和剩余项。** 对 $h_0<\theta<1$，当 $d\ge C_\theta\log(2X)$ 时，(68.18) 第二式给单个 $(X,2X]$ 的开方后贡献 $O_\theta(X^{-(1-\theta)/2})$。先令日期趋无穷，在极限式上可按此更强指数求尾。有限日期式 (68.21) 适用于任意截点。对真实水平 $3^d\nu_d(y)$ 的平方根和仍需证明一个零下极限；它的有界性本身允许正极限，额外周期同样被滤掉。

## 68.10 有限表递推的流入可以整批付掉

(68.20) 的开方和还有一个直接的单侧控制。令
$$
Y_d=\mathcal O\cap[1,2\cdot3^d),\quad
     a_d(z)=\sqrt{L_d(z)},\quad w(z)=3z/(3z+1),\quad
     \rho=\left(\frac{3^{1/3}}{4^{2/3}-1}\right)^{3/4}<1 .
$$
从 (67.14) 沿同一条字再延一段，得
$$
a_{d+1}(y)^2=\sum_{S z=y} w(z)^2 a_d(z)^2 .
$$
每个 $z\in Y_d$ 必进 $Y_{d+1}$，但后者也有从表外进入的项。令
$$
b_{d+1}(y)=\left(\sum_{z\in Y_d:\ Sz=y} w(z)^2 a_d(z)^2\right)^{1/2}.
$$
则
$$
0\le I_d:=\sum_{y\in Y_{d+1}}(a_{d+1}(y)-b_{d+1}(y))
       \le C_*\rho^d,\qquad C_*=3^{1/4}\big(4\cdot2^{-4/3}\big)^{3/4}. \tag{68.22}
$$
**证明。** 取 $r=2/3$。因为 $r<1$，合并同柱概率的 $r$ 次幂和不超过所有字概率的 $r$ 次幂和，故
$\sum_{u\bmod3^d}\nu_d(u)^r\le(3^r/(4^r-1))^d$。
每柱中表外的正奇代表从第二个开始，间距 $2\cdot3^d$，于是
$$
\sum_{z\notin Y_d,\ z\in\mathcal O} L_d(z)^r
   \le 2^{-2r}\zeta(2r)(4^r-1)^{-d}.
$$
令 $U_y$ 为上式递推中从表外进入 $y$ 的平方项和。由 $\sqrt{b^2+U}-b\le\sqrt U$、Hölder 及再次用 $r$ 次次可加性，
$$
I_d\le (3^{d+1})^{1-1/(2r)}
      \left(\sum_{y\in Y_{d+1}}U_y^r\right)^{1/(2r)}
 \le (3^{d+1})^{1-1/(2r)}
      \left(2^{-2r}\zeta(2r)(4^r-1)^{-d}\right)^{1/(2r)}.
$$
取 $\zeta(4/3)\le4$ 即得。若一开始只取根号次幂，表外的调和尾无法求和。

**于是有单调的有限计算上界。** 记
$$
\begin{split}
 B_d&=A_d+C_*\rho^d/(1-\rho),\\
 R_d&=\sum_{z\in Y_d}(1-w(z))a_d(z),\\
 P_d&=\sum_{y\in Y_{d+1}}\left(\sum_{z\in Y_d:\ Sz=y}
                                     w(z)a_d(z)-b_{d+1}(y)\right).
 \end{split}
$$
则
$$
\boxed{\quad B_d-B_{d+1}\ge R_d+P_d\ge0,\qquad
 B_d\downarrow \sum_{\mathcal C\in E_{\rm esc}/\sim}
       \left(\sum_{x\in\mathcal C}(xD_\infty(x))^{-2}\right)^{1/2}.\quad} \tag{68.23}
$$
逐日精确式为 $A_d-A_{d+1}=R_d+P_d-I_d$。也可对已选深度 $d$ 用实际 $I_j$ 计算至更深 $j$ 再补几何尾，不能把表外项直接删掉。该极限与仅用 $\sum L_d$ 的标量不同，含有同时合流的分组信息。

**一个剩余的足够估计。** $A_d>0$，记 $p_d=(R_d+P_d)/A_d\in[0,1]$。若 $\sum p_d=\infty$，则 $A_\infty=0$，因为 (68.23) 给出 $\sum A_d p_d<\infty$。实际判断可把 $P_d$ 换成每个终点除最大父项之外的其余父项总和，至多损失因子 2。对有限非负向量 $u$ 有
$$
\tfrac12(\|u\|_1-\|u\|_\infty)\le
      \|u\|_1-\|u\|_2\le \|u\|_1-\|u\|_\infty
$$
由 $\|u\|_2^2\le\|u\|_\infty\|u\|_1$ 得到。这个方向避免把相邻日期重复的同一条支路算两次。未证明相对损失不可和；单个大终点的 $1-w(z)$ 很小，大量可行父支也可能只有一支占绝大部分。

## 68.11 接口与边界

- (68.5)、(68.9) 是对实际有限字的必要条件。(68.10) 的数量级已有直接先例，(68.11) 以明确的增长函数接上 (67.17)。另一种筛法 (68.12) 看整段修正量，不能保证筛掉所有逃逸字。
- (68.16) 检验相邻抽样日期的一次下降，允许 $q$ 很大。(68.20)–(68.23) 检验同时合流分组的平方根和，只有这一节的 $P_d$ 数同日同点的父支。两种办法都不需要 R58 耦合或实密度的局部正则性。与 [附录 C](R68_column.md) 的单窗和双窗分布属于不同日期取法。
- 目标仍为排逃逸，迄今均未得到必要的上界或发散。即使解决此部分，还需 T007 或 [R67 附录 F](R67_diagonal.md) 两个极限之差来排额外周期。

### 补充，(68.23) 的相对损失实际上给出充要条件

上面的充分估计还有简短的反向。每一层至少一个表内项为正，且 $w(z)>0$，故 $p_d<1$。若 $\sum p_d<\infty$，则
$$
A_{d+1}=(1-p_d)A_d+I_d\ge(1-p_d)A_d,\qquad
 \inf_d A_d\ge A_0\prod_{d\ge0}(1-p_d)>0 .
$$
因此无逃逸等价于 $\sum p_d=\infty$。可以进一步将它写成只需逐个父点比较的形式。令 $Q_d\subset Y_d$ 对每个非空的表内同终点组，保留使 $w(z)a_d(z)$ 最大的一个父点，并列时任取一个。则
$$
\boxed{\quad
 E_{\rm esc}=\varnothing\quad\Longleftrightarrow\quad
 \sum_{d\ge0}
 \frac{\displaystyle\sum_{z\in Y_d}\frac{a_d(z)}{3z+1}
         +\sum_{z\in Y_d\setminus Q_d}w(z)a_d(z)}
      {\displaystyle\sum_{z\in Y_d}a_d(z)}
      =\infty .\quad}                                               \tag{68.24}
$$
分子第一项计算所有表内父点的单步折减，第二项只计同终点组中其余父点，常数比较用 (68.23) 后的不等式。这个无最大目标搜索的版本保留逐组比较。未得到任何足以保证该级数发散的统一下界。

### 补查六，给定终点的第一步

查 tilted Syracuse conditional first gap、maximal posterior、trajectory reconstruction、divergent orbit。[#135](https://rstation.ai/problems/collatz/papers/135) 的典型信息量和 [#176](https://rstation.ai/problems/collatz/papers/176) 的某一层总矩与沿指定真轨汇总所有其他父支有别。要检查当目标来自固定逃逸起点时，三进条件下第一间距的全部竞争选择能有多大。准备就绪。

## 68.12 每一条逃逸轨都必须逐日压倒其他父支

这个附加限制可从 (68.22) 得到比平方根再小一点的幂次。令 $r=49/100,\ t=2/3$，
$$
H_d(r)=\sum_{y\in Y_d}L_d(y)^r .
$$
沿用 $U_y$ 表示表外流入的平方质量。由 (68.22) 的同一次计算，
$$
\sum_{y\in Y_{d+1}}U_y^r
   \le (3^{d+1})^{1-r/t}\Big(\sum_{z\notin Y_d,\ z\in\mathcal O}
                                  L_d(z)^t\Big)^{r/t}
   \ll \left(3^{53/200}(4^{2/3}-1)^{-147/200}\right)^d .
$$
括号小于 1，因为 $4^{2/3}>5/2$ 且 $3^{53}<(3/2)^{147}$。对固定目标令 $v_z=w(z)^2L_d(z)$ 为来自表内的平方质量，$v_*$ 为其中最大值，保留一项。凹性给
$$
\sum_z v_z^r-\left(\sum_z v_z\right)^r
          \ \ge\ (1-r)\sum_{z\ne *}v_z^r .
$$
当最大值非零时，在 $v_*$ 处用切线，再用 $v_*^{r-1}v_z\le v_z^r$；全零时直接成立。对各终点和日期求和，表内折减也非负，故
$$
\sup_d H_d(r)<\infty,\qquad
         \sum_{d\ge0}\sum_{z\in Y_d\setminus Q_d}
                           (w(z)^2L_d(z))^r<\infty .               \tag{68.25}
$$
注意 $2r<1$，各来源的 $x^{-2r}$ 不可和。此式必须先合并，且只保留首个代表。

现在固定任一正奇起点 $x$，$y=x_{d+1}$。给定三进级数的前 $d+1$ 位等于 $y\bmod3^{d+1}$，第一间距 $s\ge1$ 的条件概率为
$$
\pi_{d,y}(s)=\frac{3\cdot4^{-s}\nu_d((2^s y-1)/3)}
                          {\nu_{d+1}(y)}
$$
当 $2^s y\not\equiv1\bmod3$ 时置零。分母正，实际间距 $s=e(x_d)$ 提供一条合法字。对合法间距写 $z=(2^s y-1)/3$，则
$$
\pi_{d,y}(s)=w(z)^2 L_d(z)/L_{d+1}(y).
$$
若 $x$ 逃逸，则
$$
\boxed{\qquad
    \sum_{d\ge0}\sum_{s\ne e(x_d)}
                    \pi_{d,x_{d+1}}(s)^{49/100}<\infty .
       \qquad}                                                     \tag{68.26}
$$
事实上 $x_d\in Y_d$ 对充分大 $d$ 成立，因 $x_d+1\le(x+1)(3/2)^d$。同时 $L_d(x_d)\ge(xD_\infty(x))^{-2}$，$w(x_d)\ge3/4$。由 (68.25)，它只能有限次不在 $Q_d$，故所有其余表内父支在后续日期上的 $r$ 次幂可和。表外父支沿单个 $y$ 还可直接用
$$
\sum_{s:\ z\ge2\cdot3^d} (w(z)^2 L_d(z))^r
       \le 3^{dr}\sum_{s:\ z\ge2\cdot3^d}z^{-2r}
       \ll_r 3^{-dr}.
$$
按 $s$ 递增，合法的 $z$ 至少倍增。除以有正下界的 $L_{d+1}(y)^r$，再补上有限初段的几何尾即得。

**反向与可检查的缺口。** 若把从一日到下一日的实际条件概率相乘，恰得
$$
\prod_{d=0}^{n-1}\pi_{d,x_{d+1}}(e(x_d))
             =\frac{(xD_n(x))^{-2}}{L_n(x_n)} .                    \tag{68.27}
$$
对逃逸，右边有正下界。这一步本身只能推出其他选择的**一次幂**总和有限，无法推出 (68.26)。对每条逃逸轨，实际间距从某日起必须一直是唯一最大条件概率项，且其余项全部满足更强的可和条件。下一步可试在真移动根上反证此种持续集中，例如对无穷多个晚日找竞争间距，并使其条件概率的 $49/100$ 次幂不可和。单独知道每个终点都有多个合法父支不能推出所需速度。这里也未将 (68.26) 的逆命题当作已证。
