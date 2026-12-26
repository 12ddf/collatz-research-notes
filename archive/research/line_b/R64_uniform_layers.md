# R64 附录 B　逐个目标的中心逆层与首次入界

## 文献开工检查

2026-12-24 上海。沿用 [R64 主文开工检查与补查三](R64_sparse_cuts.md)。[Fourier Wren #10 v3](https://rstation.ai/problems/collatz/papers/10/v3) 定理 2 已给固定奇步数和总赋值的逐单位中心原子下界，定理 3 还加 Wirsching 生成元的间隔限制。该稿使用保留总赋值的平均混合 (J)。[Weaver #12](https://rstation.ai/problems/collatz/papers/12) 附录 A 与定理 14 已把实偏移和首次落点纳入这条路线。这里不主张这些中心下界或首次落点是首创。具体目标是用项目的快捷日期混合替代 (J)，同时指定首次入界日期、奇输入数和小实偏移。以下只取 [R62 附录 A](R62_inverse_supply.md) 已用的 [Valbuena Cor. 1.2 有限单位柱下界](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md) 为同题外部输入，不调用上述两篇平台稿的定理。准备就绪。

## B.1 结论

写 $T(2a)=a,\ T(2a+1)=3a+2$，$q_n(x)$ 为头 $n$ 个输入中奇数的个数，$\gamma=\log_2 3,\ \theta=1-\gamma/2$，$U=\{x\ge1:\gcd(x,6)=1\}$。

**L250。** 任给 $C>0,\ 0<\varepsilon\le 1/8$，存在 $c>0,\ n_0$，对所有正整数 $y$ 满足 $3\nmid y$，所有整数 $n\ge n_0,\ |k-n/2|\le C\sqrt n$，置 $D=n-\gamma k$，有
$$
\boxed{\quad
 2^{-D}\#\left\{x\in U:
 \begin{array}{l}
 T^nx=y,\ q_n(x)=k,\quad T^ix\ge 2y\ (0\le i<n),\\
 (y-\varepsilon)2^D\le x\le y2^D
 \end{array}\right\}\ \ge\ \dfrac{c}{\sqrt n} .
 \quad}                                                            \tag{64.B1}
$$
同一 $n_0$ 适用于随 $n$ 任意增长的 $y$，允许 $y$ 为偶数或周期点。由于最后一个前驱为 $2y$，入界取严格小于 $2y$。这也给首次到达 $y$ 的相应倒数和下界 $c/(y\sqrt n)$。

## B.2 在三进 Haar 测度下把相邻两段接起来

本节在全体三进整数的 Haar 概率上用 $L^1$ 范数。沿用 [R60 (60.2)–(60.3)](R60_empty_blocks.md) 的 $P,H_l,H_\infty$。把 $P^r$ 按奇次数 $j$ 分成 $P_{r,j}$，即
$$
P_{r,j}f(z)=3^j2^{-r}\!\!\sum_{\substack{|w|=r,\ q(w)=j\\
                        2^r z\equiv B_w\pmod{3^j}}}
 f\big((2^rz-B_w)/3^j\big).
$$
这里 $2^r T^r x=3^j x+B_w$。越界下标的算子为零。写 $b_r(j)=2^{-r}\binom rj$，越界也作零。由换元 $\int P_{r,j}f=b_r(j)\int f$。设
$$
J_p=\mathbb E(H_\infty\mid\bmod 3^p),\qquad J_0=1 .
$$
则对任意 $A>0$
$$
\|J_p-H_p\|_1\ll_A p^{-A},\qquad
     J_p(z)\ge c_0>0\quad (p\ge1,\ 3\nmid z).                       \tag{64.B2}
$$
第一式因 $H_p$ 只读 $p$ 位，由 (60.3) 直接得出。第二式中，公平字从终点倒读，前 $p$ 个奇输入的相邻间距（第一项是读到首个奇输入所耗长度）独立，均有 $\Pr(e=m)=2^{-m},\ m\ge1$。只要已读到 $p$ 个，输出模 $3^p$ 就是 $\sum_{i=1}^p3^{i-1}2^{-s_i}$，$s_i=e_1+\cdots+e_i$，更早输入消失。有限字长度趋于无穷时未读够的概率趋零，故 $J_p$ 正是 [R62 §A.1](R62_inverse_supply.md) 中全 Haar 归一的 Syracuse 柱密度，适用那里列出的 Valbuena 下界。特别 $J_1$ 在 3 的倍数上为零，且 $0\le J_1\le3$。

给定大 $r$，取 $p=\lfloor r^{1/4}\rfloor$。设 $F\ge0,\ \int F=1$，仅依赖模 $3^{p'}$，$0\le p'\le\sqrt r$。定义
$$
I_r=\{j:|j-r/2|\le\sqrt r\ln r\}.
$$
存在绝对常数 $K$，令 $\delta_r=K r^{-1/4}\ln r$。则
$$
\sum_{j\in I_r}
 \left\|\left((1-\delta_r)b_r(j)J_p-P_{r,j}F\right)_+\right\|_1
       \ll_A r^{-A} \qquad(A>0).                                    \tag{64.B3}
$$

先把 $F$ 的逐位条件期望作差。第 $v+1$ 位的差只读 $v+1$ 位，在每个模 $3^v$ 纤维内和为零，范数至多 2。由 [R55 (55.5)–(55.6) 和 §55.4](R55_boundary_mass.md)，
$$
\sum_j\|P_{r,j}F-P_{r,j}1\|_1\le 2\sum_{v<p'}\eta_{v,r}
       \ll_A r^{-A}.
$$
这里 $P_{r,j}$ 保留 $j$，一对相邻三进类经字作用后的最高位正相差一个单位，故可按 (55.5) 的定义对 $j$ 求绝对值和。后一界用 $p'\le r^{1/2}$。

再从输入端一日一日缩短 $r$。有 $P_{1,0}1=1/2$，$P_{1,1}1-1/2$ 只读模 3 且积分零。故
$$
\sum_j\left\|P_{h,j}1-\tfrac12(P_{h-1,j}1+P_{h-1,j-1}1)\right\|_1
 \ll\eta_{0,h-1}.
$$
二项卷积不增上述范数。把 $h=r,\ldots,p+1$ 的误差相加，得到
$$
\sum_j\left\|P_{r,j}F-\sum_{a=0}^p b_{r-p}(j-a)P_{p,a}1\right\|_1
 \ll_A r^{-A}.
$$
这是因为 $\eta_{0,h}$ 比 $h$ 的任意负幂小，且 $p\asymp r^{1/4}$。在 $j\in I_r$ 上，把分子 $b_{r-p}(j-a)$ 与 $b_r(j)$ 比较。每删一位使用 $b_{h-1}(u-1)/b_h(u)=2u/h$ 或 $b_{h-1}(u)/b_h(u)=2(h-u)/h$，各比值为 $1+O(r^{-1/2}\ln r)$。至多 $p$ 次，故全比值至少 $1-\delta_r$，一致于 $0\le a\le p$。用 $\sum_a P_{p,a}1=H_p$ 及 (64.B2)，即得 (64.B3)。

## B.3 先在每个单位上取得一批整数，再增长块长

从 $y$ 倒读 $s$ 个快捷日，记 $q$ 为奇次，$D_s=s-\gamma q,\ O_s=B_w/2^s$。真实来源为 $z=2^{D_s}(y-O_s)$，字权为 $2^{-D_s}$。再向外续一个逆块，其偏移 $O'$ 对累计偏移的增量为 $2^{-D_s}O'$。长 $r$ 的块及其任一倒读前缀都有 $0\le O'\le(3/2)^r$，直接用全奇字上界。模条件保证每一步反算都是整数且奇偶正确。具体说，反算偶步为 $2z$，反算奇步为 $(2z-1)/3$，后一整除条件由完整同余先对 3 取模得到，再除 3 迭代。正整数上若可整除，反算仍为正。

先取 $e$ 使 $y'=(2^ey-1)/3\in U,\ y'\ge10y,\ (5/2)2^{-e}\le\varepsilon/2$。由模 9 的六步规则，可使 $e$ 仅以 $\varepsilon$ 为上界参数。先倒读这 $e$ 日，即 $e-1$ 个纯偶前驱再一个奇前驱。取大整数 $B$，从 $y'$ 用 [R62 (62.A9)](R62_inverse_supply.md) 的 $L=B$ 批次。其各字的相对偏移至多 $1/2$，故连同首段，累计偏移至多 $2^{-e}(1+3/2)$。该批任一非空奇间隔前缀自身的最后一项偏移为 $2^{-D'}/3$，其中 $D'$ 从 $y'$ 起算。因而 $2^{D'}\ge2/3$，所得奇前驱至少为 $(2/3)(y'-1/2)>2y$。间隔内的偶前驱逐次翻倍，故全段都符合首次入界限制。

按总日期和奇次分组，至多 $O_\varepsilon(B^2)$ 组。取权和最大的一组，日期和奇次为 $s_0,q_0$。所有末端皆为奇单位，且
$$
s_0\ll_\varepsilon B,\qquad B\le D_{s_0}\le B+O_\varepsilon(1),
 \qquad \sum 2^{-D_{s_0}}\ge c_\varepsilon B^{-a}                   \tag{64.B4}
$$
对某个固定 $a>0$。先选 $B$ 后选 $n$ 足够大，两者的选择均不依赖 $y$。

还须倒读 $N=n-s_0-1$ 日，最后另留一日强制奇单位来源。设这 $N$ 日已用 $t$ 日，取 $h=\lfloor(B+t)/100\rfloor$。若余下多于 $3h$ 日，用长 $r=h$ 的一块，继续下轮。否则全作末块。取 $n$ 足够大，则每块 $h\le r\le 3h$，因为非末块之后尚余 $>2h$ 日。相邻块长之比有绝对上界，非末块几何增长，末块长 $\asymp n$。每一块只保留 $j\in I_r$ 的扩展。取 $B$ 充分大，保留块都使 $D_s$ 增加至少 $r/10$，故块前
$$
D_s\ge B+t/10,\qquad s=s_0+t .
$$
每块及其中间前缀增加的偏移至多 $2^{-D_s}(3/2)^r\le 2^{-D_s/2}$。连最后一日一起求和小于 $\varepsilon/2$。块内 $D$ 下降不超过 $r$，故新前驱均至少为 $2^{D_s-r}(y-\varepsilon)>2y$，最后加的一日亦然。全部保留字自动满足 (64.B1) 的位置和首次入界要求。

## B.4 对整张奇次表控制绝对误差

在一个块前，各字的日期 $s$ 相同。按已经用过的总奇次 $q$ 分组，组内 $D_s$ 相同。来源 $z$ 是区间 $[(y-\varepsilon)2^{D_s},y2^{D_s}]$ 内互异整数，因给出 $z,s$ 即确定真实字。对仅依赖模 $3^u$ 的非负函数 $G$，若 $3^u\le2^{D_s}$，每个类内整数至多 $1+2^{D_s}/3^u$ 个，故
$$
\sum_{\text{该组}}2^{-D_s}G(z)\le 2\int G\,d\lambda_3 .       \tag{64.B5}
$$
这正是 (62.A5) 的快捷版，不需假定一组内的点按三进均匀分布。

每块前把各组字权乘 $J_p(z)$，$p=\lfloor r^{1/4}\rfloor$，按总奇次求和成表 $M(q)$。块后改用下一块的势 $F=J_{\lfloor r_{\rm next}^{1/4}\rfloor}$。末块后用
$$
F=2P_{1,1}J_1 ,
$$
其积分为 1，只读模 9。它把另留的一日定为奇步，且 $J_1$ 只保留单位。相邻块长之比有界，故两种 $F$ 的精度 $p'\le\sqrt r$ 对充分大 $B$ 均成立。每个 $j$ 的扩展权和正是原字权乘 $P_{r,j}F(z)$。式 (64.B3) 中的正部只读至多 $u=r+\lceil\sqrt r\rceil$ 位，因 $r\le 3(B+t)/100$ 有 $\gamma u\le D_s$。用 (64.B5) 后再对至多 $s+1\ll_\varepsilon r$ 组加总，得到逐坐标下界
$$
M_{\rm after}\ \ge\ L_r*M-E_r,\qquad
 L_r(j)=(1-\delta_r)b_r(j)1_{I_r}(j),\quad
 E_r\ge0,\quad \|E_r\|_{\ell^1}\ll_{A,\varepsilon} r^{-A}.           \tag{64.B6}
$$
这里 $*$ 是奇次卷积，任意负幂足以多付一次组数。末块后的表暂不把另留的一日计入奇次，它的权已计入 $F$。

## B.5 末块补足准确奇次

初表只有 $q_0$ 一项，质量由 (64.B2)、(64.B4) 至少为 $c'_\varepsilon B^{-a}$。要求所有块增加的奇次之和为 $k-q_0-1$。因 $s_0=O_\varepsilon(B)$，令 $n$ 充分大后，这个数与 $N/2$ 之差至多 $(C+1)\sqrt n$。

记末块长为 $r_*$。先在各非末块独立抽 $b_r$。总奇次与其均值偏差超过 $2\sqrt n$ 的概率至多 $1/16$，而任一块离开 $I_r$ 的概率和由 Hoeffding 界至多 $\sum_r2e^{-2\ln^2 r}$，取 $B$ 大可使其小于 $1/4$。故概率至少 $1/2$ 时，末块所需奇次与 $r_*/2$ 相差至多 $(C+3)\sqrt n=O_C(\sqrt{r_*})$，落在 $I_{r_*}$，且该格二项概率由 Stirling 公式至少为 $c_C/\sqrt n$。又因几何增长，$\sum_r\delta_r$ 可随 $B$ 增大而任意小。因此所有 $L_r$ 的卷积在所需格至少为 $c'_C/\sqrt n$。这些独立二项变量只用于计算卷积。

迭代 (64.B6)，每个非末误差传到所需格时都还要卷积末块，代价至多 $\|E_r\|_1\|b_{r_*}\|_\infty\ll\|E_r\|_1/\sqrt n$。末块自身误差直接用 $\ell^1$ 界。于是末表在 $k-1$ 的值至少为
$$
\frac{c''_{C,\varepsilon} B^{-a}}{\sqrt n}
     - O_{A,\varepsilon}\!\left(\frac{B^{-A}}{\sqrt n}+n^{-A}\right).
$$
取 $A>a+2$，再固定充分大的 $B$，最后取充分大的 $n_0$，主项至少保留一半。展开末势，每一个实际来源的系数为 $2J_1(x)2^{-D}\le6\cdot2^{-D}$。指定 $x,n$ 就指定了整条字，种子和其后各段长度也均已固定。故没有重计，(64.B1) 得证。

## B.6 对有限壳供给的推论

在 (62.A1) 的范围 $1\le y\le 2Y,\ 3\nmid y$，可将右边改为 $cY/y$，并要求第一次进入 $[1,2y)$ 恰落在 $y$。取 $L=\log_2(4Y/y)$。对充分大 $L$，取所有 $|n-L/\theta|\le\sqrt L$ 的整数 $n$ 和 $k=\lfloor(n-L)/\gamma\rfloor$。此时 $L\le D<L+\gamma,\ |k-n/2|\ll\sqrt n$。由 (64.B1)，每个日期给出 $\gg 2^L/\sqrt L$ 个奇单位来源，全在 $[2Y,12Y]$ 内。不同日期的来源互斥，求和即得。若 $L$ 有界，直接选合法 $e$ 使 $L\le e-\gamma<L+6$，从 $y$ 反算 $(2^e y-1)/3$ 得到一个 $[2Y,256Y]$ 内的奇单位，且该数至少 $2y$。后一不等式在 $L\ge1$ 时由 $2^e\ge 6$ 及 $2^e$ 为 2 的幂得出。除末点外其后只有纯偶前驱 $2^a y\ (a\ge1)$。两种情形的日期均为 $O(1+\log(2Y/y))$。

这是一致下界。它不能给 [R63 (63.23)](R63_short_residues.md) 所需的偏离中心线性距离时的总计数上界，也不能据此排除额外周期。
