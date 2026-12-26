# R70 附录 C　相位与后续日期

## 文献开工检查

2026-12-25 上海。对照 [本轮三路开工](R70_fresh.md)、[L295–301](../../03_CLAIMS.md)、[F-56](../FAILURE_ARCHIVE.md)、[R69.B](R69_jumps.md) 与 [STATE](../../../open/README.md)。对正奇 $x,\ Sx=(3x+1)/2^{v_2(3x+1)}$，$d$ 计奇步。保留原起点，沿 $\delta_q=\{q\log_2 3\}\to0$ 试证 $\lim_{N\to\infty} N^{-1}\sum_{d<N}(Z_{d,q}-Z_{d+q,q})^2=o(\delta_q)$ 或其可检验的新限制。目标只排逃逸。

补查 Collatz trajectory Benford leading digits rotation、harmonic weighted Fourier Syracuse、Lean 2026 leading digits，另查 atomic jump energy、Wiener lemma 与 Besicovitch coefficients。[#203](https://rstation.ai/problems/collatz/papers/203) 处理沿单轨的高位字及回转，[#176](https://rstation.ai/problems/collatz/papers/176) 有倒平方矩逃逸判据，[Plasma 目录](https://github.com/plasma-ai/collatz/blob/main/paper/README.md) 未见相同精度的二阶差形式化覆盖。[谱论讲义](https://www.math.uni-leipzig.de/~eisner/book-EFHN.pdf#page=376) 作邻域参考。需处理不同来源相位及指定终点在真实奇步日的合计，不能直接使用单轨的高位分布。采用 R39.1、L297、L300，未判首创。准备就绪。

### 补查一，斜向日期窗

查 shrinking targets Sturmian sequence discrepancy、perturbed rotation consecutive windows、Collatz leading digits bounded gaps。对照 [Chaika–Constantine](https://www.aimsciences.org/article/doi/10.3934/dcds.2018229) 的旋转缩靶及 [#203](https://rstation.ai/problems/collatz/papers/203)。要在任意窗口起日同时放大连续日期数、缩小相位宽度，真实正整数的相位另含累积修正，不默认均匀误差速度。准备就绪。

### 补查二，有限格上的插值

查 discrete Nash inequality finite path、Gagliardo–Nirenberg $p<1$ 与 fractional moment interpolation，对照 [连续插值背景](https://verso.mat.uam.es/~matteo.bonforte/papers/03p-BG05-BulPol.pdf#page=5)。这里需要的是长度可变的路径、端点自由以及小于一次的幂和。下文直接用峰值附近的有限点证明，另保留常数列的费用。准备就绪。

## C.1 任意一个有限日期格上的双向界

沿用 [R68 (68.13)–(68.14)](R68_sparse_growth.md) 的记号。$\gamma=\log_2 3,\ \delta=\{q\gamma\}$，$q\ge1$ 为整数。置 $x_d=S^d x,\ D_d(x)=\prod_{i<d}(1+1/(3x_i))$，求和取全体正奇起点，记
$$
\mathcal L_a=\sum_x(xD_a(x))^{-2},\qquad
 J_d=\sum_x 4^{\{\log_2 x_d\}}(xD_d(x))^{-2}.
$$
取任意整数起日 $a\ge0$，$n=\lceil 2/\delta\rceil,\ d_i=a+iq$。只在这个格上观察
$$
z_i=Z_{d_i,q}=J_{d_i}-4^{-\delta}J_{d_{i+1}},\qquad
 \mathcal E=\sum_{i=0}^{n-2}(z_i-z_{i+1})^2,\qquad
 Q_r=\sum_{i=0}^{n-1} z_i^r .
$$
各 $z_i$ 非负。由 [L297 (69.15)](R69_competition.md) 分为至多两段，任取 $h/2<r<1,\ h=H_2(1/\gamma)$，$Q_r\ll_r1$ 一致于 $a,q$。直接望远镜得
$$
\frac34\mathcal L_a
 \le J_a-4^{-n\delta}J_{d_n}
 =\sum_{i<n}4^{-i\delta} z_i
 \le \sum_{i<n}z_i\le256\mathcal L_a.                           \tag{70.C1}
$$
用到 $\mathcal L_a\le J_a\le 4\mathcal L_a$、$\mathcal L_{d_n}\le\mathcal L_a$、$2\le n\delta<3$。于是
$$
\boxed{\quad
  \mathcal E\le 4(256\mathcal L_a)^2,\qquad
  \mathcal L_a\le\frac43\left[
     2^{1-r}Q_r^{1/r}n^{-(1-r)/r}
    + (2^{2+r})^{(1-r)/(2+r)}
          Q_r^{3/(2+r)}\mathcal E^{(1-r)/(2+r)}\right].
 \quad}                                                       \tag{70.C2}
$$
具体地，$M=\max z_i$。若所有值至少为 $M/2$，则 $M\le2(Q_r/n)^{1/r}$。否则从最高点朝较低点沿着格前行或后退，到第一次降至 $M/2$ 以下的步数 $s$ 满足 $M^2/4\le s\mathcal E$，且 $s(M/2)^r\le Q_r$。任一情形都用 $\sum z_i\le Q_r M^{1-r}$，即得右侧。左侧用 $\mathcal E\le4(\sum z_i)^2$。

令 $J_d^\circ$ 只计 $x_d<2\cdot3^d$，相应有限读数为 $z_i^\circ,\mathcal E^\circ$，始终先作带符号差再平方。由 (68.13) 的逐日尾
$\big|\sqrt{\mathcal E^\circ}-\sqrt{\mathcal E}\big|\ll3^{-a}$，这里沿日期求几何和，不乘 $n$。特别取 $r=19/40$ 得
$$
\mathcal E^\circ\ll\mathcal L_a^2+9^{-a},\qquad
 \boxed{\quad\mathcal L_a\ll
       \delta^{21/19}+(\mathcal E^\circ+9^{-a})^{7/33}.\quad}     \tag{70.C3}
$$
因此对**任意** $a\to\infty,\ \delta_q\to0$ 的共同取法，
$$
E_{\rm esc}=\varnothing\quad\Longleftrightarrow\quad
                  \liminf \mathcal E^\circ=0.                    \tag{70.C4}
$$
根据 (67.15)，$\mathcal L_a$ 单调趋于逃逸的倒平方权 $W$，故不必先求无限日期平均。若要估算可信常数，(70.C2) 显式保留 $Q_r$，而 $Q_r\le\sum_i |z_i^\circ|^r+((\pi^2/3)3^{-a})^r/(1-3^{-qr})$ 由 (68.13) 及次可加性得到。此处求的是格上**总和**，常数级上界仍不足。格的最大深度为 $a+nq$，比 (69.B3) 的连续窗长。

## C.2 有限日期格识别全部相位

令 $g(t)=(1-|t-1|)_+$，故 $\sum_{j\in\mathbb Z}g(j-u)=1$。在圆周上以 $\delta_v^{\rm pt}$ 记位于 $v\bmod1$ 的单位点质量。沿任意 $a\to\infty,\ \delta_q\to0$，有弱收敛
$$
\boxed{\quad
 \sum_{0\le i<n}g(i\delta)z_i^\circ
             \delta^{\rm pt}_{-a\gamma-i\delta}
     \ \Longrightarrow\ 3\sum_{x\in E_{\rm esc}}
             w_x\delta^{\rm pt}_{c_x},\qquad
 w_x=(xD_\infty(x))^{-2},\quad c_x=\log_2(xD_\infty(x)).
 \quad}                                                         \tag{70.C5}
$$
这允许直接在有限表上读取固定谐波或总权。格首相位 $a\gamma$ 可以任意，真实奇步的修正在格内也不要求小于 $\delta$。

**证明。** 先取 $z_i$。固定逃逸源 $x$，记 $u=a\gamma+c_x$，
$\epsilon_i=\log_2(D_{d_i}(x)/D_\infty(x))$ 单调增，$\epsilon_0\to0$，始终 $\epsilon_i\le0$。实际的相位抬升为 $v_i=u+i\delta+\epsilon_i$，故
$$
z_i(x)=\frac{4^{\{v_i\}}}{(xD_{d_i}(x))^2}
             \big(1-4^{-(\lfloor v_{i+1}\rfloor-\lfloor v_i\rfloor)}\big).
$$
对充分晚的格，$0<v_{i+1}-v_i\le\delta+|\epsilon_0|=o(1)$。非零项对应 $v_i<j\le v_{i+1}$ 的整数 $j$，此时 $z_i(x)=3w_x+o_x(1)$，且 $|i\delta-(j-u)|\le\delta+|\epsilon_0|$。整格只有有界个这种 $j$。由 $g$ 的 Lipschitz 性，遗漏或多看的端点项权仅 $O(\delta+|\epsilon_0|)$，所以这些时刻的 $g$ 权合计 $1+o_x(1)$。每次的标记 $-a\gamma-i\delta$ 在圆周上距 $c_x$ 都趋零。固定入圈源由逐源 (70.C1) 右侧趋零。所有源按 $256/x^2$ 一致控尾，最后用 $\sum_i|z_i-z_i^\circ|\ll3^{-a}$。证毕。

## C.3 同日合流和相位重合间的误差

记 $B_2=\sum_{\mathcal C}(\sum_{x\in\mathcal C}w_x)^2$，类别 $\mathcal C$ 只计逃逸源，指某一天两者同日相遇。另记 $C(0)=\sum_c m(c)^2,\ m(c)=\sum_{x:c_x=c}w_x$（相位模 1）。则
$$
9B_2\le\liminf\sum_{i<n} g(i\delta)(z_i^\circ)^2
 \le\limsup\sum_{i<n}g(i\delta)(z_i^\circ)^2\le 9C(0).             \tag{70.C6}
$$
事实上把平方写成两源之积。固定同日合流的一对逃逸源，充分晚的格上实际终点完全相同，因此恰在相同位置跳动，给极限 $9w_xw_y$。若相位不同，跳动位置的标记分离，终于无交。若同相位却不同日类，柯西不等式和单源平方的极限仍给上界 $9w_xw_y$；没有假设相位误差是 $o(\delta)$。所有源对用 (70.C1) 的乘积支配。有限表与全表的差仍趋零。

若 $K\to\infty,\ K\delta\to0$，设
$$
\mathcal E_K^\circ=\frac1K\sum_{k=1}^K\sum_{i<n}
      g(i\delta)(z_i^\circ-z_{i+k}^\circ)^2,\qquad
                z_j^\circ=0\quad(j\ge n).
$$
则
$$
\mathcal E_K^\circ=2\sum_{i<n}g(i\delta)(z_i^\circ)^2+
 O(K^{-1}+K\delta),\qquad
 18B_2\le\liminf \mathcal E_K^\circ\le\limsup\mathcal E_K^\circ
                         \le18C(0).                              \tag{70.C7}
$$
交叉项不超过 $2(\sum_i|z_i^\circ|)^2/K$，平移平方项的误差至多 $K\delta\sum_i |z_i^\circ|^2$，用 (70.C1) 和截尾即可。每项只需同一有限格，不另取长窗。若 $B_2<C(0)$，这给出异步来源相位重合的潜在误差范围，没有宣称存在此现象。

## C.4 有限日期误差只需另付该段的真实折减

用 $\|\cdot\|_{\rm BL}$ 表示对上确界和圆周 Lipschitz 常数均至多 1 的实测试取积分绝对值的上确界。记 $\nu_{a,q}^\circ$ 为 (70.C5) 左侧。取
$$
\mu_a^\circ=\sum_{y\in Y_a}L_a(y;2)\delta^{\rm pt}_{\log_2 y-a\gamma},\qquad
 B_a^\circ=\sum_{y\in Y_a}L_a(y;2).
$$
可用以下完全有限的估计，误差不要求判断是否逃逸：
$$
\boxed{\quad
 \|\nu_{a,q}^\circ-3\mu_a^\circ\|_{\rm BL}
 \le 2000\big[\delta B_a^\circ+(B_a^\circ-B_{a+nq}^\circ)_+
                     +10\cdot 3^{-a}\big].\quad}                 \tag{70.C8}
$$
**证。** 先留所有正奇终点，去掉圆圈上标，$B_a=\mathcal L_a$。对每个源取 $w=(xD_a(x))^{-2}$，令
$b=\log_2(D_{a+nq}(x)/D_a(x))$。先证该源的误差不超过
$2000w(\delta+1-4^{-b})$。若 $\delta$ 或 $b$ 至少 $1/4$，(70.C1) 给 $259w$ 即够。否则把 C.2 的 $u$ 改为 $a\gamma+\log_2(xD_a(x))$，修正 $\epsilon_i$ 改为从 0 增至 $b$。抬升间隔小于 $1/2$，所有 $j$ 满足 $0<j-u<2$ 的都被包含，所有越过的整数合计至多 4 个。对每次越过，$|i\delta-(j-u)|\le\delta+b$，实际权为 $3w4^{-\epsilon_i-(j-v_i)}$，与 $3w$ 相差至多 $3w(\ln4)(\delta+2b)$。用 $g$ 和测试的 Lipschitz 界，再用 $b\le1-4^{-b}$（$0\le b\le1/4$），即得所述逐源误差。求和时 $\sum w(1-4^{-b})=\mathcal L_a-\mathcal L_{a+nq}$。由 (68.13) 同时有 $0\le B_a-B_a^\circ\le(\pi^2/6)3^{-a}$，且两侧截尾的测试费用合计至多 $10\cdot 3^{-a}$，代入得 (70.C8)。

特别 (70.C8) 的右侧随 $a\to\infty,\delta\to0$ 无条件趋零。这一步保留有限终点的相位，只靠平滑测试误差变小仍无法断言总权为零。若用宽度 $\delta$ 的窄窗恢复单点，Lipschitz 常数会消耗 $1/\delta$，目前的误差不足以给这个尺度上的一致结论。

## 接续卡

先读 (70.C2)–(70.C4)。所需上界现在可对一列单独的有限格证明，不要求所有长窗均值。不能将 $\mathcal E^\circ$ 换成其格平均，后者由 (70.C3) 无条件趋零。相位读数与有效误差见 (70.C5)、(70.C8)。比较异步来源时避免把 (70.C6) 的两端默认相同。工作证明，未独立复核或形式化。
