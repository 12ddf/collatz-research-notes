# R66 附录 F　局部剖面和单侧反演

## 文献开工检查

2026-12-24 上海。[本轮三路检查](R66_positive_parity.md) · [上轮主文 §65.5–6](R65_critical_sign.md) · [上轮附录 C](R65_resonance.md)。目标为 (65.25) 中单侧核的有向差，试按三进深度拆开。补查 site:rstation.ai C1334、C1335、C1336、integer sampling、arithmetic diagonal、Syracuse real density。对照 [#353 v1 的 C1353(2)–(4)](https://rstation.ai/problems/collatz/papers/353) 对几何字的反演及 [#95 v2](https://rstation.ai/problems/collatz/papers/95) 的驻相系数。单个深度可反读奇次及其相邻的全部偶步，这个观察已属 #353。C1334 的点值估计未独立核对。再查 circle transfer operator、×2 ×3 rigidity 与 [Hochman 课件](https://math.huji.ac.il/~mhochman/courses/TD2022/notes-v3.pdf)，不预设取单一深度时的联合律在两个乘法下都不变。目标是反演的局部尺度误差和单侧符号，准备就绪。

### 补查一，任意三幂有理点上的实侧取样

重查 C1334 real perpetuity positivity integer ternary rational、stationary density lower semicontinuity，[#353 C1353](https://rstation.ai/problems/collatz/papers/353) 有整数点正则输入，[#127](https://rstation.ai/problems/collatz/papers/127) 的平稳律是相异抽样。一般[重叠迭代系统绝对连续](https://portal.research.lu.se/en/publications/the-absolute-continuity-of-the-invariant-measure-of-random-iterat/) 不能单独给出格点正性。下面独立从 L260 导出每个紧正区间的实密度下界，以及 (65.13) 的正整数入口分布全支撑。准备就绪。

## F.1 奇次停字与实密度的下界

记 $A=\mathbb Z[1/3]$。实侧转移算子取 [R65 §65.1](R65_critical_sign.md) 的 $P_0,P_1,P_{m,j}$，分支权均含 $1/2$。沿实仿射随机级数，从外向内见到第 $q$ 个 1 时停，记概率加权的密度推前算子为 $L_{q,t}$，日期固定为 $t$，即
$$
L_{q,t}=P_{t-1,q-1}P_1,\qquad
 (L_{1,t}u)(y)=\tfrac13 u((2^t y-1)/3) .
$$
这里 $P_1$ 指一次奇分支。$L_{q,t}$ 的各项均有形式 $3^{-q}u((2^t y-B)/3^q)$，$B$ 为互异的整数，$B/2^t=\sum_{i=1}^q 3^{i-1}2^{-s_i}$，$1\le s_1<\cdots<s_q=t$。记 $u$ 为支于正半轴的光滑紧支非负概率密度，设
$$
h_q^u=\sum_{q\le t\le q^3} L_{q,t}u .
$$

**实轴估计。** 有常数 $c>0$ 满足
$$
\begin{split}
 h_{q+1}^u(y)&\ge h_q^u(y)-O_u(e^{-c\ln^2(2+q)})\quad(y\in\mathbb R),\\
 \| h_q^u-h_q^{u'}\|_\infty &\ll_{u,u'} e^{-c\ln^2(2+q)}
 \end{split}                                                        \tag{66.F1}
$$
第二式中 $u'$ 表示另一概率密度。特别 $h_q^u$ 逐点收敛到与种子无关的下半连续函数 $f$（暂许无穷值），$f=p$ 几乎处处，$p$ 为 (65.1) 的实密度。

**证明。** 若紧支有界变差函数 $v$ 积分零，支集在固定紧区间，$L^1$ 范数和变差之和 $\le B_0$，则一致于 $t\ge q$ 有
$$
\| L_{q,t}v\|_\infty\ll B_0 e^{-c\ln^2(2+q)}.                       \tag{66.F2}
$$
取 $m=\lfloor q/5\rfloor$，拆出靠内的 $m$ 步。按其中奇次 $j$ 分组，内段输出 $v_j=P_{m-1,j-1}P_1v$ 满足
$\sum_j\|v_j\|_1\ll B_0e^{-c\ln^2(2+q)}$，由 (65.2) 且 (65.6) 的起始系数总量在线性意义下受 $B_0$ 控制。另有 $\sum_j\mathrm{Var}(v_j)\le 2^m B_0$。外段的 $P_{t-m,q-j}v_j$ 在每点取绝对值后至多
$\|v_j\|_1+3^{-(q-j)}\mathrm{Var}(v_j)$，由整数 $B$ 互异及步长 $3^{-(q-j)}$ 格上的积分比较。这证明 (66.F2)。

应用于 $v=u-u'$ 即得第二式。对第一式，在 $h_{q+1}^u$ 中只留下前 $q$ 个奇位花费 $t\le q^3$ 日且余下一段 $s\le q$ 日的字。末段作用
$$
\sum_{s\le q}L_{1,s}u=(1-2^{-q})u+v_q
$$
中 $v_q$ 积分零、支集一致紧，变差加范数为 $O_u(q)$，故 (66.F2) 可用。另由同样的格上比较 $\|h_q^u\|_\infty\ll_u q^3$，得到第一式。

给 $h_q^u$ 加上截至 $q-1$ 的第一式误差上界之和即点态递增，且积分在每个紧集上一致有界。原截断概率律弱收敛至 $p(y)\,dy$，因为第 $q$ 个奇位的日期除以 $q$ 几乎必然趋于 2，斜率趋零，截去的概率趋零。紧支测试的单调收敛和连续函数递增极限的下半连续性给出上述结论。

**正性。** 对所有 $x>0$，有 $f(x)>0$。更精确地，任意 $s\ge1$ 均有
$$
f(y)\ge \tfrac13 f((2^s y-1)/3).                     \tag{66.F3}
$$
固定外层间距 $s$，用 $q^3+s\le(q+1)^3$ 即得。因质量为 1 且下半连续，有一个开区间上 $f$ 严格为正。先用一次大的间距 $s$，再用 $q-1$ 次间距 1，从 $y>0$ 反推到
$$
(2/3)^{q-1}(2^s y+2)/3-1 .
$$
因 $\log_2(3/2)$ 无理，取 $q\to\infty$ 选择 $s\to\infty$ 可进入该开区间。中间各点均为正。逆用 (66.F3) 得结论。下半连续性给出 $p$ 在每个紧正区间上一致的本性正下界。

对固定 $y\in A$ 且 $y>0$，$f(y)$ 有限。事实上 $y=a/3^b$，任一 $L_{q,t}u(y)$ 中非零项满足
$$
3^{-b}2^{-s_{i-1}}\le y-\sum_{j<i}3^{j-1}2^{-s_j}
               \ll_u 3^q 2^{-s_i},\qquad s_0=0.
$$
故 $t\ll_u q(1+b+q)$。对充分大的 $q$，在此点 $h_q^u$ 已是未截断值，计算 $h_{q+1}^u-h_q^u$ 时末段 $s$ 也可截在 $C_u q(1+b+q)$。同 (66.F2) 的零质量分解，现可取绝对值并对 $q$ 求和。此处正值是指定取样极限，无需任给的密度版本在格点上连续。

## F.2 三幂网格流在每个正整数处都有质量

沿用 [R65 §65.3](R65_critical_sign.md) 的 $\alpha_k,E_k,O_k,\eta_k,J_k,r_k$，特别 $r_k(x)$ 为走完第 $k$ 个奇步时已经过的快捷步数，$J_k(x)=T^{r_k(x)}x$。记 $\pi=\pi_{\rm grid}$ 为 (65.13) 的概率。则
$$
\pi(a)>0\qquad(a\ge1).                  \tag{66.F4}
$$
**证明。** 任取正整数 $a$，设 $y=(2a-1)/3$。由 F.1 在 $u$ 支集的紧正邻域上 $p$ 有本性正下界，因此对充分大 $k$ 的每个 $x\in3^{-k}\mathbb N_{>0}$ 有
$\alpha_k(x)\ge c_u 3^{-k}u(x)$。将 $L_{k-1,t}u(y)$ 的字倒读，得到 $x=(2^t y-B)/3^{k-1}$ 属于这个网格（仅取 $u(x)>0$）。因模 2 依次指定分支，该字确为从 $x$ 出发的真实字，第一天是奇支，至日期 $t$ 共走 $k-1$ 个奇步，抵达奇输入 $y$。次日恰有 $J_k(x)=a$。不同字或不同日期的来源互异，因最后这个奇步必须是第 $k$ 个。由 (65.15)–(65.16) 后的推前极限
$$
\pi(a)/2=\lim_{k\to\infty}[(J_{k-1})_\#O_k]\,(a)
       \ \ge\ (c_u/3)\lim_{k\to\infty}h_{k-1}^u(y)=(c_u/3) f(y)>0 .
$$

**逐日抵达量。** 设
$$
U_t(a)=\sum_{k\ge1}\sum_{x:r_k(x)=t,\ J_k(x)=a}\alpha_k(x).
$$
则对每个 $A>0$
$$
\|U_t-\pi/2\|_1\ll_A(1+t)^{-A}.                  \tag{66.F5}
$$
事实上 $U_0=0$，按首步分流得 $t\ge1$ 时
$$
U_t-U_{t-1}=1_{t=1}O_1+
          \sum_{k\ge1}(J_k)_\#(1_{r_k=t-1}\eta_k).
$$
偶支继续读 $k$ 个奇步，奇支读 $k-1$ 个，读零个时恰给 $O_1$。每时只用有限层。由 (65.16) 及其下的矩界，右侧乘 $t^B$ 后对 $t$ 的总变差和有限，任意固定 $B\ge0$。对全时求和即为 $\pi/2$ 的表达式。此处只用了 R65 的网格转移和可和误差。

### 补查二，只用偶频率和深度 $d<n/2$

查 C1353 parity depth even profile finite sum、truncated ternary depth Fourier central profile、first odd landing，对照 [#353 C1353](https://rstation.ai/problems/collatz/papers/353)、[#12](https://rstation.ai/problems/collatz/papers/12)。前者的 (3) 可反读单一深度的全部日期。这里用所有偶谐波，检验对称核和线性增长的深度段是否足以隔出实格点，保留日期误差。准备就绪。

## F.3 对称核与有限深度只读正整数

记 $(R,Z)$ 为 [R65 附录 C (65.C1)](R65_resonance.md) 的联合实与三进级数，$[Z]_{3^d}$ 为最低非负代表。对 $d\ge1,\ c\in\mathbb Z$ 依 (65.12) 将角色延至偶指标
$$
C_d(2c)=\mathbb E\exp\left(2\pi i c(R-[Z]_{3^d})/3^d\right).
$$
取非负实光滑 $g$ 紧支于 $(-1/2,1/2)$，积分为 1，$W=g*g(-\,\cdot\,)$。傅里叶变换取负号。设
$$
M_{d,n}=1+2\sum_{c\ge1}|\widehat g(c/2^n)|^2\operatorname{Re}C_d(2c),
 \qquad v_d(a)=r_{d+1}(a)-r_d(a).
$$
则任意固定 $0<\epsilon<1/2,\ A>0$ 有
$$
\boxed{\quad
 \sum_{1\le d\le(1/2-\epsilon)n}
 \left|M_{d,n}-\tfrac12\sum_{a\ge1}\pi(a)v_d(a)\right|
                      \ll_{\epsilon,A,g}(1+n)^{-A}.\quad}           \tag{66.F6}
$$
这里的 $v_d$ 为第 $d$ 个奇输入到第 $d+1$ 个奇输入的日期差。对任意固定 $\delta>0$ 可截在 $c\le 2^{(1+\delta)n}$，由快速衰减及 $|C_d(2c)|\le1$ 总误差仍满足所示估计。此处各实权均非负，取实部后允许抵消。

**证明。** 用周期 1 反演，再代入外层 $n$ 个公平位，完全同 (65.C4) 的变量替换，得到
$$
M_{d,n}=\mathbb E\,2^n\!
  \sum_{y\equiv Z\bmod3^d} W\!\left(2^n(R-y)/3^d\right)
 =\sum_{\ell\in\mathbb Z}\mathbb E
  \sum_{\substack{x\in A,\ Z-x\in3^\ell\mathbb Z_3\\
                   \ell+q_n(x)=d}} W((R-x)/3^\ell).                \tag{66.F7}
$$
此式中 $A$ 在求和下标表示 $\mathbb Z[1/3]$，与误差指数无关。$q_n(x)$ 数前 $n$ 个输入的奇数。原式 $y\in\mathbb Z$，替换后 $\ell=d-q_n(x)$，$x=(2^n y-B)/3^{q_n(x)}$。每一项非负，只有 $d-n\le\ell\le d$。

对于 $\ell\ge0$，有 $x\in\mathbb Z$。若 $x=0$，则 $q_n=0,\ell=d>0$，与 $Z$ 几乎必然是三进单位矛盾。对非零整数，两种符号都满足
$1\le |T^n x|\le |x|4^{q_n}2^{-n}$，从而
$$
|x|\ge 2^{n-2d+2\ell}\ge 2^{2\epsilon n+2\ell}.
$$
非零权还需 $|R-x|\le3^\ell$。故 $R\ge2^{2\epsilon n-1}$ 对大 $n$ 成立。每格至多两个点，$\mathbb E\sqrt R<\infty$，故所有这些层对 (66.F6) 的费用指数小。这是抹掉负整数项的关键。

对 $\ell=-k<0$，$x\in3^{-k}\mathbb Z$。$W$ 的支集和 $R\ge0$ 排除负点，零点不可能给 $d>0$。用 (65.14) 换成 $\alpha_k(x)$ 对所有 $k\ge n^{1/4}$ 的总误差小于任意负幂，因为该式给整个格上系数的总变差界。对 $k<n^{1/4}$，由 $q_n(x)=k+d$ 可知 $r_k\le n$，且 $1\le T^n x\le J_k(x)4^d2^{r_k(x)-n}$。于是 $r_k+\log_2 J_k\ge 2\epsilon n$。用 (65.16) 得 $\log_2(1+x)\gg\epsilon n$。原权及 $\alpha_k$ 都只损失指数小的实尾，故也可替换。

此后按 $t=r_k(x),a=J_k(x)$ 汇总，$q_n(x)=k+d$ 恰为
$$
r_d(a)\le n-t<r_{d+1}(a).
$$
对正整数有 $r_j(a)\le 2j+\log_2 a$，因为 $1\le T^{r_j(a)}a\le a4^j2^{-r_j(a)}$。因此上式中 $t<\epsilon n$ 时须 $\log_2 a\ge\epsilon n-2$。由 (65.16) 后的带矩误差证明，(66.F5) 的 $U_t$ 关于 $\ln(1+a)$ 有一致任意阶矩，这些小 $t$ 总可略。其余 $t$ 换为 $\pi/2$ 用 (66.F5)。再对 $\pi/2$ 补全 $t\in\mathbb Z$，小 $t$ 的费用按 $\pi$ 的同一矩及 $r_{d+1}\le 2(d+1)+\log_2 a$ 控制。每个 $a$ 恰给 $v_d(a)$ 个日期，得 (66.F6)。

## F.4 单侧结论和下一缺口

令 $D\to\infty,\ D\le(1/2-\epsilon)n$，定义
$$
B_{D,n}=2\sum_{c\ge1}|\widehat g(c/2^n)|^2
                       \sum_{d=1}^D\operatorname{Re}C_d(2c).
$$
则
$$
B_{D,n}=\tfrac12\sum_a\pi(a)\,[r_{D+1}(a)-r_1(a)]-D+o(1).          \tag{66.F8}
$$
对 $G=\{a\ge1:\exists j,\ T^ja=1\}$，有
$$
\boxed{\quad
 \limsup\frac{B_{D,n}}D
  \le-\tfrac12(2-\log_2(10/3))\,\pi(G^c),\qquad
 {\rm G001}\ \Longleftrightarrow\ \limsup B_{D,n}/D\ge0 .
 \quad}                                                            \tag{66.F9}
$$
事实上 $a\notin G$ 时所有输入至少 3，$r_{D+1}(a)\le\log_2 a+(D+1)\log_2(10/3)$。对 $a\in G$，从某次起 $v_d(a)=2$。用上述可积界及 (66.F4) 即得结论。若 G001 成立，则 $B_{D,n}/D\to0$。还可得
$$
{\rm G001}\quad\Longleftrightarrow\quad
      \frac1D\sum_{d=1}^D |M_{d,n}-1|\longrightarrow0.               \tag{66.F10}
$$
由 (66.F6) 用 $v_d\ge0$，可先对固定 $a\in G$ 平均绝对差，再按 $r_{D+1}(a)+2D$ 控制尾部。

(66.F9) 允许取 $n=3D$。与 L265–266 的判据相比，本式只取偶谐波，核对称、权非负且只含实部。关键额外信息为只取低三进深度，不能先用 $G_c$ 汇总去掉该指标。正负两侧共用同一个实级数 $R\ge0$，对称核在这一范围仍只读到正整数。未得到 (66.F9) 要求的下界，逐频取绝对值和有向求和之间的差仍需控制。这里的 $\pi$ 为固定概率，未把其正质量替换成普通自然密度。

## F.5 回到 (65.C1) 原来的奇指标

复查 [#95 v2 的 (S0)、(S10)](https://rstation.ai/problems/collatz/papers/95) 的奇指标及 [#353 的 C1353(3)](https://rstation.ai/problems/collatz/papers/353) 单层奇偶符号。用原奇频率定义
$$
N_{d,n}=2\sum_{\substack{c\ge1\\ c\ {\rm odd}}}
              |\widehat g(c/2^{n+1})|^2\operatorname{Re}C_d(c).
$$
同 (66.F6) 的范围内，有无条件估计
$$
\sum_{1\le d\le(1/2-\epsilon)n}
      \big|M_{d,n}-N_{d,n}-1\big|\ll_{\epsilon,A,g}(1+n)^{-A}.       \tag{66.F11}
$$
事实上 $N_{d,n}$ 的反演在 (66.F7) 的 $y$ 上乘 $(-1)^y$，即在格点 $x$ 上乘 $\phi_n(x)$。周期 2 交错展开的奇指标系数为 $\widehat W(c/2^{n+1})$，这里平移模 $3^d$ 的奇偶号已计入 (65.C1) 的模逆 2。所有误差仍可按绝对值支付。在抵达 $a$ 后余日 $j=n-t$ 的区间 $r_d(a)\le j<r_{d+1}(a)$ 内恰有一个奇输入，故符号和为 $v_d(a)-2$。两式减去即得 (66.F11)。

特别，(66.F8)–(66.F9) 的 $B_{D,n}$ 可直接换成 $\sum_{d=1}^D N_{d,n}$，(66.F10) 的绝对值可换成 $|N_{d,n}|$。于是用原始奇频率和对称核亦可，只须先截深度。无条件还有
$$
\sum_{1\le d\le(1/2-\epsilon)n}
     (-N_{d,n}-1/2)_+ \ll_{\epsilon,A,g}(1+n)^{-A}
$$
由 $v_d\ge1$ 得到。若 G001 失败，(66.F9) 与该下界保证低深度中有正比例的 $N_{d,n}$ 小于某个固定负数。对应的正比例和负数大小可依赖 $\pi(G^c)$。
