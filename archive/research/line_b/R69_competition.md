# R69 移动终点的其他前驱

## 接续卡

2026-12-24 上海。[全图复盘](../ROUTE_REVIEW_R69.md) · [连续日期 B](R69_jumps.md) · [竞争模型 C](R69_branches.md) · [有理数与整数检查](../../runs/R69_competition.md)。工作证明，未独立审查。

先看 (69.16)、(69.24)。$0.475$ 次幂在整张表上必定造成指数增长，只要在第 $j=\lfloor\sqrt n\rfloor$ 日要求已经入表就有有限极限。第一个问题仍是这个极限能否严格压至零。再看 (69.11) 的各自有限截止及 (69.6) 的所有并入日期。高质量真根上按 $e=1$ 选择的旁支只需给出 (69.12) 的下界，局部字下界遇到 (69.C2)。另可试 (69.B10) 后的二阶差。只检验逃逸，一般周期另留 T007。

### 结果怎么读

第 $n$ 天，对每个模 $3^n$ 的余数只写下最小的正奇代表。每个起点沿真实奇步前进。若当天的实际终点刚好是表上的那个整数，就把它的折减倒平方权交给该终点。同一个终点先把权相加，再对各终点分别取 $r$ 次幂相加。这就是 (69.16) 的 $H_n(r)$。$0<r<1$ 时，小数会被放大。例如一份质量 $m$ 分给 $N$ 个不同终点，平均分配后幂和变成 $N^{1-r}m^r$。

表随日期扩大。旧来源所到的终点始终留在表中，大量以前没有上表的来源也可能第一次进入。取 $r=0.475$ 时，只查终日会得到指数增长。如果多记一件事，要求每个被计入的起点在较早的第 $\lfloor\sqrt n\rfloor$ 天也已上表，幂和就收敛到有限值。被舍弃的来源在取幂之前总质量趋零。这里揭示的是两种求和方式的差别，未判定每个固定起点的最终去向。

## 文献开工检查

2026-12-24 上海。已读 [状态](../../../open/README.md)、[L289–294](../../03_CLAIMS.md)、[F-55](../FAILURE_ARCHIVE.md)、[T006](../../tasks/T006_predecessor_decay.md)、[T005](../../tasks/T005_effective_mass.md)、[R68 接续卡与 §68.12](R68_sparse_growth.md)。正奇整数 $x$ 固定，$x_d=S^d x,\ Sx=(3x+1)/2^{e(x)},\ e(x)=v_2(3x+1)$，到 1 后继续。考察假想从不重复的真轨，按真实奇步日 $d$，目标 $y=x_{d+1}$。核为 $p_s=3\cdot4^{-s}$ 的三进级数。拟证 $\sum_{d\ge0}\sum_{s\ne e(x_d)}\pi_{d,y}(s)^{.49}=\infty$，或提取更难满足的必要条件。精确定义见 (68.26)。亦考察当竞争来源在其他日期抵达时能否合并使用，以及 (68.16) 的定日降幅。要保留同一整数及全部整除条件。矛盾只排逃逸，周期另计。

**直接同题与后续。** 查 Collatz Syracuse tilted 3-adic geometric conditional distribution first gap、predecessor lower bounds divergent orbit、176 first entry component。由 [Tao](https://arxiv.org/abs/1909.03562) 的通常几何律到 [Weaver #135 v1](https://rstation.ai/problems/collatz/papers/135) 的偏置律信息量、[#176 v1 §5](https://rstation.ai/problems/collatz/papers/176) 的平方矩与较小轨道首入，再查 [后续比较](https://rstation.ai/r/collatz/posts/152)。平方矩及其逃逸判别按已有结果。另对照 [#178 v1](https://rstation.ai/problems/collatz/papers/178) 的捷径首遇更小起点整轨、[#195 v2](https://rstation.ai/problems/collatz/papers/195) 的全体逆射线截集及 [#305 v2](https://rstation.ai/problems/collatz/papers/305) 的截高树。它们分别改变了抽样起点、截集或实高度，均须检查能否保留本题的特定相遇位置和真实奇步时间。

**邻域。** 查 Bayesian merging conditional predictions countable Hellinger sums、tree flow cutset concave energy。[Lattimore–Hutter–Sunehag](https://www.hutter1.net/publ/ccbayessp.pdf) 讨论同一生成测度下的前向预测累积误差。这里相邻日期更换被条件化的三进目标，实际字的似然比望远镜只得一次幂。未见足以迫使反向预测在指定轨上不断失准的通用结论。

**近期 AI 与 Lean。** 查 site:rstation.ai tilted laws、Lean Syracuse distribution formalized inverse orbit、inverse path recovery。读 [#422 v1](https://rstation.ai/problems/collatz/papers/422) 的按权计数、[讨论 194](https://rstation.ai/r/collatz/posts/194) 的积分界和 [Plasma 现行论文目录 III](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/README.md) 中固定根恢复及有限图课题。[仓库声明](https://github.com/plasma-ai/collatz) 的 Lean 归约留有三个目标，未核得本题的形式化覆盖。此处用平台稿指认先例，不作额外定理输入，不判首创。

**决定。** 采用 R39.1、L284、L290–292。第一缺口为指定移动目标的竞争概率下界。可并行查同日相遇、异日首次并入和相位降幅三者的关系。准备就绪。

### 补查一，异日首次并入与首入低点

查 Collatz first landing sets、ancestor labels、landing power law、small barrier、uniform interval compression。最接近 [Weaver #102 v1 Theorem 1、§6](https://rstation.ai/problems/collatz/papers/102)，将同一父盆地全部源送到某个共同首落点，以父盆地最小祖先为标记，已有单根矩。另见 [#12 v1](https://rstation.ai/problems/collatz/papers/12) 的有限样本与熵、[#28 v3](https://rstation.ai/problems/collatz/papers/28) 的统一压缩、[Valbuena 盆地覆盖表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[Younso](https://hexagonmath.org/pdf/2612.01860v1) 的末段期限。本次考察整条指定轨上**所有**并入边的联合分布，首落点可能不同，要一次控制整组。回看 [R38.1–3](R38_finite_sources_fresh_cuts.md)、[R42.3](R42_ai_prior_art_and_low_sources.md)、[R46.6](R46_late_exit_high_minima.md)、[L153](R55_boundary_mass.md) 的捷径首入集合幂界，采用 L153 而不需 #102 的改进指数。另留到达时刻和去掉时刻两种划分。准备就绪。

### 补查二，时钟与压缩后的分布

查 exact date first meeting landing halving clock、ancestor labels、Rényi entropy order and guessing。[#102 式 (2)](https://rstation.ai/problems/collatz/papers/102) 对首落点集合，[#178](https://rstation.ai/problems/collatz/papers/178) 对首次接到任何更小整轨的日期，[猜测矩与 Rényi 量](https://webee.technion.ac.il/people/sason/ISIT18%20paper1.pdf) 对排好次序后的概率。有用的缺口是同一指定轨的并入位置、真实前驱及所耗奇步都要留下。拟把 (55.3) 的分段期限和 (68.18) 的同日合流放在同一源壳内，先压缩大概率部分再估分数次幂。准备就绪。

## 69.1 从所有方向首次并入一条轨道

写 $\mathcal O$ 为正奇数集，$T(2n)=n,\ T(2n+1)=3n+2$，$S$ 如开头。令
$$
h=H_2(\log_3 2)=0.9499555\ldots,\quad g=1-h,\qquad
 h<\theta<1 .
$$
所有隐常数与指定轨的起点无关。固定任一 $a\in\mathcal O$，用 $R=\{S^j a:j\ge0\}$ 表示其全部奇点集合，即便终入圈也允许。对奇起点 $u$ 记
$$
m(u)=\min\{i\ge0:S^iu\in R\},\quad y=S^{m(u)}u,\qquad
 z=\begin{cases}S^{m(u)-1}u,&m(u)>0,\\ * ,&m(u)=0.\end{cases}
$$
永不相遇者舍去。分别保留标签 $\lambda=(y,z)$ 和 $\beta=(y,z,m(u))$。$z\ne *$ 时 $z\notin R$，且 $S z=y$，亦可用最后间距 $e(z)$ 代替 $z$。只数第一次并入，绝不按后面的共同路程重复计数。

**标签数。** 对一切 $X\ge2$，
$$
\#\{\beta(u): u\in\mathcal O,\ u\le X,\ m(u)<\infty\}\ll_\theta X^\theta .
 \tag{69.1}
$$
取 $h<\theta'<\theta$，$b=\lceil C_{\theta'}\log_2 X\rceil$，由 [L290 (68.18)](R68_sparse_growth.md) 可使不同 $S^b u$ 至多 $O_{\theta'}(X^{\theta'})$ 个。若 $m>b$，从 $S^bu$ 继续追就确定了全部标签，连日期也确定。若 $m\le b$，对给定 $v=S^bu$ 及 $m$，需求 $y\in R,\ S^{b-m}y=v$。此处须计入进圈前的短尾。已知 $y$ 时，$z\ne *$ 由 $e(z)$ 确定，且 $z+1\le (3/2)^b(X+1)$，只费 $O_\theta(1+\log X)$ 个选择。

准确地说，若 $v$ 不在圈上，则 $R$ 内的逆解至多一个。若 $v$ 在圈上，只需计入圈前的最后 $b$ 个点以及圈上唯一逆解，故任意情形都至多 $b+1$ 个候选 $y$。乘上 $m$ 和最后间距的选择，共 $O_\theta((1+\log X)^3)$，可吸收。这也给
$$
\#(R\cap[1,X])\ll_\theta X^\theta,\qquad
 \#\{T^j a:j\ge0,\ T^j a\le X\}\ll_\theta X^\theta .              \tag{69.2}
$$
第一式取 $m=0$。第二式把每个捷径点按二因子分解，奇部在 $R$，再求几何和。

## 69.2 保留会合位置、前驱和耗时的大概率部分

对 $X=2^k,\ k\ge1$，在壳 $X\le u<2X$ 的奇源上，以 $1/X$ 计每个，令 $p_X(\beta)$ 为各标签所分的质量。舍弃者不计，故总质量至多 1。记 $L=1+\log_2 X$。对 $2\le H\le X$ 的二幂，有一组标签 $\mathcal B_H$ 满足
$$
\#\mathcal B_H\ll_\theta L^2 H^\theta,\qquad
 \sum_{\beta\notin\mathcal B_H}p_X(\beta)\ll_\theta L^4 H^{\theta-1}.
 \tag{69.3}
$$
关键是第二式一次付清所有未覆盖标签，不给每个标签单付误差。

**证。** 从 $u$ 用快捷步按 $X,X/2,\ldots,H$ 依次首次降到门槛或以下。每段从 $(V,2V]$ 走到 $\le V$，限 $\lfloor\log_2(2V)\rfloor$ 步。首点等于 $X$ 时第一段可跳过。成功必落在 $(V/2,V]$。总时限 $D\ll L^2$。可先假定 $H\ge C L^2$，否则第二式平凡。

按 [R55 (55.3)–(55.4)](R55_boundary_mass.md) 的有限段论证，对任一必须从 $>V$ 首入的点 $v\in(V/2,V]$，在 $t\le D$ 步、此前都 $>V$ 的源至多
$$
O\big((1+D)^2 X/V\big)
$$
个，已对日期求和。确实固定 $t$ 有 $v/u=3^j2^{-t}\exp(O(D/V))$，故只有 $O(1)$ 个奇次数 $j$。给定 $v,t,j$ 后，$u$ 落在长 $O(XD/V)$ 的区间内，整数计数另加 1。起始段无需反算，直接数源。每段失败起点数 $O(V^h)$，因为走完该段期限仍高于 $V$ 迫使奇次数至少为期限乘 $\log_3 2$ 再减绝对常数，二进奇偶柱计数即得。对第一个失败段，把失败起点按上一门槛 $2V$ 的首落点反算，得总失败比例 $O(L^4\sum_{V\ge H} V^{h-1})=O(L^4 H^{h-1})$，这里按二幂求和。

对成功源，设落到 $H$ 的捷径点为 $v$。若在这之前或当时已并入 $R$，则此后捷径点永在 $a$ 的捷径轨上。因此 $v$ 在 (69.2) 那张稀表内。这类源按同一反算，合计 $O_\theta(L^4H^{\theta-1})$。首点恰等于门槛时单计一个也满足上界。

余下源先从 $v$ 除净二因子到奇部 $v'\le H$，至此没有新的奇输入。若 $v'$ 刚好在 $R$，则 $v'$ 口径下标签丢失了最后前驱，此时 $v$ 未必在 $a$ 的捷径轨上。将这类一并丢掉，因 $v=2^j v'\le H$、$v'\in R$，同 (69.2) 的几何和给至多 $O_\theta(H^\theta)$ 个落点。若 $v'\notin R$，从 $v'$ 看见的并入点和最后前驱均正确，只需给时间加上此前走过的奇步数 $i\in[0,D]$。由 (69.1) 可取 $\mathcal B_H$ 为所有不超过 $H$ 的奇起点标签加上这些时间平移，得 (69.3)。证毕。

## 69.3 全部日期、全部竞争边的幂和

取 $0<r<1$。对 $H=2,4,\ldots,X$ 逐层保留新出现的标签，最后补全遗漏。每层数量 $\ll_\theta L^2H^\theta$，总质量 $\ll_\theta L^4H^{\theta-1}$，第一层用 1，最后一层以 $H=X$ 用 (69.1) 和 (69.3)。凹性于是给
$$
\sum_\beta p_X(\beta)^r \ll_{\theta,r}
        L^5 X^{\max(0,\theta-r)} .                                 \tag{69.4}
$$
指数来自 $\theta(1-r)+(\theta-1)r=\theta-r$。只用总数与总质量会剩下 $\theta(1-r)$，丢失 $r(1-\theta)$。

固定 $\sigma>1$，写 $B_\sigma(\beta)=\sum_{u:\beta(u)=\beta}u^{-\sigma}$，不折减。则
$$
\boxed{\quad \sup_a\sum_\beta B_\sigma(\beta)^r<\infty
              \quad \big(r>h/\sigma\big).\quad}                   \tag{69.5}
$$
对 $r\ge1$ 由总质量有界即得。否则取 $h<\theta<\min(1,\sigma r)$，在 (69.4) 乘 $X^{(1-\sigma)r}$，指数严格负。对壳用次可加性，最后补 $u=1$。此证还给去掉 $u<U$ 后的上界 $O_{\sigma,r,\theta}((1+\log U)^5 U^{\max(0,\theta-r)-(\sigma-1)r})$。常数无需知道轨道是否重复。对 $r<1$，忘掉时间或把标签继续合组只会减小这个和。

## 69.4 回到三进条件概率

按 [R67 (67.14)](R67_integer_trace.md)，用几何间距 $(2^\sigma-1)2^{-\sigma s}$，写 $w(z)=3z/(3z+1)$，有
$$
L_m(z;\sigma)=\sum_{S^m u=z}(u D_m(u))^{-\sigma},
 \qquad D_m(u)=\prod_{i<m} w(S^i u)^{-1}.
$$
对逃逸轨 $x_j=S^ja$，每个 $z\ne x_j,\ S z=x_{j+1}$ 都不在 $R$。凡 $S^m u=z$，一定位于 $\beta=(x_{j+1},z,m+1)$，因为从 $R$ 不能走回 $z$。反过来每个这样的标签都贡献给此层。因此
$$
\sup_{a:\ {\rm 逃逸}}\
 \sum_{j\ge0}\ \sum_{\substack{S z=x_{j+1}\\ z\ne x_j}}
       \ \sum_{m\ge0} L_m(z;\sigma)^r \ \ll_{\sigma,r} 1
        \qquad(r>h/\sigma).                                      \tag{69.6}
$$
此式按每个符合前提的 $a$ 解读，无需假定存在。对任意轨，所有 $z\notin R,\ S z\in R$ 只计一次时也成立。对逃逸再限 $m=j$，有 $L_{j+1}(x_{j+1};\sigma)\ge (C a)^{-\sigma}$ 由 [R39.1](R39_R40_signed_short_preimages.md)。最后间距 $s$ 对应的反读条件概率为 $w(z)^\sigma L_j(z;\sigma)/L_{j+1}(x_{j+1};\sigma)$，其中 $z=(2^s x_{j+1}-1)/3$，非法取零。于是
$$
\sum_{j\ge0}\ \sum_{s\ne e(x_j)}
     \pi^{(\sigma)}_{j,x_{j+1}}(s)^r
 \ll_{\sigma,r} a^{\sigma r},\qquad
 \boxed{\ \sigma=2\text{ 时可取 }r=19/40=0.475\ }.                 \tag{69.7}
$$
更一般地可取任意 $r>h/2=0.4749777635\ldots$（以精确式为准）。(69.6) 还保留每个位置全部异日来源；不能把分母也换到任意异日，它可能很小。到这里仍未得到相反方向的发散。

## 69.5 真实自然密度也有低于一次的约束

下面放开日期，换为全部正整数源的自然密度。对整条 $R$ 令
$$
\mathcal Z=\{z\in\mathcal O\setminus R:S z\in R\},\quad
 P(z)=\{n\ge1:T^i n=z\text{ 对某 }i\ge0\},\quad
 q_z=\min P(z),\quad d(z)=d(P(z)).
$$
$q_z$ 为奇数。各 $P(z)$ 两两不交，均为按首次并入划分的真实支路。自然密度来自 [L159](R55_boundary_mass.md)。则
$$
\#\{z\in\mathcal Z:q_z\le H\}\ll_\theta H^\theta,\qquad
 \sum_{z\in\mathcal Z:q_z>H}d(z)\ll_\theta H^{\theta-1}.
 \tag{69.8}
$$
第一式直接用 (69.1)。第二式固定任意有限个 $q_z>H$ 的支路。若 $n\in P(z)$，在命中 $z$ 之前和当时都未到 $\le H$，否则有更小前驱。之后到下一奇点 $S z\in R$ 仅有奇输入 $z$ 及除二。故 $n$ 的第一个 $\le H$ 捷径点若存在，其奇部必在 $R$。这也包括奇步中途首次跌破 $H$ 的情形。

取 $H\ge2$ 为整数，使用 $W_Y(n)=(Y-2|n-Y|)_+/(4n^2)$ 除以 $\kappa=\tfrac12\ln(4/3)$ 的抽样，$Y>2H$。首落点在 $(H/2,H]$，其中奇部在 $R$ 者由 (69.2) 至多 $O_{\theta'}(H^{\theta'})$ 个，$h<\theta'<\theta$。[L153 (55.2)](R55_boundary_mass.md) 一次性把落入此集和永不跌破的总质量界为
$O_{\theta',\eta}((H^{\theta'-1}+H^{h-1})^{1-\eta})$，选 $(1-\theta')(1-\eta)>1-\theta$。有限并有自然密度，$Y\to\infty$ 时该平滑平均趋于它的自然密度，由分部求和或黎曼和即知。再对有限子族取上确界，不需假设自然密度可数可加。

令 $U(z)=\sup_{X\ge1}\#(P(z)\cap[1,X])/X$。对 $h<p<1,\ 0\le t<p-h$，有
$$
\boxed{\qquad
    \sup_a\sum_{z\in\mathcal Z} q_z^t U(z)^p <\infty .
       \qquad}                                                     \tag{69.9}
$$
**从极限到各自的有限截止。** 当 $3\mid z$，无奇前驱，$U(z)=1/z=1/q_z$，因为 $1+\lfloor\log_2 b\rfloor\le b$ 对 $b\ge1$。当 $3\nmid z$，$z$ 不在周期上，否则它的后继已在 $R$，自己也在。此时 $U(z)\ll d(z)$。为交代统一性，复用 [R38.1](R38_finite_sources_fresh_cuts.md) 的有限树论证。对 $P(z)$ 中至多 $X$ 的奇单位连到根，若有 $N>0$ 个标记，则 $\sum_v(\deg^-(v)-1)_+\le N-1$。至少一半标记树内入度至多 2。每个选一个不在树内、相对高度有界的单位前驱，在指数 1 到 12 内有四个单位前驱可选。所选盆地均在 $P(z)$ 内且两两不交。由已采用的 Valbuena 统一倒数下界 $d(u)\gg 1/u$，得 $N\ll Xd(z)$。奇三倍源 $v\ne z$ 改成 $4v+1$，为单射、单位、同后继，仍在 $P(z)$，截止至多 $5X$。最后按初始二因子求和。此处只用统一倒数下界于固定单位根，未将下界误作任意小截止的下界。

综上 $\sum_{q_z>H}U(z)\ll_\theta H^{\theta-1}$，三倍源部分按第一条计数逐壳相加。对 $H<q_z\le2H$ 用凹性，(69.9) 左侧对应壳至多
$O(H^{t+\theta(1-p)+(\theta-1)p})=O(H^{t+\theta-p})$。取 $h<\theta<p-t$ 求和。如只需 $d(z)$ 版，整个有限树步骤可删去。

## 69.6 旧的实际供给问题降到了什么程度

固定逃逸轨，丢掉开头至多一步使所有点均为三进单位。记 $E_j=P(x_{j+1})\setminus P(x_j)$、$\Delta_j=d(x_{j+1})-d(x_j)$，定义
$$
V_j=\sup_{X\ge1}\#(E_j\cap[1,X])/X.
$$
由 [R23 (3)](R23_high_mass_sibling_branches.md) 或直接按首次并入分组，$E_j$ 为所有 $z\ne x_j,\ S z=x_{j+1}$ 的 $P(z)$ 不交并，另含 $x_{j+1}$ 自身及其二倍提升。后者贡献 $1/x_{j+1}$ 的上确界。由 (69.2)、(69.9) 及次可加性，对任意 $h<p<1$
$$
\boxed{\quad\sum_j \Delta_j^p\le\sum_j V_j^p\ll_p 1 .\quad}       \tag{69.10}
$$
同样可把相邻几步并成任意两两不交的时间段。特别是 [R38 (38.4)](R38_finite_sources_fresh_cuts.md) 中各段选独立的 $X_k$ 并认证 $N_k$ 个不同源，只需
$$
\sum_k (N_k/X_k)^{19/20}=\infty                \tag{69.11}
$$
就能排逃逸。这比一次幂发散允许更弱的证书。若将每个 $X_k$ 缩到只能给出一个最小种子，此界仍要与 [R37.3–4](R37_height_cut_minimal_source.md) 的特殊低种子临界估计区分，后者在限制范围内可取 $h$。本式的用处在于聚合任意多的实来源、任意时钟和任意切分。

对应 [R23 (6)](R23_high_mass_sibling_branches.md)，对每个固定 $\epsilon>0$，只需证明下述真高质量条件就够。对所有充分大的不在圈上的奇单位 $x\equiv3\bmod4$，若 $d(x)\ge\epsilon$，则
$$
d(Sx)-d(x) \gg_\epsilon (\log(2x))^{-20/19}.                     \tag{69.12}
$$
事实上，逃逸时 $d(x_j)\ge d(x_0)>0$ 用 V005，且 $e(x_j)=1$ 的日期下密度至少 $2-\log_2 3$ 用 R23 (4)。$\log(2x_j)\ll_{x_0}j+1$，(69.12) 取 $19/20$ 次幂会迫使 (69.10) 发散。一般可把 $20/19$ 换成任意固定 $b<1/h$。对 (69.11) 只需在有正上密度的日期上有相同数量级的有限源比例，此时取足够分开的好截点再作谐和求和。

对 [R36 (36.7)](R36_record_exit_source.md) 的重叠窗也可直接替换。沿用该文的 $W_j$，对每个充分晚严格纪录 $x_j$，由 [R35 (35.2)](R35_record_reverse_exit.md) 得
$J(x_j)^p\le\sum_{j-L(x_j)\le i<j}\Delta_i^p$。用同一计重界即得
$$
\sum_{j\ {\rm 晚纪录}} J(x_j)^p/W_j<\infty .
                 \tag{69.13}
$$
故 (36.8) 的 $(\log\log(b+10))^{-1}$ 也可放至 $(\log\log(b+10))^{-20/19}$。仍未证明这些下界。逐支只用倒数下界时，所有候选高度的倒数取 $19/20$ 次幂仍有有限总和，由 (69.1) 和 $h<19/20$ 即知。

### 补查三，同日类和双日相关

查 Collatz entropy coalescence fixed clock distinct images、synchronized phase、terminal vector。[Frinkle](https://hexagonmath.org/pdf/2612.03291v1) 研究通常图的同步仿射族，[Petojević–Tamura](https://arxiv.org/abs/2611.39424) 研究轨道会合与不变集，[#28 v3](https://rstation.ai/problems/collatz/papers/28) 对有限区间不同像有更强计数。本节考察在同一奇步日期先合并再计权，以及 [附录 B](R69_jumps.md) 中可用的相位相关。只用 L290 和本轮的有限阶段估计。准备就绪。

## 69.7 同日类、同相位类与降幅

对 $X\le u<2X$，把 (69.4) 中的标签换成 $S^d u$，只要 $d\ge C_\theta (1+\log_2 X)^2$ 仍有同一个界。确实，(69.3) 中只丢掉第一次失败的源，不再需要丢掉落在指定轨的点。其余在至多 $D$ 个快捷步后落到 $H$ 以下，若累计奇次为 $i$，则剩余标签恰为 $S^{d-i}v'$。对 $d-D\ge C'_\theta\log_2(2X)$ 用 (68.18) 即得每个 $i$ 至多 $O_\theta(H^\theta)$ 个像。最后补齐用 (68.18) 于 $2X$。这是本节要用的有限日期版本。

对同日合流类 $\mathcal C$ 或 [附录 B](R69_jumps.md) 的同相位类，逃逸起点的总权因此满足
$$
\sum_{\mathcal C}
   \left(\sum_{x\in\mathcal C}(xD_\infty(x))^{-\sigma}\right)^r<\infty
 \qquad(\sigma>1,\ r>h/\sigma).                                   \tag{69.14}
$$
同日同点后必同相位，故两种分组都可在任一足够晚的日期进一步合并，再同 (69.5) 分壳求和。特别 (69.B9) 的 $\sum_k C(k)^r<\infty$ 适用全部 $r>h/2$，因为一对相位至多决定一个时差。

对 (68.15) 的整组日期还有
$$
\sup_{a,q}\sum_{i<m_q} Z_{a+iq,q}^{\,r}<\infty
                 \qquad(r>h/2).                                  \tag{69.15}
$$
只需证 $r<1$。在每壳先单计开头 $O_\theta(L^2)$ 个观察日，此部分费用至多 $O_\theta(L^2 X^{-r})$，按日期直接用 $J_d(x)\le4/x^2$。其余日从第一个保留日期按同日像分组，每组以后 $\ell$ 相同，首权至多 $4p_X/X$。第 $j+1$ 次非零降幅由 (68.19) 前的几何衰减至多为该组首权乘 $4^{1-j}$。先对次数的 $r$ 次幂求和，再用本节有限日期版 (69.4) 及 $h<\theta<2r$ 逐壳求和。

### 补查四，整张三进表的临界指数

查 tilted 3-adic Syracuse laws entropy dimension、Rényi spectrum、critical prefixes、random walk ballot。[Weaver #135 v1](https://rstation.ai/problems/collatz/papers/135/v1) §1 转引 [David Leen，Tilted 3-adic Syracuse laws，Theorem C](https://doi.org/10.5281/zenodo.23268832) 的熵维数公式，另见 [原讨论 67](https://rstation.ai/r/collatz/posts/67)。本次 DOI、Zenodo 主页与 API 未直接取到该稿。按已有结论记归属，下文给所需特例的自足论证以去掉未验前件。#135 的前缀越界覆盖和临界奇异性用于辨认方法，单有定性奇异性不足以将各日期相加。采用 [Mallein 引理 3.7](https://www.math.univ-toulouse.fr/~bmallein/publications/brwi.pdf#page=14) 的中心有限方差随机游走上界，已对照两段的符号。现在检验 (69.7) 的幂是否也能用于 (68.25) 的全表，特别是临界点上的流入能否求和。准备就绪。

## 69.8 两个幂次不能混用

接下来固定 $\sigma=2$，$Y_n$ 是小于 $2\cdot3^n$ 的全部正奇数，$H_n(r)=\sum_{y\in Y_n}L_n(y;2)^r$。记
$$
\begin{gathered}
 -\ln p_*-\frac{1-p_*}{p_*}\ln(1-p_*)=\ln3,\qquad
 t_*=-\frac{\ln(1-p_*)}{\ln4},\qquad r_*=\frac{p_*\ln3}{\ln4},
 \quad \alpha=\frac{r_*}{t_*},\\
 p_*=0.60908976\ldots,\quad t_*=0.67754537\ldots,\quad
 r_*=0.48269222\ldots,\quad \alpha=0.7124131\ldots .
 \end{gathered}
$$
左侧是正整数几何律的熵，随 $p$ 从 0 到 1 严格下降，从无穷到 0。只需 $0.609<p_*<0.610,\ 0<r_*<t_*<1,\ \alpha>2/3,\ 19/40<r_*<49/100$。[整数与有理数检查](../../runs/R69_competition.md) 给有余量的包围。

**全表的精确分界。** 不对猜想的真假加前提。有
$$
\boxed{\quad
 \begin{aligned}
 0<r<r_*:\quad &\lim_{n\to\infty}\frac{\ln H_n(r)}{n}
                   =(1-r/r_*)\ln3>0,\\
 r\ge r_*:\quad &\lim_{n\to\infty} H_n(r)=
 \sum_{\mathcal C\in E_{\rm esc}/\sim}
       \left(\sum_{x\in\mathcal C}(xD_\infty(x))^{-2}\right)^r
 <\infty .
 \end{aligned}\quad}                                               \tag{69.16}
$$
等价关系为同一奇步日相遇。[R68 (68.20)](R68_sparse_growth.md) 是 $r=1/2$ 的情形。在 $r=r_*$ 还可对 (68.25) 的非最大父支费用逐日求和。特别，$19/40$ 在 (69.7)、(69.14)、(69.15) 都可用，放进有限表 $H_n$ 则必指数增长。这个障碍来自每天增加的来源，和固定来源是否逃逸无关。

**柱与词。** 对反读间距 $w=(s_1,\ldots,s_n)$，令 $E_i=\sum_{j\le i}s_j$，
$B_n(w)=\sum_{i=1}^n3^{i-1}2^{-E_i}$，写 $w\mapsto b$ 表示 $B_n\equiv b\bmod3^n$。定义
$$
P_n(b)=\sum_{w\mapsto b}4^{-E_n},\qquad
 M_n(r)=\sum_{b\bmod3^n} P_n(b)^r,\qquad
 L_n(y;2)=9^n P_n(y\bmod3^n)/y^2 .                                \tag{69.17}
$$
此处 $P_n$ 未归一。表内 $H_n(r)\ge 4^{-r} M_n(r)$。对 $r>0$，表内每柱恰取一个值，表外同柱各正奇数由加 $2k3^n$ 得到。故当 $2r\le1$ 不能在整个表外直接求 $r$ 次幂和。只需在**下一步合并后**计表外流入。

**流入的计费。** 写
$U_{n,y}=\sum_{z\notin Y_n:S z=y} w(z)^2 L_n(z;2)$，此处 $w(z)=3z/(3z+1)$，求和只用正奇 $z$。对任意 $0<r\le1$，
$$
\sum_{y\in Y_{n+1}} U_{n,y}^{r}\ \ll_r M_n(r).                   \tag{69.18}
$$
须小心多次提升。固定 $z\bmod 3^n$ 和 $e(z)=s$，$y=(3z+1)/2^s$ 的模 $3^{n+1}$ 剩余类唯一，故在 $Y_{n+1}$ 中至多一个。反之，每个 $y$ 和 $s$ 唯一确定 $z$。**仅凭此唯一性仍不能给每个 $s$ 一份几何衰减**，因为 $y$ 可能很小。下面直接计入提升次数与允许的间距。

具体地，取 $b\in Y_n$，写 $z=b+2\cdot3^n k,\ k\ge1$。若 $k\in[2^j,2^{j+1})$ 且 $S z\in Y_{n+1}$，则
$2^{e(z)}=(3z+1)/(S z)>k$，所以 $2^{j+1}\mid 3b+1+2\cdot3^{n+1}k$。这在该区间唯一指定 $k\bmod 2^j$，至多一个 $k$。又 $L_n(z;2)\le P_n(b)/(4k^2)$。各 $j$ 求几何和，再对 $b$ 求和，由次可加性得 (69.18)。甚至在限制下一步入表后可先取各项幂再加。下界一侧不用 (69.18)。

## 69.9 临界点的全部流入仍然可和

在字空间取间距律 $\mathbb P_*(s)=p_*(1-p_*)^{s-1}=Z4^{-t_*s}$，$Z=4^{t_*}-1$。令
$$
A_i=\ln(3^i\mathbb P_*(s_1,\ldots,s_i))
     =t_* \ln4\, (i/p_*-E_i),\qquad
 3^{1-\alpha}Z^{-\alpha}=1 .                                    \tag{69.19}
$$
这是中心、有限正方差的随机游走，$A_0=0$。对任一组字 $G$，只将 $G$ 计入 (69.17) 得 $M_n(r;G)$，若其覆盖的柱数为 $N$，有
$$
M_n(r_*;G)
 \le N^{1-\alpha}\Big(\sum_{w\in G} 4^{-t_* E_n}\Big)^\alpha
 = (N/3^n)^{1-\alpha}\mathbb P_*(G)^\alpha .                      \tag{69.20}
$$
先用 $t_*<1$ 的次可加性，再对柱用凹性。整批取 $G$ 剩常数 1。为获得可和的界，令 $B=20\ln(n+1)$，分三批。

1. $\max_{i\le n} A_i\ge B$。取首次达界的前缀，各词事件不交。长 $i$ 的这样的前缀确定模 $3^i$ 的一柱，覆盖的相对份额为 $3^{-i}\le e^{-B}\mathbb P_*(\text{此前缀})$。因此 $N/3^n\le e^{-B}$，(69.20) 给 $e^{-(1-\alpha)B}$。
2. $A_n<-B$。此时
$$
4^{-E_n}=3^{-n/r_*}e^{A_n/t_*}
       \le 3^{n-n/r_*}\,\mathbb P_*(w)\, e^{-(1/t_*-1)B}.
$$
对字相加后直接用 $3^n$ 个柱的凹性，得 $M_n(r_*;G)\le e^{-r_*(1/t_*-1)B}$。
3. 其余字满足 $\max A_i\le B$ 且 $-B\le A_n\le B$。以 $T_i=-A_i$ 代入 [Mallein 引理 3.7](https://www.math.univ-toulouse.fr/~bmallein/publications/brwi.pdf#page=14)，两段长度取 $\lfloor n/2\rfloor,\lceil n/2\rceil$，该引理的 $x=B,y=-B$，终点窗为 $[-B+j,-B+j+1]$。对 $0\le j\le\lceil 2B\rceil$ 求和，概率至多 $O((1+B)^3 n^{-3/2})$。在 (69.20) 用 $N\le3^n$。

合并三批时用 $r_*<1$。由 $3\alpha/2>1$ 得
$$
\boxed{\quad
 M_n(r_*)\ll (1+\ln(n+1))^{3\alpha}(n+1)^{-3\alpha/2},\qquad
 \sum_{n\ge0}M_n(r_*)<\infty .\quad}                               \tag{69.21}
$$
两个指数尾均比显示的幂衰减快。此处三进柱可任意重叠。只用终点在临界窗内而不控制前缀最大值时，中心局部概率通常只给 $n^{-1/2}$，不够在取幂后求和。

**临界表极限。** 由 (69.18)–(69.21)，表内沿同点并入的 $r_*$ 次幂总和不会增加，外部新来的全部费用可和。故 $\sup_n H_n(r_*)<\infty$；按 (68.25) 的切线不等式，非最大表内父支的幂和也跨日可和。为认出极限，固定某日 $N$，在该日将表内各 $L_N$ 当作有限个实权源，只按真轨和后续折减推进。表内点下一步仍在表内，由 $S z\le(3z+1)/2<2\cdot3^{n+1}$。各晚日的幂和与这批权的幂和之差在
$[0,C\sum_{n\ge N}M_n(r_*)]$ 内。由有限分组的永久合并及入圈后折减，此有限系统有 (69.16) 的极限，只计 $S^N x\in Y_N$ 的原来源。后者随 $N$ 单调扩大全体，因为 $S^N x+1\le(3/2)^N(x+1)$。单调收敛及可和尾就给 $r=r_*$ 的 (69.16)。对 $r_*<r\le1$ 用各权及总质量有绝对上界，将流入的 $r$ 次幂费用控制在同一可和尾内。对 $r>1$ 用幂函数在该有界区间的 Lipschitz 性及一次幂流入即可。

## 69.10 阈值以下的指数增长

先证明所需的 [Leen 熵维数公式](https://doi.org/10.5281/zenodo.23268832) 临界特例。此处按 [Weaver #135 §1](https://rstation.ai/problems/collatz/papers/135/v1) 所引认定为已有结论。以下仅为不用外部未核稿而给的独立推导。

令 $\mu$ 是上节几何律下 $B_\infty$ 的三进分布。写 $\mathsf H_j$ 为模 $3^j$ 的自然对数熵，$h_j=\mathsf H_{j+1}-\mathsf H_j$。条件于第一间距 $s$，有 $B_\infty=2^{-s}(1+3 B'_\infty)$，其中 $B'_\infty$ 独立同律。额外给出 $s$ 只会降低下一位条件熵，故 $h_j(\mu)\ge h_{j-1}(\mu)$ 对 $j\ge1$ 成立。设其极限为 $\delta\le\ln3$。

**一位加法。** 若 $\delta<\ln3$，则对任一 $\epsilon>0$（小于 $\ln3$）存在 $c_\epsilon>0$。对任一三进整数上的概率律 $\xi$、任一三进单位 $v$ 及每个 $j$，都有
$$
h_j(\xi*v\mu)\ge h_j(\mu)
           + c_\epsilon 1_{\{h_j(\xi)\ge\epsilon\}} .              \tag{69.22}
$$
星号为两个独立变量相加。先分别给出两者的低 $j$ 位，此时和的低位与进位已知，下一位是两个独立数字在模 3 下相加再平移。单位乘法保持每一级熵。卷积不降低熵，且第一项数字分布非点质量、第二项非均匀时严格增加第二项的熵，因非零平移在模 3 上只有均匀不变概率，熵严格凹。第二项数字条件熵的均值至多 $\delta$，故以统一正概率不超过 $(\delta+\ln3)/2$；第一项均值若至少 $\epsilon$，以统一正概率至少 $\epsilon/2$。两种低位独立，交集仍有统一正概率。在这两个闭条件下，严格增加量由概率单纯形的紧性有正下界。去掉额外条件得 (69.22)。

**截断字在更高位不能再携带线性熵。** 固定足够大的整数 $K$，给出
$V=(B_n\bmod 3^n,E_n)$，取首个分量的非负代表 $b$。条件于 $V$，
$$
(B_\infty-b)/3^n=(B_n-b)/3^n+2^{-E_n}B'_\infty .
$$
将第一项的条件律记为 $\xi_V$，右侧仍条件独立。对 (69.22) 求和至 $(K-1)n$ 位并取期望，左边至多为 $\mathsf H_{Kn}(\mu)-\mathsf H_n(\mu)$，因给出 $E_n$ 只减小熵。右侧的基础项为 $\mathsf H_{(K-1)n}(\mu)$。两者相差 $o(n)$，故满足 $h_j(\xi_V)\ge\epsilon$ 的位置数期望为 $o_\epsilon(n)$。其余位置总熵至多 $(K-1)n\epsilon$。再让 $\epsilon\downarrow0$ 得
$$
\mathsf H(B_n\bmod3^{Kn}\mid V)=o(n).
$$

但在 $E_n\le Cn$ 上，给出 $E_n$ 与 $B_n\bmod3^{Kn}$ 就恢复整字，只要固定 $C>1/p_*$ 且 $K$ 足够大。事实上
$2^{E_n}B_n=\sum_{i=1}^n3^{i-1}2^{E_n-E_i}$ 是正整数，小于 $3^{Kn}$，逐次去掉最后一项 $3^{n-1}$ 再取二赋值，恢复 $s_n$，除净后重复，最后由总和恢复 $s_1$。当 $n=1$ 直接用总和。余下事件的条件熵贡献至多 $\ln2\cdot\mathbb E_*[E_n1_{E_n>Cn}]=o(n)$，因为固定总和下字数至多 $2^{E_n}$，几何变量有指数矩。同时 $\mathsf H(E_n)=O(\ln(n+1))$，可与同均值几何律用相对熵非负比较。于是
$$
n\ln3=\mathsf H(s_1,\ldots,s_n)\le \mathsf H_n(\mu)+o(n),
$$
矛盾。故 $\mathsf H_n(\mu)=n\ln3-o(n)$。

**回到整表。** 典型事件 $E_n\le n(1/p_*+\epsilon)$ 概率趋一。被它命中的柱至少有 $\exp(n\ln3-o(n))$ 个，否则按事件与补集分解熵，至多为 $\ln2+\ln(\#\text{命中柱})+o(n)$，与上式不符。每个这样的柱至少有一项 $4^{-E_n}$。由 (69.17) 的下界并令 $\epsilon\downarrow0$，
$$
\liminf_n n^{-1}\ln H_n(r)\ge\ln3-r(\ln4)/p_*.
$$
对 $0<r<r_*$，另一侧由
$H_n(r)\le (3^n)^{1-r/r_*} H_n(r_*)^{r/r_*}$
直接得到。(69.16) 全证。相同的上下界还给 $M_n(r)$ 在 $r<r_*$ 的同一指数率。上界没有用逃逸假设，故不能将表格增长解释成正整数逃逸的证据。

### 补查五，将两种指数放进同一张表

查 finite sample log X clock compression、moving barrier、power stage、first landing labels，回看 [#102](https://rstation.ai/problems/collatz/papers/102)、[#28](https://rstation.ai/problems/collatz/papers/28) 及 [关于固定门槛指数的讨论](https://rstation.ai/r/collatz/posts/54)。目标为只在某一过去的日期要求在表内，之后不收新来源，问 (69.16) 的低指数增长能否消除。用幂次门槛将 §69.7 的时限压到单对数，以便过去的日期可取当前深度的固定比例。准备就绪。

## 69.11 只加一个中间日期，就能把两种效应分开

**把 §69.7 的时限降至单对数。** 沿用 $X=2^k$。对任一 $h<\theta<1$，若
$d\ge C_\theta\log_2(2X)$，令 $p_{X,d}(y)=X^{-1}\#\{u\in\mathcal O\cap[X,2X):S^d u=y\}$。则
$$
\sum_y p_{X,d}(y)^r
       \ll_{\theta,r} (1+\log_2 X)^5 X^{\max(0,\theta-r)}
        \qquad (0<r<1).                                          \tag{69.23}
$$
这里只关心任一固定的 $\theta>h$，常数在靠近 $h$ 时可能很大。

为证，取足够小的 $\eta>0$ 使 $(1-\eta)/\log_2 3>1/2$，且 $H_2((1-\eta)/\log_2 3)<\theta$。对每个待试的 $H=2^l\le X$，从 $2X=2^{k+1}$ 开始，门槛 $2^v$ 的下一门槛取
$2^{\max(l,\lceil (1-\eta)v\rceil)}$，直到 $H$。可假定 $H\gg_\theta (k+1)^2$ 且 $l>2/\eta$，否则 (69.3) 的误差已足取平凡上界。每段给 $v$ 个捷径步，总时限 $D\ll_\theta k+1$，因末段以前各对数至少按 $1-\eta/2$ 的比例缩小。

在前一门槛以下开始却未按时降到下一门槛者，记 $j$ 为其 $v$ 步奇输入数。仿射上界给
$2^{(1-\eta)v}<T^v u\le 3^j+(3/2)^j\le2\cdot 3^j$。
在 $1\le u\le2^v$ 内坏起点至多 $O_\theta(2^{\theta v})$，由奇偶柱计数和上述严格裕量。第一次失败若在首段，直接数；其余将坏起点按前一门槛的**首次**落点反算，成本至多 $O((1+D)^2 X/2^v)$ 每点，同 §69.2。首段起点在 $[X,2X)$，大门槛间严格下降至少一倍，成功时的首落点在所过门槛上一半，因此后续各段起点确实是首次落点。对各段相加，失败总比例 $\ll_\theta(1+k)^2 H^{\theta-1}$。成功者按此前奇次数与奇部用 (68.18)，$d$ 取足使 $d-D$ 仍足够，余下照 §69.7 及 (69.4) 即得。对平凡误差适用的很小 $H$，可直接取空覆盖。

**中间日期。** 对 $j\le n$，先取日 $j$ 表内每个正奇代表的全部平方权，之后只沿正向真轨推进，合并后再取幂。即
$$
H_{n\mid j}(r)=
 \sum_{y\in Y_n}
 \left(\sum_{\substack{v\in Y_j\\S^{n-j}v=y}}
        L_j(v;2)\,D_{n-j}(v)^{-2}\right)^r .
$$
此式只用有限表及整数正推。给定 $h/2<r<1$，存在 $c_r>0$，任取 $j=j(n)\to\infty$ 满足 $j\le c_r n$，都有
$$
\boxed{\quad
 \lim_{n\to\infty}H_{n\mid j}(r)
   =\sum_{\mathcal C\in E_{\rm esc}/\sim}
       \left(\sum_{x\in\mathcal C}(xD_\infty(x))^{-2}\right)^r .
 \quad}                                                           \tag{69.24}
$$
特别可取 $j=\lfloor\sqrt n\rfloor$，不必先算出 $c_r$。这里的 $j$ 是从起点正向数的第 $j$ 日，在反读时为走完 $n-j$ 步所到的位置。

**证。** 由 (67.14) 和折减积的乘法，内和正好选出 $S^j x\in Y_j$ 的全部来源。先看 $x\ge 2^{2j}$。取幂前的平方权总和 $O(2^{-2j})$，且以后至多 $3^j$ 个像，故其 $r$ 次幂总费用
$$
O\big((3^{1-r}4^{-r})^j\big)=o(1),
$$
因 $r>h/2>\ln3/\ln12$。其余壳用 $h<\theta<\min(1,2r)$，取 $c_r$ 足够小使 $n\ge C_\theta\log_2(2X)$ 对全部 $X<2^{2j}$ 成立。由 (69.23) 各壳费用至多
$O_{\theta,r}((1+\log X)^5 X^{\max(0,\theta-r)-r})$，对二幂可和。任一固定有限起点集终于全被保留，且同日合流分组终于稳定。以可和尾放开有限集即得。

**这给出实际差异。** 同样用 $19/40$ 次幂，对同一终日和同一批柱，(69.16) 的无筛选表必指数增长，(69.24) 的中途筛选表必有有限极限，且为零当且仅当无逃逸。若只计被筛走的来源，所得幂和夹在两表之差与全表之间，故具有全表的同一指数增长率。甚至被筛走者在一次幂下仅有 $O(2^{-j})$ 的质量，因为 $S^j x\notin Y_j$ 迫使 $x+1\ge 2\cdot2^j$。**一小批总权趋零的来源，足以解释无筛选表的整个正指数。** 这没有逼迫剩余表趋零。
