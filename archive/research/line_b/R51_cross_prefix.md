# R51｜跨前缀抵消与单时刻原像计数

## 接续卡

**先读 R51.5 的 (51.20) 和 R51.7 的 (51.25)–(51.28)。** 快捷步对偶数除 2，对奇数取 $(3x+1)/2$。从 $1$ 到 $2^N$ 各走 $5N$ 步。记终点 $b$ 的人数为 $n_N(b)$。依本项目采用的输入，沿某个无界子列证明
$$
\sum_{b\ge3}n_N(b)^2=o(4^N/\sqrt N)
$$
即得全猜想。这个小 o **还没有证明**。R51.6 说明在排除短回返并对观察时刻做短平均后，这一尺度的准确常数由全部逃逸分量的密度平方和决定。R51.7 已在同一尺度排去高处首次相遇的尾，仍须排去固定分叉的长期存活，并处理额外圈。

- R51.1 是原主攻前缀的实质结论，推进到 $\theta_*N-N^{2/3}$，临界点本身仍悬。
- R51.2 是新主线的共同工具。R51.3、R51.4 是两种独立可读的中间版本。读 R51.5 时需 R51.3 的正原子构造和 R51.4 的统一尾界。
- [全路线检查](../ROUTE_REVIEW_R51.md) · [整数试验](../../runs/R51_meetings.md) · [F-38](../FAILURE_ARCHIVE.md) · [原始状态快照](../../EXTERNAL.md)〔未附〕。本文为项目内部研究推导，未作独立验收。

2026-12-20 上海。前件为 [R50](R50_true_absorption.md) 的 (50.12)、(50.24)、(50.26)–(50.30)，[R50 深审](../ROUTE_REVIEW_R50.md) 与 [F-37](../FAILURE_ARCHIVE.md)。

## 文献开工检查

**开工量词。** 对正奇 $x$ 走 $S(x)=(3x+1)/2^{e(x)}$，$e(x)=\nu_2(3x+1)$。记 $\theta_*=\log_4(4/3)$，$n=\lfloor\theta_*N\rfloor$，$\psi$ 在模 8 的 $1,3,5,7$ 上依次为 $0,1,-2,1$。主攻沿无界整数子列的
$$
\sum_{a<2\cdot3^n,\ a\ {\rm odd}}U_n(a)\,\psi(S^{N-n}a)\le o(N),
 \qquad U_n(a)=\sum_{x\ {\rm odd},\,S^nx=a}1/x .
$$
先试在不同前缀之间比较准确的正、负权，争取以可证明的小误差缩短前缀或替换余下时钟。副问题为 $0<\theta\le\theta_*$ 时 R50.7 的 $D_{N,\lfloor\theta N\rfloor}$ 能否排除此前那种无条件线性背景。每项均保留真实整数，区分同一奇步日期和快捷日期。

**三路核对和决定。** 2026-12-20 先对照上轮的量词、原件和新增版本。

- 直接查 Collatz parity harmonic weight first representative、prefix conditioning endpoint progression 与 valuation clock。重取 [Weaver #176 v1](https://rstation.ai/problems/collatz/papers/176/v1) 的居中倒数矩、[#48 v2](https://rstation.ai/problems/collatz/papers/48) 的联合提举、[#179](https://rstation.ai/problems/collatz/papers/179) 的指定选择和 [#117](https://rstation.ai/problems/collatz/papers/117) 的真实端点低位特征。前者已识别逃逸占据，后几项依赖剩余宽度、选择律或钟，不能直接用于每个赋值词首个正整数代表再推进线性多步。
- 跨域查 renewal process geometric lengths prefix harmonic sums、coupling signed total variation、mixing conditioning。对照[更新方程](https://stats.libretexts.org/Bookshelves/Probability_Theory/Probability_Mathematical_Statistics_and_Stochastic_Processes_%28Siegrist%29/15%3A_Renewal_Processes/15.02%3A_Renewal_Equations) 和[耦合讲义](https://web.stanford.edu/class/archive/cs/cs265/cs265.1232/Lectures/Lecture15/l15.pdf)。不能预设在初始奇偶字读完后又有独立的公平位。
- 近期 AI／Lean 查 2026 December Collatz proof joint passage, first landing, harmonic moments。复取 [Valbuena 对照表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)，[12 月 14 日的双时钟原稿](https://hexagonmath.org/pdf/2612.01860v1) 研究给定低点的最后一段，另有有限下降形式化。对照 [rStation 目录](https://rstation.ai/problems/collatz/papers)，继续补查 #359 后修订与新文。未经确认的外部声明不作无条件前件。
- **准备就绪。** 依项目现行规则先用 R49–50 的传输、首达钟和真实整数算术。跨前缀比较须给总误差及适用的时间范围。

## 定向补查 01｜在准确前缀内除去宽区间贡献

对 $n$ 项赋值词，首个终点为 $a$，其他终点为 $a+2\cdot3^n l$。要让 $l$ 处于 $2^k$ 量级的调和平均经 $b$ 步后忘掉 $a\bmod3^n$，保留精确总赋值。并检验能否通过小幅改动观察日期跨组抵消。

- 补到 12 月 20 日公开目录的 #360–405，取相关原稿。直接先例为 Mahler [#395 v1 §2、Prop.3.1](https://rstation.ai/problems/collatz/papers/395/v1)。网页入口在本轮有抓取失败，已从平台取得其全文。作者用两个独立块证明未保留时钟的覆盖，Lemma 2.2 的细条件实际上已包含总赋值，适合本题。原拟重用两块办法。补查 02 后改用实偏移直接计数，未把该文的覆盖定理当作前件。另有 [#5 v3](https://rstation.ai/problems/collatz/papers/5) 的和条件化至本身深度，[#48 v2](https://rstation.ai/problems/collatz/papers/48) 已给带钟线性超出比的任意幂误差。这里需要明确可用的比例与真实源最小代表，允许慢速误差。
- [#389 v1](https://rstation.ai/problems/collatz/papers/389) Thm 1–2 针对任意平移的连续区间，[#384](https://rstation.ai/problems/collatz/papers/384) Thm 3 允许奇步距而时钟接近完整二进周期。二者不能直接把步距 $3^n$ 的稀薄来源推至任意长的后轨。对照 [#401](https://rstation.ai/problems/collatz/papers/401) 首入及局部退出、[#375](https://rstation.ai/problems/collatz/papers/375) 不同斜率的永久标记，三进同斜率与真实整数后缀仍要处理。补查 Allikvere、Syracuse total valuation 及 AI／Lean prefix conditioning、entropy chain rule，详见本轮来源表。
- 跨域查 conditional entropy chain rule、independent digit convolution、KL Pinsker、ballot skip-free walk 与 occupation smoothing。对照 [Duchi 讲义](https://web.stanford.edu/class/ee377/lecture-notes.pdf)、[随机游走讲义](https://perso.ens-lyon.fr/thomas.budzinski/RW.pdf)。独立性只在显式生成的几何块和完整二进周期中使用。
- **准备就绪。** 两条试验分别保留同一终点日期、允许一小段真实时间平均，须分开给结论。新输入足以触发[本轮路线检查](../ROUTE_REVIEW_R51.md)。

## 定向补查 02｜直接数给定前缀、给定终点的整数原像

比原来逐一抹去三进条件更弱的问题如下。把前 $n$ 项赋值给定，到较后奇步 $j$ 再给定总赋值 $s$，若 $2^s\ge3^j$（这里 $s$ 只算去掉前缀后的部分），真实终点分布能否由同高度普通计数乘多项式支配，从而排除与任意事先选定的有界符号表相关？

- 检索 Collatz injectivity over horizon、prefix entropy、Inselmann log height uniform path、[固定时刻与长轨道](https://rstation.ai/problems/collatz/papers/87)、[首达前奇偶偏差](https://rstation.ai/problems/collatz/papers/211) 及 [#395 §2](https://rstation.ai/problems/collatz/papers/395/v1)。固定总和时从仿射分子恢复赋值词，以及按实偏移高度计柱内重数，均须归给已有方法。此处要在**整数全词已超出可用二进位**时作前缀内计数，同时容许每个前缀及每个观察日期各选符号。只在第二次计数时去掉初始前缀，保留末端三进模数中的全部前缀精度。
- 去掉 Collatz 检索 change of measure weighted prediction、[信息与鞅](https://www.stat.yale.edu/~arb4/publications_files/information%20theory%20and%20martingales.pdf)、独立符号序列的偏差。跨域工具只提供未加权参考律的浓缩。AI／Lean 再查 [Palomar 的首次传输归档](https://github.com/PalomarArchive/shaikidris--FirstPassageLinearTransport)、[#384](https://rstation.ai/problems/collatz/papers/384)、[#389](https://rstation.ai/problems/collatz/papers/389)，未将预印本标题中的“超过时限”外推到任意等差列。
- **准备就绪。** 下面单独证明从高起点到接近通常下降时间的所需界，不调用 #395 的命题或 #389 的耦合结论。

## R51.1 把前缀推进到临界比例左侧（L124）

记 $\alpha=\log_2 3,\ d=2-\alpha,\ \theta_*=d/2,\ \kappa=\log(4/3)/2$。这里 $d$ 为常数，$d(G)$ 另指到 1 的密度。沿用 R50.1 的固定 $B=B_{1/4}$、正的首入律 $\nu$ 及 R50.6 的 $T_M=\kappa\mathbb E_\nu\min(M,\tau_1^S)$。记 $E_i$ 为前 $i$ 奇步累计赋值，${\cal A}_i=\{x\ {\rm odd}:S^ix<2\cdot3^i\}$。每个赋值词 $w$ 的最小正奇源恰是该词在 ${\cal A}_{|w|}$ 中的唯一代表。

**结论。** 对整数 $M\to\infty$，令
$$
h=\lceil(\log M)^2\rceil,\quad n_-=\lfloor\theta_*M-M^{2/3}\rfloor,\quad
 D_{N,n}=\sum_{|w|=n}\left|
    \sum_{x\in{\cal A}_N,\,\mathbf e_n(x)=w}\frac{\psi(S^N x)}{x}\right|.
$$
在 $M\le N<M+h$ 内，允许 $n_N=n_-+O(h)$。有
$$
\frac1h\sum_{N=M}^{M+h-1}D_{N,n_N}
  =\kappa\sum_{j=0}^{M}\mathbb E_\nu|\psi(S^j z)|+o(M).               \tag{51.1}
$$
这里及下文的 $z\sim\nu$。每个日期、每个组的绝对值都在平均以前取。右侧介于 $\sigma T_M-o(M)$ 与 $2T_M+o(M)$ 之间，$\sigma=(5-3\log_2(22/7))/2>0$。所以
$$
G001\quad\Longleftrightarrow\quad
 \liminf_{N\to\infty}N^{-1}D_{N,\lfloor\theta_*N-N^{2/3}\rfloor}=0.    \tag{51.2}
$$
对每个固定 $0<\theta<\theta_*$ 换成 $n=\lfloor\theta N\rfloor$ 仍为等价判据。由 F-37，任何固定 $\theta>\theta_*$ 都不能有这样的次线性绝对和。**尚未处理**恰取 $\lfloor\theta_*N\rfloor$ 的端点，也未把 (51.1) 的平均换成逐个日期的等式。这里 $M^{2/3}$ 可换成任意 $o(M)$ 且比 $\sqrt{M\log M}$ 大无界倍的正量。

### 步骤一，真实高段的统一估计

固定 $\epsilon>0$。考虑壳 $2^k\le x<2^{k+1}$ 中均匀奇源，
$$
(d+\epsilon)M\le k\le 2M .
$$
写
$$
S^i x=3^i2^{-E_i(x)}x+F_i(x),\quad
 F_i=\sum_{v=1}^{i}3^{i-v}2^{-(E_i-E_{v-1})}.
$$
除概率 $O_\epsilon(M^{-3})$ 外同时有
$$
\max_{0\le i\le M}|E_i-2i|\le C_\epsilon\sqrt{M\log M},
 \qquad \max_{0\le i\le M} F_i\le M^{C_\epsilon}.                   \tag{51.3}
$$

给出初等证明，以免依赖短区间论文的适用范围。把前 $M$ 奇步分为固定个数的块，每块长度 $m\le\epsilon M/40$，块数只依赖 $\epsilon$。归纳到块首 $i$，假定保留的源满足上式至 $i$，常数可随块数增大。对固定 $s=E_i$，置 $Z=2^{k+\alpha i-s}\ge2^{\epsilon M/2}$。块首整数 $y=S^i x$ 位于 $[Z,3Z]$。给定 $y,s$，因 $0\le F_i\le M^C$，可能的 $x$ 至多
$$
1+M^C2^s/3^i .
$$
若 $i>0$ 为非首块的起点，可取各块近等长，故 $i\gg_\epsilon M$，上式的 1 可吸收到第二项。$i=0$ 直接用恒等映射。于是每个 $s$ 下任意坏 $y$ 集合的**原始源占比**至多该集合在 $[Z,3Z]$ 的比例乘 $O(M^C)$。此处没有除以条件事件的概率。

在这段整数上取奇数，其前 $\lfloor\epsilon M/4\rfloor$ 个自由二进位与均匀律相差指数小。由每个赋值词只规定模 $2^{1+\sum e_i}$ 的一个奇类，在消耗完这些位前可用独立几何律 $\Pr(e=j)=2^{-j}$ 计数。整块消耗过多的概率指数小。任给固定 $A$，各块内前缀总和偏离其均值 $2l$ 超过 $C_A\sqrt{M\log M}$ 的概率 $O_A(M^{-A})$，由几何变量指数矩及并集界。令 $G$ 为一个这样的几何变量，则
$$
q=\mathbb E(3\,2^{-G})^{1/2}=\sqrt3/(2\sqrt2-1)<1 .
$$
所以块内起始至任意前缀的斜率平方根期望至多 1，块内实偏移的平方根期望由 $\sum_{r\ge1}3^{-1/2}q^r$ 控制。Markov 不等式和并集界使每个前缀的两个数均至多 $M^{C_A'}$，例外 $O_A(M^{-A})$。取 $A>C+6$，求和至多 $O(M)$ 个 $s$，可使新增坏源概率为 $O_\epsilon(M^{-3})$。实偏移按“新斜率乘旧偏移再加新偏移”合成，因此归纳保持多项式上界。有限个块证明 (51.3)。

### 步骤二，给定真前缀后仍能数清同一终点

这一处是核心。取 $n=n_-+O(h)$，给定词 $w$，其总和为 $s$，最小源 $x_w$，对应的终点 $a_w$。该组中的奇源及其像为
$$
x=x_w+2^{s+1}l,\qquad S^n x=a_w+2\cdot3^n l,\qquad l\ge0 .
$$
再给定后段总赋值 $r=E_M-s$，记 $z=S^M x$。只在 (51.3) 保留的源上计数。后段实偏移非负且至多全段的 $F_M$，故
$$
z=3^{M-n}2^{-r}(a_w+2\cdot3^n l)+F_{\rm tail},\qquad
 0\le F_{\rm tail}\le M^{C_\epsilon}.
$$
给定 $z,w,r$，可取的 $l$ 至多
$$
1+M^{C_\epsilon}2^r/(2\cdot3^M)
       \ll M^{C_\epsilon}2^r/3^M.                                  \tag{51.4}
$$
最后一步利用 $r-\alpha M=dM-2n+O_\epsilon(\sqrt{M\log M})>0$。**后段斜率中的 $3^{M-n}$ 还须乘初始步距里的 $3^n$**。这使得超过完整二进周期以后也可以计数。

现 $Z=2^{k+\alpha M-s-r}\ge2^{\epsilon M/2}$，$Z\le z\le 3Z$。任意对 $w,r$ 选定的坏集合若在此区间中至多占 $\delta$，由 (51.4) 它在原壳上的倒数贡献至多
$$
2^{-k}O\!\left(\delta ZM^{C_\epsilon}2^r3^{-M}\right)
      =O\!\left(\delta M^{C_\epsilon}2^{-s}\right).                  \tag{51.5}
$$
对 $r$ 只需付 $O(M)$，而全部 $w$ 满足 $\sum_w2^{-s(w)}=1$。这一步允许指数多个组，未以组数乘一个统一绝对误差。

### 步骤三，先取每一天的组内绝对值

固定上面的壳。对每个 $w$ 预选 $h$ 个符号 $\xi_{w,j}\in[-1,1]$，可取为每一天本组有符号总和的符号。在普通的 $[Z,3Z]$ 奇整数中，除质量 $O(e^{-c h})+O(2^{-\epsilon M/4})$ 外，前 $h$ 个赋值可按几何律取样。因 $\psi=1,0,-2$ 分别对应赋值 $1,2,\ge3$，其均值为零。于是
$$
\Pr\left(\left|\sum_{0\le j<h}\xi_{w,j}\psi(S^j z)\right|>u h\right)
 \le 2e^{-c u^2 h}+O(e^{-c h}+2^{-\epsilon M/4})
$$
对 $0<u<1$ 一致。用 (51.5) 和 $u=(\log M)^{-1/4}$ 得，在每个上述源壳上
$$
\frac1h\sum_{j<h}\sum_w
 \left|\sum_{x\text{ 在该壳},\,\mathbf e_n(x)=w}
            \psi(S^{M+j}x)/x\right|=o_\epsilon(1).                 \tag{51.6}
$$
先去掉 (51.3) 的坏源，总代价 $O_\epsilon(M^{-3})$。对其余源选取使左边展开的符号，交换日期求和，在好集合上逐源损失至多 $u$，坏集合上用 2。若每天的组长不同，统一用最长一组细分求上界，由三角不等式即可。这个结论不使用 G001，也不要求各来源之间独立。

### 步骤四，精确扣除背景

按 (50.27)，对 $N=M+j,\ j<h$，把 ${\cal A}_N$ 换成奇数 $x<4^N$，每个日期的倒数误差 $O(\sqrt M)$。再换成 $x<4^M$ 的损失 $O(h+1)$。上界先按壳分组，$k\ge(d+\epsilon)M$ 部分由 (51.6) 合计 $o_\epsilon(M)$。中间带 $dM\le k<(d+\epsilon)M$ 只要 $O(\epsilon M+1)$。所以平均绝对和至多
$$
\frac1h\sum_{j<h}\sum_{x\le 2^{dM},\,x\ {\rm odd}}
              |\psi(S^{M+j}x)|/x+o_\epsilon(M)+O(\epsilon M).
$$
下界用 (50.26) 步骤四的首项估计。其证明只需 $n_N\asymp N$，每组首源被同组其余抬升抵消的总额 $o(M)$，一致于此处各 $N,n_N$。由 (50.27)，首源集 ${\cal A}_{n_N}$ 和 $x\le2^{dM}$ 只差 $O(\sqrt M+M^{2/3}+h)$ 的倒数和。故上述主项也是下界，误差 $o(M)$。

令 $P$ 表示沿 $S$ 推前。(50.17)–(50.18) 在日期 $M$ 将 $x\le2^{dM}$ 的像律换成 $\kappa\sum_{i=0}^M P^i\nu$，总绝对误差 $o(M)$。再走 $j$ 步不放大误差，区间平移只损失 $O(h)$。令 $\epsilon\downarrow0$ 得 (51.1)。上界来自到 1 后测试为零，下界来自 $|\psi|\ge\psi$ 及 (50.24)。若 G001 成立，则 $T_M=o(M)$，可从各窗口选一个日期。否则 $D_{N,n}\ge |M_N^U|$ 且 (50.13) 给逐日期线性下界。更短前缀下用组的单调性，得 (51.2)。

**含义。** 对 $0<\theta<\theta_*$，在 G001 下取 $D_{N,\lfloor\theta N\rfloor}/N$ 的窗口平均亦趋零。因而 F-37 的线性背景在临界比例左侧可以严格排掉。仍需控制的量正是 (51.1) 中首次进入 $B$ 以后尚未消失的质量。把同一个普通源高段论证延长到低点后会失去 $Z$ 的指数下界，不能用作收尾。

## 定向补查 03｜保留两个精确时钟，改用正和

改问正奇 $1<b\le2\sqrt N$，只取第 $N$ 奇步到达 $b$ 且快捷总赋值恰为 $2N$ 的来源，是否有
$$
\max_b b\sum_{S^Nx=b,\ E_N(x)=2N}x^{-1}\longrightarrow0?
$$
要先证对可随 $b,N$ 改变的首入集合保留精确总赋值，特别是局部误差能够在不同入口日期上使用。

- 本项目 [R21 P2101 (3)](../../reports/MATH_R21_joint_entrance_clock_clt_v1.md) 及 [Tao §7.1](https://arxiv.org/html/1909.03562v7#S7.SS1) 允许只依赖总赋值的权。[#5 v3](https://rstation.ai/problems/collatz/papers/5) 明确写出联合混合及 Allikvere 等人的早期先例。[#10](https://rstation.ai/problems/collatz/papers/10) 给中央带单位柱逐点下界，不能用为这里的移动根上界。[#176](https://rstation.ai/problems/collatz/papers/176) 的固定根极限也有折扣和时钟区别。查 Syracuse joint local limit first entry、fixed valuation harmonic masses、joint landing。
- 去掉 Collatz 检索 negative binomial discrete derivative、[离散卷积与更新理论](https://pergamos.lib.uoa.gr/uoa/dl/object/2898647/file.pdf)，这里用明确格点核的差分界。复取 [Valbuena 形式化对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md)，查近期 AI／Lean 的 joint atom, exact stopping 和固定钟声明。未将任何逐点下界反转。 
- **准备就绪。** 采用 R21 的联合估计及 R49–50 的实际首入分解。以下把误差界写在首入标签与确切快捷时钟上，再追踪每个标签到目标的实际后程。

## R51.2 首入层的双时钟局部律（L125）

写 $p_0=\delta_0$，$p_1(s)=2^{-s}$ 对正整数 $s$，$p_k=p_1^{*k}$。用星号表示在总赋值坐标卷积。令
$$
U_k(a,s)=\sum_{S^kx=a,\ E_k(x)=s}1/x,\qquad
 h_k^C(z,s)=\sum_{\substack{t_C(x)=k,\ S^kx=z\\E_k(x)=s}}1/x ,
$$
一律只取正奇源，$t_C$ 为首次进入 $C$ 的奇步日期，可取零。$C$ 含 $B=B_{1/4}$，且 $\#(C\cap[1,Y])\le K Y^{1-\delta}$，所有常数对固定 $K,\delta>0$ 一致。特别允许 $C=B\cup\{b\}$ 随目标改变，$\nu_C$ 为奇源首入的自然概率律。

**结论。** 令 $h_{-1}=0$，
$$
D_k(z,s)=h_k^C(z,s)-(p_1*h_{k-1}^C)(z,s).
$$
此处有两个下标 $z,s$，与前缀读数 $D_{N,n}$ 区分。对任意 $A>0$，
$$
\sum_{k,z,s}(1+k+s+\log(2z))^A |D_k(z,s)|\ll_{A,K,\delta}1,\qquad
 \sum_{k,s} D_k(z,s)=\kappa\nu_C(z).                                 \tag{51.7}
$$
取 $d_z=\sum_{k,s}(1+k+s)^2 |D_k(z,s)|$，于是
$$
\begin{split}
 \|h_k^C-\kappa\nu_C\otimes p_k\|_1&\ll (1+k)^{-1/2},\\
 \sup_s|h_k^C(z,s)-\kappa\nu_C(z)p_k(s)|&\ll d_z/(1+k),\\
 \sum_z(1+\log(2z))^A d_z&\ll_A1 .                                   \tag{51.8}
 \end{split}
$$
对同一个 $C$，第二式允许每个 $z$ 另选 $s$ 及 $k$，这是使用全表总变差时容易失去的一点。

### 证明一，增量用随机平移

令 $H_k(a,s)$ 为 $U_k(a,s)$ 每个源另乘
$w_k(x)=\prod_{i<k}3S^ix/(3S^ix+1)$ 的表。由 (48.1) 逐词有
$$
H_k(a,s)=\rho_k(a,s)/a,\qquad
 \rho_k(a,s)=3^k\Pr(\beta_k\equiv a\bmod3^k,\ G_k=s).
$$
这里 $G_k$ 为 $k$ 个独立几何变量的和，$\beta_k=\sum_{i=1}^k3^{i-1}2^{-G_i}$ 用反读顺序生成。令 ${\cal P}$ 把 $(x,s)$ 推到 $(Sx,s+e(x))$。它与 $p_1*$ 交换。对 $V=U,H$ 用 $\partial V_k=V_k-p_1*V_{k-1}$，$V_{-1}=0$。投影到模 $3^{k-1}$ 后，最后一个几何变量只改变总和，所以 [P2101 (3)](../../reports/MATH_R21_joint_entrance_clock_clt_v1.md) 给
$$
3^{-k}\sum_{a\bmod3^k,s}|\rho_k(a,s)-(p_1*\rho_{k-1})(a,s)|
           \ll_A k^{-A}.                                            \tag{51.9}
$$
具体对 $s\le12k$ 逐个用标记 $1_{\{G_k=s\}}$，先取强两次幂再加总。其余尾用 $\mathbb E(3/2)^{G_k}=3^k$。此处只用本身深度上的混合，无需三进超出深度的估计。

设 $g_0=0,\ g_k=1_{a<X_k}\partial U_k,\ X_k=2\cdot3^k$（$k\ge1$），$f_k=g_k-{\cal P}g_{k-1}$。有
$$
\|f_k\|_1\ll_A k^{-A},\qquad
 \sum_{a\in C,s}|(\partial U_k-g_k)(a,s)|\ll_A k^{-A}\quad(k\ge1).      \tag{51.10}
$$
第一项按 R49.2 的真实边界 $x\ge X_{k-1},\ Sx<X_k$ 求和。在壳 $[2^lX_{k-1},2^{l+1}X_{k-1})$ 内，必要条件 $2^{l+1}\mid3x+1$ 只留一个二进类，逐个遍历三进周期。带权部分用 (51.9) 乘 $2^{-l-1}$ 加总。其余误差先对 $s$ 求和，因 $U_k-H_k\ge0$，(49.2) 给指数小量。第二项先用三角不等式再对 $s$ 求和，即 (49.14)。日期零另计 $U_0(a,s)=1_{\{s=0\}}/a$。

### 证明二，首次访问和尾

在时空表上记 ${\cal R}$ 为从 $z\in C$ 移到下一次正返回，同时增加该段的奇步数与实际累计赋值。该操作和总赋值卷积、日期平移都交换。由唯一的上一次访问，
$$
h^C=(I-{\cal R})(U|_C),\qquad D=(I-{\cal R})((\partial U)|_C).
$$
逐个日期先等式后取差。把 $g$ 写成各笔 $f_i$ 的推前之和。每笔的所有访问在 $I-{\cal R}$ 下只余首访。另一部分 $(\partial U-g)|_C$ 留本日和正返回两笔。由 (50.1)，首达不迟于 $4\log_2 x$，正返回不迟于 $1+4\log_2(2x)$。$f_i$ 支撑在 $x<X_i$，故 (51.10) 已给这部分全部日期矩。另一部分在日期 $i$、高度 $x\ge2^v$ 的绝对和 $\ll 2^i2^{-\delta v}$，用 $U_i(x)\ll2^i/x$ 和稀疏性。取 $v>C(1+i)$ 后加总，余部用 (51.10)。得 $\sum_{k,z,s}(1+k)^A|D_k(z,s)|\ll_A1$。

还需验证两个无界坐标。因 $S^k x\le 4^k2^{-s}x$，每个固定总和词给定终点至多有一个源，
$$
h_k^C(z,s)\le U_k(z,s)\le4^k p_k(s)/z .
$$
卷积项有相同上界。对 $s>12k$ 用上面的几何指数矩与 $\sum_{z\in C}1/z<\infty$ 得任意次矩。对 $\log_2 z>L(1+k)$ 用 $2^k/z$ 的无标记界，取 $L\delta>2$。剩余坐标只需已经得到的日期矩。这证明 (51.7) 第一式。对 $s$ 求和后差分成为原来的时间差，由 (50.7) 望远镜得第二式。

### 证明三，格点逼近

精确展开
$$
h_k^C(z,\cdot)=\sum_{i=0}^k p_{k-i}*D_i(z,\cdot).                   \tag{51.11}
$$
$p_m(s)=2^{-s}\binom{s-1}{m-1}$ 对 $s\ge m\ge1$。最大值 $O((m+1)^{-1/2})$，由单峰性相邻平移的 $\ell^1$ 距离同阶。相邻平移的逐点差 $O((m+1)^{-1})$，例如对特征函数 $\phi(t)=e^{it}/(2-e^{it})$ 在 $[-\pi,\pi]$ 积分，$|1-e^{it}||\phi(t)|^m\ll |t|e^{-cmt^2}$。逐个 $i\le k/2$，把 $p_{k-i}(\cdot-u)$ 换成 $p_k$ 可平均一个独立 $G_i$，平移代价乘 $u+2i$。对较大 $i$ 及补入的 $i>k$ 使用 (51.7) 的矩。得到 (51.8)。特别当 $|s-2k|\le C_0\sqrt k$ 时，Stirling 公式给
$$
p_k(s)=\frac{1}{2\sqrt{\pi k}}
      \exp\!\left(-\frac{(s-2k)^2}{4k}\right)+O_{C_0}(k^{-1}).         \tag{51.12}
$$
没有将平均三进误差直接用在一个指定的罕见代表上。

## 定向补查 04｜一个确切的总赋值、两个公共半幅窗

能否进一步把移动根的倒数权改为普通计数，对所有根只用两段相同的源窗？直接检索 synchronized maximum fiber、fixed attainable valuation、uniform point count 、[自然终点与相位](https://rstation.ai/problems/collatz/papers/175)、[固定锚点回返](https://rstation.ai/problems/collatz/papers/265)、[三进逆律](https://rstation.ai/problems/collatz/papers/12)。另查[停止占据的最大计数](https://arxiv.org/abs/2506.20411)、lattice renewal local limit，以及 [Shaik 的形式化](https://github.com/shaikidris/FirstPassageLinearTransport) 和 [双时钟原稿](https://hexagonmath.org/pdf/2612.01860v1)。只需要逐目标上界，允许目标随 $N$ 变，保留所有重复绕圈的来源。不能从一个固定目标正质量推断某个预设窗口一定有足够多的源。**准备就绪。** 先算从固定入口走到移动根后实尺度的变化，单独处理会回到较低位置的周期。

## R51.3 两个公共半幅窗里的普通计数（L126）

取任意预先指定的 $Y=Y_N\to\infty,\ 1\le Y_N\le\sqrt N$。令
$$
A=(4/3)^N,\qquad X_+=A Y,\quad X_-=A/Y,\qquad
 C_N(b;X)=\#\{x\ {\rm odd}:X/2<x\le X,\ S^Nx=b,\ E_N(x)=2N\}.
$$
为简洁令 $b$ 一律为正奇数。定义
$$
R_N^\pm=\frac{\sqrt N}{X_\pm}
         \max_{b\in I_N^\pm} C_N(b;X_\pm),\quad I_N^-=\{1<b\le Y^2\},\qquad
 I_N^+=\{b\in I_N^-: S^i b\ne b\ (1\le i\le N)\}.
$$
空最大值取零。单独判逃逸时，大窗排除会在前 $N$ 奇步回到自己的根。第三行合判 G001 时可撤掉这一限制。
$$
\begin{array}{rcl}
 R_N^+\to0 &\Longleftrightarrow&\text{无逃逸轨道},\\
 R_N^-\to0 &\Longleftrightarrow&\text{无额外奇圈},\\
 \liminf_N\max(R_N^+,R_N^-)=0 &\Longleftrightarrow& G001 .
 \end{array}                                                        \tag{51.13}
$$
前两行均可换成下极限等于零。反例给的是对每个充分大的 $N$ 都成立的正下界。第二行的左侧在无额外圈时甚至最终恒零。下面对第一行证明时显式排除可能由额外圈引起的干扰。取 $Y_N=\sqrt N$ 只需看 $b\le N$，取 $Y_N=\log\log N$（从充分大 $N$ 起）也成立。若取 $Y=2^{h_N}$，还可以统一在 $X=A$ 的一个窗内，仅把两个总赋值改为 $2N-h_N$ 与 $2N+h_N$，见下文。

### 入口后沿真实轨道选择同一尺度

任一源 $x$ 若走 $i$ 奇步到 $a$，则
$$
a w_i(x)=3^i2^{-E_i(x)}x,\qquad
 w_i(x)=\prod_{j<i}\frac{3 S^jx}{3 S^jx+1}.
$$
[R39.1](R39_R40_signed_short_preimages.md) 给无重复段 $w_i\ge c_*>0$，并且其全部输入都大于固定的充分大 $Z$ 时 $w_i\ge0.95$。因此 $E_N=2N$ 时恰有 $x/A=b w_N(x)$。

若一个漏 1 的会合分量 $D$ 存在，用项目采用的 V005 得 $d(D)>0$。由 $\nu(D)=d(D)$，先取 $z_0\in D$ 满足 $\nu(z_0)>0$，再取上述 $Z\ge z_0$。令 $C=B\cup\{a\le Z\}$。先到 $B$ 的点为 $z_0$ 的源，先到 $C$ 的点必在 $D\cap[1,Z]$，故有固定 $z$ 在该集合中且 $\nu_C(z)>0$。首次到 $C$ 以前的段没有重复，故这段的乘积至少为 0.95。

从 $z$ 出发记
$$
b_j=S^jz,\quad L_j=b_j w_j(z),\qquad L_{j+1}/L_j=3\,2^{-e(b_j)}\le3/2.
$$
要找 $j=O_D(\sqrt N)$，使 $b_j\le Y^2$，且对于 $q=Y$ 或 $Y^{-1}$ 有
$$
0.6q<L_j\le0.9q.                                \tag{51.14}
$$

- **逃逸分量，取 $q=Y$。** $w_j(z)\ge c_*$，故 $L_j\to\infty$。取第一次严格超过 $0.6Y$。此前所有 $b_j\le0.6Y/c_*$ 互异，故日期 $O(Y)$。跨越点也满足 $b_j\le0.9Y/c_*<Y^2$。
- **额外圈，取 $q=Y^{-1}$。** 圈上最小、最大奇点记为 $m,M'$，乘积一周为 $\rho<1$。最小点至少 7，且 $S(m)=(3m+1)/2$，所以 $M'/m\ge3/2$。按奇整数间距 2，
$$
-\log\rho\le\sum_{u\ {\rm 在圈上}}\frac1{3u}
       \le\frac1{3m}+\frac16\log(M'/m),
 \qquad
 \rho^2 M'/m\ge e^{-2/(3m)}(M'/m)^{2/3}>1 .
$$
只在每一圈的 $m$ 处取样，第一次 $L_i\le0.6/Y$ 时必有 $L_i>0.6\rho/Y$，对充分大 $Y$ 已经至少多走一周。此后该周到 $M'$ 的途中乘积至少保留 $\rho$，故在 $M'$ 时 $L>0.6/Y$。取这段中的首次严格上穿，即得 (51.14)。日期只需 $O_D(1+\log Y)$。这一步利用圈内反弹，避免了直接下穿时除以很大的二次幂而跳过整段窗口。

取 $k=N-j,\ s=2N-E_j(z)$。因为 $j\le E_j(z)\le\log_2 z+j\log_2(10/3)$，有 $k=N-O_D(\sqrt N)$ 及 $|s-2k|\ll_D\sqrt N$。由 (51.8)、(51.12)，
$$
h_k^C(z,s)\gg_D N^{-1/2}.
$$
这批源以**同一个**日期和总赋值首次进入 $C$，再走同一段 $j$ 步，终点 $b_j$，总赋值 $2N$。对每一个源 $x$，
$x/(Aq)=w_k(x)L_j/q\in(1/2,1]$。由 $1/x<2/(Aq)$ 得相应的 $R_N^\pm\gg_D1$。没有把不同绕圈次数重复计到同一个源上。

### 反向上界，包含移动终点

无额外圈时，任何到 $b>1$ 的段都无重复，故 $b w_N\ge c_* b>1/Y$ 对充分大 $N$ 成立。小窗为空。

现证明大窗部分。先给一个对所有 $b\in I_N^+$ 的估计，允许其后入圈。取 $C=B\cup\{b\}$。对每个 $z\in C$，若有 $0\le j\le N$ 满足 $S^j z=b$，则 $j=j_z$ 唯一。按首次进 $C$ 的日期分解，
$$
U_N(b,2N)=\sum_{z:\,j_z\le N}
       h_{N-j_z}^C(z,2N-E_{j_z}(z)).                                \tag{51.15}
$$
无这样的 $j_z$ 则省略。$j_z\le N/2$ 时每项 $\ll d_z/\sqrt N$。其余项合计任意幂小。为看后者，写 $k=N-j_z$，在到达 $b>1$ 之前不会经过 1，故
$$
2N-E_{j_z}(z)-2k\ge (2-\log_2(10/3))j_z-\log_2 z .
$$
在 (51.11) 中，所有 $\log_2 z$、$i$ 或 $u$ 大于足够小的常数乘 $N$ 的 $(i,z,u)$ 由 (51.7) 一并删去。其余 $p_{k-i}(2N-E_{j_z}(z)-u)$ 在均值之上至少 $cN$，统一指数小。这里每个 $z$ 只用一次。对大窗中被计入的 $b$ 还必有 $b>Y/2$。若无逃逸，各固定小 $z$ 的后轨有界，$b\to\infty$ 时能到它的最小 $z$ 一致趋于无穷。由 (51.8) 的统一尾，$\sqrt N\,U_N(b,2N)=o(1)$ 对这些 $b$ 一致。又 $C_N(b;X)/X\le U_N(b,2N)$。

合判时若 G001 成立，$b>1$ 都不会回到自己，撤掉大窗的排除不改变任何计数。若 G001 不成立，撤掉排除只会增大最大值。故第三行确可用完全相同的 $I_N^-$ 做两次。保留第二行而删掉第一行的排除并想单独判逃逸，会在 (51.15) 遇到同一 $z$ 可有多次访问的问题。本轮不作此加强。

**两个变式。** 固定 $Y=2^{h_N}$，把两个源窗都改成 $(A/2,A]$，计数中总赋值分别取 $2N-h_N,2N+h_N$，归一化都用 $\sqrt N/A$。因为 $x/A=2^{E_N-2N}b w_N$，(51.14) 的要求不变，(51.12)、(51.15) 只改动 $O(\log N)$ 个钟位，结论不变。另对总赋值恰为 $2N$，令 $F=4^{-N}\sum_{i=0}^{N-1}3^{N-1-i}2^{E_i}$。则 $C_N(b;Aq)$ 就是正整数组合 $e_1+\cdots+e_N=2N$（此处下标从 1 起）中满足
$$
4^N F\equiv4^N b\pmod{3^N},\qquad q/2<b-F\le q
$$
的个数。由仿射公式反解 $x=A(b-F)$ 得正整数。整除条件按逆向逐步保留，每次逆算 $(2^e y-1)/3$ 为奇数，故各步赋值准确。每个真源的词唯一。

## 定向补查 05｜只留一次快捷日期与一个普通截止

现在令 $X=(4/3)^N$，问对所有整数 $1\le x\le X$ 在日期 $2N$ 的最大原像计数，按目标 $b$ 加权能否同时检出两类反例。重查 Collatz shortcuts maximum number preimages fixed time、fixed endpoint natural interval、[原像与首降](https://rstation.ai/problems/collatz/papers/12)、[指定落点与联合时钟](https://hexagonmath.org/pdf/2612.01860v1) 和近期 AI／Lean 的 fixed-time upper bound。前述联合律控制首次进入，普通时间可能落在一段除 2 的中途，不能只对奇终点用同一个公式。另查 [圆周转动与极小性](https://www.math.uni-leipzig.de/~eisner/book-EFHN.pdf#page=52) 对小窗的反复回访。对整个 $[1,X]$ 可直接向上取整对数，免去转动假设。**准备就绪。** 以下仅用本项目已采用的输入和 (51.7)–(51.12)，把初始偶段、末尾偶段和反复绕圈均计入。

## R51.4 单时刻、普通整数、全部原像（L127）

令 $T(x)=(3x+1)/2$（奇输入），$T(x)=x/2$（偶输入）。本节的 $b,x$ 均可为偶数。设
$$
X=(4/3)^N,\qquad
 a_N(b)=X^{-1}\#\{1\le x\le X:T^{2N}x=b\},\qquad
 Q_N=\max_{3\le b\le\sqrt N} b\,a_N(b).
$$
则
$$
G001\iff Q_N\longrightarrow0\iff\liminf_N Q_N=0.              \tag{51.16}
$$
空最大值取 0。没有首次访问、奇步数、总赋值或回返过滤。下面先证一个对所有暂态点统一的估计，以便继续消掉这个最大值。

### 到达暂态点的计数

称 $T$ 下不回到自己的点为暂态点。奇目标令 $I_b=\{b\}$，偶目标令
$$
I_b=\{(2^v b-1)/3:v\ge1,\ (2^v b-1)/3\text{ 为正奇数}\}.
$$
取 $C=C_{Z,b}=B\cup[1,Z]_{\rm odd}\cup I_b$，先固定 $Z$。因 $I_b$ 在高度 $H$ 以下至多 $O(1+\log H)$ 个，(51.7)–(51.8) 对 $b$ 统一。奇源的轨道若到 $b$，必在此之前或当时已按奇步进入 $C$。对偶目标，最后一个奇输入属于 $I_b$，即使本次只除去它的部分二次幂也如此。

记 $J_b(z)=\{t\ge0:T^tz=b\}$，对 $t\in J_b(z)$ 记 $j=j(z,t)$ 为途中奇输入数，$L=z3^j2^{-t}=b w_j(z)$。末段可以只走一部分偶步，乘积恒等式仍精确。暂态目标有 $|J_b(z)|\le1$。把 $x=2^i y$（$y$ 奇）按 $i$ 和源壳 $2^{-h-1}X<x\le2^{-h}X$ 分组。因 $X<2^{2N}$，必有 $i<2N$。从 $y$ 首入 $C$ 之奇步数、总赋值分别写 $r,s$。则
$$
s=2N-i-t,\qquad x/X=3^{N-r-j} Lw_r(y).
$$
首入以前没有重复，$c_*\le w_r(y)\le1$。设 $\alpha=\log_2 3,\ \gamma=2/\alpha-1>0$。对每个 $i,h,z,t$ 只需考虑有界多个 $r$，满足
$$
r=N-t/\alpha+\log_3 z+h/\alpha+O(1),\qquad
 s-2r=\gamma t-2\log_3 z-i-2h/\alpha+O(1).                          \tag{51.17}
$$
这一步消去了后程的奇步数 $j$。该组对 $a_N(b)$ 的贡献至多 $2^{-h-i} h_r^C(z,s)$，因为每个 $1/X\le2^{-h-i}/y$。

为便于后面加总，给出统一的尾界。任给 $A>2$，存在
$$
d'_z=\sum_{l,u}(1+l+u+\log(2z))^{A+4}|D_l(z,u)|,\qquad
 \sum_z(1+\log(2z))^K d'_z\ll_{A,K,Z}1
$$
使 (51.17) 的所有非负 $r,s$ 均有
$$
h_r^C(z,s)\ll_A
 \frac{d'_z(1+i+h)^{A+2}}{\sqrt N}\,(1+t/\sqrt N)^{-A}.              \tag{51.18}
$$
事实上 $0\le t\le2N$。在 (51.11) 的每项写 $V=1+l+u+\log(2z)+i+h$。若 $V\ge cN$，直接用 $p\le1$ 及矩。否则 $m=r-l\le C N$，且 $s-u-2m=\gamma t+O(V)$。当 $t\le N/2$ 时 $m\gg N$（$c$ 取充分小），负二项核满足
$p_m(v)\ll_A N^{-1/2}(1+|v-2m|/\sqrt N)^{-A}$
对 $0\le v\le2N$ 一致。这由二项式公式在均值附近用 Stirling、远离均值用指数矩得到。将 $O(V)$ 的偏移吸收到 $O_A(V^A)$ 即可。若 $t>N/2$ 且 $V<cN$，则偏差至少 $\gamma N/4$，对 $m\le CN$ 一律指数小，含 $p_0$。逐项相加证明 (51.18)。

暂态点每个 $z$ 至多用一次。先对 $i,h$ 按几何权求和，便得
$$
\sup_{b\ge3\ {\rm 暂态}}\sqrt N\,a_N(b)\ll1 .
 \quad\text{若无逃逸，则}\quad
 \lim_{H\to\infty}\sup_{N,\ b>H\ {\rm 暂态}}\sqrt N\,a_N(b)=0 .        \tag{51.19}
$$
第二句因为每个固定有限集的后轨并集有界，能到达大目标的首入点必一致变大，用 $d'_z$ 的统一尾。G001 下所有 $b\ge3$ 都暂态。固定有限多个 $b$ 由第一句，余下由第二句，合得 $Q_N\to0$。

### 两种反例都能被每个充分大的日期看见

在 (51.14) 的分量和固定首入原子 $z$ 上，选任意后程 $t=O_D(\sqrt N)$，终点 $b=T^t z$，奇输入数 $j$。令
$$
k=\lceil\log_3 L\rceil,\qquad r=N+k-j,\qquad s=2N-t .
$$
则 $r=N-t/\alpha+O_z(1)$，$s-2r=\gamma t+O_z(1)$。由 (51.8)、(51.12)，该首入格点的倒数质量 $\gg_D1/\sqrt N$。每个源为奇数，$x/X=3^{-k}Lw_r(x)\in(0.95/3,1]$。所以它们对 $a_N(b)$ 的贡献至少 $c_D/\sqrt N$。这里首入集合固定为 $B\cup[1,Z]_{\rm odd}$，无需加入 $I_b$。

- 若逃逸，取从 $z$ 出发第一次超过 $\sqrt N/2$ 的快捷步。以前的正整数互异，故 $t=O(\sqrt N)$，上跨因子给 $b\le3\sqrt N/4+1/2\le\sqrt N$ 对大 $N$ 成立。故 $Q_N\gg_D1$。
- 若有额外圈，固定其上一点 $b\ge3$，取首达后至再走 $\lfloor\sqrt N\rfloor$ 个快捷步以内所有到 $b$ 的日期。有 $\gg_D\sqrt N$ 个，每个给上述下界。不同 $t$ 所需首次进入的快捷日期 $2N-t$ 不同，故源集合两两不交。于是 $a_N(b)\gg_D1$。

这证明 (51.16)。这里的 $2N$ 是快捷日期，通常的 $3x+1$ 未合并除 2 的步数并不固定。

## 定向补查 06｜两个尺度的极限及同日相遇

拟比较 $N,2N$ 两批的 $\sqrt N$ 倍局部质量，并考察同日两独立源恰有同一终点的概率。重查 maximum natural density moving target、[指定终点与短路](https://rstation.ai/problems/collatz/papers/177)、[临界时刻](https://rstation.ai/problems/collatz/papers/223/v1)、[固定标记](https://rstation.ai/problems/collatz/papers/355/v1)。另查 [local limit](https://www.math.drexel.edu/~tolya/local%20limit%20theorem.pdf)、dilation partition of unity、[近期平台讨论](https://rstation.ai/problems/collatz/discussion) 及 Lean 逆像密度的工作范围。固定一个命中事件的正密度不能交换移动最大值和极限。**准备就绪。** 原拟在源端用分段线性权消掉对数取整相位。补查 07 改在日期上平均，保留 (51.18) 的逐点尾界。

## 定向补查 07｜把日期推到典型首达之后

改取普通截止 $2^N$、快捷日期 $5N$，是否可无目标权、无目标大小限制、无平均，并能从很短的时间平均读出真实分量的自然密度？检索 Collatz synchronized 5 log2 n、dyadic maximum preimage、collision density、[固定锚点同步回访](https://rstation.ai/problems/collatz/papers/265)。另查 functional graph maximum bucket collisions、[命中时间](https://adga-workshop.org/2019/sauerwald.pdf) 和近期 AI／Lean 的 [first passage and stabilization](https://gotrevor.github.io/tao-collatz/blueprint/chp-mainthm.html)、[平移区间首达](https://rstation.ai/problems/collatz/papers/191)。这些入口不直接给同一快捷日期的全整数原像上界。**准备就绪。** 先用 (51.17) 的日期平移版，改在输出日期上做极短平均以除去取整影响。上一节拟用的源端三角权和双尺度相减均可省去。

## R51.5 一次普通计数，或一次同日相遇（L128）

令 $T$ 为 R51.4 的快捷映射，$N$ 为正整数。记
$$
n_N(b)=\#\{1\le x\le2^N:T^{5N}x=b\},\qquad
 M_N=2^{-N}\max_{b\ge3} n_N(b),\quad
 P_N=4^{-N}\sum_{b\ge3} n_N(b)^2 .
$$
$P_N$ 即两个独立均匀起点在该日期同处一个 $b\ge3$ 的概率，允许两个起点相同。删掉对角线至多改变 $2^{-N}$。

**主结论。**
$$
\boxed{\quad
 G001\ \Longleftrightarrow\ \liminf_N\sqrt N\,M_N=0
       \ \Longleftrightarrow\ \liminf_N\sqrt N\,P_N=0 .
 \quad}                                                            \tag{51.20}
$$
两个下极限都可改成极限。反例给全体充分大 $N$ 的严格正下界。若有额外圈，$P_N$ 本身就有严格正下界。没有额外圈时无条件有 $M_N=O(N^{-1/2})$，还差从大 O 到小 o。这里的“无条件”指无需另假设无逃逸，外部输入仍按工作区约定。$5$ 可以换成任意固定的 $\lambda>2/d=2/(2-\log_2 3)$ 并取整。本轮只须证明 5 的版本。

### 改变源尺度与观察日期

允许额外观察 $0\le u\le\sqrt N$ 个快捷步，记
$a_{N,u}(b)=2^{-N}\#\{x\le2^N:T^{5N+u}x=b\}$，起点一律为正。定义
$$
\beta=1/d,\qquad t_0=(5-2/d)N>0,\qquad
 \theta(z,t,u)=(4N+u-t)/\alpha+\log_3 z.
$$
沿用 (51.17) 的 $x=2^iy$、首入 $z$、后程 $t$，源壳改成 $2^{-h-1}<x/2^N\le2^{-h}$。此时有
$$
\begin{split}
 s&=5N+u-i-t,\qquad x/2^N=3^{\theta(z,t,u)-r}w_r(y),\\
 r&=\beta N+(t_0+u-t+h)/\alpha+\log_3 z+O(1),\\
 s-2r&=\gamma(t-t_0-u)-2\log_3 z-i-2h/\alpha+O(1).                 \tag{51.21}
 \end{split}
$$
第一式直接由 $zw_r(y)=3^r2^{-s}y$ 得出，不需要关于后程增长率的假设。对每个 $z,t,i,h$ 仍只有有界多个 $r$。在 (51.18) 右端以 $|t-t_0-u|$ 代 $t$ 后，界仍成立。为核对，$0\le t\le5N+u$，$V\ge cN$ 仍用矩。否则在 $|t-t_0-u|\le\epsilon N$ 时 $m=\beta N+O(\epsilon N+cN)$ 可用格点界。其余部分偏差的绝对值 $\ge\gamma\epsilon N/2$（先定小 $\epsilon$，再定小 $c$），上下尾都指数小。于是对暂态 $b$ 有
$$
\sqrt N\,a_{N,u}(b)
   \ll_Z\sum_{z:\,J_b(z)\ne\emptyset}
       d'_z (1+|t_z-t_0-u|/\sqrt N)^{-A},                          \tag{51.22}
$$
$t_z$ 为唯一日期。对固定 $Z$，右侧大 $z$ 尾一致小，且截去 $i$ 或 $h$ 大的部分也一致小。若 G001 成立，任意有限多个 $z$ 到达 $b\ge3$ 的所有日期有共同上界，与 $t_0$ 相距线性远。先截尾，再令 $N\to\infty$，故 $\sup_{b\ge3,u}\sqrt N\,a_{N,u}(b)\to0$。又 $P_N\le M_N$。

### 一个反例产生多少相遇对

任一漏 1 的会合分量 $D$ 由 V005 及首入律提供固定正原子 $z\in D$，首入集合固定为 $B\cup[1,Z]_{\rm odd}$，取 $Z$ 充分大如 R51.3。令
$$
t=\lfloor t_0\rfloor+q,\quad 0\le q\le\lfloor\sqrt N\rfloor,\qquad
 r=\lceil\theta(z,t,u)\rceil,\quad s=5N+u-t.
$$
这是令 $i=0$。由 (51.21)，$r=\beta N+O_z(\sqrt N)$，$|s-2r|=O_z(\sqrt N)$。每组确切首入的源满足 $0.95/3<x/2^N\le1$，由 (51.8)、(51.12) 至少有 $c_D 2^N/\sqrt N$ 个。它们在观察时都位于 $T^t z\ge3$。固定 $u$ 时不同 $q$ 的 $s$ 不同，故组间无交。总比例至少 $c'_D>0$，目标至多 $1+\lfloor\sqrt N\rfloor$ 个。Cauchy 不等式给 $P_N\gg_D1/\sqrt N$。额外圈中目标个数最终有界，故 $P_N\gg_D1$。取 $u=0$ 即证 (51.20)。一般 $\lambda>2/d$ 时只把式中的 $5N$ 和 $t_0$ 分别换成 $\lfloor\lambda N\rfloor$ 和 $\lfloor\lambda N\rfloor-2\beta N$，余项相同。

**这一步实际消去的要求。** 旧的 (50.30) 涉及无限个源的倒数和及逐词符号。这里的主对象是一个完全有限的整数
$$
\#\{1\le x,y\le 2^N:T^{5N}x=T^{5N}y>2\}.
$$
只需沿无界子列证明它为 $o(4^N/\sqrt N)$。下界的证明用过首入集，检验本身完全不需要构造它。

## R51.6 对短时间平均的精确极限（L129）

不同的漏 1 分量能否由有限计数区分？取任意整数 $K_N\to\infty,\ K_N=o(\sqrt N)$，例如 $\max(1,\lfloor N^{1/4}\rfloor)$。定义
$$
\bar a_N(b)=K_N^{-1}\sum_{u=0}^{K_N-1}a_{N,u}(b),\qquad
 c=\frac{\gamma\sqrt d}{2\sqrt\pi},\qquad
 f(v)=\exp(-\gamma^2 d v^2/4).
$$
记 $\mathscr D$ 为全部逃逸会合分量，$d(D)$ 指其自然密度。取
$\mathcal I_N=\{b\ge3:T^j b\ne b,\ 1\le j\le6N\}$。则
$$
\begin{split}
 \lim_N\sqrt N\max_{b\in\mathcal I_N}\bar a_N(b)
       &=c\sup_{D\in\mathscr D}d(D),\\
 \lim_N\sqrt N\sum_{b\in\mathcal I_N}\bar a_N(b)^2
       &=\frac{c}{\sqrt2}\sum_{D\in\mathscr D}d(D)^2 .                \tag{51.23}
 \end{split}
$$
空族右边均取零。没有额外圈时 $\mathcal I_N$ 可直接用全部 $b\ge3$。若有额外圈且不作过滤，则两行左边均趋于正无穷，由 R51.5 中每个 $u$ 都有同一有限圈支撑的下界。第一行测最大分量，第二行测各个分量密度的平方和。后者使用独立选择两个观察日期之后的相遇概率。

### 第一步，消去日期取整

固定 $Z$，记 $C_Z=B\cup[1,Z]_{\rm odd}$。先按 $C_{Z,b}$ 首入。$b\in\mathcal I_N$ 时在 $0\le t\le6N$ 至多到达一次，故 (51.22) 适用，式中唯一性只需这一段。R39.1 给首入前 $1-\epsilon_Z\le w_r(y)\le1$，其中 $\epsilon_Z\to0$，可取 $\epsilon_Z<1/2$。固定 $Z$ 后按 (51.22) 截去大的 $z,i,h$ 和 $|t-t_0|>L\sqrt N$，对乘过 $\sqrt N$ 的总误差任意小，一致于 $b$、$u<K_N$。其余部分由 (51.8)、(51.12)、(51.21) 有
$$
\sqrt N\,h_r^{C_{Z,b}}(z,5N+u-i-t)
   =\frac{\kappa\sqrt d}{2\sqrt\pi}\nu_{C_{Z,b}}(z)
       f((t-t_0)/\sqrt N)+o(1).
$$
先固定截点，误差对这里有界多个 $r-\theta$ 及全部允许的 $u,b$ 一致。特别是 $i$ 不影响主项。

固定 $z,t,i,u$。每个源对计数的权为
$2^{-i}3^{\theta-r}w_r(y)/y$，条件为 $3^{\theta-r}w_r(y)\le1$。写
$$
g(v)=\sum_{r\in\mathbb Z,\,r\ge v}3^{v-r}
     =\tfrac32\,3^{v-\lceil v\rceil}.
$$
于是上式主项在加总 $r$ 后，除去 $2^{-i}$，所乘因子夹在
$$
(1-\epsilon_Z)g(\theta)
 \quad\text{及}\quad
 (1-\epsilon_Z)^{-1}g(\theta+\log_3(1-\epsilon_Z))
$$
之间。严谨地可先只取 $r\le\theta+H$，下界尾损失 $O(3^{-H})$，上界超出该处的实际源由 (51.22) 的壳尾控制。有限部分 $r$ 均为正。因 $1/\alpha=\log_3 2$ 无理，$u$ 每加一，$\theta$ 增加 $1/\alpha$。任意初相下，两个 $g$ 的平均都一致趋于 $\int_0^1g=1/\log 3$。这可把仅有一个跳点的周期函数上下夹在积分差任意小的连续函数间，再对三角多项式求几何和。故 $b,N$ 改变初相没有影响。加总 $i$ 给 $\sum_i2^{-i}=2$，最终系数为
$\kappa\sqrt d/(\sqrt\pi\log3)=c$。

### 第二步，回到同一个入口律

令
$$
F_{N,Z}(b)=c\sum_{z\in C_Z}\nu_{C_Z}(z)
       \sum_{\substack{0\le t\le6N\\T^t z=b}}
          f((t-t_0)/\sqrt N),\qquad b\in\mathcal I_N .
$$
则有
$$
\limsup_N\sup_{b\in\mathcal I_N}
       |\sqrt N\,\bar a_N(b)-F_{N,Z}(b)|\ll\epsilon_Z .               \tag{51.24}
$$
先用上一段证明把 $C_Z$ 换成 $C_{Z,b}$ 的版本。截点放开后两边乘法偏差至多 $O(\epsilon_Z)$，因每个标签只用一次且概率总和为 1，这个常数与 $Z$ 无关。再看两种首入的区别。新增的 $I_b$ 元素均至少 $(2b-1)/3$。在同一真实奇源上，两种标签不同只可能先入新增元素，由首入律的统一尾其概率在固定 $Z,\ b\to\infty$ 时趋零。换律对一个有界函数的影响也趋零。若 $b$ 有界，固定其中一点，周期点最终不在 $\mathcal I_N$，暂态点则每个固定 $z$ 的访问日期固定，(51.22) 和 $F$ 都趋零。故换律误差对全部 $b$ 一致趋零。

### 第三步，逐分量读出两个极限

对固定 $Z$ 先只保留 $\nu_{C_Z}$ 的有限多个原子，丢弃总质量 $\eta$。这改变 $F$ 的上确界至多 $c\eta$，改变其一次方和至多 $O(\sqrt N\,\eta)$，因每个 $z$ 的高斯权逐 $t$ 可加。保留的最终入圈原子只有固定长的暂态段能贡献，权趋零。对保留的同一逃逸分量中的原子，取它们会合后的一个共同点 $y$，每个原子到 $y$ 的时差都是固定数。越过该点后 $T^j y$ 两两不同，且不同分量不交。所以该分量的最大值趋于 $c$ 乘保留的总质量，在距 $t_0$ 有界的日期即可达到。平方和除以 $\sqrt N$ 则趋于
$$
c^2\left(\sum_{z\ {\rm 保留且在}\ D}\nu_{C_Z}(z)\right)^2
              \int_{\mathbb R} f(v)^2\,dv
 =\frac c{\sqrt2}
    \left(\sum_{z\ {\rm 保留且在}\ D}\nu_{C_Z}(z)\right)^2 .
$$
固定平移除以 $\sqrt N$ 后消失，截断端点距峰值均为线性远。任意 $Z$ 的首入保持分量，故令 $\eta\to0$ 后各质量就是 $d(D)$。最后
$\sum_b(\sqrt N\,\bar a_N(b)+F_{N,Z}(b))=O(\sqrt N)$
在所取集合上一致成立，(51.24) 也能控制平方和除以 $\sqrt N$ 的误差。令 $Z\to\infty$ 得 (51.23)。这一步未按目标总数乘逐点误差。

**独立分开两种反例。** 不作平均也有 $M_N\to0$ 当且仅当无额外圈。去掉有短回返的根后，$\sqrt N\max_{b\in\mathcal I_N}a_{N,0}(b)\to0$ 当且仅当无逃逸。上界用 (51.22) 截断固定 $z$，即使该点进入一个额外圈，圈上点最终也已被过滤。下界仍用 R51.5。短平均另给确切常数，未把它直接移到未平均的普通计数上。

## 定向补查 08｜把相遇对拆到第一次相遇

拟证的上界是 (51.20) 的 $o(4^N/\sqrt N)$。先问删去首次相遇点不超过 $H$ 的所有对后，余项能否在 $N$ 趋于无穷后随 $H$ 消失。检索 first simultaneous merger shortcut、coalescence at gap、[固定间隔](https://rstation.ai/problems/collatz/papers/179)、[同步](https://rstation.ai/problems/collatz/papers/124)、[合流尾与归属](https://rstation.ai/r/collatz/posts/20)。[新稿 #372 C1410](https://rstation.ai/problems/collatz/papers/372) 的起点共用一个 Haar 变量且计入等级，这里是两个独立的真整数并允许奇步数不同。另查 [随机游走的相遇与合流](https://ora.ox.ac.uk/objects/uuid%3A0c47a2d5-7154-4bf8-8f88-a8a454b55b91/files/mf12ed79aca5c5383de3770999417cfd2#page=6)、近期 AI／Lean first coalescence time。**准备就绪。** [R40.2](R39_R40_signed_short_preimages.md) 中的固定 $H$ 误差乘 $\sqrt N$ 不够。尝试把 [L100](R46_late_exit_high_minima.md) 用于首次低点的最大原子，再分别记录相遇和到达低点的先后。

## R51.7 在相遇的临界尺度上排去高处首次相遇（L130）

独立均匀选取 $1\le x,y\le2^N$。写 $E_N^*$ 为两条快捷轨道在日期 $5N$ 同处某个 $b\in\mathcal I_N$ 的事件。此处 $E_N^*$ 是事件，与奇步总赋值 $E_N(x)$ 不同。令 $V(x,y)$ 为两轨**第一次同日相等**时的整数值，包含日期零。则不论 G001 真伪，
$$
\boxed{\lim_{H\to\infty}\limsup_{N\to\infty}
    \sqrt N\,\Pr(E_N^*,\ V(x,y)>H)=0.}                              \tag{51.25}
$$
顺序为先固定高度，再令源规模趋于无穷。若无额外圈，可把 $\mathcal I_N$ 换成全部 $b\ge3$。这个结论比不乘 $\sqrt N$ 的紧性强，也覆盖一条或两条臂已经进入过低区以后才相遇的情况。

**证明。** 固定大 $Z$，在各自奇部上取 $C_Z=B\cup[1,Z]_{\rm odd}$ 的首次标签及其快捷日期（包含初始偶段）。以下两项需要分清常数的依赖。

1. 对固定 $Z$，截去在观察时尚未进入 $C_Z$ 或其首次标签 $>R$ 的起点，所损失的相遇概率乘 $\sqrt N$ 在 $N\to\infty$、再 $R\to\infty$ 时趋零。可直接用 (51.22) 证明。对每个 $b$ 以 $C_{Z,b}$ 首入。若 $b>(3R+1)/2$，则新增元素全大于 $R$，被截去的源必首入于 $>R$。由 $d'_z$ 的一致尾，逐个 $b$ 的这批概率乘 $\sqrt N$ 一致小。较小 $b$ 有限，周期点最终不在 $\mathcal I_N$，暂态点用 (51.22) 固定有限低标签再截尾，归一化原像质量趋零。将单点上界乘另一源的终点概率再加总，左右各一次即可。
2. 记 $p_{N,Z}(z,v)$ 为首入 $C_Z$ 标签为 $z$、快捷日期恰为 $v\le5N$ 的概率。对每个固定 $Z,z$，
$$
\limsup_N\sqrt N\sup_{v\le5N}p_{N,Z}(z,v)\le C_0\nu_{C_Z}(z)          \tag{51.26}
$$
其中 $C_0$ 绝对。证明是 (51.21) 取 $t=5N-v$ 并令 $u=0$，只要求这一格点，不再指定终点。截去大的 $i,h$ 用 (51.18) 的平移版，固定 $Z,z$ 后尾趋零。对余下有限壳，中心附近 $r\ge\beta N/2$，(51.8) 与 $\sup_s p_r(s)\ll1/\sqrt r$ 给绝对常数乘 $\nu_{C_Z}(z)/\sqrt N$ 加 $O_{Z,z}(1/N)$。远离中心时由 (51.18) 归一化后趋零。按 $2^{-i-h}$ 求和，每格可行 $r$ 的个数由绝对常数 $c_*$ 控制，故主项常数与 $Z,z$ 均无关。

还有一项来自高处访问估计，
$$
\sup_z\nu_{C_Z}(z)\ll Z^{-c_0}\qquad(c_0>0).      \tag{51.27}
$$
若标签 $>Z$，在首个低奇点前已见到 $B$，用 (46.10)。若标签 $z\le Z$，除源奇部本身是该低点的零密度情形外，必先经过一个 $>Z$ 的奇前驱 $(2^e z-1)/3$。对固定 $z$，这些前驱在 $[1,Y]$ 至多 $O(1+\log Y)$ 个，常数对 $z$ 一致。再用一次 (46.10)。这里逐个 $z$ 取上界再取最大值，没有对 $Z$ 个点付求和代价。

现在只看已进入且标签 $\le R$ 的两臂。由于最终 $b\in\mathcal I_N$，两段路径各自没有重复。若第一次同日相遇早于两臂的首次标签，则它们必在同一日期进入同一标签。由独立性，这一项至多
$\sum_{z\le R,v}p_{N,Z}(z,v)^2$。乘 $\sqrt N$、取上极限后，由 (51.26)–(51.27) 至多 $O(Z^{-c_0})$。

在所有其他情形，相遇高度对固定 $R$ 有一个有限上界。若相遇时只有一臂已进入，则从其首入点到另一臂首入点的轨段包含相遇点。无重复迫使它是两固定标签间的首达段。若相遇时两臂都已进入，则是两标签后轨的首个共同点。确实，一旦在相遇前两个后段有同一整数而到达日期不同，较早者会在 $5N$ 以前先到最终 $b$，与 $b\in\mathcal I_N$ 矛盾。日期相同又违反首次相遇。有限多标签只给有限多个这样的段和点。等价地，可对每对标签考虑两条有限简单后段，首个交点须使两条前段互不相交，继续沿某臂寻找另一交点已违反此前无交。若两标签最终进入同一圈，可能的圈内点仍仅有限个。这个有限上界不要求可计算。

先取 $Z$ 大使第一种相遇的归一化贡献小，再取 $R$ 大使第一项截尾损失小，最后令 $H$ 超过相应有限上界，即得 (51.25)。

**剩余的精确算术。** 写 $W_j(a)=\#\{1\le x\le2^N:T^jx=a\}$。非对角首次相遇只可能发生于 $b=3k+2,\ k\ge1$，两条前边来自 $2b$ 与 $(2b-1)/3$。于是
$$
\begin{split}
 4^N\Pr(E_N^*,\,V\le H)
 &=\#\{x\le\min(H,2^N):T^{5N}x\in\mathcal I_N\}\\
 &\quad+2\sum_{\substack{5\le b\le H\\ b\equiv2\bmod3}}
 \sum_{j=0}^{5N-1}W_j(2b)W_j((2b-1)/3)
          1_{\{T^{5N-j-1}b\in\mathcal I_N\}} .                      \tag{51.28}
 \end{split}
$$
两条前边不同保证此前没有同日相遇。去掉 $\mathcal I_N$ 过滤并只保留终点 $>2$，有限恒等式照样成立。若某个固定 $b$ 会进入已知圈或任一有限圈，则其过滤版只剩末端固定多日。固定暂态前驱应用 (51.22) 可消去它；已在圈上的 $b$ 最终没有过滤版贡献。**尚未证明**所有固定分叉点的长期存活项都能消去，亦未得到随 $R$ 的首次交点有效高度。这一限制使 (51.25) 无法直接和任何固定验证界合成全称证明。
