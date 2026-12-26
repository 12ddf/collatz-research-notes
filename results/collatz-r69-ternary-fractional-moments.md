# R69　三进余数表的幂和何时开始指数增长？

**Critical fractional moments of merged Syracuse weights on least odd representatives**

**Abstract.** For each residue modulo $3^n$, retain its least positive odd representative and sum the discounted inverse-square weights of starts that actually reach it at step $n$. The draft identifies the exact growth rate below a critical exponent and a finite limit at and above it. Requiring membership at one earlier time removes exponential growth at $r=19/40$. Whether the resulting limit vanishes remains open.

**Keywords**　Syracuse map, 3-adic cylinders, fractional moments, geometric entropy, random walk, escape

[成果目录](README.md) · [仓库首页](../README.md) · [完整原稿 §§69.8–11，L298–299，2026-12-24](../archive/research/line_b/R69_competition.md) · [分段合并的应用 R70](collatz-r70-first-hits-and-coalescence.md)

**工作证明，待独立复核。** 同一个 $r=0.475$ 下，只看终日的统计量必定指数增长。额外要求起点在第 $\lfloor\sqrt n\rfloor$ 步已经入表，统计量就收敛到有限值。被筛掉的来源原本总权趋零。这个例子说明，看到原表增长还不能推断有整数轨道逃逸。

## 1　实际计算的量

用 $\mathcal O$ 表示正奇数，令 $x_0=x$，$x_i=S^i x$，其中

$$
e(x)=\nu_2(3x+1),\qquad S(x)=\frac{3x+1}{2^{e(x)}}.
$$

到 1 后继续走。第 $n$ 日的折减积、终点总权和代表集是

$$
D_n(x)=\prod_{i=0}^{n-1}\left(1+\frac1{3x_i}\right),\qquad
L_n(y)=\sum_{\substack{x\in\mathcal O\\ S^n x=y}}(xD_n(x))^{-2},
\qquad Y_n=\mathcal O\cap[1,2\cdot3^n).
$$

每个模 $3^n$ 的类恰有一个代表在 $Y_n$。例如 $Y_1=\{1,3,5\}$。$7$ 走一步得到 $11$，尽管 $11\equiv5\bmod3$，这份权不能算给 5。对 $r>0$ 令

$$
H_n(r)=\sum_{y\in Y_n}L_n(y)^r,\qquad
H_{n\mid j}(r)=\sum_{y\in Y_n}
\left(\sum_{\substack{x\in\mathcal O\\ S^nx=y,\ S^jx\in Y_j}}
(xD_n(x))^{-2}\right)^r,\quad 0\le j\le n .
$$

先按同一整数终点相加，再取幂。若 $0<r<1$，总权 $m$ 平分给 $N$ 个终点会产生 $N^{1-r}m^r$，可以远大于 $m^r$。

## 2　两条定理

令 $E$ 为 $S^n x\to\infty$ 的奇起点集。在 $E$ 中，$x\sim x'$ 当且仅当存在同一个 $k\ge0$ 使 $S^k x=S^k x'$。只在不同日期经过同一位置不够。记

$$
F(r)=\sum_{\mathcal C\in E/\sim}
\left(\sum_{x\in\mathcal C}(xD_\infty(x))^{-2}\right)^r .
$$

不重复的正整数轨道最终离开每个有限集合。[R39.1](../archive/research/line_b/R39_R40_signed_short_preimages.md) 证明这类轨道的倒数和有统一上界，故 $D_\infty(x)<\infty$。入圈的起点则有 $D_n(x)\to\infty$。因此在以下有限极限公式中，$F(r)=0$ 恰好等价于无逃逸，额外的周期不会被检出。

**全表分界 (69.16)。** 令 $p_*\in(0,1)$ 是下式唯一解，左边为取值 $1,2,\ldots$ 的几何分布的熵，随参数严格递减。

$$
-\ln p_*-\frac{1-p_*}{p_*}\ln(1-p_*)=\ln3,\qquad
r_*=\frac{p_*\ln3}{\ln4},\qquad 0.48269222<r_*<0.48269223 .
$$

原稿给出

$$
\begin{aligned}
0<r<r_*&:\qquad \lim_{n\to\infty}\frac{\ln H_n(r)}n=(1-r/r_*)\ln3,\\
r\ge r_*&:\qquad \lim_{n\to\infty}H_n(r)=F(r)<\infty .
\end{aligned}
$$

**中途筛选 (69.24)。** 设 $H_2$ 为以 2 为底的二元熵，$h=H_2(\log_3 2)=0.9499555\ldots$。对每个 $h/2<r<1$，存在 $c_r>0$，使任意整数列 $0\le j(n)\le n$，只要 $j(n)\to\infty$ 且最终满足 $j(n)\le c_r n$，就有

$$
\lim_{n\to\infty} H_{n\mid j(n)}(r)=F(r)<\infty .
$$

特别可选 $j(n)=\lfloor\sqrt n\rfloor$。此结论没有覆盖任意趋于无穷的中间日，更没有证明 $F(r)=0$。

## 3　把真实轨道写成三进余数的权

从 $y$ 反读 $n$ 次除二指数 $s_1,\ldots,s_n\ge1$。记 $E_i=\sum_{k\le i}s_k$，定义

$$
B_n=\sum_{i=1}^n 3^{i-1}2^{-E_i},\qquad
P_n(b)=\sum_{B_n\equiv b\pmod{3^n}}4^{-E_n},\qquad
M_n(r)=\sum_{b\bmod3^n}P_n(b)^r .
$$

分母是 2 的幂，在模 $3^n$ 下可逆。$P_n$ 未归一化，总和为 $3^{-n}$。逐步反推 $(2^s y-1)/3$，上述同余恰好保证各步整除，所得全是正奇数。合法字与实际起点一一对应，且 $2^{E_n}y=3^nxD_n(x)$。故由 [R67 (67.14)](../archive/research/line_b/R67_integer_trace.md) 得

$$
L_n(y)=\frac{9^n}{y^2}P_n(y\bmod3^n),\qquad H_n(r)\ge4^{-r}M_n(r).
$$

固定 $n$ 的表可用有理数计算。把每个 $s_i$ 按 $2$ 在模 $3^n$ 下的乘法阶分组，余数条件不变，组内的权为几何级数。枚举成本会随 $n$ 增大。

**表外流入的关键估计 (69.18)。** 表内点走一步仍在下一张表。记从表外流到 $y$ 的权为

$$
U_{n,y}=\sum_{\substack{z\in\mathcal O\setminus Y_n\\Sz=y}}
\left(\frac{3z}{3z+1}\right)^2 L_n(z).
$$

固定 $b\in Y_n$，写 $z=b+2\cdot3^n k$，$k\ge1$。若 $2^j\le k<2^{j+1}$ 且 $Sz\in Y_{n+1}$，则 $2^{e(z)}>k$，从而

$$
2^{j+1}\mid 3b+1+2\cdot3^{n+1}k .
$$

除以 2 后唯一确定 $k\bmod 2^j$，所以此区间只有至多一个可用 $k$。又 $L_n(z)\le P_n(b)/(4k^2)$。先对 $j$ 求几何和，再用次可加性，得到

$$
\sum_{y\in Y_{n+1}}U_{n,y}^r\ll_r M_n(r),\qquad 0<r\le1 .
$$

若忽略下一步确实入表的条件，$2r\le1$ 时同柱所有提升的幂和会发散。

## 4　临界点为何也有有限极限

置 $t_*=-\ln(1-p_*)/\ln4$，$\alpha=r_*/t_*$，$Z=4^{t_*}-1$。有 $r_*<t_*<1$、$\alpha>2/3$。取独立指数的概率律 $\Pr_*(s)=Z4^{-t_*s}$，令

$$
A_i=\ln\left(3^i\Pr_*(s_1,\ldots,s_i)\right)
=t_*\ln4\,(i/p_*-E_i).
$$

这是零均值、正有限方差的随机游走。对一批字 $G$，仅把它们计入 $P_n$ 后的幂和记为 $M_n(r;G)$，覆盖的柱数记作 $N$。先用 $t_*<1$ 的次可加性，再对 $N$ 柱用凹性及 $3^{1-\alpha}Z^{-\alpha}=1$，得到 (69.20)

$$
M_n(r_*;G)\le N^{1-\alpha}
  \left(\sum_{w\in G}4^{-t_*E_n}\right)^\alpha
  =(N/3^n)^{1-\alpha}\Pr_*(G)^\alpha .
$$

只取全体字会留下常数 1。为得到按日可和的界，令 $B=20\ln(n+1)$，依次分三批。

1. **曾到高位** $\max_{i\le n}A_i\ge B$。首次越界的各个前缀事件不交。长度 $i$ 的前缀固定模 $3^i$ 的一柱，它在末层覆盖的比例 $3^{-i}$ 至多为其概率乘 $e^{-B}$。合并后得 $N/3^n\le e^{-B}$，费用至多 $e^{-(1-\alpha)B}$。
2. **终点太低** $A_n<-B$。由 $4^{-E_n}=3^{-n/r_*}e^{A_n/t_*}$，可界为 $3^{n-n/r_*}\Pr_*(w)e^{-(1/t_*-1)B}$。对字求和再对 $3^n$ 柱用凹性，费用至多 $e^{-r_*(1/t_*-1)B}$。
3. **余下字** 满足 $\max A_i\le B$、$|A_n|\le B$。对 $-A_i$ 应用 [Mallein 引理 3.7](https://www.math.univ-toulouse.fr/~bmallein/publications/brwi.pdf#page=14)，分成前后两个近等长时段，将终点窗切成单位区间求和，概率为 $O((1+B)^3n^{-3/2})$。把它代入 (69.20)，柱数只用 $N\le3^n$。

前两项衰减均快于 $n^{-2}$。因 $3\alpha/2>1$，得到 (69.21)

$$
M_n(r_*)\ll(1+\ln(n+1))^{3\alpha}(n+1)^{-3\alpha/2},
\qquad\sum_{n\ge0}M_n(r_*)<\infty .
$$

**由流入转成极限。** 固定第 $N$ 日，冻结该日表内有限个终点及各自总权，之后只沿真轨折减、合并。合并不增加 $r_*$ 次幂和。冻结系统与整表在任一晚日的幂和之差介于 0 与 $C\sum_{n\ge N}M_n(r_*)$ 之间。冻结系统只有有限个位置，同日合流关系最终稳定，入圈权趋零，余者给出 $F(r_*)$ 中第 $N$ 日已入表的部分。每个固定源最终入表，因为 $S^Nx+1\le(3/2)^N(x+1)$。令 $N\to\infty$，用单调收敛与可和尾得等号处的结论。$r_*<r\le1$ 用总权有界控制同一流入尾，$r>1$ 用幂函数在有界区间上的 Lipschitz 性和一次权流入。

## 5　临界点以下的增长率

由凹性及临界点有界性，

$$
H_n(r)\le (3^n)^{1-r/r_*}H_n(r_*)^{r/r_*}.
$$

反向要证明足够多的柱确有可用的字。关键输入是临界几何律下 $B_\infty$ 的模 $3^n$ 熵为 $n\ln3-o(n)$。原稿 §69.10 重证了这一已有熵维数结论所需的特例。证明主干如下。

- 写 $\mu$ 为 $B_\infty$ 的三进分布，$h_j$ 为已知低 $j$ 位时下一位的条件熵。给出首个指数并用 $B_\infty=2^{-s_1}(1+3B'_\infty)$，可知 $h_j(\mu)$ 不降。若其极限小于 $\ln3$，则在某一位加上独立、条件熵至少 $\varepsilon$ 的数字，会使该位的平均熵增加一个只依赖于 $\varepsilon$ 和熵缺口的正量。原因是给出双方低位后进位已知，在模 3 上，非点质量与非均匀分布卷积严格增加后者的熵。紧性给出统一增量，详见 (69.22)。
- 给定 $V=(B_n\bmod3^n,E_n)$，将第一项代表记为 $b$。高位满足 $(B_\infty-b)/3^n=(B_n-b)/3^n+2^{-E_n}B'_\infty$。右边条件独立。将上一条增量求和至固定大 $K$ 的 $(K-1)n$ 位，因为条件熵已有极限，两段基准熵之差只有 $o(n)$。让 $\varepsilon\downarrow0$ 得 $\mathcal H(B_n\bmod3^{Kn}\mid V)=o(n)$。
- 当 $E_n\le Cn$，固定 $C>1/p_*$ 并取足够大的 $K$，整数 $2^{E_n}B_n<3^{Kn}$ 可完整恢复。减去末项 $3^{n-1}$ 后取二进赋值即可读出 $s_n$，除净再重复，最后用总和取回 $s_1$。尾事件的熵贡献由指数矩控制为 $o(n)$，总和 $E_n$ 的熵为 $O(\ln n)$。因此整字熵 $n\ln3$ 至多比低 $n$ 位熵多 $o(n)$，与严格熵缺口矛盾。

事件 $E_n\le n(1/p_*+\varepsilon)$ 的概率趋一，故其支撑至少有 $\exp(n\ln3-o(n))$ 个柱。每柱至少有一项 $4^{-n(1/p_*+\varepsilon)}$。用第 3 节下界并令 $\varepsilon\downarrow0$，得到增长率下界 $\ln3-r\ln4/p_*$，与上界相同。

## 6　中途筛选为何有效

这里需要另一项估计。对二幂 $X$，令 $p_{X,d}(y)=X^{-1}\#\{u\in\mathcal O\cap[X,2X):S^du=y\}$。对任意 $h<\theta<1$ 和 $0<r<1$，若 $d\ge C_\theta\log_2(2X)$，则 (69.23) 给出

$$
\sum_y p_{X,d}(y)^r
\ll_{\theta,r}(1+\log_2 X)^5 X^{\max(0,\theta-r)} .
$$

**计数过程。** [R68 (68.18)](../archive/research/line_b/R68_sparse_growth.md) 先把不超过 $X$ 的奇源在足够晚日期的不同像数界为 $O_\theta(X^\theta)$。证明将快捷奇步比例按一个略低于 $\log_3 2$ 的常数切分，高比例的字由二元熵计数，低比例的字走完 $\lceil\log_2 X\rceil$ 个快捷步后高度降至 $O(X^\lambda)$，$\lambda<1$，可对高度归纳。

为控制每个像分到多少源，§69.11 从 $2X$ 开始试降到二幂 $H\le X$，门槛的对数 $v$ 每次改成 $\max(\log_2 H,\lceil(1-\eta)v\rceil)$，$\eta>0$ 取足够小。每段限 $v$ 个快捷步，总限 $O_\theta(\log X)$。未按时下降迫使奇步比例至少为 $(1-\eta)/\log_2 3-O(1/v)$，由奇偶字计数，坏起点至多 $O_\theta(2^{\theta v})$。按 [R55 (55.3–4)](../archive/research/line_b/R55_boundary_mass.md) 的首落点反算，每个失败点对应的原源至多 $O((1+\log X)^2 X/2^v)$ 个。

因此除 $O_\theta((1+\log X)^4H^{\theta-1})$ 的总质量外，余者按已用奇步数与过门槛后的奇部分类，由 (68.18) 可用 $O_\theta((1+\log X)^2H^\theta)$ 个像覆盖。对各二幂 $H$ 逐层只收新像，凹性给出每层的幂指数 $\theta(1-r)+(\theta-1)r=\theta-r$。求和即得 (69.23)。[R70](collatz-r70-first-hits-and-coalescence.md) 也用此式，那里无需临界点证明。

**将估计用于筛选。** 先看 $x\ge 2^{2j}$ 的保留起点，总权为 $O(4^{-j})$，第 $j$ 日以后至多有 $3^j$ 个不同像。因此费用为 $O((3^{1-r}4^{-r})^j)=o(1)$，这里用 $r>h/2>\ln3/\ln12$。其余各二幂区间取 $h<\theta<\min(1,2r)$，并取 $c_r$ 足够小，保证 (69.23) 可用于 $d=n$。每段费用至多

$$
O_{\theta,r}\!\left((1+\log X)^5 X^{\max(0,\theta-r)-r}\right).
$$

对二幂 $X$ 可和。任何固定有限起点集最终都入表，合流关系也最终稳定。用上述尾界放开起点集，得到 (69.24)。

被筛掉者满足 $S^jx\notin Y_j$，故 $x+1\ge2\cdot2^j$，原权总和仅 $O(2^{-j})$。设这部分单独的合并幂和为 $Q_n$。由单调性和次可加性，$H_n-H_{n\mid j}\le Q_n\le H_n$。在 $h/2<r<r_*$ 时，它有全表的同一正增长率。

## 7　可复算范围与文献边界

在仓库根目录运行

```text
python check.py r69
```

[原始脚本](../archive/code/exact/r69_competition.py) 用有理区间夹住 $r_*$ 和 $3\alpha/2$，另核对 26,252 条入表边、19,530 个字及整数提升、7,499 次首落点和 104 张有限来源表。最后一项用奇源至 511，终日 1 至 13 及全部中间日。[原始记录](../archive/runs/R69_competition.md) 不包含无限表极限的数值证明。

平方矩及逃逸判别已有 [Weaver #176 §5](https://rstation.ai/problems/collatz/papers/176)。偏置几何律、前缀越界与熵维数可对照 [Weaver #135 §1](https://rstation.ai/problems/collatz/papers/135/v1)、[Leen 的稿件标识](https://doi.org/10.5281/zenodo.23268832) 和 [#150 定理 3](https://rstation.ai/problems/collatz/papers/150)。原稿对 Leen 的归属据 #135 转引。这里值得独立核查的新增部分是**同一整数终点合并后的分数幂分界、临界可和性与单次中途筛选**。未据此主张全球首创。

**尚未完成的步骤。** 若能对 $r=19/40,\ j=\lfloor\sqrt n\rfloor$ 的筛后表证明零下极限，就能排除逃逸。该下极限仍未证明，且排除额外周期另需论证。
