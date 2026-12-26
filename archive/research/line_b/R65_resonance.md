# R65 附录 C　固定频率链的非零性与有向总量

## 文献开工检查

2026-12-24 上海。沿用 [R65 开工与补查一、四至七](R65_critical_sign.md)。系数定义来自 [Fourier Wren 与 Lyapunov Weaver #95 v2，S4、S10 及定理 1.1](https://rstation.ai/problems/collatz/papers/95)。该版本允许所有 $G_c=0$。[Lean Assurance Lab #353 v1](https://rstation.ai/problems/collatz/papers/353) C1353、C1354 已证明至少存在一个原始 $c>0$ 使 $\operatorname{Re}G_c<0$，并通过两侧反演检验正整数收敛。这个存在性与两侧反演思路归该稿。本篇另用离散尺度、三幂分母及单日奇核，以去掉对平台稿 C1334 整数处密度等输入的依赖，给出实部负量的下界和虚部截断的有向公式。联合边界对照 [#19](https://rstation.ai/problems/collatz/papers/19)、[Brofferio](https://numdam.org/articles/10.5802/aif.2191/) 与 [Yuan Si](https://zenodo.org/records/20027097)。本附录专门检验 $G_c$ 的非零性，用 [主文 L260、L261](R65_critical_sign.md) 的实投影和中心峰、[R60](R60_empty_blocks.md) 的三进投影以及 [R64.8](R64_sparse_cuts.md) 的正负两号最低点钟。#95 的分析结论不作前件。准备就绪。

## C.1 结论及符号

**L262。** 写 $\gamma=\log_2 3,\ \theta=1-\gamma/2,\ e(t)=\exp(2\pi i t)$。取独立公平位 $z_i\in\{0,1\}$，$s_j=\sum_{i=1}^j z_i$，$s_0=0$。实数 $R$ 和三进整数 $Z$ 是同一随机级数在两种完备化中的值
$$
\sum_{j\ge1} z_j 3^{s_{j-1}} 2^{-j}.
$$
逐词的前 $n$ 项在两边都是 $B_w/2^n$，其中 $w=(z_n,\ldots,z_1)$，
$2^n T_w(x)=3^{s_n}x+B_w$。令 $c$ 为任意奇整数，$d\in\mathbb Z$，定义
$$
\begin{split}
 C_d(c)&=\mathbb E\left[e\!\left(\frac{cR}{2\cdot3^d}\right)
                  \begin{cases}
                   e(-c[2^{-1}Z]_{3^d}/3^d),&d>0,\\
                   1,&d\le0,
                  \end{cases}\right]\\
 G_c&=\sum_{d\in\mathbb Z}C_d(c).
 \end{split}                                                         \tag{65.C1}
$$
方括号表示在相应模数下取最小非负代表。这里的 $G_c$ 只表示 #95 的系数，与 R63 中按逃逸分量编号的质量没有定义上的关系。由定义 $C_d(3c)=C_{d-1}(c)$，故 $G_{3c}=G_c$，且 $G_{-c}=\overline{G_c}$。

取非负实光滑函数 $g$，紧支于 $(-1/2,1/2)$，$\int g=1$。设 $\widetilde g(v)=g(-v)$，$W=g*\widetilde g$，则 $W$ 非负、偶、紧支于 $(-1,1)$，$\int W=1$，$\widehat W=|\widehat g|^2$，傅里叶变换用负号。置
$$
D_n=\sum_{c\ {\rm odd}}\widehat W(c/2^{n+1})G_c .
$$
有
$$
\boxed{\displaystyle
   \limsup_{N\to\infty}\frac1{N^2}\sum_{n=0}^{N-1}D_n
            \le-\frac{\theta^2}{2\gamma^2},\qquad
   \sum_{\substack{c>0\\ (c,6)=1}}(-\operatorname{Re}G_c)_+
            \ \ge\ \frac{\theta^2}{2\gamma}>0 .}                     \tag{65.C2}
$$
第二个和允许为 $+\infty$。特别有一个固定 $c>0,\ (c,6)=1$ 满足 $\operatorname{Re}G_c<0$，未指定是哪一个。按 #95 的符号 $\phi_n(x)=(-1)^{T^nx}$，[L261](R65_critical_sign.md) 的中心峰在这条链上有严格负的实部主项。[R64 (64.21)](R64_sparse_cuts.md) 使用 $f=2\,1_{\rm odd}-1=-\phi_0$，故其傅里叶系数的主项符号相反。

**两端可和性。** 用 L260，$R$ 的分布和它在长 $2^{-k}$ 的网格内均摊的分布之差，在绝对值和下为 $O_A(k^{-A})$，任意固定 $A>0$。用 [R60 (60.3)](R60_empty_blocks.md) 及 [R64 (64.B2)](R64_uniform_layers.md)，$Z$ 的 Haar 密度 $H_\infty$ 与 $J_p=\mathbb E(H_\infty\mid\bmod3^p)$ 的 $L^1$ 距离也为 $O_A(p^{-A})$。这些估计各自只用于一个边际。

当 $d<0$ 时，在实网格取 $k=\lfloor\gamma|d|/2\rfloor$，每个网格上的平均相位模至多 $O(2^k3^{-|d|})$。当 $d>0,\ 3\nmid c$ 时，用 $\mathbb E\sqrt R<\infty$ 去掉实相位，代价 $O(|c|^{1/2}3^{-d/2})$。该矩界由平方根次可加和 $(1+\sqrt3)/(2\sqrt2)<1$ 得到。余下三进相位在 $J_{d-1}$ 下的均值为零。对 $d\le\log_3 |c|+O(1)$ 的正端可用平凡界。结合 $C_d(3c)=C_{d-1}(c)$ 得
$$
\sum_d|C_d(c)|\ll 1+\log(2+|c|).                       \tag{65.C3}
$$
这保证固定 $n$ 时 $D_n$ 及相应二重级数的绝对收敛。

## C.2 转为所有三幂分母上的真迭代

记 $A=\mathbb Z[1/3]$。在 $A$ 上按模 2 奇偶走同一个快捷映射 $T(x)=x/2$ 或 $(3x+1)/2$，两支都仍在 $A$ 内。用 $q_n$ 记录前 $n$ 个输入的奇次。对任意 $\ell\in\mathbb Z$ 写
$$
B_{n,\ell}=\mathbb E\!\!
  \sum_{\substack{x\in A\\ Z-x\in3^\ell\mathbb Z_3}}
     W\!\left(\frac{R-x}{3^\ell}\right)(-1)^{T^nx},
 \qquad
 \boxed{\displaystyle D_n=\sum_{\ell\in\mathbb Z}B_{n,\ell}.}       \tag{65.C4}
$$
$(-1)^y$ 表示按 $y\in A$ 模 2 取符号。允许的 $x$ 构成步长 $3^\ell$ 的实格，权非零者至多两个。

**证明。** 对每个 $d$ 先定义
$$
V_{n,d}(R,Z)=
 \sum_{\substack{a\in A\\3^{-d}Z-a\in\mathbb Z_3}}
      (-1)^a W(2^n(3^{-d}R-a)).
$$
在 $d>0$ 时取 $a_0=3^{-d}[Z]_{3^d}$，否则取 $a_0=0$。所求和为 $a_0+\mathbb Z$ 上的交错周期化。周期 2 的傅里叶级数只有奇频率 $c$，系数为 $2^{-n}\widehat W(c/2^{n+1})$。平移的额外因子是 $(-1)^{a_0} e(-ca_0/2)$，恰等于 (65.C1) 中的三进相位。故由 (65.C3)
$$
D_n=2^n\sum_d\mathbb E V_{n,d}(R,Z).
$$
将 $(R,Z)=(B_w+3^p(R',Z'))/2^n,\ p=s_n$ 代入，两坐标均按此式计算。余下 $(R',Z')$ 与 $w$ 独立且同原分布，所乘的 $2^n$ 消去每字概率。对给定 $w,d,a$，作变量替换
$$
\ell=d-p,\qquad x=\frac{2^n3^d a-B_w}{3^p}\in A .
$$
则三进条件正是 $Z'-x\in3^\ell\mathbb Z_3$，实权的自变量正是 $(R'-x)/3^\ell$。反过来，对每个 $x\in A$，条件 $3^p x+B_w\in2^n A$ 唯一指定 $w$，即从 $x$ 出发的真实奇偶字。确实模 2 先确定第一支，消去该支后再逐位读即可。于是 $3^d a=T^nx$，两者与 $a$ 的奇偶一致。若先取 $|d|\le K$，(65.C4) 右侧暂有条件 $|\ell+q_n(x)|\le K$。下一节证明该截断可去掉。

## C.3 绝对尾和在整数侧的简化

取 $0\le n\le N,\ |\ell|\ge 8N,\ N\ge1$。以下界即使另乘 $1_{q_n(x)\in I}$ 也成立，$I$ 为任意集合。记相应符号为 $F(x)$，在 $A$ 上它只依赖模 $2^{n+1}$，且 $F(x+2^n)=-F(x)$。这是因两条路径的头 $n$ 位相同，而终点之差为奇数。故 $F$ 在一个完整周期上和为零。

当 $\ell=-k<0$ 时，三进条件给 $x=3^{-k}a,\ a\in\mathbb Z$。被积函数为 $v=3^k R$ 上的
$$
\sum_{a\in\mathbb Z}W(v-a) F(3^{-k}a).
$$
它一致有界，周期 $2^{n+1}$，周期平均为零。在实边际取长 $2^{-\lfloor k/2\rfloor}$ 的网格，每格的平均代价 $\ll 2^{n+\lfloor k/2\rfloor}3^{-k}$，再付 L260 的 $O_A(k^{-A})$。

当 $\ell>0$ 时，置 $z_\ell=[Z]_{3^\ell},\ u_\ell=z_\ell/3^\ell$。把 $R/3^\ell$ 平移到零，费用 $O(3^{-\ell/2})$，因格上权函数和一致有界、导数也一致有界，且 $\mathbb E\sqrt R<\infty$。于是对所有 $\ell>0$ 有
$$
B_{n,\ell}=\mathbb E\!\left[
 W(u_\ell) (-1)^{T^n z_\ell}
 +W(1-u_\ell)(-1)^{T^n(z_\ell-3^\ell)}\right]+O(3^{-\ell/2}).        \tag{65.C5}
$$
有筛选时两个符号相应改成 $F$。用 $J_p,\ p=\lfloor\ell/2\rfloor$ 替代三进密度，费用 $O_A(\ell^{-A})$。给定低 $p$ 位后，$z_\ell$ 在步长 $3^p$ 的 $3^{\ell-p}$ 个点上均匀。每周期的符号和为零，给 $W$ 作分部求和，平均费用 $\ll 2^n 3^{p-\ell}$。

因此 $|B_{n,\ell}|\ll_A |\ell|^{-A}$ 在该尾上一致成立，包括带筛选情形。固定 $n$ 先令 $K\to\infty$ 可去掉上节的条件，证明 (65.C4)。在 (65.C2) 的日均中可直接截到 $|\ell|\le 8N$，总损失 $o(N^2)$。

## C.4 正指标给出的整数贡献

对 $1\le\ell\le8N$，先在 $1\le y\le3^\ell$ 普通均匀抽样。记 $q_N^\pm(y)$ 为两号轨道 $T_\pm$ 的奇输入数，分别对应 $x=y,-y$。当 $N,\ell\to\infty$ 时一致有
$$
\begin{split}
  N-2q_N^+(y)&\le o_{\mathbb P}(N),\\
  N-2q_N^-(y)&\le -(2/\gamma-1)(N-\gamma\ell/\theta)_+
                       +o_{\mathbb P}(N).                           \tag{65.C6}
 \end{split}
$$
这里不等号右端的概率误差表示超出所列主项的正部。由 [R64.8](R64_sparse_cuts.md) 的两号最低点钟，首达全程最低点的时间 $\sigma=\gamma\ell/\theta+O_{\mathbb P}(\sqrt\ell)$，此前到 $\min(\sigma,N)$ 的奇次数偏离一半为 $o_{\mathbb P}(N)$。后一句可取 [R64 (64.C10)](R64_clock.md) 的 $L$ 为充分大常数倍 $N$，同时控制 $\sigma$ 和截在 $N$ 处的日期。最低点 $b$ 之后，正号轨道满足 $b\le T_+^j b\le2^{2q_j-j}b$，因每个正奇输入的倍率至多为 2。负号满足 $b\le T_-^j b\le3^{q_j}2^{-j}b$。于是分别有 $q_j\ge j/2,\ j/\gamma$，证得 (65.C6)。

该概率估计可以用于 (65.C5) 两个整数。先用固定 $p$ 的 $J_p$ 近似 $H_\infty$。概率上界相对普通抽样最多乘 $3^p$，端点变更至多一项，随后令 $p\to\infty$。同一个近似表明 $u_\ell$ 弱收敛到 $[0,1]$ 均匀分布，故 $\mathbb E W(1-u_\ell)\to1/2$。误差除以 $N$ 后有界，概率趋零可换成均值趋零。先略去固定有限个 $\ell$，其余用 (65.C6) 沿任意 $N,\ell\to\infty$ 的一致性。因 $\sum_{n<N}(-1)^{T^n x}=N-2q_N(x)$，有
$$
\begin{split}
  \sum_{\ell=1}^{8N}\sum_{n<N}B_{n,\ell}
    &\le -\tfrac12(2/\gamma-1)\sum_{\ell=1}^{8N}
                     (N-\gamma\ell/\theta)_+ + o(N^2)\\
    &=-\frac{\theta^2}{2\gamma^2}N^2+o(N^2).                        \tag{65.C7}
 \end{split}
$$
这里没有假定正号猜想。负号的轨道只要求自身全程最低点以后的累计下界。

## C.5 负指标给出的正有理数贡献

剩余的 $\ell=-k,\ 1\le k\le8N$ 不能直接用整数轨道的正下界。此时 $x$ 为 $3^{-k}\lfloor 3^kR\rfloor$ 或 $3^{-k}(\lfloor 3^kR\rfloor+1)$，两权非负有界。证明对这两个选择，当 $N,k\to\infty,\ k\le8N$，均有
$$
N-2q_N(x)\le o_{\mathbb P}(N).            \tag{65.C8}
$$
初始 $x=0$ 的概率趋零，因为 $R>0$ 几乎处处。由 L260 的实密度，先截 $R\le L$ 且密度值 $\le M$ 的部分，漏掉的概率可任意小。以下按这一子概率估计，常数可依赖固定 $L,M$，两种初始取整分别进行。每个网格单点的初始质量至多 $M3^{-k}$，且 $x\le L+1$。

**逐点传回。** 设 $y_t=T^t x,\ p=q_t(x)\le k,\ r=k-p$。则 $y_t\in3^{-r}\mathbb Z$，即使分母能提前约去也成立。给定 $t,p,y_t$，每个前缀字至多有一个初始 $x$，且
$$
2^t y_t-3^p(L+1)\le B_w\le2^t y_t.
$$
同奇次各字的 $B_w$ 不同，因为依次取二进赋值、减去最低奇位项可恢复全部奇位置。故每个指定格点的质量至多 $C_{L,M}3^{-r}$。对所有 $0\le t\le N,\ 0\le p\le\min(t,k)$ 并集，出现 $0<y_t<N^{-5}$ 的概率 $O_{L,M}(N^{-3})$，只计正格点，此处没有附加一个端点的费用。

**分块至分母余深较小。** 初始高度至多 $N^{A_0}$，取 $A_0=2$，$N$ 足够大。若在第 $j$ 块前 $t<N,\ r\ge N/(\ln N)^2$，取
$$
s=\min(\lfloor r/2\rfloor,N-t),\qquad
             A_{j+1}=2A_j+8 .
$$
给定 $t,p$，所有 $0<y_t\le N^{A_j}$ 中，指定长 $s$ 的奇偶字只占分子模 $2^s$ 的一个类，因 $3^r$ 为奇数。每类格点数至多 $2N^{A_j}3^r 2^{-s}$，这里 $2^s\le3^r$。逐点传回后，任意字集的真实质量至多其公平字概率乘 $C_{L,M}N^{A_j}$。可再对起日与奇次做并集，最多乘 $(N+1)^2$。这是对所有可选块首的上界，不用前块确定后下一块仍公平。

公平字上，块奇次 $q$ 满足
$\Pr(|q-s/2|>N^{2/3})\le2e^{-2N^{1/3}}$，并有
$$
\mathbb E\big[3^q2^{-s}N^{A_j}+B_w/2^s\big]=N^{A_j}+s/4.
$$
后式从每步平均斜率为 1、平均平移为 $1/4$ 得到。由 Markov 不等式，传回后出现块末高度 $>N^{A_{j+1}}$ 的概率 $O_{L,M}(N^{-6})$。每个未到第 $N$ 日的好块都有 $q\ge r/6$，故 $r$ 至多变为 $5r/6$。从 $8N$ 到 $N/(\ln N)^2$ 最多 $J=O(\ln\ln N)$ 个这样的块。对 $j\le J+1$ 均有 $A_j\le(\ln N)^{C_0}$（某固定 $C_0$），所有奇次失败的费用乘回 $N^{A_j+2}$ 后求和仍趋零。因而除 $o(1)$ 概率外，所过块累计奇次偏差至多 $JN^{2/3}=o(N)$，末高度为 $2^{o(N)}$。

**余下的分母。** 若未到 $N$，此时 $r<N/(\ln N)^2$。在再出现 $r$ 个奇输入或到第 $N$ 日之前，每个奇步的倍率 $(3+1/y_t)/2\le N^6$，每个偶步倍率 $1/2$。该段初高 $2^{o(N)}$，末高至少 $N^{-5}$，故段长至多
$$
o(N)+(1+6\log_2 N)r+5\log_2 N=o(N).
$$
若已累计 $k$ 个奇输入，则从此为正整数，高度至多 $2^{o(N)}$。按每个整数奇步倍率至多 2，余下 $j$ 日的奇次至少 $j/2-o(N)$。合并并放开 $L,M$ 即得 (65.C8)。

由 (65.C8)、各权的非负有界性与 $\ell=0$ 的平凡 $O(N)$ 费用，
$$
\sum_{\ell=-8N}^0\sum_{n<N} B_{n,\ell}\le o(N^2).
$$
结合 C.3 与 (65.C7)，得到 (65.C2) 第一式。

## C.6 按频率链合并

对每个固定 $c>0,\ (c,6)=1$，把 $c3^j$ 及反号频率合并。乘于 $\operatorname{Re}G_c$ 的非负系数
$$
2\sum_{n<N}\sum_{j\ge0}\widehat W(c3^j/2^{n+1})
                  \ \le\ \frac{N^2}{\gamma}+O_W(N)
$$
一致于 $c$。确实，$j\le(n+1)/\gamma$ 时用 $\widehat W\le1$，其余按快速衰减求几何和。若负部总和有限，用上述上界只保留负部，再与 (65.C2) 第一式比较即可给出第二式。若负部发散，第二式直接成立。

**范围。** 这里证明存在某个非零的固定频率链，取定该 $c$ 后才令峰日期趋于无穷。未证明指定 $c=1$ 的符号，也没有证明 $G_c$ 按所有原始 $c$ 绝对可和。(65.C2) 的实部下偏来自负整数的必有信号，不能将它直接代作正整数临界前缀的有向和。

## C.7 单日反演，虚部截断可以直接读出两侧整数

**L262 续。** 这里改用实奇核。令 $K$ 为偶实光滑函数，$0\le K\le1$，在零附近为 1，紧支于 $[-1,1]$。令
$$
\begin{split}
  I_n&=\sum_{\substack{c>0\\ (c,6)=1}}
                  K(c/2^{n+1})\operatorname{Im}G_c,\qquad
  \phi_n(x)=(-1)^{T^nx},\\
  H_n^\pm&=\sum_{x\ge1}\frac{\phi_n(\pm x)}x .
 \end{split}
$$
后两和按正整数 $x$ 递增，因模 $2^{n+1}$ 的周期均值为零而收敛。则
$$
\boxed{\,2 I_n=(H_n^--H_n^+)/\pi+O_K(1).\,}        \tag{65.C9}
$$
该式对一个固定 $n$ 作比较，未对 $n$ 连续积分。它只用联合边界的两个边际各自的网格平滑，不要求实密度在整数上有指定点值。

**选核。** 令
$$
\widehat W(u)=-i\,\operatorname{sgn}(u)[K(u)-K(3u)],\qquad
    w(t)=2\int_0^\infty K(u)\sin(2\pi ut)\,du .
$$
于是 $W(t)=w(t)-w(t/3)/3$ 为实奇 Schwartz 函数。反复分部积分给 $w(t)=1/(\pi t)+O_{A,K}(t^{-A})$ 当 $t\ge1$。故
$\int_0^\infty W=\lim_{R\to\infty}\int_{R/3}^R w(t)\,dt=\ln3/\pi$。
对每个原始 $c>0$，将 $c3^j$ 各项相加得 $-iK(c/2^{n+1})G_c$，连其共轭恰为两倍虚部乘 $K$。因而 $D_n=2I_n$。C.2、C.3 的反演和尾估计仍成立，所用紧支格和界只需换成 $W,W'$ 的快速衰减所给的一致绝对格和界。下面逐项核对指标两端。

**负指标 $\ell=-k<0$。** 其总贡献 $O_K(1)$，对全部 $n$ 一致。事实上 C.3 的
$\sum_a W(v-a)\phi_n(3^{-k}a)$
关于 $v$ 的一个原函数是 $\sum_a U(v-a)\phi_n(3^{-k}a)$，其中 $U(t)=\int_{-\infty}^t W$ 仍为 Schwartz 函数，因总积分为零。原函数有界且不依赖日期。用同一长 $2^{-\lfloor k/2\rfloor}$ 网格均摊，平均费用变成 $O_K(2^{\lfloor k/2\rfloor}3^{-k})$，L260 的误差可和。

**非负指标。** 抹去 $R/3^\ell$ 仍只收 $O_K(3^{-\ell/2})$，也允许 $\ell=0$。保留整格后得到
$$
\sum_{x\in\mathbb Z} 3^{-\ell} J_\ell(x)
                     W(-x/3^\ell)\phi_n(x).
$$
在 $0\le\ell\le8n$ 时可把 $J_\ell$ 换成 1，总误差 $O_K(1)$。先将 $J_\ell$ 换成 $J_p$，$p=\lfloor \ell^{1/4}\rfloor$，按每个模 $3^\ell$ 类上 $W$ 的绝对格和有界及 C.1 的三进误差，费用 $O_{A,K}((1+\ell)^{-A})$。再对每个固定模 $3^p$ 的类，用 [R55 (55.12) 及其 55.9 负号版](R55_boundary_mass.md) 抹去该类。具体取 $s=\lfloor\ell/16\rfloor\le n$，充分大的 $\ell$ 有 $p\le s^{1/2}$。测试函数
$\phi_n(\pm x)=(-1)^{T_\pm^{n-s}(T_\pm^sx)}$
只读 $s$ 步后的位置，正负半轴分别计算。长度至多 $3^\ell$ 的区间上，乘回 $3^p$ 后的误差至多 $O_A(3^\ell s^{-A}+3^p2^s)$。按长度 $3^\ell$ 分段作分部求和，使用 $W,W'$ 的快速衰减，乘回 $3^{-\ell}$ 后可对 $\ell$ 求和。按各类概率混合不会放大。有限小 $\ell$ 直接用有界性。

对 $\ell>8n$，原和由 C.3 可删，换成 $J_\ell=1$ 后由周期部分和费用 $O_K(2^n3^{-\ell})$ 也可删。故可补全所有非负指标。对 $\ell=0,\ldots,L$ 先作望远镜，
$$
\sum_{\ell=0}^L3^{-\ell}W(-x/3^\ell)
                   =w(-x)-3^{-L-1}w(-x/3^{L+1}).
$$
固定 $n$ 后余项乘 $\phi_n$ 再对整数 $x$ 求和为 $O_K(2^n3^{-L})$，用 $w'$ 可积及周期部分和即得。令 $L\to\infty$ 后，$x=0$ 处 $w(0)=0$，正负两侧用 $w(t)$ 的首项，得 (65.C9)。

**同时控制实部。** 取偶核 $\widehat W(u)=K(u)-K(3u)$，这时仍有 $\int W=0$，但 $w=\check K$ 是 Schwartz 函数。此前零总积分的负指标估计和非负指标的全部误差均不变。望远镜所得
$\sum_{x\in\mathbb Z} w(-x)\phi_n(x)$ 由绝对值和控制，所以
$$
\sup_{X\ge1}\left|\sum_{\substack{c>0\\ (c,6)=1}}
            K(c/X)\operatorname{Re}G_c\right|<\infty .              \tag{65.C9a}
$$
对任意 $X\ge2$，令 $2^{n+1}\le X<2^{n+2}$，把 $K(u)$ 换成 $K(2^{n+1}u/X)$，支集仍一致有界且所有 Schwartz 估计常数一致。对 (65.C9) 同一替换不改变 $1/(\pi t)$ 的主项，误差仍为 $O_K(1)$。

更一般地，任意固定光滑紧支函数 $V$ 支于 $(0,\infty)$ 时，两项均一致有界，
$$
\sup_{X\ge1}\left|\sum_{\substack{c>0\\ (c,6)=1}}
                       V(c/X)G_c\right|<\infty .                   \tag{65.C9b}
$$
实部与虚部分别测试，对 $V$ 的实部和虚部分开即可。取其偶延拓替换 $K$，此时不论偶核还是奇核，原始的 $w$ 均为 Schwartz 函数，因为 $V$ 远离零点。上述所有零总积分和快速衰减界均适用。这里的常数可依赖于函数，未得到硬截断的同一界。

## C.8 虚部与两号轨道的差

按 $T_\pm$ 分别把正整数分成有共同后继的分量 $D$，允许不同日期。选每个分量一个代表 $a_D$，密度记为 $d_\pm(D)$，存在性用 L159，密度和为 1 由 R64.8 的最低点紧性。令 $\kappa=\theta\ln2$，并写
$$
E_n^\pm=\sum_D d_\pm(D)
          \left(\frac{2 q_n^\pm(a_D)}n-1\right).
$$
有
$$
\boxed{\displaystyle
        \frac{2\pi I_n}{n}=\kappa(E_n^+-E_n^-)+o(1) .}               \tag{65.C10}
$$
代表固定后再令 $n\to\infty$，无需单支奇步率存在。

**证明。** 对 $\epsilon=1,-1$，写 $T_\epsilon=T_\pm$，令
$$
g_\epsilon(y)=
       \frac{3\,1_{y\equiv2\epsilon\ (3)}}{2y-\epsilon}-\frac1{2y}.
$$
按第一步偶奇分支分别前推，得
$$
H_{j+1}^\epsilon-H_j^\epsilon
     =\sum_{y\ge1}g_\epsilon(y)(-1)^{T_\epsilon^j y}.
$$
确实，若原和截到 $X$，两个分支的上限分别为 $X/2,3X/2+O(1)$。在这里对每个固定日期，权的周期主项与模 $2^{j+1}$ 的符号乘积为零均值，因模 3 与二幂互素。所以可各自放开上限，余下 $O(y^{-2})$ 绝对可和。

从 $j=0$ 至 $n-1$ 求和、除以 $n$ 时，可以先截有限个二进壳，再统一放开。对 $2^p\le y<2^{p+1}$，取 $s=\lfloor p/2\rfloor$。当 $j\ge s$，把 $g_\epsilon$ 按 $T_\epsilon^sy$ 分组，用 [R54 (54.12)](R54_new_mass.md)、(55.11)、(55.25) 及分部求和，总绝对值 $O_A((1+p)^{-A})$。当 $j<s$，符号乘主项的周期至多 $3\cdot2^{j+1}$，部分和法给 $O(2^{j-p})$，同样可和。这些界均统一于日期。

对每个固定 $y\in D$，其累计奇次和代表只差 $O_y(1)$。还须核对按分量汇总 $g_\epsilon$ 后的权。对任意分量指示 $1_D$，它沿迭代不变，故
$$
\sum_{y\le Y}g_\epsilon(y)1_D(y)
   =\sum_{\substack{x\ge1\\T_\epsilon x\le Y}}\frac{1_D(x)}x
                        -\sum_{x\le Y}\frac{1_D(x)}x
    \longrightarrow \kappa d_\epsilon(D).
$$
末步从原像中将偶数 $x\le2Y$ 和奇数 $x\le(2Y-\epsilon)/3$ 分开，偶数在 $D$ 内的密度为 $d_\epsilon(D)/2$ 由 $T_\epsilon(2x)=x$，奇数同样。因此两段端点的调和变化为 $d_\epsilon(D)(\ln2+\ln(2/3))/2$。按 $T_\epsilon^s y$ 分组的可和界还保证按所有分量合并时尾部的绝对值和一致可控。由此
$H_n^\epsilon/n=-\kappa E_n^\epsilon+o(1)$。代入 (65.C9) 即得。

**无穷多虚部或正侧快速增长。** 记 $\eta=2/\gamma-1$，$d_1$ 为正侧经典圈密度，$d_{\rm esc}$ 为正侧逃逸总密度。负侧总有 $E_n^-\ge\eta-o(1)$。正侧经典圈的极限为零，所有额外圈各有奇步率严格小于 $1/\gamma$，逃逸部分平凡上限为 1。利用对固定分量的有界收敛或上极限不等式，得到
$$
\limsup_n \frac{2\pi I_n}n
           \le \kappa[(1-\eta)d_{\rm esc}-\eta d_1].               \tag{65.C11}
$$
这里可再扣去每个额外圈的严格差和负号非平凡超额。特别，当
$(1-\eta)d_{\rm esc}<\eta d_1$，例如没有逃逸时，由 V005 知 $d_1>0$，故
$$
\liminf_{n\to\infty}\frac1n
        \sum_{\substack{1\le c\le2^{n+1}\\ (c,6)=1}}
           (-\operatorname{Im}G_c)_+
   \ge \frac{\kappa}{2\pi}[\eta d_1-(1-\eta)d_{\rm esc}]>0 .
$$
这时有无穷多个原始 $c$ 的虚部严格为负。

一个不预设逃逸总密度的推论如下。若每条正侧逃逸路径都满足
$\limsup_n n^{-1}\log_2 T^n a=0$，则沿它的奇步率趋于 $1/\gamma$，由 [R39.1](R39_R40_signed_short_preimages.md) 的简单轨修正立即得出。上面虚部负量下界仍成立，且方括号可换为 $\eta d_1$。反过来，若虚部负量沿某无界子列是 $o(n)$，(65.C10) 便迫使至少有一条正侧逃逸轨满足
$\limsup_n n^{-1}\log_2 T^na>0$。
没有证明此种增长不可能。这里的方向性限制不能单独判断正侧是否收敛。
