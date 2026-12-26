# R50｜平滑正部的真实吸收

2026-12-14（上海）。[R49](R49_signed_depth.md) · [上次全路线深审](../ROUTE_REVIEW_R48.md)

**阅读入口。** 最终主攻式是末节 (50.30)，其必要的跨组比较见 (50.26)。先看 (50.12)–(50.13) 和 (50.24)，再看 R50.7。R50.5 单列未验预印本的条件结论，不影响 L119–123。R50.6 后原接续卡记录实试前的提议，已由 R50.7 修正。

## 文献开工检查

**本轮原目标。** 正奇数图 $S(x)=(3x+1)/2^{\nu_2(3x+1)}$，记 $Q$ 为遇 1 即删除的推前，$A=(I+Q)/2$。用 (49.18) 的有符号真实源 $v_m$，$p_m=(A^m v_m)_+$，$B_m=\|A^m v_m\|_1$。求固定 $\eta>0$、无界的 $m$ 及各自有限的奇步时限 $r_m$，使 $\sum_x p_m(x)1_{\tau_1^S(x)\le r_m}\ge\eta B_m-o(1)$。可自选能够保证首次进入的幂稀疏集合，保留实际入口和入口后时钟。独立检验能否将非周期根的最大 $p_m$ 从 $O(m^{-1/2})$ 压至子列上的 $o(m^{-1/2})$。后者还须另处理额外圈。

**文献对照与开工决定。**

- 直接查询 Collatz uniform absorption hitting fixed barrier、Syracuse harmonic occupation survivor、coalescence lazy transfer peak escape。复取 Weaver [#102 v1](https://rstation.ai/problems/collatz/papers/102) 的逐首落点上界、[#176 v1](https://rstation.ai/problems/collatz/papers/176) 的加权占据与固定点迹、[#215 v1](https://rstation.ai/problems/collatz/papers/215) 的截顶树及指定模式。[R49 的原件与检索](R49_signed_depth.md) 已把普通源和同根真实入流分开。上述结果的样本或时钟没有直接给 $p_m$ 的真实命中份额。
- 去掉 Collatz 关键词查 approximate invariant measures killed semigroup、induced map absorption、Foster Lyapunov drift time to hit a set。[Markov 链分类与漂移](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/criteria-for-classifying-general-markov-chains/E703260726E0E78B1615B608D964C8A4) 只作比较。这里遇 1 删除，正质量可能走向无穷，也可能分布在额外圈。不能预设不可约、平稳概率、紧性或一致负漂移。
- 近期 AI／Lean 查 2026 December Collatz Lean fixed barrier Valbuena、rStation 12 月 14 日新稿。复取 [Valbuena 对照表 16、19、22、25、31](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)。第 31 项的逆路径速度有指定的逆树概率律，不能用为正向漂移。第 16、19、22 项按工作区原条件继续采用。[12 月的自然密度一工作](https://mathdiscoveries.org/results/ouroboros-natural-density) 的目标为几乎有界。上轮取得的 #353 仍按平台先例处理。更晚编号和讨论另作补查，未取到的原件不用于下文，暂不作原创性断言。
- **准备就绪。** 先用 R49 的已证相邻层传输和有符号误差定理。特别重视非周期根、额外圈和可保证首入三者的区别。

## 定向补查 01｜重开 R48 判据和 R49 的入口后时钟

直接同题新稿触发[全路线深审](../ROUTE_REVIEW_R50.md)。先将问题具体化。固定 $K,\delta>0$，问所有 $\#(B\cap[1,Y])\le KY^{1-\delta}$ 的奇数集合上，关联两臂的不同首次标签质量乘 $\sqrt k$ 后能否在总变差下由独立的两个 $\nu_B$ 描述，允许随 $k$ 改换集合及其后验判据。另问是否存在有确定性短首达、短返回的稀疏截面，使 R49 平滑表能在全图按给定误差由非负首入律代替，并量化截面必须承担的长期访问。

- Lean Assurance Lab [#355 v1，C1357–1358](https://rstation.ai/problems/collatz/papers/355/v1) 的开头定理已给每个**固定、在充分大数处不变**的二元标记、有自然密度时的永久有向失配渐近。文内指出没有跨标记速度。对照 [H. Shoukat 12 月 12 日原文 Thm 3 与 Lemma 4](https://github.com/placeparks/lean-proofs/blob/main/Climb/Pointwise.typ#L58-L95)、[联合提举 #48](https://rstation.ai/problems/collatz/papers/48) 和 [#124 v1 Thm 1](https://rstation.ai/problems/collatz/papers/124/v1)。晚截止替换已有，普通奇偶对同步已有，提举仅处理一臂。上述未验预印本按条件使用。核查 #354–359 和 [post 169](https://rstation.ai/r/collatz/posts/169)、[post 19 新讨论](https://rstation.ai/r/collatz/posts/19)，具体区别见本轮来源表。
- 直接查 Collatz finite descent record recurrence, ballot, sparse set first-hit, affine synchronization。特别是 Weaver [post 96 及所附修订说明](https://rstation.ai/r/collatz/posts/96) 已有双向约束、正频稀疏集，另有借 #28 越过临界熵指数的计数。早期 [R17](../../reports/MATH_R17_sparse_entrance_v1.md) 已有保证命中的入口。此处不争稀疏指数，只取一个无需上述预印本，能控制实际返回倍率和传输误差的版本。
- 去掉 Collatz 关键词查 Pliss lemma positive frequency、[有限方差投票问题](https://arxiv.org/abs/0802.2491)、[停时、势与访问](https://web.math.wisc.edu/~roch/mdp/roch-mdp-full.pdf)、[稀事件与命中位置](https://www.numdam.org/item/10.5802/ahl.154.pdf) 和 total variation convergence joint laws。通用停时或弱收敛不提供两个算术相关起点的低点前条件概率。新查 AI／Lean 的 Syracuse joint mixing modulo uniform lifts、Collatz sparse set stopping bound、[Shaik 仓库](https://github.com/shaikidris/FirstPassageLinearTransport) 及上列各平台原稿，未据此认定目标已形式化。以上只记录本次检索边界。
- **准备就绪。** 先走 R49 真实传输，再对 #355 固定标签的限制做定向转换。区分全图有符号、非负概率及条件结论。

## 定向补查 02｜以未来最低点确定真实入口

问是否可以让 $J(x)\le x$，入集前不迟于 $O(\log x)$ 奇步，相邻两次所选点的增长和间隔满足同一精确不等式。查 Collatz discounted running minimum, tilted future minima 及 [Tao 的最低点问题](https://arxiv.org/abs/1909.03562)，去掉 Collatz 查 [pathwise optimal stopping](https://business.columbia.edu/sites/default/files-efs/pubfiles/25474/Moallemi_pathwise.pdf)，并查 [CET](https://github.com/shaikidris/CET) 与 Lean local minima。相关最低点、稀疏纪录和下降结论分别见前两次检查。本文只需确定性有限极小和初等二进计数。**准备就绪。**

## R50.1 能逐次控制真实返回的稀疏集（L119）

全篇奇步用 $S$，快捷步用 $T$。所有对数在标有 2 的地方以 2 为底，$\log$ 为自然对数。取
$$
\alpha=\log_2 3,\qquad 0<\lambda<2-\alpha,\qquad
 D_\lambda(x)=\min_{j\ge0}\{\log_2 S^j x+\lambda j\},\qquad
 B_\lambda=\{x\text{ 正奇}:D_\lambda(x)=\log_2 x\}.                 \tag{50.1}
$$
用最早的极小日期 $t_\lambda(x)$。可固定有理 $\lambda$，如 $1/4$，以整数幂比较。取到最小值只须读至 $\lfloor\log_2 x/\lambda\rfloor$。任何较早日期都能从最小处见证自己不属于 $B_\lambda$，达到最小值时从该处看未来已不可能更低。故这**正是首入日期**，$J_\lambda(x)=S^{t_\lambda(x)}x\le x2^{-\lambda t_\lambda(x)}$。同样，若 $b\in B_\lambda$，首次正返回所需奇步 $r=1+t_\lambda(Sb)$，则
$$
b\,2^{-\lambda r}\le R_\lambda b
     \le \tfrac{3b+1}{2}\,2^{-\lambda(r-1)}.                         \tag{50.2}
$$
左端用 $b$ 本身的定义，右端从 $Sb$ 重新开始。两次之间的中间高度不声称也在这条带内。特别地，以 $b>1$ 为起点若 $r>1+\log_2(5/3)/\lambda$ 就必下降。每一步均可由实际奇轨生成，包含 1 的自返。

**统一稀疏性。** 固定 $\lambda_0<2-\alpha$。取 $\alpha+\lambda_0<\beta<2$，则所有 $0<\lambda\le\lambda_0$ 都有
$$
\#(B_\lambda\cap[1,Y])\ll_{\lambda_0,\beta}Y^{H_2(1/\beta)},        \tag{50.3}
$$
$H_2$ 为二元熵。确实 $B_\lambda\subset B_{\lambda_0}$。在 $[2^k,2^{k+1})$ 取 $l=\lfloor k/\beta\rfloor$。沿 $B_{\lambda_0}$ 的点出发，前 $l$ 个奇步起点 $x_i\ge2^{k-\lambda_0 l}$，故总赋值
$$
E_l=l\alpha+\log_2(x/x_l)+
       \sum_{i<l}\log_2(1+1/(3x_i))\le(\alpha+\lambda_0)l+o(1)<\beta l .
$$
前 $k$ 个快捷输入至少有 $l$ 个奇数。全壳的快捷奇偶字逐一遍历，由每加一位可翻转下一个奇偶性即得。二项尾给 (50.3)，取整只改常数。这里未使用外部更尖锐的纪录集计数。

**精确收费。** 记 $L=\log_2(5/3)$，令
$$
F_\lambda(x)=\lambda+D_\lambda(Sx)-D_\lambda(x).
$$
由 $D_\lambda(x)=\min(\log_2x,\lambda+D_\lambda(Sx))$ 及 $Sx/x\le5/3$（$x>1$），
$$
0\le F_\lambda\le(\lambda+L)1_{B_\lambda},\qquad
 \sum_{i<N}F_\lambda(S^ix)=\lambda N+D_\lambda(S^Nx)-D_\lambda(x). \tag{50.4}
$$
在 $B_\lambda$ 中 $F_\lambda(b)=\lambda r+\log_2(R_\lambda b/b)$。每条轨道在 $N$ 奇步内至少访问 $(\lambda N-\log_2 x)/(\lambda+L)$ 次。逃逸时去掉有限个小点可将下极限中的 $L$ 降到 $\log_2(3/2)$。令 $\lambda$ 从下趋于 $2-\alpha$ 可将这族集合的下界逼近 $2-\alpha$，集合也在随之变大。

**可用的尾。** 令 $\nu_\lambda$ 为全部奇源首入点的自然概率律，如 (49.23)。任何源若先见到 $\le H$ 的奇点且此前没有进 $B_{\lambda_0}$，则以后首入 $B_\lambda$ 必不超过 $H$。由 [L100](R46_late_exit_high_minima.md) 得
$$
\sup_{0<\lambda\le\lambda_0}\nu_\lambda((H,\infty))\ll H^{-c},
 \qquad \sup_{\lambda\le\lambda_0}\int(\log(2b))^a\,d\nu_\lambda(b)<\infty
 \quad(a>0).                                                       \tag{50.5}
$$
任意给定的 $\lambda$ 也可把它本身选作 $\lambda_0$。这些是**第一次**的尾，没有将此尾沿返回反复套用。

## R50.2 同一非负首入律近似所有真实占据表（L120）

固定 $0<\lambda_0<2-\alpha$，全篇只取**同一张** $\nu=\nu_{\lambda_0}$。沿用 R49 的 $P$ 为 $S$ 的推前，$\kappa=\log(4/3)/2$，
$U_n(a)=\sum_{S^nx=a,\ x\ {\rm odd}}1/x$，$X_n=2\cdot3^n$，
$g_n=1_{a<X_n}(U_n-U_{n-1})$ 对 $n\ge1$，$g_0=0$。
对任意 $K,\delta>0$，所有计数至 $Y$ 不超过 $KY^{1-\delta}$ 的奇数集合 $E$，有
$$
\boxed{\ \left\|\,1_E U_N-
      \kappa\,1_E\sum_{j=0}^N P^j\nu\,\right\|_1\ll_{K,\delta,\lambda_0}1 .\ } \tag{50.6}
$$
允许每个 $N$ 另选 $E$，也允许同时取其中所有标签的绝对误差。左边按**同一个准确深度** $N$ 取样，右边从首次进 $B_{\lambda_0}$ 的点起沿真实后轨数访问次数。右边不重置任何入口，返回间不假设独立性。

**第一步，快速首入。** 置 $C=B_{\lambda_0}\cup E$，对所有这类 $C$ 有
$$
\sum_{n>N}\|\Delta h_n^C\|_1+
 \|h_N^C-\kappa\nu_C\|_1\ll_{A,K,\delta,\lambda_0}(1+N)^{-A}
 \quad(A>0).                                                       \tag{50.7}
$$
这里 $h_n^C$ 为 (49.23) 的首次命中源倒数和。说明 (49.26) 的升级。按 R49.7 的时空分解，$\Delta h$ 来自 $(s,x)$ 上 $f_s=g_s-Pg_{s-1}$ 在首入时的读数，以及 $e_s|_C$ 当日与下次返回这两笔相反读数。前者支撑 $x<X_s$，因为 $Sx\le 2x$。后者 $e_0=1/x,\ e_s=1_{x\ge X_s}(U_s-U_{s-1})$ 在 $C$ 上的总量尾由 (49.14) 控制。二者从日期 $s\le cN$、高度 $x<2^{cN}$ 发出的读数全在 $N$ 内完成，取 $c>0$ 充分小即可，因为首达至多 $\log_2 x/\lambda_0$，正返回至多 $1+\log_2(2x)/\lambda_0$。

具体划分可先取足够小的 $c$ 限制高度，再取更小 $c'$ 限制日期 $s\le c'N$。其余日期由 (49.3)、(49.14) 得任意幂尾。早期高点没有 $f_s$，而 $\sum_{x\in C,\ x\ge 2^{cN}}|e_s(x)|\ll 2^s 2^{-cN\delta'}$，由 (49.2) 及 (50.3)，其中 $\delta'=\min(\delta,1-H_2(1/\beta))>0$。取 $c'<c\delta'/2$ 且 $c'\log_2 3<c$ 即可。故总变差尾满足所述界，极限识别沿用 L116。这不对普通前缀的经验比例宣称同样的速度。

**第二步，首访分解。** 以 $J_C$ 记首入。逐源分解，严格有
$$
1_E U_N=1_E\sum_{j=0}^N P^j h_{N-j}^C .
$$
(50.7) 在日期上求和，换成 $\kappa\nu_C$ 的总误差 $O(1)$。对 $y=J_C(x)$，先进入 $C$ 再进 $B_{\lambda_0}$ 恰好给原来的 $J_{\lambda_0}(x)$。故 $(J_{\lambda_0})_*\nu_C=\nu$。这里可在普通源上先作同一确定性推前，再由首入分布紧性取极限。紧性也可直接证。若在进 $C$ 前先见到 $\le H$ 的奇点 $z$，从该点至进入 $C$ 不迟于 $\log_2 H/\lambda_0$，故首入高度至多 $H^{1+1/\lambda_0}$。其余源由 L100 对 $C$ 的上界控制，先入时恰为低点的也满足高度界。因此 $\nu_C$ 一致有幂尾。把每个 $y$ 的 $N+1$ 点轨道段向前平移 $t_{\lambda_0}(y)$ 个日期，两端所删所添的总质量至多 $2t_{\lambda_0}(y)$。由幂尾其期望一致有界，证明 (50.6)。

**第三步，全图的更强形式。** 不加稀疏截断时应改用 $g_n$。有
$$
\sup_{N\ge0}\left\|\sum_{n=0}^N(g_n-\kappa P^n\nu)\right\|_1<\infty,
 \quad
 \|w_m-\kappa A^m Q^m\nu'\|_1+
 \|p_m-\kappa A^m Q^m\nu'\|_1\ll_{\lambda_0}m^{-1/2},               \tag{50.8}
$$
其中 $\nu'=1_{x>1}\nu$，$Q$ 在 1 删去，$A=(I+Q)/2$，
$w_m=A^m1_{x>1}g_m,\ p_m=(w_m)_+$。这给 R49 末尾仅定性趋零的负部一个速度。正部逼近中的起点是**真实且固定的概率分布**删去 1 后的部分。没有假定它有有限的到 1 时间矩。

证明第一式。由 $g_n=\sum_{s\le n}P^{n-s} f_s$，$\pi=\sum_{s\ge1}f_s$，把每个 $f_s$ 移回日期零，累积和的差至多 $\sum s\|f_s\|_1<\infty$。再把每个 $x$ 上的 $\pi(x)$ 移到其首入 $J_{\lambda_0}(x)$，代价至多 $2\sum_x|\pi(x)|t_{\lambda_0}(x)<\infty$，因为 $f_s$ 的支撑高度对数为 $O(s)$。最后用 (49.24)，须处理的差是 $K_0|_{B_{\lambda_0}}$ 与其正返回推前之差。累计代价至多 $2\sum_{b\in B_{\lambda_0}}K_0(b)r(b)<\infty$，由 (49.14) 按 $X_s$ 分壳及 $r(b)\ll1+\log b$。这一步也解释了为什么不能把 $U_N$ 的全图总和直接拿来用。

第二式逐笔作相同操作。对二项时钟 $Z_m\sim{\rm Bin}(m,1/2)$，相隔 $l$ 个整数的两个平移律的 $\ell^1$ 差至多 $2|l|\max_j\Pr(Z_m=j)\ll |l|/\sqrt m$，由单峰性和三角不等式。对每笔 $s\le m$ 先比较 $m-s+Z_m$ 和 $m+Z_m$，其余尾按 (49.3) 丢弃。再按首入和返回时差做上面两次比较。最后限制到 $x>1$ 即得第一项，因 1 在奇图上吸收。取正部不扩大与非负表的差。

**两个不同的误差。** (50.8) 还给出 $B_m=\kappa\Pr_{b\sim\nu,Z_m}(\tau_1^S(b)>m+Z_m)+O(m^{-1/2})$。未控制这里的真实晚到尾。另由 (50.6) 取 $E=\{1\}$ 并按轨道数日期，
$$
\left|U_N(1)-\kappa\mathbb E_\nu (N+1-\tau_1^S)_+\right|\ll1 .     \tag{50.9}
$$
无穷首达时间对正部贡献为零。

## 定向补查 03｜由稀疏正和换到固定的二进周期测试

需要一个有界且与深度无关的测试，对均匀奇数均值为零，在 1 处为零，在任意漏 1 后轨上平均严格为正。再问这种测试在 $\rho_N(a)/a$ 与 $U_N(a)$ 上是否保留正斜率。直接查 ternary harmonic moments, periodic test, modulo 8, additive twist，重读 [Weaver #176 v1 Thm 1 (1)–(3)](https://rstation.ai/problems/collatz/papers/176/v1) 及 [post 93](https://rstation.ai/r/collatz/posts/93)。Weaver 已把**减去均匀项的总倒数矩**与每一固定指数高度下的逃逸占据相接。故本轮不将总矩诊断列为新结果。这里另取固定的低位函数，保留无折扣版以同时侦测额外圈。比对 [Valbuena 两坐标项目](https://github.com/x1xhlol/collatz-two-coordinate-obstruction)、[R24](../scratch/R24_correction_product_candidate.md) 与 R48–R49。检索 AI／Lean 的 endpoint reciprocal trace、2-adic observable、Syracuse canonical occupation，工作区内搜索“模 8”“periodic test”。跨域查 [Kac 访问公式](https://www.stat.berkeley.edu/~pitman/kac.pdf)、[指数和与等分布](https://www.math.columbia.edu/~mhaseliu/Docs/ESE.pdf) 及周期权调和和。没有将正整数轨道视为平稳概率样本，未发现可直接给所需次线性上界的结果。**准备就绪。**

## R50.3 正和判据与一个只有四项的测试（L121）

**先看稀疏正和。** 固定 $0<\lambda\le\lambda_0$，令 $E=B_\lambda\setminus\{1\}$，
$G$ 为到 1 的分量，$d=d(G)$，$d_\infty$ 为逃逸分量总密度。由 (50.4)、(50.6)，
$$
\frac{\lambda\kappa}{\lambda+L}(1-d)
 \le\liminf_N\frac{\sum_E U_N}{N}
 \le\limsup_N\frac{\sum_E U_N}{N}\le\kappa(1-d).                    \tag{50.10}
$$
对 $\nu$ 抽到的漏 1 起点，直接用 (50.4)，对到 1 者只访问有限次。首入保分量，故 $\nu(G)=d$。同一论证给更强的有限式
$$
\sum_E F_\lambda(b) U_N(b)\ge\kappa\lambda(N+1)(1-d)-O(1),
$$
常数可统一于 $0<\lambda\le\lambda_0$，因为 (50.6) 的入口始终固定，(50.5) 可积。不声称 $\lambda\to0$ 时仍有固定线性下界。另有精确的补时公式
$$
\sum_{b\in E}\ \sum_{0\le j<r(b),\ j\le N}U_{N-j}(b)
   =\sum_{n=0}^N\|h_n^{B_\lambda}\|_1-U_N(1)
   =\kappa(N+1)-U_N(1)+O_\lambda(1).                              \tag{50.11}
$$
逐源取截至 $N$ 的最后一次访问即得，1 的返回时间为 1。故补时后除以 $N$ 的极限恰为 $\kappa(1-d)$。

**低位测试。** 对正奇数只读三位
$$
\psi(a)=
 \begin{cases}
 0 &a\equiv1\pmod 8,\\
 1 &a\equiv3,7\pmod 8,\\
 -2&a\equiv5\pmod 8 .
 \end{cases}
 \quad
 M_N^V=\sum_{a<X_N,\ a\ {\rm odd}}\psi(a)V_N(a),
 \qquad V=U,H .                                                     \tag{50.12}
$$
这里 $H_N(a)=\rho_N(a)/a$ 为 R48 (48.1) 的三进密度除以奇代表，
$H_N(a)=\sum_{S^Nx=a}w_N(x)/x$，$w_j(x)=\prod_{i<j}3S^ix/(3S^ix+1)$。
令 $\sigma=(5-3\log_2(22/7))/2>0$，$\sigma_\infty=(5-3\alpha)/2>0$。有
$$
\boxed{\quad
 \sigma\kappa(1-d)\le\liminf_N M_N^U/N\le\limsup_N M_N^U/N\le\kappa(1-d),
 \qquad
 c_*\sigma_\infty\kappa d_\infty
 \le\liminf_N M_N^H/N\le\limsup_N M_N^H/N\le\kappa d_\infty .
 \quad}                                                            \tag{50.13}
$$
这里 $c_*>0$ 为 R39.1 的简单轨乘积统一下界。结合工作区已采用的正密度输入，前者下极限为零等价于 G001，后者等价于无逃逸。额外周期不能从后者排除。

**证明一，逐轨不等式。** 写 $e(a)=\nu_2(3a+1)$。逐类有
$$
\psi(a)\ \ge\ (5-3e(a))/2 .
$$
$e=1,2,\ge3$ 分别对应上表的 $1,0,-2$。漏 1 的轨道至少为 7，因为 $3\to5\to1$。故
$$
\sum_{i<n} e(S^i x)
 =\log_2 x-\log_2 S^n x+\sum_{i<n}\log_2(3+1/S^i x)
 \le \log_2 x+n\log_2(22/7).
$$
由 $(22/7)^3<32$ 得到严格正下界。逃逸时对数项的平均趋于 $\alpha$，得到更好的下界 $\sigma_\infty$。实际到 1 后贡献恒为零。

**证明二，消掉大背景。** 对 $V=U,H$ 令 $g_n^V=1_{a<X_n}\Delta V_n$，
$K_V(a)=V_{r_0(a)}(a)$，$r_0(a)=\max(\{0\}\cup\{j\ge1:X_j\le a\})$。逐点望远镜给
$$
M_N^V=\sum_{n=1}^N\langle\psi,g_n^V\rangle+
        \sum_{a<X_N}\psi(a)K_V(a)
      =\sum_{n=1}^N\langle\psi,g_n^V\rangle+O(1).                    \tag{50.14}
$$
最后的常数需要证明。分壳 $X_j\le a<X_{j+1}$，另计 $a=1$。由 (49.2)，无权改为带权每壳误差 $O((2/3)^j)$。带权为 $\rho_j(a)/a$，将 $\rho_j$ 换成 $\rho_{\lfloor j/2\rfloor}$，由 GGM 的 (4.4) 如 R49.2、R49.4，每壳绝对误差 $O_A(j^{-A})$。因 $8$ 与 $3^l$ 互素，奇点上的 $\psi(a)\rho_l(a)$ 在每个长 $8\cdot3^l$ 的整周期和为零，任意不完整段的绝对和至多 $8\cdot3^l$。对 $1/a$ 分部求和给 $O(3^{l-j})$。取 $l=\lfloor j/2\rfloor$ 即可求和。此处只在尺度与模数同阶的各自初始壳作低精度替换，**没有**在 $a\ll 3^N$ 的深层使用该替换。对幂稀疏集的指示函数，(50.14) 同样成立，由 (49.14) 即得。

**证明三，两个时间权。** 对 $U$，(50.8) 将右端换成 $\kappa\sum_{n=0}^N\int\psi(S^n x)\,d\nu(x)+O(1)$。逐轨应用证明一和有界收敛的不等式形式即得。

对 $H$，用 (49.4) 的 $f_s^H$。对每个逃逸分量 $D$ 固定代表 $x_D$，定义
$$
b_D=\sum_{s\ge1,\ x\in D}f_s^H(x)w_\infty(x).
$$
对任意固定有界测试 $\varphi$，
$$
\frac1N\sum_{n=1}^N\langle\varphi,g_n^H\rangle
 =\sum_{D\ \mathrm{逃逸}} b_D\,\frac1N\sum_{j<N}\varphi(S^jx_D)+o(1). \tag{50.15}
$$
每笔先移动其固定日期，再用 $w_j(x)\to w_\infty(x)$ 的 Cesàro 形式。最终周期者权趋零。逃逸者在共尾以后仅有固定日期差，平均误差趋零。由 $\sum_s\|f_s^H\|_1<\infty$ 放开有限截断。没有假设代表的时间均值存在。

为排除 $b_D$ 的符号问题，取测试为单个代表的完整正向奇轨指示。它按 R39.1 幂稀疏。(50.14) 的稀疏版和 (50.15) 说明其 $H_N$ 截断总量除以 $N$ 趋于 $b_D$。同一集合的 $U_N$ 截断总量除以 $N$ 由 (50.8) 趋于 $\kappa d(D)$。所有命中它的前段无重复，逐源有 $c_*U_N\le H_N\le U_N$ 在此集合成立。因此 $c_*\kappa d(D)\le b_D\le\kappa d(D)$。取 $\varphi=\psi$ 完成 (50.13)。同理将 (50.10) 的 $U_N$ 换成 $H_N$ 时，上下界中的 $1-d$ 分别换为 $d_\infty$ 与 $c_*d_\infty$（上界无 $c_*$），尾部由 (49.14) 消去。

## R50.4 实攻固定低位界

**先确定需要处理的整数。** 给定 $N$ 个正赋值组成的词 $\mathbf e$，总和 $s$。以 $x_{\mathbf e}$ 记该词的唯一最小正奇源，$a_{\mathbf e}=S^N x_{\mathbf e}$。全部允许源按间距 $2^{s+1}$ 排列，终点按间距 $2\cdot3^N$ 排列。反向每次只要整除，$(2^e a-1)/3$ 就是正奇数。故 $a_{\mathbf e}$ 必为首周期代表，否则向下减一个终点周期仍能合法反解，违背源最小。于是恰有
$$
M_N^U=\sum_{\mathbf e}\frac{\psi(a_{\mathbf e})}{x_{\mathbf e}},
 \qquad M_N^H=\sum_{\mathbf e}
       \frac{3^N 2^{-s}}{a_{\mathbf e}}\,\psi(a_{\mathbf e}).          \tag{50.16}
$$
可同时限 $s\le12N$，绝对误差至多 $2[12(2/3)^{12}]^N$。确实 $a_{\mathbf e}\le4^N2^{-s}x_{\mathbf e}$，几何赋值单字母的 $(3/2)^e$ 矩为 3。由此得到**无需判定任何根是否最终到 1 的有限有理式**。要证 G001，只须证明第一和沿无界子列至多 $o(N)$。这里的计数不把同一源的多个日期累加。

**换到普通高度。** 设 $B=B_{\lambda_0}$。从所有奇源中只保留截至 $N$ 已经进过 $B$ 的源，以 $1/x$ 推到 $S^Nx$ 得 $W_N$。首入分解和 (50.7) 给
$$
W_N=\sum_{j=0}^NP^jh_{N-j}^B,\quad
 \left\|W_N-\kappa\sum_{j=0}^NP^j\nu\right\|_1=O(1),\quad
 \|W_N-1_{a<X_N}(U_N-K_0)\|_1=O(1).                                \tag{50.17}
$$
最后一步用 (50.8) 和逐点望远镜。特别是 $1_{a<X_N}(U_N-K_0)$ 的负部总量一致有界。再记 $Y_N=(4/3)^N$，有
$$
\left\|W_N-\sum_{\substack{x\le Y_N\\x\ {\rm odd}}}
          x^{-1}\delta_{S^Nx}\right\|_1=o(N).                       \tag{50.18}
$$
两张源表各有总量 $\kappa N+O(1)$。在 $e^{\epsilon N}<x\le Y_N e^{-\epsilon N}$ 的调和窗中，R49.7 的成功子事件时钟论证用于保证首入的 $B$，奇步首达为 $\log x/\log(4/3)+o_{\Pr}(\log x)$。可先对固定首入点作此论证，再用首入律紧性去掉标签。故该窗中缺失的源倒数和 $o(N)$。两端所删质量 $O(\epsilon N+1)$，再令 $\epsilon\downarrow0$。相同总量也控制另一侧的漏项。此式未声称 $O(1)$ 的确定高度截断误差。

(50.14)、(50.17)–(50.18) 给 $M_N^U=\sum_{x\le Y_N,\ x\ {\rm odd}}\psi(S^N x)/x+o(N)$。这个位置恰在常规下降时钟附近及其后方。若把 $x$ 改为遍历完整二进周期，真实低起点只占极小部分，所需的倒数权偏差无法由整周期低位公平性推出。

**再试只用三进混合，确切失败。** 即使把线性背景换成均值为零的固定 $\psi$，[R25 P2505](R25_correction_product_checkpoints.md) 的模型仍会伪造线性信号。固定任意粗深 $m\ge1$，取 $u\in\{1,3\}$ 使 $3^m u\equiv1\bmod4$，置
$$
v_j=1+2\cdot3^m(4j+u),\quad C=\{z=1\bmod 3^m\},\quad
 F=\rho_m+\epsilon\sum_{j\ge J} v_j
        (1_{z=v_j\bmod3^j}-3^{m-j}1_C).
$$
取 $J>m$ 使 $v_j<3^j$，再取足够小的 $\epsilon>0$。$F$ 非负、单位支持、均值 1，投到深度 $m$ 正好是原表。每个固定有限 $L^p$ 的层尾为 $O_{m,p}(N3^{-N/p})$，由逐项范数相加得。因 $v_j\equiv3\bmod8$，所有首个尖点均有 $\psi(v_j)=1$。对 $j\le N$，每个正柱在首周期 $a<X_N$ 给出 $\epsilon$ 的主项，其余代表 $v_j+2l3^j$ 的 $\psi$ 每四项和零，调和加权余项 $O(\epsilon v_j3^{-j})$。粗项与负项同样按整周期抵消后共 $O_m(1)$。对 $j>N$，投到深度 $N$ 后正柱系数再乘 $3^{N-j}$，在 $v_j<X_N$ 时主项总贡献 $O(1)$，其余 $j\gg_m3^N$ 的贡献按几何尾可忽略。每个固定奇点的读数也收敛，因为大 $N$ 时迟到柱若要落在该点需 $v_j\gg3^N$。故
$$
\sum_{a<X_N,\ a\ {\rm odd}}\frac{\psi(a)}a
      \mathbb E(F\mid z\bmod3^N)(a)=\epsilon N+O_m(1).              \tag{50.19}
$$
这是针对**证明方法**的反例。该模型没有真实的 $H_{n+1}=P(\eta H_n)$，$\eta(a)=3a/(3a+1)$，更没有 (50.16) 的同时最小源。它也不反驳对真表使用额外关系的分析。下次若试三进傅里叶展开，需要在产生低位偏差的同一批柱上使用真实递推，不能只套字符衰减或每个有限 $L^p$ 的投影尾。

## R50.5 两条相关起点的低点与入口后分布（条件线）

这一节用未经项目验收的外部稿。前面各节不依赖本节。快捷钟用 $\tau^T$，$t$ 在 $I_k=(2^k,2^{k+1}]$ 上均匀。设
$$
c_{\rm pair}=\sqrt{2(2-\alpha)/\pi}\,H(1,-1)>0.
$$
这里 $H(h,c)$ 为 [#355 v1 C1358](https://rstation.ai/problems/collatz/papers/355/v1) 的容量。它与带权表 $H_N$ 无关。Haar 下 $x,3x-1$ 两臂各自的累计奇数数期望相同，取绝对值期望前的有符号差加初始高度 1，故由凸性 $H(1,-1)\ge1$。

**R48.7 的损失量。** $u_k=\Pr(\tau^T_1(t)\le5k,\ \tau^T_1(2t-1)>5(k+1))$。用 [Shoukat Thm 3](https://github.com/placeparks/lean-proofs/blob/main/Climb/Pointwise.typ#L58-L67) 的两个输入及 #355，因为 $5>1/(1-\alpha/2)$，$T(2t-1)=3t-1$，
$$
\sqrt k\,u_k\longrightarrow c_{\rm pair}d(1-d),
 \qquad K^{-1/2}\sum_{k<K}u_k\longrightarrow2c_{\rm pair}d(1-d).     \tag{50.20}
$$
端点相差一个整数的代价 $O(\sqrt k\,2^{-k})$。这是两项外部结果的直接合取。无需先排除 (48.11) 的所有近共振。晚期限误差不保证可和，仍然缺失方向相反的真实上界。

**从固定二元标记到任意幂稀疏首入对。** 另用 [#124 v1 Thm 1](https://rstation.ai/problems/collatz/papers/124/v1) 和 [#48 v2 Thm 6 (62),(65)–(66)](https://rstation.ai/problems/collatz/papers/48)。对任意奇点集 $B$ 满足 (50.6) 的计数约束，首入 $J_B$ 先剥去初始偶因子，永不进入记为 $\partial$，$\bar\nu_B$ 补足此标记成为概率律。令
$$
Y_1=J_B(2t),\qquad Y_2=J_B(2t-1).
$$
对有序对分布 $\mathcal L$，$\operatorname{Sym}\mathcal L$ 与其换序分布各取一半，${\rm off}$ 表示仅保留不同标签，**不重新归一化**。则
$$
\boxed{\ 
 \sup_B\left\|\sqrt k\,{\rm off}\operatorname{Sym}{\cal L}(Y_1,Y_2)
   -c_{\rm pair}\,{\rm off}(\bar\nu_B\otimes\bar\nu_B)\right\|_1\to0 .
 \ }                                                              \tag{50.21}
$$
上确界按固定 $K,\delta$ 作。允许标签依赖于 $k$，允许再取任意共同的入口后判别。这里没有从二元切割擅自推出多色有向边的反对称部分。

**第一步，有限低点。** 取 $L_H$ 为首次遇到的 $\le H$ 奇点或 $\partial$。该有限标记的任意二分在 $H$ 以上严格 $T$ 不变，有自然密度（R49.7）。记其律 $\mu_H$。对每个二分应用 #355，标记 $i,j$ 之间的无向割由单点 $i$、单点 $j$ 两个割之和减去并集的割再除以 2 得到。因此固定 $H$ 有 (50.21) 对 $L_H$ 的有限维版本。把同一个函数分别作用到两坐标，再删对角，误差不增。特别适用于 $b\mapsto J_B(b)$，约定 $\partial\mapsto\partial$。这一步对任意 $B$ 一致。

**第二步，为什么普通尾界不能直接乘 $\sqrt k$。** 用 $D_H^B$ 表示在首见 $\le H$ 奇点以前进 $B$，或根本不见该低点。由 L100 在普通整段的概率 $\ll H^{-c}$，奇偶源和固定比例窗口也适用。单用它，乘 $\sqrt k$ 后误差可能变大。为此先在快捷日期 $r=\lfloor\epsilon k\rfloor$ 截断，$\epsilon>0$ 为稍后固定的小常数。记 $\mathcal S_r$ 为 $2t-1,2t$ 在此日期尚未同值且同累计奇数数地合流，即两条件未同时成立。由 #124 的 $D=2$ 版，限制较小者奇只损失因子 2，
$\Pr(\mathcal S_r)\ll r^{-1/2}$。该事由 $t\bmod 2^{r-1}$ 决定，因为计数相同时两斜率相同。两臂至 $r$ 的高度均指数大于低点。此前任一臂曾进 $B$ 的无条件代价为 $O(2^{-c'k})$，由 L100 取指数高门槛，例如 $2^{k/3}$。在其余已合流的情形，真实对和有限低点推前对均在对角线上。

**第三步，在保留前缀下恢复一臂的尾界。** 每个前缀格内，任一臂在日期 $r$ 恰为步距 $3^p$ 的等差列，$p\le r$ 为该臂累计奇数数。其窗口是 $I_z$，$z=k+1-r+\alpha p$，端点误差 $O((3/2)^r+1)$，相对总变差指数小。需要的是**保留整段后轨测试**的一臂估计。具体用法如下。

在此窗口的一条 $3^p$ 剩余类内，先剥去 $a$ 个二因子，舍掉 $a>C\log_2 k$ 的质量 $O(k^{-3})$，其余 $a$ 的概率与普通窗口相差指数小。给定 $a$，令 $N'=\lfloor(z-a)/10\rfloor$，再走 $N'$ 奇步。保留总赋值 $s\in[1.9N',2.1N']$。更外侧概率指数小，直接计保留各词的类数并用几何和集中即可。确切地，对每词在输入奇数间取模 $2^{s+1}3^p$ 的一类，权 $2^{-s}$ 乘以 $1+O(2^{s+1}3^p/2^{z-a})$。输出奇数构成步距 $2\cdot3^{N'+p}$ 的列，区间是原区间乘 $3^{N'}2^{-s}$ 再加实偏移 $\beta_{N'}\le(3/2)^{N'}$。抹掉区间平移和端点取整的误差指数小，列的剩余类仍保留。给定输入类 $w\bmod3^p$，输出三进坐标为
$$
\beta_{N'}+3^{N'}2^{-s}w \pmod{3^{N'+p}} .
$$
取 $\epsilon$ 足够小，使 $p\le\delta_3N'$ 且 $p\le N'/100$。#48 的联合提举将 $(s,\beta_{N'})$ 在模 $3^{N'}$ 以上改为均匀提升，总绝对误差 $O(k^{-3})$。平移只置换提升，每个保留列上的任意 $[0,1]$ 终点测试都可用。于是输出整数律与不限制三进类的同一实验相差 $O(k^{-3})$。这是 Shoukat Lemma 4 的终点用法，未要求对每个罕见 $s$ 的条件相对误差。另见 [#179 附录 A](https://rstation.ai/problems/collatz/papers/179) 的整段未来耦合先例。

保留的混合前段连同 $r$ 步始终在 $2^{k/3}$ 以上。在**原始整臂**上由 L100 无条件删去这期间进 $B$ 的事件，总代价仍指数小。在不限制三进类的比较实验中，上述高段若结束后有 $D_H^B$，则从比较实验的开头已有 $D_H^B$，因为低点尚未出现。故可用 L100 得 $O(H^{-c})$。对每个保留下来的前缀用这一个边际界，再乘前缀生存概率，得到对两臂分别成立的
$$
\Pr(\mathcal S_r,\ D_H^B\text{ 在该臂发生})
   \ll \Pr(\mathcal S_r)(H^{-c}+k^{-3})+O(2^{-c'k}),                 \tag{50.22}
$$
先固定 $H$ 再令 $k$ 大。不要求两臂的后轨独立。

**第四步，换序。** 除上述例外，首入对可由有限低点对逐臂推前。乘 $\sqrt k$ 后取上极限，左侧换点代价 $O(H^{-c})$。右侧用普通 L100 得 $\|(J_B)_*\mu_H-\bar\nu_B\|_1\ll H^{-c}$，乘积律也同阶。再令 $H\to\infty$ 即证 (50.21)。

**接回这轮的真正目标。** 现只取 $B=B_{\lambda_0}$。令 $L_m(y)=A^m Q^m\delta_y$，对 $y=1$ 定为零。若 $m=m(k)\to\infty$，则有同时极限
$$
\left\|\frac{\sqrt k}{2}\mathbb E
   \sum_{(i,j)=(1,2),(2,1)}
    1_{\{\tau_1^S(Y_i)\le m\}}L_m(Y_j)
       -\frac{c_{\rm pair}d}{\kappa}\,p_m\right\|_1=o(1).            \tag{50.23}
$$
在对角线上测试自动为零，因一侧在 $m$ 步内到 1，另一侧至少走 $m$ 步并在 1 删去。测试对每对输入的输出范数至多 1，故可用于 (50.21) 的总变差结论。独立乘积下两项分开，第一项概率趋于 $d$，第二项为 (50.8) 的非负表除以 $\kappa$。无需在 $k,m$ 间配比。这里两条实际证书的钟从**各自首入之后**起算，不是 (50.20) 的 $5k$ 钟。

该式接通了两条路线，也显出限制。若使用任何 $m\to\infty$ 而无法判别入口后的归宿，放大后的相关对仍完整复制 $p_m$ 的质量。首入前的同步单独不会给 (49.27) 要求的额外损失。

## R50.6 有界与次线性的区别（L122）

无须 R50.5 的条件输入。仍用固定的 $\nu=\nu_{\lambda_0}$，$\tau=\tau_1^S$，允许取无穷。比 (50.13) 的无折扣式更精细的是
$$
T_N=\kappa\mathbb E_\nu\min(N,\tau)=\kappa N-U_{N-1}(1)+O(1),
 \qquad
 \boxed{\ \sigma T_N-O(1)\le M_N^U\le T_N+O(1).\ }                  \tag{50.24}
$$
常数独立于 $N$。证明用 (50.9) 和 (50.14)、(50.8)。从任一 $x$ 出发，取 $l=\min(N,\tau(x))$。这 $l$ 个输入中 3 与 5 各至多出现一次，之后若到 1 则不再贡献。故证明一中的上界改为
$\sum_{i<l}e(S^i x)\le\log_2 x+l\log_2(22/7)+O(1)$，
从而全段 $\psi$ 和介于 $\sigma l-(3/2)\log_2 x-O(1)$ 和 $l$ 之间。用 (50.5) 积分即可。

由此得到三种互斥的情况。

1. 存在漏 1 的点。按 V005 有 $\nu\{\tau=\infty\}=1-d>0$，$M_N^U$ 有严格正的线性下界。
2. 全部到 1，但 $\mathbb E_\nu\tau=\infty$。此时 $M_N^U\to+\infty$，同时 $M_N^U/N\to0$。这里给出条件后果，未声称这种情况确实发生。
3. $\mathbb E_\nu\tau<\infty$。此时 $M_N^U$ 甚至收敛到有限实数。

第三项补证如下。由 V005，有限均值保证 G001，故 $Q^n f\to0$ 在去掉 1 的 $\ell^1$ 中对任意固定 $f$ 成立，先证有限支撑再逼近。重新看 (50.8) 的第一次换日期，每笔差只在末端留下 $s$ 个日期，限制到 $a>1$ 后趋零。后两次将起点沿轨道前移固定 $t$，每笔差只在两端各留 $t$ 个日期，末端消失，首端固定。各笔界已可和，故
$$
1_{1<a<X_N}(U_N-K_0)-\kappa\sum_{j=0}^N Q^j\nu'
             \ \text{在 }\ell^1(a>1)\text{ 中收敛}.                \tag{50.25}
$$
此式只需 G001。有限均值恰使右侧所减的非负和也在 $\ell^1$ 中收敛。背景项在 (50.14) 已按整壳绝对可和，故 $M_N^U$ 收敛。反过来，只要无界子列上的 $M_N^U$ 有共同有限上界，(50.24) 与 $T_N$ 单调就强迫有限均值。这解释了为什么逐层证 $M_N^U\le0$ 可能远强于所需。

[整数试验](../../runs/R50_mod8.md) 在第 11、12 层显示带折扣和无折扣的符号不同，不能从前几层的负号断言同号或单调。

## 试验长前缀以前的接续卡

- 先读 (50.12)–(50.16)、(50.24)。下轮主攻保留真实最小源的 (50.16) 第一和，试沿无界深度证明 $\sum_{a\equiv3,7}U_N(a)\le 2\sum_{a\equiv5}U_N(a)+o(N)$，两边均限奇根 $a<X_N$。若做逐根分摊，只需总坏账次线性。最先检查能否把两种符号放在同一真实短前史中比较，同时约束最低代表越过周期边界的代价。不要以均匀源或单纯三进投影代替它。
- 独立备选为 (50.10) 的固定集合 $B_{1/4}\setminus\{1\}$ 的正和。若取 (50.8) 的 $p_m$，可以先从固定的非负入口律采样，无需反复消去负部。条件分支 (50.23) 允许从一对入口后经过有限时间的实体轨道上读同一张表。开工检索与[全路线深审](../ROUTE_REVIEW_R50.md) 仍须先看。
- 本轮未证要求的次线性上界，也未证非平凡周期不存在。A004、A005、B001、C002、G001 仍开放。

## 定向补查 04｜同一赋值前缀内抵消是否够用

对长度 $N$ 的 (50.16)，保留前 $n=\lfloor\theta N\rfloor$ 个真实赋值，在组内求和再对各组取绝对值相加，问能否为 $o(N)$。查 Collatz harmonic prefix conditioned endpoint, representative lifts, TV loss，比较 [Tao](https://arxiv.org/abs/1909.03562)、[#179 附录 A](https://rstation.ai/problems/collatz/papers/179)、[Shaik 首入](https://github.com/shaikidris/FirstPassageLinearTransport) 和 [CET](https://github.com/shaikidris/CET)。区别在于每组包含最小的正整数代表，取实际倒数权。去掉题名查 harmonic weighted prefix partitions, total variation cutoff, large atom 和 [条件随机游走](https://imag.umontpellier.fr/~quint/Publications/CRWLGI.pdf)。这里不要求条件随机模型的截断定理。已知的二进前缀剥离、固定时间公平和入口钟足够实试。**准备就绪。**

## R50.7 组内抵消的严格障碍（L123）

设 ${\cal A}_n=\{x\text{ 正奇}:S^nx<X_n\}$，即每个长 $n$ 赋值词的唯一最小源组成的集合。它随 $n$ 嵌套，因为 $S(y)\le2y$。令 $\mathbf e_n(x)$ 为从 $x$ 出发的前 $n$ 个赋值。对 $1\le n\le N$ 记
$$
D_{N,n}=\sum_{w\in\mathbb N_{>0}^n}
    \left|\sum_{\substack{x\in{\cal A}_N\\\mathbf e_n(x)=w}}
       \psi(S^Nx)/x\right|,\qquad
 \theta_*=\log_4(4/3)=1-\tfrac12\log_2 3 .
$$
固定 $\theta_*\le\theta\le1$，$n=\lfloor\theta N\rfloor$。有
$$
\begin{split}
 \sum_{x\in{\cal A}_n}\psi(S^Nx)/x
      &=M_N^U+o(N),\\
 D_{N,n}&\ge \sum_{x\in{\cal A}_n}|\psi(S^Nx)|/x-o(N)\\
      &\ge(\theta-\theta_*)N\log2+\sigma T_N-o(N).
 \end{split}                                                       \tag{50.26}
$$
尤其任何 $\theta>\theta_*=0.2075187\ldots$ 都使 $D_{N,n}$ 至少线性，**不要求存在反例**。对 $\theta\le\theta_*$ 没有由此证明组内绝对和次线性，也未证明此界是最大可能障碍。

**一，最小源相当于硬高度截断。** 以 $E_n(x)$ 记赋值总和。由 (50.16)，$x\in{\cal A}_n$ 当且仅当 $x<2^{1+E_n(x)}$。在 $2^k\le x<2^{k+1}$ 等价于 $E_n(x)\ge k$。对 $k\ge1$，壳内奇数的前 $k$ 个快捷输入恰有 $1+{\rm Bin}(k-1,1/2)$ 个奇数的分布。上述事件等价于这个数不超过 $n$，即第 $n+1$ 个奇输入不早于日期 $k$。每壳的倒数和受常数控制，故
$$
\sum_{x\ {\rm odd}}\frac{|1_{{\cal A}_n}(x)-1_{x<4^n}|}{x}
 \ll 1+\mathbb E|G_n-2n|\ll\sqrt n,                               \tag{50.27}
$$
其中 $G_n$ 为 $n$ 个独立、取值概率 $2^{-j}\ (j\ge1)$ 的几何变量之和。第一不等式按 $k$ 求两侧尾，端点差一吸入常数，第二式用方差 $2n$。特别地 (50.18) 在 $n\sim\theta_*N$ 允许保留的正是各前缀的第一个代表。

**二，按首次进 $B=B_{\lambda_0}$ 的时刻拆开。** 写 $t=t_{\lambda_0}$，$L'=\max(N,\lfloor n/\theta_*\rfloor)$。由 (50.18) 的**源集合对称差证明**用于 $L'$，结合 (50.27)，${\cal A}_n$ 与 $\{t\le L'\}$ 的源倒数对称差为 $o(N)$。在日期 $N$ 以 $a$ 为终点的全体源中，${\cal A}_N$ 恰对应 $a<X_N$。把 $\{t\le L'\}$ 也限制在 ${\cal A}_N$ 中仍只有 $o(N)$ 损失，因 ${\cal A}_n\subset{\cal A}_N$。其 $t\le N$ 部分给 $W_N$ 到总误差 $O(1)$，由 (50.17) 在截断外的界。余下 $N<t\le L'$ 部分由 $t(a)\le L'-N$ 精确选出。由 (50.17) 在截断内作减法得
$$
\left\|\sum_{x\in{\cal A}_n}x^{-1}\delta_{S^Nx}
     -W_N-1_{a<X_N}1_{t(a)\le L'-N}K_0(a)\right\|_1=o(N).             \tag{50.28}
$$

**三，按高度认出背景。** 写 $q=L'-N$。在 (50.28) 的 $K_0$ 项中可将 $t(a)\le q$ 换成 $a\le(4/3)^q$，总误差 $o(N)$。详细地，按 (50.14) 先用 $K_H$ 代 $K_0$，代价 $O(1)$。固定 $l$，在各壳 $j\ge l$ 用 $\rho_l(a)/a$ 代 $\rho_j(a)/a$，GGM (4.4) 给总绝对误差 $O_A(N l^{-A})$，其余有限壳为 $O_l(1)$。在有界密度 $\rho_l\le2^l$ 下由 (50.18) 的源对称差证明得 $o_l(N)$（若 $q$ 有界，只需 $O_l(1)$）。先令 $N$ 增大，再放开 $l$。故对任何固定模 8 测试 $\varphi$，以 $\bar\varphi$ 记四个奇类的平均，背景读数为
$$
\bar\varphi\,\tfrac12\min(N\log3,\ q\log(4/3))+o(N)
       =\bar\varphi(\theta-\theta_*)N\log2+o(N).                    \tag{50.29}
$$
周期分部求和与 (50.14) 相同，对固定低精度即使末壳不完整也成立。取 $\varphi=\psi$ 平均为 0，取 $\varphi=|\psi|$ 平均为 1。又 $\langle|\psi|,W_N\rangle\ge\langle\psi,W_N\rangle=M_N^U+O(1)$。这给 (50.26) 的第一式和最后一行。

**四，每个前缀的其余代表够不够抵消首项。** 词 $w$ 总赋值 $s$，首源 $x_w$，终点 $a_w$。其余源 $x_w+2^{s+1}l$ 在日期 $n$ 变为 $a_w+2\cdot3^n l$。若它属于 ${\cal A}_N$，则 $l<2^{E_{N-n}(a_w+2\cdot3^n l)}$。在 $2^k\le l<2^{k+1}$ 内，后者要求 $E_{N-n}>k$。因为 $3^n$ 为奇，$l$ 恰让奇输入的后 $k$ 个自由二进位遍历一次，此事件比例精确为 $\Pr(G_{N-n}>k)$。每个 $l$ 的绝对读数至多 $2^{-s-k}$。故全部 $l\ge1$ 的绝对贡献至多 $2(N-n)2^{-s}$，这只用到几何变量的期望。若 $x_w\le 2^{s+1}/N^2$，则损失至多 $4/(Nx_w)$，对所有词相加为 $O(1)$（(50.27)）。

其余首源的倒数和为 $o(N)$。在 $s<2n-n^{2/3}$ 的词中它至多 $N^2\Pr(G_n<2n-n^{2/3})$，由几何和指数矩得 $O(N^2 e^{-c n^{1/3}})$。在其余词中首源至少 $2^{2n-n^{2/3}}/N^2$，由 (50.27) 和两端高度之比的对数，代价 $O(n^{2/3}+\log N)$。保留第一类大权首源的绝对值再扣掉各自组内能抵消的量，(50.26) 即证。

**本轮最终排序修正。** 上一接续卡建议的短后缀配对若要求每个长前缀独立打平，已被 (50.26) 排除。真正剩下的目标可写成
$$
\sum_{a<X_{\lfloor\theta_*N\rfloor}}\!
 U_{\lfloor\theta_*N\rfloor}(a)
      \psi(S^{\,N-\lfloor\theta_*N\rfloor}a)\le o(N)
 \quad\text{沿某个无界子列}.                                      \tag{50.30}
$$
奇根求和。此处应跨不同前缀作有符号比较。若想再缩短前缀，要保留尚未走完的入口后段。原始单点峰值、额外圈与条件双臂判据的地位见[深审](../ROUTE_REVIEW_R50.md)。
