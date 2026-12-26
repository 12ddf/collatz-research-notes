# R60 两棵前驱树都没到过的区间

## 接续卡

2026-12-24 上海。[全路线深审](../ROUTE_REVIEW_R60.md) · [整数检查](../../runs/R60_empty.md) · [F-47](../FAILURE_ARCHIVE.md) · [下个任务](../../tasks/T005_effective_mass.md)。

- **上轮双根空块问题**见 60.2–4。(60.4) 给最慢收缩及奇次极差的一阶极限，(60.8) 是避免下尾速率条件的关键。(60.10)–(60.15) 给两根的联合未中率和线性指数判据。未知 $d(G)$ 仍在式中。
- **真逆路**见 60.5–7 和 60.9。以真实前驱密度抽点，短头段能同时保留完整的奇偶字与增长的三进坐标。存在很省步数的逆路与这些路所占质量是两件事。新的待试问题是 (60.31) 后的截断及对根 4 的绝对质量下界。
- **独立备选**见 60.8。临界有符号表在起始奇模选择下的比较只给共同主项。全部为工作证明，未独立审查，G001 未解。

## 文献开工检查

2026-12-24 上海。[R59 59.1–3、59.10](R59_joint_misses.md) · [T005](../../tasks/T005_effective_mass.md) · [F-46](../FAILURE_ARCHIVE.md) · [上次深审](../ROUTE_REVIEW_R59.md)。

**首个问题。** 在 $I_k=(2^{k-1},2^k]$ 左端对齐取长度 $D=2^m$ 的整块，$m=\lfloor A\sqrt k\rfloor$，固定 $A>0$。快捷 $T(2n)=n,T(2n+1)=3n+2$，$\tau_a$ 首次到 $a$ 的日期，含 0 和无穷。令 $Z_a(J)$ 为在 $J$ 中 $\tau_a\le5k-4$ 的真实起点数，$a=5,16$。每个 $h$ 位逆字保留 $2^h a-B_w\equiv0\bmod 3^p$，$p$ 个奇步，且商在原块。试证明对某个固定 $A$，均匀块号上 $V_k(A)=\Pr(Z_5=Z_{16}=0)$ 下极限为 0，或其下极限的负对数除 $A^2$ 无界。先试按两根短尾分组时的新增覆盖、整组幸存类的精确分布。独立备选检验 L199 的保留奇因子和 (50.30) 的带权日历。

**三路核对。** 查 Collatz predecessor holes coverage、inverse integer words consecutive intervals、small sibling basins、joint Syracuse atoms。对照 [#10](https://rstation.ai/problems/collatz/papers/10/v3)、[#37](https://rstation.ai/problems/collatz/papers/37/v1)、[#200](https://rstation.ai/problems/collatz/papers/200/v1)、[#81](https://rstation.ai/problems/collatz/papers/81/v1)。固定根正下密度仍只按 [V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 在 $3\nmid a$ 的范围使用。单树总质量与指定同一块的联合空缺有差别。

去掉题名查 coalescing gap probabilities maximal entrance law、entropy Bernoulli convolution overlap、affine digit holes。参照 [Tribe–Zaboronski](https://arxiv.org/abs/1009.4565)、[FitzGerald–Tribe–Zaboronski](https://arxiv.org/abs/2107.14504) 的空窗模型，及 [Breuillard–Varjú](https://www.imo.universite-paris-saclay.fr/~emmanuel.breuillard/EntropyBernoulli.pdf)。R59 (59.22)–(59.23) 已有有限路的初等指数估计，先沿用，不能将实数重叠代替未去模的整数表。

复查新版、AI 稿与形式化入口，查 growing block synchronization、clock range、minimum inverse cost、terminal disagreements。[#374 §6](https://rstation.ai/problems/collatz/papers/374) 把整块早段奇次极差与最慢收缩联系起来。[#383](https://rstation.ai/problems/collatz/papers/383) 用三进逆成本给其上下界、极限所需的尾条件和障碍。[#355](https://rstation.ai/problems/collatz/papers/355) 已有真实双点归宿的直接先例。增量接口从 434 起本次仍不能直接访问，改用索引及原页，未声称全面或原创。外部未验稿只作先例及明确条件输入。

**还缺的量。** 先把原表的联合空缺压到尽可能尖锐的上下界。稀疏组的随机公差不能等同完整连续块。必须保留对齐、短尾、整数条件、五倍日期和两根的区别。并行查 (50.30) 的剩余权及三进逆成本，换题先刷新文献。准备就绪。

### 补查一，极差和三进逆成本

细读 [#374 §6 (21)–(22)](https://rstation.ai/problems/collatz/papers/374) 与 [#383 §2–5](https://rstation.ai/problems/collatz/papers/383)，查 clock range、optimal inverse slope、full entropy dimension、Syracuse absolute continuity 与后续。设 $\gamma=\log_2 3$，$\eta=1/\gamma$，$p_*$ 为 $h_2(p)=\gamma p$ 在 $(1/2,\eta)$ 的根。#383 把整个极差的线性极限联系到 Haar 单位上 $q$ 步最小逆成本 $C_q$，其中低于典型成本的尾还需速度。[Leen](https://doi.org/10.5281/zenodo.23268832) 的熵维数结论和 [#135](https://rstation.ai/problems/collatz/papers/135/v1) 的临界奇异性说明维数一不保证正比例覆盖。核对 [#336](https://rstation.ai/problems/collatz/papers/336) 的乘性系数，不能当成加性指数界。另对照 [#150](https://rstation.ai/problems/collatz/papers/150) 与 [#383 摘要](https://rstation.ai/r/collatz/posts/187)。先不用该尾假设，查整块闭合缺失率能否有保留真实终点的上下夹逼。准备就绪。

### 补查二，模数及短尾筛选

查不同终点余数和时钟在 [#176](https://rstation.ai/problems/collatz/papers/176/v1)、[#209](https://rstation.ai/problems/collatz/papers/209)、[#205](https://rstation.ai/problems/collatz/papers/205)、[#255](https://rstation.ai/problems/collatz/papers/255)、[#263](https://rstation.ai/problems/collatz/papers/263)、[#389](https://rstation.ai/problems/collatz/papers/389) 的范围。关心的是选定一个**起始**奇模类后保留准确的终点与累计奇次数，及同一大块的所有起点能否一起脱离这张表。首达日期与任意变化的低处条件也要保留。项目已有输入为 R59 L179、L189–192、L199 及 R55 (55.12)，另参 [R50 (50.30)](R50_true_absorption.md)、[R57 (57.27)](R57_after_peak.md)。准备就绪。

### 补查三，能否只用无速度的最小成本极限

重读 [#383 Theorem 3 及 (13)–(14)](https://rstation.ai/problems/collatz/papers/383) 与 [#374](https://rstation.ai/problems/collatz/papers/374)。查 LLN earliest slope crossing、reference fusion、minimum inverse cost concentration、stationary inverse laws。直接前件是对每个严格次典型成本，$h(C_j\le cj)=o(1/(j\ln j))$ 或极值已等于熵界。此前路径按所有首次日期、所有可能整数偏移并合，故要速率。以下改为先选**未达收缩界前**第一次穿过指定中心化奇次水平的一条路，再与确定日的参照点接合。参照终点只保留**固定深度**的逆字。目标为由概率趋零直接推出整块极差的概率极限，不主张证明三进尾速率，也不预设熵界取等。早段用 R59 的平衡合流，三进绝对连续另从 R55 (55.11) 引出。准备就绪。

**中断时优先恢复的断言。** 若 $J>j$ 且 $j\sim b m$，选未收缩先达 $z\approx(\eta-1/2)j-\eta m$ 的二进停止路。再读到确定 $t=j+\epsilon m$ 使 $q_t-t/2=z+O(\sqrt m)$，偏移为多项式。与 $Y=\lfloor3^{q_0}2^{-t}X\rfloor,\ q_0=\lfloor t/2+z\rfloor$ 在额外 $\epsilon m$ 公平步内以固定正概率真实平衡合流。则 $T^{\lfloor\epsilon m\rfloor}Y$ 有深度 $q_0-1$ 的单位逆字，成本至多 $t+\epsilon m$。未条件化的 $Y$ 在低三进与后续二进联合下近均匀，故其终点对 Haar 一致绝对连续。下面须逐项落实。

## 60.1 最小逆成本和一个绝对连续性工具

用 $\gamma=\log_2 3,\ \eta=1/\gamma,\ \theta=1-\gamma/2$。此处 $\eta$ 对应 [#383](https://rstation.ai/problems/collatz/papers/383) 的 $\theta$。写 $h$ 为三进单位群 $U$ 上归一 Haar 概率，$\lambda_3$ 为全体三进整数上的 Haar 概率。$C_l(z)$ 只在 $z\in U$ 上定义。每次取 $e\ge1$，须使
$$
I_e(z)=(2^e z-1)/3\in U .
$$
取 $l$ 次累计 $e$ 的最小值即 $C_l$，由 $z\bmod3^{l+1}$ 决定。每步至少 1，且总能在 1 到 4 中选一步，故 $l\le C_l\le4l$。

**沿用 #383 的无速度输入。** 有 $\lambda=\lim_l \mathbb E_h C_l/l$，且
$$
C_l/l\ \longrightarrow\ \lambda\quad\text{在 }h\text{ 下依概率},\qquad
      1/2<\Theta=1/\lambda\le p_*<\eta .                             \tag{60.1}
$$
为明确前件，给出所需范围的证明。对每个固定深度 $L$，先取字典序最小的最优字。给定输入模 $3^{L+1}$，末点均匀于一个单位模 3 类，因为未读部分的线性系数是单位乘 3。再取唯一 $e\in[1,6]$ 使 $2^ez\equiv7\bmod9$，末点均匀于 2 模 3 类且与已读信息独立。这样的整段重复给独立同分布成本（首段可不同）。起于 1 模 3 类时，第一步必为偶数，删一即是 $2z$ 的同一选择，故两类的期望相差 1。于是固定 $L$ 后，除 $o(1)$ 概率外，$C_l/l\le (\mathbb E_h C_L+7)/(L+1)+o(1)$，余下短段每步至多 4。取 $L$ 沿期望比值的下极限趋无穷，利用有界性同时得期望收敛、上尾趋零，下尾再由期望得出。上端 $\Theta\le p_*$ 用每个长 $l$ 的合法字在 $U$ 内占 $3^{-l}$，成本 $\le t$ 的正整数组至多 $\binom tl$，再用二项熵界。严格 $\Theta>1/2$ 只须在期望上串接深度 9 的最优字，不另加重置步。每段开始时条件于已读三进位，仍在某一个单位模 3 类内均匀。每段期望成本至多较大的 1 模 3 类的均值 $352658/19683<18$，由枚举 $3^9$ 个剩余类得到，见[整数检查](../../runs/R60_empty.md)。所以 $\lambda\le352658/(9\cdot19683)<2$。这里不需要精细的窗口证书，也没有认定 $\Theta=p_*$。

**L202，定点参照的三进输出。** 记
$$
Pf(y)=\tfrac12 f(2y)+\tfrac32 1_{\{y\equiv2\bmod3\}}f((2y-1)/3),
       \qquad H_l=P^l1.
$$
该正算子保持 $\lambda_3$ 积分，是每步独立公平选择 $z/2,(3z+1)/2$ 后的密度更新。直接展开得
$$
H_l(y)=2^{-l}\sum_{w\in\{0,1\}^l}3^{p(w)}
           1_{\{2^l y\equiv B_w\pmod {3^{p(w)}}\}}.                  \tag{60.2}
$$
这里 $T^l x=(3^{p(w)}x+B_w)/2^l$ 是快捷奇偶字的整数表。由 $P1-1=g_0$，按 $p(w)$ 分组再取绝对值，[R54 (54.12)](R54_new_mass.md) 给
$$
\|H_{l+1}-H_l\|_{L^1(\lambda_3)}
       =\|P^lg_0\|_1\le\epsilon_l\ll \exp(-c\ln^2(2+l)).             \tag{60.3}
$$
最后一步用 [R55 (55.11)](R55_boundary_mass.md)。故有概率密度 $H_\infty$，收敛误差比任意负幂小。特别若 $\lambda_3(E_j)\to0$，则 $\sup_l\int_{E_j}H_l\,d\lambda_3\to0$。这一步只需一致可积性，不用二阶矩。

若输入 $Y$ 的二进低 $v$ 位均匀且独立于它的模 $3^q$ 值，后一分布与均匀相差总变差 $\epsilon$，则真实 $T^vY\bmod3^q$ 与 $H_v\lambda_3$ 的同级投影相差至多 $\epsilon$。因为初始二进到奇偶字是一一对应，三进坐标按字递推。可以只在整数上取模叙述，无须同时把一条二进无穷字解释为三进整数。

## 60.2 最慢收缩时间的极限

**L203。** 令 $D=2^m$，起点为 $X+i,\ 0\le i<D$，其中 $X$ 取二进 Haar，或者取 $X=1+2^m Z,\ Z$ 二进 Haar。后者对应真正的等长对齐块。记
$$
\begin{gathered}
 q_j(x)=\#\{0\le h<j:T^hx\text{ 奇}\},\quad
 d_j(x)=j-\gamma q_j(x),\quad
 \sigma_i=\inf\{j:d_j(X+i)\ge m\},\\
 J=\max_{i<D}\sigma_i,\qquad
 W=\max_i q_{64m}(X+i)-\min_i q_{64m}(X+i),\\
 B=\frac{\eta}{\eta-\Theta},\qquad w=(\eta-1/2)(B-1).
 \end{gathered}
$$
则
$$
J/m\longrightarrow B,\qquad W/m\longrightarrow w
                       \quad\text{依概率且在 }L^1.                    \tag{60.4}
$$
这个问题和极限常数见 [#374 Theorem 5](https://rstation.ai/problems/collatz/papers/374) 和 [#383 (13)–(14)](https://rstation.ai/problems/collatz/papers/383)。此处新处理的是上界中从 (60.1) 到慢收缩罕见的步骤，不用 (13) 规定的速度。下界、时钟换算沿用两稿的方法并说明对齐版本。$m$ 是块长的二进对数，不是整层指数 $k$。

### 60.2.1 只在一条路上停一次

固定 $B<b<64$，$j=\lfloor bm\rfloor$。由 (60.1) 中的熵上界，$B<64$。写
$$
z=(\eta-\tfrac12)j-\eta m,\quad t=j+\lfloor\epsilon m\rfloor,\quad
 l=\lfloor\epsilon m\rfloor,\qquad q_0=\lfloor t/2+z\rfloor .
$$
这里 $z>0$ 有正线性余量，因为 $\Theta>1/2$。单凭这个不等式不能推出 $z>m/2$，故下文只在第 $m$ 日起观察。在 $\epsilon=0$ 时 $q_0/j\to\eta(1-1/b)>\Theta$。固定充分小的 $\epsilon>0$ 后仍有某固定 $\delta>0$ 满足
$$
(t+l)/(q_0-1)\le\lambda-\delta,\qquad
   t-\gamma q_0\ge m+\theta\lfloor\epsilon m\rfloor .                \tag{60.5}
$$
第二式直接从 $j-\gamma(j/2+z)=m$ 得到。

若 $J>j$，某路在 $j$ 日前及当日均未过界，且 $q_j-j/2>z$。因此下列事件 $\mathcal E$ 发生。在所有路中，有一路在某个 $m\le s\le j$ 且其首次收缩前达到 $q_s-s/2\ge z$。按最早这样的 $s$ 停，同日取超出最少者，再取最左一条，记为 $X+i_*$。此事件和选择在停止日都由已读位决定。$s\ge m$，故对齐源后续也是公平的。若 $s>m$，由半步跨越，中心化奇次在 $[z,z+1/2)$。若 $s=m$，因头 $m$ 位遍历全部字，可取 $q_m=\lceil m/2+z\rceil$，超出量小于 1。此路确实尚未收缩，因为 $q_m>0$ 且 $a<m$ 时 $d_a<m$。**随后只条件于停止历史，不再条件于 $J>j$。**

用 $T^u(X+i)=3^{q_u}2^{-u}X+R_i(u)$ 记共同斜率和实偏移。对所选路，在 $\mathcal E$ 上，
$$
\Pr\left(|q_t-q_0|\le K\sqrt m,\quad |R_{i_*}(t)|\le m^3
                 \ \middle|\ \mathcal F_s\right)\ge 3/4              \tag{60.6}
$$
对充分大的固定 $K$ 及充分大 $m$ 成立。确实续读 $t-s$ 位的奇次是二项律。在所给偏差内，$d_t\ge m+\theta\epsilon m-O_K(\sqrt m)$。初始平移和第 $s$ 日以前的全部偏移在第 $t$ 日贡献
$$
2^{-d_t}\left(i_*+\tfrac13
                    \sum_{a<s,\ T^a(X+i_*)\ {\rm odd}}2^{d_a}\right)
                     \le(1+s)2^{m-d_t}.
$$
这是实际恒等式，关键在所选路在 $s$ 日以前尚未收缩到界。第 $s$ 日以后新生的仿射偏移由 R58 58.1 的平方根矩收缩一致控制。先截二项偏差再扣无条件于该偏差的偏移例外即可。

### 60.2.2 固定的参照点接收所有可能的停止日期

写 $X=X_0+2^t Z_t,\ 0\le X_0<2^t$。参照起点为
$$
Y=\lfloor 3^{q_0}X_0/2^t\rfloor+3^{q_0} Z_t.          \tag{60.7}
$$
它在第 $t$ 日入场，标号 $q_0$。其初始实偏移在 $(-1,0]$。在 (60.6) 的任何好历史上，实际路与参照路的标号之差至多 $K\sqrt m$，各为同一未读商 $Z_t$ 的奇系数仿射式。由 [R59 (59.25)](R59_joint_misses.md)，另给 $l$ 日，标号追平且真实整数相同的条件概率至少某 $c_\epsilon>0$，一致于好历史。为使本支不依赖该精确尾公式，下段给出只用 L179 的推导。

若标号差已为零，直接用 L179。否则先把差额的高端固定。已知下位奇偶不同时，以 $1/2+\xi$ 的概率令差额减一，$\xi=K'/\sqrt m$，同位日公平。至首次到 0、到 $M=\lceil (K+1)\sqrt m\rceil$ 或第 $\lfloor l/2\rfloor$ 日为止，随后公平。异位步上的有偏游走从任一 $1\le g\le K\sqrt m$ 先撞 $M$ 的概率至多 $2\exp(-c\xi(M-g))$，每个正间距的期望离开次数至多 $1/(2\xi)$，因为一次左移后不再返回的概率至少 $2\xi$。下一异位等候均时至多 $C(1+v_2(g))$，由 $v_2(3^g-1)\le2+v_2(g)$ 及读到异位以前的公平位。故不截时的均时 $O(M/\xi)$。先取 $K'$ 足够大，额外 $l/2$ 日内追平的偏置概率至少 $3/4$。改动的密度二阶矩至多 $(1+4\xi^2)^l=O_\epsilon(1)$，换回公平律仍有固定正下界。公平律下每路的实偏移从 $O(m^3)$ 起，所有 $l$ 日偏移都至多 $m^{10}$，除 $o(1)$ 概率外。追平后整数差已知且为多项式，余下时间用 (58.1) 重启。由此得所需的常数。

在真正合流的事件上，所选整数起点在 $t+l$ 日时的总奇次恰为 $q_0+q_l(Y)\ge q_0$。沿真实字从 $T^lY$ 倒推最后 $q_0-1$ 个奇步，所见各点均为三进单位。因为每次奇步输出模 3 为 2，再除二仍为单位，保留未倒推的至少一次奇步保证最早被倒推的奇输入也为单位。因此
$$
c_\epsilon\Pr(J>j)\le c_\epsilon\Pr(\mathcal E)
     \le \Pr\{T^lY\in U,\ C_{q_0-1}(T^lY)\le t+l\}.                  \tag{60.8}
$$
已将 (60.6) 的常数并入 $c_\epsilon$。这也是有限低位柱的整数论证。取任意充分高的正整数抬升，平衡合流对整个柱成立，三进测试与抬升无关。

**只在右边去掉条件。** 在原始分布下 $Y\bmod3^{q_0}$ 的总变差距均匀至多 $O(3^{q_0}2^{m-t})$。对齐时 $X_0$ 在步长 $2^m$ 的格上均匀，逐个取整原像的计数差至多 1，普通源更好。由 (60.5) 指数小。且 $Z_t$ 给的后续 $l$ 个二进位独立公平。用 (60.3)，右边至多
$$
o(1)+\int_{\{y\in U:\ C_{q_0-1}(y)\le t+l\}}H_l\,d\lambda_3=o(1).
$$
最后用 (60.1)、(60.5) 及一致可积性。这里始终只有一个确定深度的测试，既没有对日期求和，也没有对可能偏移求和。未对选中的整数路声称 Haar 性。证得上界。

### 60.2.3 下界与两种日历

先写出 [#374 (21)](https://rstation.ai/problems/collatz/papers/374) 的换算。对齐和普通两种源，整块各点的头 $m$ 位遍历所有字，故最早过界为 $m$。对任一过界日 $u$，$m\le d_u<m+1$，奇次唯一，实偏移在 $[0,1+u/3]$。同奇次下不同的实偏移相差至少 1，故每天只须保留 $O(1+u)$ 个过界代表。过界日可见，后续公平。到 $r=64m$，用二项尾对这些代表并合，由概率趋 1 的 $J\le r$，
$$
q_r(X+i)-r/2=(\eta-1/2)\sigma_i-\eta m+O(\sqrt{m\ln m})
                         \quad\text{对全部 }i .                     \tag{60.9}
$$
更大的 $J$ 有指数尾。对齐以后的每一路前 $m$ 日至多 $m$ 奇，余下按公平字，$J>n$ 要求某路 $q_n>\eta(n-m)$。对 $n\ge64m$，所需二项比例至少 $\eta-1/63>0.61$，Hoeffding 给 $2^m\exp(-2(0.11)^2(n-m))\le e^{-cn}$。普通源同样成立。这保证一致可积性。因而
$W=(\eta-1/2)(J-m)+o_{\mathbb P}(m)$。

给出 [#383 §3](https://rstation.ai/problems/collatz/papers/383) 下界的对齐适配。任取 $1/2<u<\Theta$，$1<b'<\eta/(\eta-u)$。令 $t'=\lfloor b'm\rfloor,\ q=\lfloor u t'\rfloor,\ \Lambda=3^q2^{m-t'}$，于是 $\Lambda\ge2^{c m}$。暂取 $X_0=X\bmod2^{t'}$。在
$$
3^q X_0/2^{t'}+[\Lambda/3,2\Lambda/3]
$$
找整数 $y\in U$，使 $C_q(y)\le t'$，并使某一合法字的前缀成本 $A_h$ 满足
$\frac13\sum_{h=1}^q2^{\gamma h-A_h}<\Lambda/4$。
由 (60.1) 第一要求在单位中只有 $o(1)$ 比例例外。对第二要求，取 $\gamma<c_2<1/p_*$，由 (60.1) 前的二项计数，$\Pr_h(C_j<c_2j)\ll e^{-c_3j}$。并合 $j\ge\delta_0 m$ 的例外，短前缀用 $A_j\ge j$，$\delta_0$ 充分小即可。有限窗口总例外数为 $o(3^q)$，因全周期是 $3^{q+1}$。对齐 $X_0$ 的窗口起点间距为 $\Lambda$，故找不到所需点的比例为 $o(1)$，每个坏窗须占用 $\gg\Lambda$ 个单位例外。普通源的窗口重叠至多 $O(2^m)$ 倍，计数同样给 $o(1)$。

将字反算，补 $t'-A_q$ 个初始偶步。初值为
$$
2^{t'}3^{-q}\left(y-\tfrac13
                       \sum_{h=1}^q 2^{\gamma h-A_h}\right).
$$
合法性给整数性，所取余量确保在 $[X_0,X_0+2^m)$。故可在已读 $t'$ 位时选一条路恰有 $q$ 奇，之后公平。它在 $64m$ 日的中心化奇次至少 $(u-1/2)b'm-o_{\mathbb P}(m)$。最早过界路线的中心化奇次为 $-m/2+o_{\mathbb P}(m)$。使 $b'\uparrow\eta/(\eta-u)$ 再 $u\uparrow\Theta$，得到 $W/m\ge w-o_{\mathbb P}(1)$ 的下极限意义，结合上界及一致可积即 (60.4)。附带地，第 $m$ 日的全奇字和全偶字各自继续公平走至第 $64m$ 日，故 $W/m\ge1-o_{\mathbb P}(1)$，从而 $w\ge1$。此结论没有拿来作上界证明的前提。

## 60.3 两棵树的联合空块极限

**L204。** 令 $d=2-\gamma$，$w$ 如 (60.4)，$\xi=\sqrt d\,w$。用 [R59 59.6–7](R59_joint_misses.md) 的 $A_b(R)$，即在长 $R$ 的区间上放任意有限多个点，跑到时间 1 的合并布朗运动（每路方差率 $1/2$），每个不同终点独立染成失败色的概率为 $b$，再取全失败概率的下确界。$A_0=0,\ A_1=1$。令 $p=d(P(5)),q=d(P(16)),b=1-p-q=1-d(G)$。则对于每个固定 $A>0$，
$$
\begin{split}
   \lim_k\Pr_J(Z_5=0)&=A_{1-p}(\xi A),\\
   \lim_k\Pr_J(Z_{16}=0)&=A_{1-q}(\xi A),\\
   \boxed{\displaystyle\lim_k V_k(A)}&=\boxed{A_b(\xi A)} .         \tag{60.10}
 \end{split}
$$
这里 $Z_a$ 只看 $5k-4$ 天，块号均匀，每个块有 $2^{\lfloor A\sqrt k\rfloor}$ 个整数，不对起点再作稀疏抽样。允许把成功改为任何固定的高处不变颜色或有限多个固定目标的并，并相应改变 $b$。本节需要 L197。有疑问时可以保留为以该项目结论为前件的推论，(60.4) 不用它。

### 60.3.1 整个奇次区间都能见到

取 $r=64m$，在均匀块 $J$ 的第 $r$ 日收集全部
$(q_r(X+i)-r/2)/\sqrt k$，$X=\min J$。其与
$$
K_A=[-A/2,(w-1/2)A]                                        \tag{60.11}
$$
的 Hausdorff 距离依概率趋零。两端由 (60.4)、(60.9) 给出。要排除内部空隙，在每个日期 $v=m,\ldots,r$ 选当日奇次最大的一个点，平手取最左。极大中心值从 $m/2$ 走到最后上端，每次增减 $1/2$，所经半整数无缺口。所选点在后 $r-v$ 日中心化奇次的变化为 $O(\sqrt{m\ln m})$，对所有选点同时成立的概率趋 1，因为各次选择仅看过去，对 $O(m)$ 次选择用二项尾即可。第 $m$ 日另对所有可取奇次各选一人，同法填好下半段。这一步没有对 $2^m$ 个起点直接求尾和。

### 60.3.2 对齐与漏掉的类

外加独立均匀 $U_0\in(0,1)$，令 $X^*=X-1+2^m U_0$，故 $X^*$ 在整层连续均匀。在包含 $K_A$ 的两端各扩 $e>0$ 的区间上置含端点的固定网格，格距至多 $\Delta\le1$，只用充分小的 $e$。标号 $Q_y=r/2+\lfloor y\sqrt k\rfloor$，参照路从
$$
Y_y=\lceil3^{Q_y}2^{-r} X^*\rceil
$$
开始。相对共同实主项 $3^{Q_y}2^{-r}X$ 的偏移为 $O(1)$，因为 $\theta\,64>1+\gamma(w-1/2)$，由 $p_*<0.61$ 及 $B\le\eta/(\eta-p_*)$ 即够。给定 $U_0$ 及低 $r$ 位，所有路面对同一个未读商，后续可完整读 $\lfloor k/4\rfloor+o(k)$ 位。

R59 (59.28) 之前只压缩多项式条路。现在先用所有实际路都已经过界的事件，它的概率趋 1。按 60.2.3 只保留 $O(m^2)$ 条初次过界代表，每条的过界实偏移至多 $1+r/3$。续读至 $r$ 日，每条实偏移的平方根期望条件于过界历史至多 $O(1+\sqrt r)$，故同时至多固定多项式，除去 $o(1)$ 概率。至此才接 R59 的压缩。先用 $v=\lceil k^{1/3}\rceil$ 日，以 (59.3) 前的递推把代表数与偏移矩和的期望降到 $O(\sqrt k)$；再给 $v$ 日相邻配对，除 $o(1)$ 外剩至多 $k^{5/12}$ 类。各路相对原位置最多移动 $2v=o(\sqrt k)$，外网仍包住全部实际路。

按标号把实际代表和参照路排在一起。用 (59.25) 在再过 $k/4$ 天时对细分边求和，再扣粗网相邻端点未合流的下界。由 (59.28)，存在实际终类没有网格代表的概率上极限至多 $O_{A,e}(\Delta^2)$。在余下事件上，若网格全未中，真实整块全未中。反向，取任一位于 $K_A$ 内部的固定有限网格，按 60.3.1 在低 $r$ 位选每个网点最近的一条路。差为 $o_{\mathbb P}(\sqrt k)$，偏移至多多项式，L179 给在 $k/4$ 天内各自真正合流，失败率 $o(1)$。若真实整块全未中，则内网格全未中，除去这一误差。

### 60.3.3 真实日期和极限次序

真实点在已用日期内都不可能进入固定界，参照点也如此。将截止还原到参照点须扣去 $r$，即 $5k-4-r$ 日，单个参照点仍在 $k+O_A(\sqrt k)$ 高度的可比区间上均匀至端点误差。由 (55.21) 及 (55.23) 的固定标签论证，支付全部有限迟到 $o(1)$，只对固定网格使用。按 R58 58.3 的正负指标归一化，参照路的标签可换成 $B_n(\lfloor y\sqrt k\rfloor)$，$n=\lfloor(k-1)/d\rfloor-r/2$，因为 $r$ 偶。归一化时已从总日历中扣去这 $r$ 日。应用 L197 时网格坐标乘 $\sqrt d$。取 $k\to\infty$，固定网格的全未中率分别夹住真值。再令两网格加密及 $e\downarrow0$，由 (59.22) 后的密网估计和连续性即得 (60.10)。

**L205，改进的判别式。** 若有反例，则 V005 给 $0<b<1$。记 $\kappa_b$ 为 (59.23) 的指数常数。由 (60.10)
$$
-\ln(\lim_k V_k(A))\ \sim\ \xi\kappa_b A\qquad (A\to\infty).
                                                                        \tag{60.12}
$$
上轮 (59.34) 中分母 $A^2$ 可改为 $A$。只要
$$
\limsup_{A\to\infty}
                  \frac{-\ln(\liminf_k V_k(A))}{A}=\infty           \tag{60.13}
$$
就足够，反向在 G001 下由 (55.23) 立即成立。若只取 **(60.13) 的充分性**，甚至不需 (60.1)、(60.4) 或内网格。用 $r=64m$ 的粗外窗与 (59.22) 的 Jensen 下界即可，详见 60.4 的另一条证明。

若按上轮的设想只问 5 未中时 16 能补多少块，则条件漏项趋
$$
A_b(\xi A)/A_{1-p}(\xi A).                    \tag{60.14}
$$
当 $b>0$ 时，这个量每个固定 $A$ 都严格正，但随 $A\to\infty$ 指数下降。严格性可从 R59 59.7 的初等论证看出。置 $f(x)=\kappa_{e^{-x}}$，按 Hölder 和密网极限可知 $f$ 单调不减且凹。该节独立自由路上界中取网距 $g=K\sqrt x$，最大位移 $V$ 满足 $\ln\mathbb E\exp(4xV/g)\le C+C x/K^2$。固定足够大 $K$，得 $f(x)\gg\sqrt x$ 对大 $x$ 成立。无界非降凹函数必严格增。故 (60.14) 的负对数除 $A$ 趋于 $\xi(\kappa_b-\kappa_{1-p})>0$。**补入比例随块尺度趋近百分之百本身不能排除反例。** 必须保持固定尺度或控制正确的衰减阶。

## 60.4 只取线性指数所需的证明

给一条不需要最慢收缩时间的备选，分开各结论的风险。仍让 $A$ 固定，$m=\lfloor A\sqrt k\rfloor$。对普通滑动窗口起点，至 $64(m+1)$ 日，长度 $2^{m+1}$ 的所有平移类数与实偏移平方根和的总期望为 $O(m+1)$，由 L189 证明的 (59.3)。也可只保留类数。对齐块有至少 $2^m$ 个更长滑窗包含它，故同日平衡类数的均值仍是 $O(m+1)$。为控制偏移，只须分开长度 $2^{m+1}$ 滑窗与 $2^m$ 对齐块的基点。若长窗所有路在第 $r=64(m+1)$ 日相对滑窗左端的偏移 $\le k^C$，则相对其中对齐块左端，偏移仍在 $[0,k^C]$，因为减去的是非负平移、余项仍非负。由 Markov 及上述窗口包含关系，这个事件对对齐块成立至 $o(1)$。包含右端的滑动起点可在整层两端放宽一个窗口，边界成本指数小。

所有标号在第 $r$ 日平凡地位于 $[0,r]$。在此范围用 $X_{\min}$ 的整数低位构造参照点 $\lfloor 3^{Q_y}2^{-r} X_{\min}\rfloor$ 时，若接近全奇端，补齐块内连续源可能付出大的位移。先用单路二项尾排掉 $Q>0.60r$ 的实际路。普通滑动窗口的并集费 $\le2^{m+1}e^{-0.02r}=o(1)$，对齐仍由包含关系。取稍宽的上界 $0.605r$，则 $r-\gamma(0.605r)>2m$。下端取 0，在网格构造时可直接用标号 0 为最左端，或同样用二项尾排掉 $Q<0.40r$ 后略放宽至 $0.395r$。如此取得一个长度至多 $C A$ 的固定外窗，足以照搬 60.3 的压缩、外网与真实标签替换。故若 $b>0$，
$$
\liminf_k V_k(A)\ge A_b(C'A)\ge b^{1+C''A}.              \tag{60.15}
$$
仅用 L197 和 R59 的整组上界及网格估计，未用最慢收缩常数。若连多点输入也暂时搁置，仍留 R59 的 $c_b e^{-CA^2}$ 下界。

### 补查四，按真实低处后缀作任意选择

检索 posterior of inverse word、first landing canonical inverse law、terminal mass conditioned branches 和普通整数目标。对照 [#12](https://rstation.ai/problems/collatz/papers/12)、[#9 v2](https://rstation.ai/problems/collatz/papers/9/v2)、[#102](https://rstation.ai/problems/collatz/papers/102) 及 [#429 (2)](https://rstation.ai/problems/collatz/papers/429)。最后一篇已对普通整数目标给排除一小批晚像后的逐目标误差绝对值和估计，不能把被删集合自动判为对前驱密度权也很小。这里考察特殊的真实根 4 逆层，保留全体点包括晚像，并取真实前驱质量为测度。对照 [R53.5 (53.10)](R53_root4_bounds.md) 的二次矩障碍。准备就绪。

## 60.5 真逆层上的全质量比较

记 $P(y)=\{x:\exists n\ge0,\ T^n x=y\}$（与 60.1 的算子按自变量区分），$p(y)=d(P(y))$，$d_1=d(G)$，$\kappa=\tfrac12\ln(4/3)$。取
$$
R_s=\{y\ge1:T^s y=4\}.
$$
4 无正返回，故同层各 $P(y)$ 不交，有限条短路除外它们并为 $G$，每层 $\sum_{R_s}p(y)=d_1$。$3\mid y$ 时 $p(y)=0$。由 L159 与 [R52 (52.11)、(52.15)、(52.19)](R52_fork_survival.md) 的固定列极限，
$$
A_v(y):=\sum_{T^v x=y}\frac1x\to\kappa p(y)\quad(y\in R_s\text{ 固定}),
       \qquad \sum_{R_s}\frac1y\to\kappa d_1 .                       \tag{60.16}
$$
对每个固定 $y$ 都是同一个无返回论证，首入的固定界可放大至含 $y$。只出偶步的起点 $2^v y$ 权重趋零。令 $\delta=1/50$。还有
$$
\sum_{R_s,\ y<2^{2\delta s}}1/y=o(1).              \tag{60.17}
$$
按 R52 的尾界，$q_s=s/2+O_{\mathbb P}(\sqrt s)$ 在归一倒数权下成立。取对数有 $\log_2 y=2+s-\gamma q_s-O(\ln(s+2))$，修正项由到 4 以前各点不同，对其倒数求和得到。

**L206。** 对任何固定 $j\ge0$，
$$
\lim_{s\to\infty}\sum_{y\in R_s}
          \left|\kappa p(y)-H_j(y)/y\right|
    =\kappa d_1\|H_\infty-H_j\|_{L^1(\lambda_3)} .                    \tag{60.18}
$$
因此整个逆层上做任意筛选的误差，在先让 $s$ 趋于无穷后，比 $j$ 的任意负幂小。这里绝对值在和内。不能从逐点极限直接交换层与时钟。

### 60.5.1 从中间日期到无穷远，防止质量漏入小数

令 $L=\lfloor\sqrt s\rfloor$，
$$
f_v(x)=(1-\sqrt{2^{\delta v}/x})_+,\qquad
 C'_v(y)=\sum_{T^v x=y}f_v(x)/x.
$$
对 $v\ge L$，任取 $E\subset R_s$，先求 $\sum_{y\in E}C'_{v+1}(y)$。按第一步后的整数 $x$ 合并，得到在 $T^v x\in E$ 上求和的权
$$
\frac{f_{v+1}(2x)}{2x}
     +1_{x\equiv2\bmod3}\frac{3f_{v+1}((2x-1)/3)}{2x-1}.
$$
后项把 $2x-1$ 改成 $2x$ 的总误差为 $O(2^{-\delta v})$，因有效部分 $x\gg2^{\delta v}$，单点差为 $O(x^{-2})$。再把指标改成 $1/3$，误差对任意 $B>0$ 至多 $O_B((s+v+1)v^{-B})$，一致于 $E$。具体以 $x\le 2^{s+v+2}$ 分二进壳，先走 $a=\lfloor\delta v/3\rfloor$ 步，测试只读 $T^a x$ 的余下 $v-a$ 日。用 (55.12) 的一位去模及 (55.11)，再在壳上分部求和，权的上界与变差均为壳左端的倒数阶。端点费 $O(2^a)$ 除以壳左端后可求和。

现在利用正部的凸性，
$$
\frac12 f_{v+1}(2x)+\frac12 f_{v+1}(2x/3)\ge f_v(x),
 \qquad 2^{\delta/2}(\sqrt{1/2}+\sqrt{3/2})/2<1 .
$$
对同一 $E$ 从 $L$ 起望远镜求和。固定 $s$ 后，$\limsup_{v\to\infty} C'_v(y)\le\kappa p(y)$ 由 (60.16) 成立。取正差的全体 $y$ 作 $E$，得到
$$
\sum_{R_s}(C'_L(y)-\kappa p(y))_+\ll_B s^{-B} .                 \tag{60.19}
$$
另一方面 $\sum_{R_s}C'_L\to\kappa d_1$，因为这就是 $R_{s+L}$ 上带截止的总倒数和，(60.17) 控制全部截止损失。故 (60.19) 中的正部可换为绝对值，代价为右端只余 $o(1)$。

若 $y<2^{\delta s}$，所有长 $L$ 的前驱都小于 $2^{\delta s+L}$，其 $C'_L$ 总和为 $o(1)$。从而这部分 $p(y)$ 的总和也为 $o(1)$。若 $y\ge2^{\delta s}$，(60.2) 中的每个合法同余字都有正整数原像。逐日倒推，任一步分子可被 3 整除由完整同余保证，奇偶相符。因 $B_w/2^L\le (3/2)^L$，统一有
$$
C'_L(y)=(1+O(e^{-cs}))H_L(y)/y .
$$
故只在高处应用三进表，低处质量已由真逆路控制。

### 60.5.2 在高处读取多位，先付完所有壳的误差

令 $M_s=\sum_{R_s,\ y\ge2^{\delta s}}1/y$，则 $M_s\to\kappa d_1$。对 $0\le u\le10^{-15}s$ 与所有余数 $a$，有
$$
3^u\sum_{\substack{y\in R_s,\ y\ge2^{\delta s}\\y\equiv a\bmod3^u}}
                         1/y=M_s+o(1) .                            \tag{60.20}
$$
这里误差对各类一致，已计入前面的 $3^u$。先走 $a_0=\lfloor\delta s/3\rfloor$ 日，再测 $T^{s-a_0}=4$。在 [R56 56.9](R56_marked_sources.md) 中用八段代替三段，取 $t=\lfloor a_0/17^8\rfloor\ge u$（充分大时）。(55.6) 逐段给每一位 $O((\ln s/s)^4)$，全部位至多乘 $2u$。每壳分部求和的端点代价至多 $O(3^u 2^{a_0-\delta s})$。共 $O(s)$ 壳，合计趋零。不能直接把三段的误差累加 $s$ 次。

取 $u=L$（最终 $L\ge j$ 且 $L\le10^{-15}s$），对非负测试 $|H_L-H_j|$ 用 (60.20)，其 Haar 积分不超过 2。得高处差的倒数和为 $M_s\|H_L-H_j\|_1+o(1)$。低处只须处理固定、有界的 $H_j$。结合 (60.19) 后的绝对值结论、(60.3) 证得 (60.18)。不要求 [R53 (53.10)](R53_root4_bounds.md) 中失效的二次矩一致界。

## 60.6 真路径和最省路径的区别

**L207。** 以 $p(x)/d_1$ 抽取 $x\in R_{s+t}$。记 $W_t(x)$ 为其头 $t$ 日奇偶字。对任意 $0\le r,t\le 10^{-17}s$，
$$
\left\|\mathcal L(W_t(x),x\bmod3^r)-
  \operatorname{Unif}(\{0,1\}^t)\otimes
                  (H_\infty\lambda_3\bmod 3^r)\right\|_{\rm TV}=o(1).
                                                                    \tag{60.21}
$$
总变差控制整个增长的字表。这里读的是进入 4 **以前**倒数第 $s+t$ 至第 $s+1$ 日。固定最后若干天没有这样的断言。

**证明。** 固定 $j$，先用 (60.18) 把原权换成 $H_j(x)/(\kappa d_1 x)$，总绝对误差上极限至多 $\|H_j-H_\infty\|_1$。可先在两边同时只保留 $y=T^t x\ge2^{\delta s}$，丢掉的原权为 $o(1)$，因为 $p$ 对真实分支严格相加，故 $y$ 的边缘为 $p(y)/d_1$。置 $u=\max(j,r)$。对任给 $w$ 和 $a\bmod3^u$，唯一可取的 $x$ 满足
$$
2^t y=B_w+3^{q(w)}x,\qquad
       2^t y\equiv B_w+3^{q(w)}a\pmod {3^{q(w)+u}}.
$$
高处同余充分，且 $1/x=(1+O(e^{-cs}))3^{q(w)}2^{-t}/y$。按 (60.20)，这对 $(w,a)$ 的替换质量为
$$
(1+o(1))\,2^{-t}3^{-u}H_j(a)
$$
一致成立，因 $q(w)+u\le10^{-15}s$ 且 $M_s\to\kappa d_1>0$。乘性误差求和仍小。投影至 $r$ 位，再令 $j\to\infty$ 即得。

**含义。** 设 $l\to\infty,\ 2l+1\le 10^{-17}s$，以 $p(y)/d_1$ 在 $R_s$ 上抽根。取 (60.21) 的 $t=0,r=l+1$，由 (60.1) 和绝对连续，
$$
C_l(y)/l\ \longrightarrow\ \lambda<2
                           \quad\text{依概率}.                      \tag{60.22}
$$
这里 $H_\infty\lambda_3$ 集中于单位，乘 3 的类在 $H_j$ 下仅有 $2^{-j}/3$ 的质量。另取固定 $\lambda<c<2,\ t=\lfloor cl\rfloor$。把每个根的全部 $t$ 日真实前驱按 $p(x)$ 计，得到
$$
\frac1{d_1}\sum_{y\in R_s}\ 
       \sum_{\substack{T^t x=y\\q_t(x)\ge l}}p(x)
       =\Pr(\mathrm{Bin}(t,1/2)\ge l)+o(1)=o(1).                    \tag{60.23}
$$
在几乎所有被抽到的根下，都有一条 $t$ 日内倒经至少 $l$ 次奇步的合法路。确实把每个 $I_e$ 展成 $e-1$ 次偶逆和一次奇逆，余日作偶逆，所有节点正且终点为单位。可是把**所有**符合该日期要求的路合起来，所带的前驱质量仍趋零。按 Markov，这也对除去 $o(1)$ 根权的各根条件比例成立。这解释了为何同一最小成本既能支配整块的极端跨度，又不足以代表典型的归宿。这里只得到真质量 $o(1)$，未把二项的指数速率转给误差。

## 60.7 稀少的真质量能否分散到大量整块

**L208。** 固定 $A>0$，沿用 (60.10) 的分块。先给出允许随 $k$ 变的标签。设 $F_k\in\{0,1\}$ 在 $x>2^{ck}$ 时满足 $F_k(x)=F_k(Tx)$，$0<c<1$ 固定。令 $\mu_k$ 为 $I_k$ 的普通平均，$B_k$ 为随机对齐块上至少一个点取 1 的概率。则
$$
\mu_k\to0\iff B_k\to0,\qquad
 \mu_k\to1\iff B_k\to1 .                                           \tag{60.24}
$$
两式也适用于任意子列。第二式的实质是若单点失败比例至少 $\epsilon$，全块失败比例就有只依赖 $A,c,\epsilon$ 的正下界。第一式则排除了单点极罕见、分布在很多块内的标记。证明不用 L197。

### 60.7.1 低位柱上保留日历

取 $h=\lfloor(1-c)k/4\rfloor,\ n=2\lfloor h/10^6\rfloor$。允许更一般的
$$
F_k(x)=g_k(q_n(x),q_{n+h}(x),T^{n+h}x)
$$
其中 $g_k$ 为任一布尔函数。高处不变者显然可用，因头 $n+h$ 日内一定未降至界。给定一个低 $n$ 位柱，设其前 $n$ 日奇次为 $p$，真实像是 $3^p2^{-n}I_k$ 平移后模 $3^p$ 的一个完整类。移除平移只花常数个点，因为 $B_w/2^n\le 3^p$。其后 $h$ 日仍保留 $(q_h,T^h)$ 作测试。用 (55.12) 及 56.9 的三段，端点费相对量 $O(2^{n+h-k})$，在该柱上
$$
\mathbb E(F_k\mid x\bmod2^n)=a_k(p)+o(1),\qquad
  \mu_k=\sum_p b_n(p)a_k(p)+o(1),                                  \tag{60.25}
$$
$0\le a_k(p)\le1$ 由无模限制的共同像区间给出，$b_n$ 是公平二项质量。误差一致于全部柱和测试。块号的低 $n-m$ 位及所选块内位置一起给出一个点的低 $n$ 位，剩余高位仍在该柱上均匀。因此即使选点读过整个块的低 $n$ 位历史，仍能用第一式。

### 60.7.2 代表数、极差和反向纯块

在 $n/2$ 日用 L189 (59.2)（把其中 $n$ 选到使显示日恰为这里的 $n/2$）。同 60.4 用双长滑窗转对齐，得到代表数均值 $O_{A,c}(1)$，奇次极差均值 $O_{A,c}(\sqrt k)$。$n$ 日也有这两界。随机点的奇次为公平二项，故 $n$ 日存在一个点的奇次在 $|p-n/2|>H\sqrt k$ 内的概率至多 $O_{A,c}(1/H)$，$H\ge1$。每个 $n/2$ 日代表继续公平走 $n/2$ 日，在任一固定 $p$ 上的概率至多 $O_c(1/\sqrt k)$，无需代表之间独立。按 (60.25) 只对这些代表求和，中心窗内 $b_n(p)\gg_{H,c}1/\sqrt k$，得到
$$
B_k\le C_{A,c}/H+C_{A,c,H}\mu_k+o(1).
$$
先令 $k$ 趋于无穷再放开 $H$ 得第一式，反向用 $B_k\ge\mu_k$。

另一方面，L190 (59.5) 给双长滑窗全体在 $n/2$ 日已经平衡合流的正概率。每个这样的窗口包含一个全合流对齐块，每个对齐块至多被 $2^m+1$ 个这样的窗口包含，故对齐全合流的概率也有正下界。再要求当日共同奇次距 $n/4$ 至多 $H_0\sqrt k$，取 $H_0=H_0(A,c)$ 充分大，由普通点二项尾仍留下正概率。此后公平走至 $n$，在上述中心窗里每个 $p$ 上，**全体同值同奇次**的概率均至少 $c_{A,c,H}/\sqrt k$。(60.25) 的测试此时在全块只有一个值。因此若 $\mu_k\ge\epsilon$，取 $H$ 足够大使二项窗外损失小于 $\epsilon/4$，用 (60.25) 得全块均为 1 的概率有正下界。对补集应用这句话得第二式。

### 60.7.3 接回真逆层

再说明此处的普通平均如何与 $p(y)$ 相接。若 $r_k=o(k)$，对任意 $E_k\subset R_{r_k}$，有
$$
\frac{\#(I_k\cap\bigcup_{y\in E_k}P(y))}{|I_k|}
                   =\sum_{y\in E_k}p(y)+o(1)                        \tag{60.26}
$$
一致成立。这里不能直接对增长个数的标签相加逐点误差。

确实并集标签在 $2^{r_k+2}$ 以上不变。在所有对数位置 $v\ge k-1$ 的倍长壳 $(2^{v-1},2^v]$ 上，(58.3) 的证明只要求去模的头 $\lfloor(v-O(1))/3\rfloor$ 日仍高于该界，故误差一致为 $O_B(v^{-B})$。从任意更高壳开始，按 (58.3) 的步长 $-1,\gamma-1$ 做独立公平游走，停在首次到达 $v\le k$，落点在 $[k-1,k]$。每个单位带的期望访问次数一致有界，因首次进入后从该带内任一点起，第 $j$ 日还在带内的概率对大 $j$ 用负漂移和二项尾给 $O(e^{-cj})$。至停时累计误差 $O_B(k^{1-B})$。在落点带上照 [R58 (58.6)](R58_interval_energy.md) 比较同宽倍长壳，取连分数分母 $Q\le k^{1/4}$ 最大者，均值振幅
$O(Q/\sqrt k+1/Q)+o(1)=o(1)$，因为用于比较的 $k/3+O(Q)$ 步和去模读位仍高于界。至此固定 $k$ 让出发壳高度趋无穷，L159 给出该固定并集的自然密度，得到 (60.26)。

由 (60.23) 取 $s+t=o(k)$，令 $E_k$ 为全部快路起点，(60.24)–(60.26) 表明命中这些路的整块比例也趋零。即便把每条路首达其顶端的时间无限延长，也不能靠它们覆盖固定 $A$ 下的空块。反之，若想用一个短尾选择让几乎每块都命中，必须已能证明它有趋一的单点质量。此结论只在固定 $A$ 下使用。

## 60.8 独立回查有符号表，连起始奇模也去掉

**L209。** 给定奇数 $g\ge1,\ r\ge0$，记 $D_0=1+r+\ln g$。均匀取 $t$ 位字，$Q=q(w)$，令 $K_t(a)$ 为
$$
\left(Q,\ 2^{-t}(B_w+3^Q a)\bmod g3^{r+Q}\right)
$$
的律。这里第二坐标的模随第一坐标变化，$2^{-t}$ 在该模上取逆。则
$$
\sup_{a,b}\|K_t(a)-K_t(b)\|_{\rm TV}
       \le C\exp\{-c\ln^2(t/D_0)\},\qquad t\ge D_0.                 \tag{60.27}
$$
因子 $g$ 不必与 3 互素。由 (59.30) 的整周期还原法，对实长 $H$ 的正整数区间内两个指定模 $g3^r$ 类，测试 $(q_t,T^t)$ 的绝对值至多 1 的函数，归一均值的比较只需再付 $O(g3^r2^t/H)$。也可把各类之和都乘 $g3^r/H$ 再比较，允许空类。

**先匹配模 $g$。** 只留 $Q$ 与输出模 $g$。取初始两类差的整数代表 $c_0$，$|c_0|\le g$。在源的模 $g$ 坐标上相差 $c_0$，二进坐标用同一个 Haar 输入及其平移 $c_0$。两路各自字公平。若已平衡合流，仿射差的分子 $3^Q c_0+B_{w'}-B_w$ 为零，故两个模 $g$ 的输出相等。由 (58.1)，取 $C_0(1+\ln g)$ 日向上取整，常数充分大，联合律总变差至多 $1/2$。同一 $Q$ 内尽量匹配，不匹配的两边仍可成对保留相同 $Q$，因其边缘相同。对每对剩余值用此估计重启。成功者共用后续字，失败者继续匹配，故 $u$ 日后只剩 $O(e^{-cu/(1+\ln g)})$。这里平衡合流仅用于一次边缘比较，重配后没有宣称真实邻居仍共用同一串位。

**再匹配提升。** 先假设 $D_0\le t/10^6$，取 $u=\lfloor t/20000\rfloor$。在前 $u$ 日的上述匹配上保留更深坐标，成功对在模 $g$ 上相同，提升深度相同且至多 $r+u$。由 (59.30) 之前的熵论证，取 $U=3u$，三段长度 $16U,16\cdot17U,16\cdot17^2U$ 可放入余下的日期。其第一个门槛
$7U+U+U/2<(14U-\log_2 g)/\gamma$ 有固定线性余量，后二段亦然。故任一提升位对最终直方图的影响 $O((\ln t/t)^{3/2})$，如 56.9 逐位比较每个指定提升与其三元平均，至多乘 $4(r+u)$。剩余日期让已配对者用同字。两部分合计
$$
O\!\left(e^{-ct/(1+\ln g)}+t^{-1/2}\ln^{3/2}t\right).
$$
对全部联合坐标再在每个 $Q$ 内最大匹配。若未匹配，下一段开始的提升深度为 $r+Q$。依次用长 $\lceil 10^{7j} D_0\rceil,\ j=1,2,\ldots$ 的段，各段开始时新 $D_0$ 至多原值加已用时长，故每段都满足上面的比例限制。第 $j$ 段费用至多 $C e^{-c' j}$，相乘并用余段的单调性，即得 (60.27)。这一步同时保留累计奇次及每一位提升。

**应用于 [R50 (50.18)、(50.30)](R50_true_absorption.md)。** 对正奇数用加速映射 $S(x)=(3x+1)/2^{\nu_2(3x+1)}$。设
$$
Y_N=(4/3)^N,\qquad
  M_N^*=\sum_{x\le Y_N,\ x\ {\rm odd}}x^{-1}\delta_{S^N x}.
$$
则对任何奇数 $g$ 和余数 $a$，
$$
\left\|g\!\!\sum_{\substack{g\le x\le Y_N,\ x\ {\rm odd}\\x\equiv a\bmod g}}
      x^{-1}\delta_{S^N x}-M_N^*\right\|_1\ll 1+\ln g .              \tag{60.28}
$$
下限 $g$ 必须说明，起始 $x=1$ 的单个权乘 $g$ 就可能超界。对二进壳 $I_k$ 取 $t=\lfloor k/2\rfloor\le N$，在 (60.27) 用 $r=0$，读 $(q_t,T^t x)$ 可恢复 $S^N(\operatorname{oddpart}x)=S^{N-q_t}\operatorname{oddpart}(T^t x)$。要限奇数，先对全体作比较，再减 $x=2z$ 的一半权比较，$z$ 的起始类为 $2^{-1}a$ 模 $g$。在任意部分壳上分部求和，本壳误差
$$
\ll \exp\{-c\ln^2(k/(1+\ln g))\}+g2^{-k/2}
$$
对 $k\ge C(1+\ln g)$ 成立。求和为 $O(1+\ln g)$。更小的壳直接求和，指定类在 $x\ge g$ 的每壳乘回 $g$ 后有 $O(1)$ 质量，全源小壳也有同样界。测试任意有界终点函数便得 (60.28)。

于是 $\ln g=o(N)$ 时，在 R50 **已经换成确定高度的源表以后**，任选一个奇模类做筛选（去掉 $x<g$ 并按比例放大），都只改变 $o(N)$ 的读数。没有把 (50.18) 的原始 $o(N)$ 乘上 $g$，也没有证明 $\langle\psi,M_N^*\rangle\le o(N)$。留下的是各类共同的有符号均值。与 [Petojević–Tamura](https://arxiv.org/abs/2611.39424) 的整数平移合流和 R59 L199 的指定提升比较分开记录。

### 补查五，头段公平律的必要长度限制

沿 (60.21) 增大 $t/s$。查 parity vector variation cutoff、inverse root words、Shannon typical set support bound，另比 [Tao](https://arxiv.org/abs/1909.03562) 的三进高频、[Eberhard–Varjú](https://arxiv.org/abs/2003.08117) 的仿射游走、[#167](https://rstation.ai/problems/collatz/papers/167) 的逆生存和 [#383](https://rstation.ai/problems/collatz/papers/383) 的极小成本。这里固定到达 4 的整数层，以真实前驱密度抽样。要看的是增长字表本身相对公平律的总变差，既不只看奇次，也不只问是否存在便宜的字。试利用 $T^t x\bmod 3^{q_t}$ 的支持限制。准备就绪。

## 60.9 在何处必然看见整数长度

**L210。** 写 $N=s+t\to\infty$，以 $p(x)/d_1$ 取 $x\in R_N$。其长 $t$ 头段奇偶字相对于公平字的总变差记为 $\mathcal D_{N,t}$。若
$$
\frac{t-\theta N}{(\gamma/2)\sqrt N}\to z
                    \quad(-\infty\le z\le+\infty),
$$
则以标准正态分布函数 $\Phi$ 记，
$$
\liminf\mathcal D_{N,t}\ge\Phi(z),\qquad
 \mathcal D_{N,t}\to1\quad\text{若 }z=+\infty .                      \tag{60.29}
$$
特别是 $t=\lfloor\theta N\rfloor$ 时下限为至少一半。这里只有总变差**下界**。结合 (60.21)，已知十分短的线性长度是公平的，真分界是否可以一直推到 $\theta N$ 的左侧尚未得到。

**证明。** 先把倒数权下的中心极限搬到 $p$ 权下。对每个固定 $j$，在 (60.20) 的证明中额外保留 $q_N$ 是否在任给窗口。因为实际测试只读头 $a_0$ 日奇次以及 $T^{a_0}x$，其后 $N-a_0$ 日从这个真实整数继续，逐 $Q$ 分组的 (55.12) 仍成立。于是高处各窗口的 $H_j(x)/x$ 之和与 $1/x$ 之和相差 $o(1)$，低处用 (60.17)。由 (60.18) 先令 $N\to\infty$ 再令 $j\to\infty$，(52.15) 与总质量极限给
$$
\frac{q_N-N/2}{\sqrt N/2}\Rightarrow \mathcal N(0,1),
 \qquad
 \frac{\log_2 x-\theta N}{(\gamma/2)\sqrt N}\Rightarrow\mathcal N(0,1)
                        \quad\text{在 }p(x)/d_1\text{ 下}.             \tag{60.30}
$$
第二式用 60.5 开头的简单路径修正。现在连三进逆算也不需要。头 $t$ 日字与 $x\bmod2^t$ 一一对应。取 $h=\lceil N^{1/4}\rceil$，检测低 $t$ 位代表是否在 $[1,2^{t-h}]$ 中。公平概率至多 $2^{-h}$，真概率至少 $\Pr(\log_2 x\le t-h)$，即得 (60.29)。这个检验允许公平奇次的边缘与严重偏离公平的整字同时出现。

**下个可判定问题。** 对任一固定 $0<\epsilon<\theta$，令 $t=\lfloor(\theta-\epsilon)N\rfloor$。试证或否定
$$
\sum_{a\bmod 2^t}
       \left|\sum_{\substack{x\in R_N\\x\equiv a\bmod 2^t}}p(x)
                            -d_1 2^{-t}\right|\longrightarrow0 .    \tag{60.31}
$$
比整式更有针对性的检验是 $t=\lfloor\theta N+z(\gamma/2)\sqrt N\rfloor$ 时，先去掉 $x\le2^{t+h}$ 的真实点，余下的**未归一**分布是否在绝对值和下接近 $(1-\Phi(z))d_1 2^{-t}$。若成立，三角不等式给 (60.29) 的匹配上界。取 $h\to\infty,\ h=o(\sqrt N)$ 即可。先试保留 $x>2^{t+\epsilon N}$ 的版本。它仍须与 4 的低处条件连接才可能给 $d_1$ 的值。即使整字边缘完全处理了，除以 $d_1$ 后的概率律也有可能根本不决定 $d_1$。
