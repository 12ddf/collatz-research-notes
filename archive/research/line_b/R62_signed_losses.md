# R62 同日合流的正负质量

## 接续卡

2026-12-24 上海。[全路线复查](../ROUTE_REVIEW_R62.md) · [计算](../../runs/R62_losses.md) · [附录](R62_inverse_supply.md) · [F-49](../FAILURE_ARCHIVE.md) · [T005](../../tasks/T005_effective_mass.md)。

- **先读 62.9.1 和 62.10–11。** (62.34) 在第 $m$ 日只看奇次恰好为 $\lceil11m/20\rceil$ 的真逆源，不要求首次。若有逃逸，首次层也可达到 $1/\sqrt m$ 量级。若有额外圈，全层会达到至少常数量级。尚未得到所需的统一小量。下一轮优先试 (62.40) 与最小正差。
- 62.6–8 证明固定暂态根上与同一串公平位的整条无限路径耦合，以及假想逃逸根的平方尺度延迟。62.1–5 说明冻结损失的适用范围、负格如何检出逃逸、平滑为何不能提供吸收。主判据证明不依赖耦合或附录。G001 未解决，以下均为工作证明。

## 文献开工检查

2026-12-24 上海。[R61 (61.23)–(61.31)](R61_prefix_cutoff.md) · [上次全图](../ROUTE_REVIEW_R61.md) · [R49](R49_signed_depth.md) · [F-48](../FAILURE_ARCHIVE.md) · [T005](../../tasks/T005_effective_mass.md)。

**目标。** 快捷 $T(2x)=x,\ T(2x+1)=3x+2$，整数推前 $\mathcal P$。$g(x)=3\,1_{x\equiv2(3)}/(2x-1)-1/(2x)$，$m_v=\mathcal P^v(1_{x\le2^v}g)$，$E_v=\sum_{y\ge3}|m_v(y)|$。按 (61.27) 将每一步损失 $L_v$ 分成 $4\to2$ 的进圈项及不同真实前驱在同一天异号相消的部分。试找固定 $\epsilon>0$、无界的 $n$ 和相应有限 $m>n$，使 $\sum_{n\le v<m} L_v\ge\epsilon E_n-o(1)$。先查冻结起始表后所有未来日期的统一误差，再查真实异号匹配与低端未分类来源的关系。若成功，由 (61.23)–(61.29) 与 V005 得 G001。另查 (61.9) 中同奇次数内部的单侧偏差，保留第 $N$ 日真到 4 的整数条件。

**直接同题与近题。** 查 Collatz inverse harmonic weights、adjacent layers signed mass cancellation、same clock orbit meeting、fixed components 和 inverse density。重读 [#429 (3)–(4)](https://rstation.ai/problems/collatz/papers/429) 的部分壳和调和差分，[#178 v1](https://rstation.ai/problems/collatz/papers/178/v1) 较小来源首次相遇、[#315](https://rstation.ai/problems/collatz/papers/315) 给定平移的整数合流、[#374](https://rstation.ai/problems/collatz/papers/374) 早合流。固定批中绝大部分初始质量可能已在很早时相消。需要在相消后的有符号表上继续估计，不能按原始人数再次套用早合流概率。

**去题名查询。** 查 signed measures annihilation deterministic functional graph、transfer operator exactness total variation tail、ultrametric matching。参照 [Koch–Zweimüller](https://mat.univie.ac.at/~zweimueller/MyPub/KochZ1.pdf) 的推前混合背景及 [Houry 等](https://proceedings.mlr.press/v238/houry24a/houry24a.pdf) 的贪心运输。这里只能按真实同日合并形成的嵌套分割相消。不能假定正整数映射的尾事件平凡，也没有已知概率平稳律可直接推出所需衰减。

**近期 AI、Lean 与修订。** 核到 [#287 v1](https://rstation.ai/problems/collatz/papers/287/v1) 的分号取向与平衡合流容量、[#355](https://rstation.ai/problems/collatz/papers/355) 两条仿射臂的永久异色、[#117](https://rstation.ai/problems/collatz/papers/117) 和 [#90](https://rstation.ai/problems/collatz/papers/90) 的有条件余数精度。未把其中的符号分离解释为本题谐和权的正负。按 [ProofAtlas V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 公开范围只用固定正非三倍数的正前驱下密度。增量 #434 原页本次仍未读到，另查搜索索引、原文与 [Open Collatz](https://opencollatz.com/component-populations.html)，不作首创声明。

**采用范围。** [R49 (49.8)、(49.10)、(49.18)](R49_signed_depth.md) 的相位与平滑、[R50 (50.24)–(50.30)](R50_true_absorption.md) 的净信号、[R61 (61.16)、(61.25)–(61.31)](R61_prefix_cutoff.md) 的真实整数版本为项目工作前件。先检验把异号抵消和进入低点拆开以后，到底有没有可能单独靠一项支付。备选关注同一奇次数下的不同字，不能混用任意终点。准备就绪。

### 补查一，跨所有未来日期、按入口时钟和稀疏读位

查 signed mass common ancestor coupling on trees、first passage signed weights、natural terminal laws、conditional sparse block parity skeleton。对照 [树上合并](https://www.normalesup.org/~foutelrodier/these_foutelrodier.pdf)、[#175](https://rstation.ai/problems/collatz/papers/175) 的终端时钟、[#12](https://rstation.ai/problems/collatz/papers/12) 的有限来源和首入律、[#194](https://rstation.ai/problems/collatz/papers/194) 的平移逆转。近期有条件字估计仍参照 [#90](https://rstation.ai/problems/collatz/papers/90)、[#117](https://rstation.ai/problems/collatz/papers/117)。本轮要求同一张有符号表的整个未来损失预算、入口前及入口后真实日期。备选把读位限制为按时间先后由已有答案决定，保留最终精确计数。准备就绪。

### 补查二，入口时钟的负部与可观测的细分割

查 uniform first hitting predecessor density lower bounds hard deadlines、signed convolution negative part 与 conditional skeleton entropy。对照 [#12 定理14](https://rstation.ai/problems/collatz/papers/12)、[#102 定理1](https://rstation.ai/problems/collatz/papers/102)、[V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 和 [符号测度讲义](https://users.math.msu.edu/users/banelson/teaching/828/ch3_notes.pdf)。项目 [R50 (50.8)](R50_true_absorption.md) 已有奇步占据和，[R52 (52.12)](R52_fork_survival.md) 已有首次进 $B$ 的绝对矩表。这里试保留任意快捷日窗核，并核准负部能否比窗宽倒数更小。第一次落到门槛与第一次进 $B$ 的事件不同。备选查在 [R61 (61.2)](R61_prefix_cutoff.md) 中记录所有等距小段的奇次，比较所需的熵预算和前读长度。准备就绪。

### 补查三，整路径的有界误差与双时钟

查 conditioned Collatz path strong coupling、functional central limit、constant mesh counts and prefix projection、synchronized relative clocks。比对 [#87](https://rstation.ai/problems/collatz/papers/87)、[#91](https://rstation.ai/problems/collatz/papers/91)、[#13 v1](https://rstation.ai/problems/collatz/papers/13/v1)、[#117](https://rstation.ai/problems/collatz/papers/117) 和 [R61 (61.1)–(61.4)](R61_prefix_cutoff.md)。跨域对照 [Völlering](https://arxiv.org/abs/1608.01511) 与 [MEXIT](https://arxiv.org/abs/1702.03917) 的最大一致耦合，实际只用有限树上自底向上的配对。新增问题是固定大间距 $d$，真实第 $N$ 日到 4 的层上按前驱密度抽样，所有完整的 $d$ 日小段可否同时保留准确奇次数，并把暂留的尾段缩短到任意缓慢增长。另试把同日类按累计奇次再细分。准备就绪。

## 62.1 固定一批源，比较整个未来

**L222。** 原点、日期、$g,m_v,E_v,L_v$ 见开头。经典圈是 $1\leftrightarrow2$。记 $Q$ 为只在 $y\ge3$ 上的 $T$ 推前，进入圈即删除。记
$$
\Phi_M=C\exp(-c\ln^2(2+M)),\quad
 f_{v,M}=1_{y\ge3}\mathcal P^v(g1_{x\le2^M}),\quad v\ge M\ge1 .
$$
常数 $C,c>0$ 下文允许改变。固定源表满足 $f_{v+1,M}=Q f_{v,M}$。写 $m_v$ 时也只看圈外。对任意 $n\ge M$ 有
$$
\|m_n-f_{n,M}\|_1+\sum_{v\ge n}\|m_{v+1}-Qm_v\|_1\le\Phi_M.        \tag{62.1}
$$
事实上把 $x>2^M$ 切为 $(2^k,2^{k+1}]$，$k\ge M$。每壳在源表中出现的日期不早于 $k+1$。在 $\lfloor k/2\rfloor$ 日按真实终点分组，[R54 (54.12)–(54.13)](R54_new_mass.md) 对 $g_0(x)/x$ 的分部求和与 $O(x^{-2})$ 修正给壳的总绝对误差
$O(\epsilon_{\lfloor k/2\rfloor}+2^{-k/2})$。真推前和删除都不增大范数。对每壳只付一次，由 [R55 (55.11)](R55_boundary_mass.md) 得 (62.1)。此处不能对同一壳在每个未来日期重复估计。

给任一圈外表 $u$，写 $A(u)=|u(4)|$，$C_z(u)=\sum_{Ty=z}|u(y)|-|\sum_{Ty=z}u(y)|,\ z\ge3$，$C(u)=\sum_z C_z(u)$。空前驱和为零。$A$ 是进圈损失，$C_z$ 是在 $z$ 合并两臂时的异号损失。令 $L(u)=A(u)+C(u)=\|u\|_1-\|Qu\|_1$。给定任意 $m>n$，有
$$
\begin{split}
 \sum_{v\ge n}|A(m_v)-A(f_{v,M})|&\le\Phi_M,\\
 \left|\sum_{v=n}^{m-1}\{L(m_v)-L(f_{v,M})\}\right|&\le2\Phi_M,\\
 \left|\sum_{v=n}^{m-1}\{C(m_v)-C(f_{v,M})\}\right|&\le3\Phi_M .
 \end{split}                                                       \tag{62.2}
$$
第一行把初始误差及每次新增误差的绝对值真实推前，任何一份误差只可能经 4 被删除一次。第二行分别望远镜，段首误差加段末误差加新壳误差至多为 (62.1) 的两倍。第三行相减。这三式一致于段长，包括无穷未来。

**精确分离。** 取 $f=f_{n,M}$，$r=m-n$。记
$$
H_r(f)=\sum_{\tau_1^*(y)\le r}|f(y)|,\qquad
 D_r(f)=\sum_{z\ge3}\min((Q^rf_+)(z),(Q^rf_-)(z)),
$$
$\tau_1^*$ 是从圈外首次到 $\{1,2\}$ 的快捷日期。令 $I_r(f)$ 是按相同入圈日分组后，组内原始正负质量较小者之和。则
$$
\begin{split}
 \sum_{v=n}^{m-1}A(f_{v,M})&=H_r(f)-2I_r(f),\\
 \sum_{v=n}^{m-1}C(f_{v,M})&=2I_r(f)+2D_r(f),\\
 \|f\|_1-\|Q^r f\|_1&=H_r(f)+2D_r(f).                               \tag{62.3}
 \end{split}
$$
入圈前一天一定到 4，同日入圈的所有正负质量已在该日之前或当日相遇。圈外各终点逐点取净值即可。若已将某些来源的绝对质量全计入 $H_r$，就不应再把它们在 4 以前的异号合并加入总损失。反之，只统计到 4 的净值又必须补回 $2I_r$。这里的 $D_r$ 只看截至当日仍在圈外的两侧。

### 补查四，修正高度最低点能否与正源同日相消

回查 [Weaver #207 v1](https://rstation.ai/problems/collatz/papers/207/v1) 的修正高度极小者及原定期限内访客禁区，相关 [#213](https://rstation.ai/problems/collatz/papers/213)、[#334](https://rstation.ai/problems/collatz/papers/334)。极小者的思路有先例。新检验把 $g$ 的符号和原日历的累计奇次一起保留，问最小者所在相位与正源能否相消、不同奇次至少要差多少。另看同日双时钟类的倒数权递推。准备就绪。

## 62.2 日期与位置可以在事后挑选

**L223。** 将进圈和每个圈外终点的损失分别记在事件 $(v,2)$、$(v,z)$ 上，分别为 $A(m_v),C_z(m_v)$。把每条输入边所带的来源追溯到真正的起始整数。在日期 $v$，位置 $y\ge3$ 的最小来源
$$
b_v(y)=\min\{x\le 2^v:T^v x=y\}
$$
不存在时取无穷。对非零圈外损失，把两臂的 $b_v$ 较大者记为事件的 $b$；进圈损失取 $b_v(4)$。不要求最小来源的符号等于该臂的净符号。

**所有 $b>2^M$ 的事件的损失总和至多 $2\Phi_M$。** 早于 $M$ 的日期不可能出现。自 $M$ 日起，所有经过某个 $x\le2^M$ 的位置称有标记。标记跟随确定轨道向前传播，进入圈即停。此时所有圈外质量均在标记上，以后未标记位置只从新增壳得到注入。两个无标记位置相遇时的损失从未标记总绝对量中扣除；未标记位置进入圈同理。未标记臂第一次流入标记位置时，最多消去该臂绝对量的两倍，此后不再成为未标记臂。因此由 (62.1) 得到全时段的界。证明允许一条路在标记内部一再改变净符号。

所有 $b\le2^M$ 的非零事件至多 $2^M$ 个。可在 $x\le2^M$ 的来源首次出现之日让它入场，每次有两条已标记的臂合并，或有一条入圈，活跃的标记位置至少减少一个，新入场总次数有界。由此全部事件按损失量降序排列，在第 $2^M$ 项以后的尾和也至多 $2\Phi_M$。例如对任意固定 $A>0$，
$$
\sum_{e:L_e>0} L_e(1+|\ln L_e|)^A<\infty .            \tag{62.4}
$$
按 $2^{M-1}<b\le2^M$ 切分，损失小于 $2^{-2M}$ 的用事件个数，其余用尾和乘 $O_A((1+M)^A)$ 即可。这里没有任何关于碰撞日期的矩界。

**整张损失表的总变差。** 对 $n\ge M>l\ge1$，把两个版本的事件损失都限制到 $v\ge n$。两表在只有至多一条臂含 $x\le2^l$ 的圈外事件及无此来源的进圈事件上，合计至多 $4\Phi_l$，因为冻结表在 $l$ 日后仍只是按相同壳注入到 $M$ 为止。其余事件的候选集合由小源的真实相遇和进圈决定，至多 $2^l$ 个，与符号和版本无关。每个局部损失是两输入在绝对值和下的 2-Lipschitz 函数，(62.1) 给单个费用 $2\Phi_M$。于是
$$
\sum_{e:\ v\ge n}|L_e-L_e^{(M)}|
      \le4\Phi_l+2^{l+1}\Phi_M
      \ll\exp[-c'\ln^2(2+\ln(2+M))] .                               \tag{62.5}
$$
最后取 $l=\lfloor c_0\ln^2(2+M)\rfloor$，$c_0>0$ 足够小。这个上界允许看完全表后再任选日期和位置，不能以单日一致小量直接对无穷日求和。

**对原题的含义。** 给任意慢增的 $M(n)\le n$，只需比较 $x\le2^{M(n)}$ 的有限条真轨道。反过来，若一项方案只找两臂中至少一臂没有小源的碰撞，它所能支取的总量已独立于猜想趋零。即使把将来所有这类碰撞都找出来，也无法直接给一个独立于 $E_n$ 的正量。

### 补查五，有限高度的真实逆向供给

为去掉 [#12 Thm 14](https://rstation.ai/problems/collatz/papers/12) 这个额外条件，改问对每个奇单位 $y\le2Y$，在固定比例的 $Y$ 壳中用 $O(1+\log Y)$ 快捷步能到它的整数，是否至少有 $\gg(Y/y)(1+\log Y)^{-C}$ 个。无首次落点要求。查 uniform odd precursor deadline、[Krasikov–Lagarias 指数及 #18](https://rstation.ai/r/collatz/posts/18)、weighted trees first passage cutsets 和近稿 [individual first landings](https://hexagonmath.org/pdf/2612.01860v1)。取得 [Valbuena 的 Lean 对照表 Cor. 1.2](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md)，按工作区先前范围采用全 Haar 归一化下有限深度单位原子的统一下界。尝试在逆树的有限字上从这个条件取种子，再反复使用较短的扩展。只把已核过条件的输入写入无附加假设一栏。准备就绪。

## 62.3 同时保留日期和奇次，单独检测逃逸

**L224。** 记 $q_v(x)=\#\{0\le i<v:T^ix\ \text{奇}\}$，$\gamma=\log_2 3,\ \theta=1-\gamma/2,\ \kappa=\ln(4/3)/2$。将表细分成
$$
m_v(y,q)=\sum_{\substack{x\le2^v\\T^vx=y,\ q_v(x)=q}}g(x).
$$
以下 $u_-=\max(0,-u)$。有不调用正前驱下密度的判据
$$
\boxed{\text{不存在向无穷逃逸的正整数轨道}
 \quad\Longleftrightarrow\quad
 \liminf_{v\to\infty}\sum_{q\ge v/\gamma,\ y\ge1}m_v(y,q)_-=0.}       \tag{62.6}
$$
事实上极限存在。若含逃逸轨的一个普通分量 $D$ 的最小整数是 $b$，它单独迫使这个极限至少为 $1/(2Cb)$，$C$ 为绝对常数。这个试验有意不计任何周期，包括可能的额外圈。

**细分和高度。** 对两个源，若在同一天到同一整数且累计奇次也一致，则以后始终如此。这是等价关系。保留 $q_j$ 是 (54.12)–(54.13) 本身允许的，因此 (62.1) 对细分表同样成立，推前时奇次按当前位置的奇偶更新。更一般地，对所有细等价类，按 $x$ 递增取 $g$ 的和得到一个绝对可和的类向量，截到 $2^M$ 的尾范数至多 $\Phi_M$。因为每个壳上类的任意符号由 $(T^jx,q_j)$ 决定，可在该壳先合并再求绝对值。部分壳也成立。不能把这一步改成对每个源取绝对值。

若正轨不最终周期，则它无重复且趋于无穷。在这样的普通分量上令
$$
V(x)=x\prod_{i\ge0:\,T^ix\ {\rm odd}}(1+1/(3T^ix)),\quad
 x\le V(x)\le Cx,\quad V(Tx)=3^{1_{x\ {\rm odd}}}V(x)/2.
$$
界由 [R39.1](R39_R40_signed_short_preimages.md) 的简单轨倒数和给出。取 $V$ 最小的 $a\in D$，则 $a\le Cb$。修正高度极小法参照 [Weaver #207](https://rstation.ai/problems/collatz/papers/207/v1)。令 $y_j=T^ja$。每个 $x\in D$ 对充分大的 $j$ 在 $t=j+r$ 日到 $y_j$，累计奇次为 $q_j(a)+s$，此后整数差 $r,s$ 不再改变。因此
$$
V(x)=V(a)2^r3^{-s}.                               \tag{62.7}
$$
这对整数唯一，由它恰好划分上述细类。每一细类只有有限多个 $x$。记该类的 $1/x$ 和、$g(x)$ 和分别为 $U_{r,s},\beta_{r,s}$，省略分量下标。全分量 $\sum_{r,s}\beta_{r,s}=\kappa d(D)$ 由 (61.21) 得。

若 $V(x)<3V(a)/2$，则 $x$ 没有奇前驱，因为该前驱的高度为 $2V(x)/3<V(a)$。故该带内只有负源。特别
$$
\beta_{0,0}\le-1/(2a),\qquad
 \sum_{r,s}|\beta_{r,s}|\ge\kappa d(D)+1/a .                          \tag{62.8}
$$
与 $a$ 同日合流的正源必有 $r=0,\ s\le-1$，即沿途的奇次**更少**，其高度是 $3^{|s|}V(a)$。即使只留奇次模 $K$，其他可混入 $(0,0)$ 的类也全有 $x\ge 3^K V(a)/C$，因而在每个固定分量内 $K$ 足够大后该格仍严格为负。这里是把同余格内的完整细类相加，尾部界没有乘类数。

**有限观测取极限。** 对每个固定逃逸源，
$\gamma q_v-v=\log_2(V(T^vx)/V(x))\to+\infty$。每个进入周期的固定源最终有 $\gamma q_v-v\to-\infty$，因为周期一周的乘法斜率严格小于 1，正的仿射常数项必须补足差额。先冻结 $x\le2^M$，其中相同细类最终合并，不同类永不合并，刚才的筛选也最终稳定。由细表的统一尾界再让 $M\to\infty$，得到
$$
\lim_{v\to\infty}\sum_{q\ge v/\gamma,y}m_v(y,q)_-
     =\sum_{D\ {\rm 逃逸}}\sum_{r,s}(\beta_{r,s})_- .                  \tag{62.9}
$$
这证明 (62.6)。同一筛选下的有符号和趋于 $\kappa\sum_{D\ {\rm 逃逸}}d(D)$。先合并不同 $q$ 会破坏 (62.8)，逐源要求沿途每个前缀都过线也未经尾界许可。

### 62.3.1 两个差值上的逆层

仍设有逃逸分量。用 $b_i(k)=2^{-i}\binom ik$，非法指标一律为零。偶前驱贡献 $U_{r,s}/2$，奇前驱的倒数和恰是 $U_{r,s-1}/2+\beta_{r,s-1}$，所以
$$
\begin{split}
 U_{r+1,s}&=(U_{r,s}+U_{r,s-1})/2+\beta_{r,s-1},\\
 U_{r,s}&=\sum_{u<r,v}\beta_{u,v}\,b_{r-1-u}(s-1-v).                \tag{62.10}
 \end{split}
$$
第二式从负端迭代，用 (61.22) 的 $\sum_s U_{r,s}\to0\ (r\to-\infty)$。因此当 $r\to+\infty$，整行相对 $\kappa d(D)b_r$ 的绝对差之和趋零。先截有限的 $(u,v)$，二项律固定平移的绝对差和趋零，余项用绝对可和性。

还有按实际高度的局部式。令 $H=\log_2 V(a)+r-\gamma s$，固定 $D$，则
$$
U_{r,s}=\kappa d(D)b_r(s)+o(H^{-1/2})\qquad(H\to+\infty).      \tag{62.11}
$$
在 (62.10) 中，若 $0\le r-1-u<H/3$ 且核不为零，则 $\log_2 V(a)+u-\gamma v\ge2H/3-1$。这些完整类的 $|\beta|$ 合计至多 $\Phi_{\lfloor H/2\rfloor}$，因为整类源都大。较早的核一致 $O(H^{-1/2})$，$b_r(s)$ 非零时也如此。截有限个固定源格，若任一核非零则 $r\ge H-O(1)$，固定移位的核差为 $O(1/H)$，由相邻二项概率的最大差 $O(1/r)$ 和一步平均得到。再放开有限截断即可。这个局部极限与 (62.8) 并存，远处的中心极限形状不排斥最小高度处的负源。

## 62.4 入口表怎样恢复相邻日的差

**L225。** 这里的 $m_v$ 恢复所有终点，包括 1、2，且把奇次合并。取 [R50 (50.1)–(50.3)](R50_true_absorption.md) 的 $B=B_{1/4}$。它包含 1，仅含正奇数，在 $[1,X]$ 有 $O(X^{1-\rho})$ 个元素，某个 $\rho>0$。记 $\tau_B$ 为快捷图上的首次入集日，有 $\tau_B(x)\le C\log(2x)$。事实上先取奇部，沿奇步 $S$ 最小化 $\log_2 S^i z+i/4$，所选日 $i\le4\log_2 z$，相应总赋值至多 $2i+\log_2 z$，由 $3z+1\le4z$ 连乘即可。

令 $H_j(z)$ 是首次在第 $j$ 日从任一正整数到 $z\in B$ 的源倒数和，$H_{-1}=0,\ e_j=H_j-H_{j-1}$。由 [R52 (52.12)](R52_fork_survival.md)，有
$$
\sum_{j,z}(1+j+\ln(2z))^A|e_j(z)|<\infty,\qquad
                 \sum_{j\ge0}e_j=\kappa\nu_B
$$
对任意固定 $A>0$ 成立，$\nu_B$ 是自然抽样下首次入集的分布。则
$$
\left\|m_n-\sum_{j=0}^{n+1}\mathcal P^{n+1-j}e_j\right\|_1
                 \ll_A (1+n)^{-A}.                                  \tag{62.12}
$$
这里的误差在所有整数终点取绝对值再加。它也适用于根据终点再决定的任何未来事件。

**证明。** 写 $a(x)=1/x,\ F_n=\sum_{j\le n}\mathcal P^{n-j}H_j$。右边欲逼近的表恰为 $F_{n+1}-F_n$。未入集表 $G_n=\mathcal P^na-F_n$ 逐终点有限。其相邻差为
$$
G_{n+1}-G_n=\mathcal P^n\left[1_{\tau_B>n}
                  \left(g-\mathcal P(a1_B)\right)\right].
$$
这是按第一步的位置反算，因源本身也必须不在 $B$。先看 $y\le 2^{2n}$。由 (61.25)，$\mathcal P^ng$ 在此与 $m_n$ 的总差任意幂小。上式中有贡献的第一步位置 $u$ 在 $2^{c n}\le u\le2^{3n}$ 内，$c>0$ 可减小。每壳 $2^k\le u<2^{k+1}$ 上 $\mathcal P(a1_B)$ 的总量为 $O(2^{-\rho k})$。取 $j=\lfloor\epsilon k\rfloor$，$\epsilon>0$ 充分小。前 $j$ 天已入集的 $u$ 至多
$$
O\big(2^j[2^{k+1}(3/2)^j]^{1-\rho}\big)
$$
个，按每个到达日的至多 $2^i$ 个前驱相加。故以指数小费用将 $\tau_B(u)>n$ 换为 $\tau_B(T^j u)>n-j$。此后全部测试都由 $T^ju$ 决定，用 (61.16) 的证明，取这个较小固定比例的 $j$ 即可。对壳求和仍任意幂小。最后在 $y>2^{2n}$，$m_n$ 为零，右表只能来自 $\ln(2z)\gg n$，由 $e_j$ 的矩界收尾。

**任意日期窗。** 对任意非负权 $w_i$，总和 1，支集 $i\ge n$，其余补 0。将 (62.12) 中 $e_j$ 的日期平移 $j$ 格，得
$$
\left\|\sum_i w_i m_i-\kappa\sum_i w_i\mathcal P^{i+1}\nu_B\right\|_1
        \ll_A n^{-A}+\sum_i|w_i-w_{i-1}| .                           \tag{62.13}
$$
用 $\sum_i|w_{i+j}-w_i|\le j\sum_i|w_i-w_{i-1}|$ 和 $e_j$ 的一阶矩，向负日延伸时将测试补零即可。宽 $h$ 的平窗因此有 $O(1/h+n^{-A})$ 的负部。将这张平均表冻结，删除经典圈后再走任意 $r$ 日，全部圈外异号损失至多负部的两倍。经 4 入圈的绝对损失与
$$
\kappa\sum_i w_i\nu_B\{i+1\le\tau_4<i+1+r\}
$$
差同阶，由 (62.2) 首行的同一证明。$B$ 内的 1 以后不会到 4。此处先平均后取绝对值，不能颠倒。平均后所需的真实吸收份额，依然取决于入口以后能否到 4。

## 62.5 光滑的时间窗可以把负部压到任意负幂

**L226。** [附录 L226a](R62_inverse_supply.md) 只从已有的单位柱下界推出一个有限日期的供给估计。此处使用其 (62.A1)。更强的首次落点输入 [#12 定理14](https://rstation.ai/problems/collatz/papers/12) 足以代用，但不作为依赖。

设 $n\ge h\to\infty$，$w_i$ 在 $0\le i\le h$ 上正比于 $\exp(-|i-h/2|/\sqrt h)$，归一成概率，其余为零。取足够小的绝对 $\delta_0>0$，$K=\lfloor h^{\delta_0}\rfloor,\ Y=2^K$，令
$$
f_Y(x)=x^{-1}(1-\sqrt{Y/x})_+,\quad d_Y(x)=1/x-f_Y(x),\quad
 W_Y^*(x)=f_Y(2x)+f_Y(2x/3)/3-f_Y(x).
$$
最后一个函数在正整数上取值，函数内部用实自变量。写
$$
U=\sum_{i=0}^h w_i m_{n+i},\qquad V=\sum_{i=0}^h w_i\mathcal P^{n+i}W_Y^* .
$$
对每个整数 $y$ 同时有
$$
\boxed{\quad |U(y)-V(y)|\le C h^{-1/4}V(y)+R(y),\quad R\ge0,\quad
      \sum_y R(y)\ll_A h^{-A}\quad(\forall A>0).\quad}                \tag{62.14}
$$
特别，$\sum_y U(y)_-\ll_A h^{-A}$，且这一上界也控制冻结后整个未来的圈外异号损失的一半。与 (62.13) 的区别在于容许乘性误差的主项为真实非负整数源的推前，任意稀少事件的加性误差都可任意幂小。这里的 $V$ 是表，与 62.3 的修正高度无关。

**分解。** $d_Y$ 总量 $O(1+K)$。实函数代入得 $W_Y^*\ge0$，且对 $x\ge Y$，
$$
W_Y^*(x)\ge [1-(\sqrt{1/2}+\sqrt{3/2})/2]\,d_Y(x).
$$
因两项中截为零的部分只使这个下界增大。$x<Y$ 时没有减项，$x\le Y/2$ 时恒为零，$x\ge3Y/2$ 时取等，故总量 $O(1)$。沿用 [R54 (54.17)](R54_new_mass.md) 的实窗思路，在 $v\ge h$ 有
$$
\|m_v-\mathcal P^v[(\mathcal P-I)d_Y+W_Y^*]\|_1\ll_A K^{-A}.          \tag{62.15}
$$
在 $x\le2^v$，源差为
$1_{x\equiv2(3)} f_Y((2x-1)/3)-f_Y(2x/3)/3$。
把第一项自变量换为 $2x/3$ 的总费用为 $O(Y^{-1})$。其余为三进最低位的零均值函数乘 $f_Y(2x/3)$，在每个 $k$ 壳上的上界和总变差都是 $O(2^{-k})$。用 (54.12)–(54.13) 的部分壳界及 (55.11)，每壳先推前 $\lfloor k/2\rfloor$ 步，在 $k\ge K-1$ 上相加即得。$x>2^v$ 上只剩替代表的尾，大小 $O(\sqrt{Y/2^v})$。取更高次的 $K$ 负幂可换成任意指定的 $h$ 负幂。

**相邻权差的逐点比较。** 望远镜后，需控制
$$
\sum_{i=0}^{h+1}|w_i-w_{i-1}|\mathcal P^{n+i}d_Y .
$$
$i\notin[h/4,3h/4]$ 的总量 $O((1+K)e^{-c\sqrt h})$。中间项有 $|w_i-w_{i-1}|\ll h^{-1/2}w_i$，平移 $O(1+K)$ 天仍在窗内，权彼此可比。$x\ge Y$ 部分由同日 $W_Y^*(x)$ 支付。对 $x<Y$，取奇部 $z$，再走一次奇数加速步到 $y=S z$，它是奇单位且 $y\le 2Y$，总快捷日数 $d(x)\ll 1+K$。对每个 $y$，
$$
\sum_{x<Y:\ S(x_{\rm odd})=y}d_Y(x)
        \le \sum_{r\ge0,\ e\ge1}\frac{3}{2^r(2^e y-1)}\ll 1/y .
$$

按 (62.A1)，每个 $y$ 有一批不同的 $u\in[2Y,256Y]$，各选一个 $b=b(u,y)\ll 1+K$，使 $T^bu=y$。该批 $W_Y^*$ 总量 $S_y\gg (1+K)^{-A_0}/y$，因为壳上 $W_Y^*(u)\gg 1/Y$。按 $W_Y^*(u)/S_y$ 分摊每个 $(x,i)$ 的需求。相应使用 $u$ 的日期下标恰为
$$
i'=i+b-d(x),\qquad T^{n+i'}u=T^{n+i-d(x)}y=T^{n+i}x.
$$
固定 $u,i',b$，则 $y=T^bu$ 唯一，对每个 $x$ 也只有一个 $i$。因此分摊给这一项的总量至多
$C h^{-1/2}(1+K)^{A_0} w_{i'} W_Y^*(u)$。
固定 $u,i'$ 可有 $O(1+K)$ 个 $b$，全部计入。取 $\delta_0(A_0+1)<1/4$，得到 (62.14)。真实整数的重用次数和日期平移都已扣除。

**边界。** 选定非负测试 $0\le F\le1$，即使根据结果选，仍有
$|U(F)-V(F)|\le C h^{-1/4}V(F)+O_A(h^{-A})$。特别可测试从当下在任意有限期限内进入经典圈。这没有证明 $V$ 在该事件上占任何给定份额，也不控制分日期取负部再相加的量。即便在假想逃逸分量上，时间平均也允许不同日差的来源相遇，(62.8) 与 (62.14) 不矛盾。

### 补查六，从有限逆层到一整条无限逆路径

查 Collatz inverse path almost sure invariance、stationary inverse laws 及 exact successful coupling tail sigma field。对照 [#127](https://rstation.ai/problems/collatz/papers/127)、[#12](https://rstation.ai/problems/collatz/papers/12)、[Valbuena 盆地表第 31 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[Thorisson 的耦合讲义](https://interacting.math.cnrs.fr/HT_book-1-7.pdf) 及补查三。具体试验是按从根出发的逆日期固定网格，网格端点累计奇次数从某个随机有限日以后全都与同一条公平游走准确相同。仅在每一个有限长度上重新耦合不能直接作出此结论。用嵌套有限分割再取紧极限，须控制一个有限区间内所有网格点同时相等的概率。准备就绪。

### 补查七，改用远处的倒数层生成真逆链

为把根 4 扩到每个固定暂态根，查 harmonic inverse chain projective laws、finite reciprocal layers、stationary prefix laws。对照 [#429](https://rstation.ai/problems/collatz/papers/429)、[#127](https://rstation.ai/problems/collatz/papers/127)、[R52 (52.11)–(52.16)](R52_fork_survival.md) 和 [R60 (60.18)](R60_empty_blocks.md)。尝试先在任意很远的一层用倒数抽样，剥去头段直到距根若干日，再把所取远层推向无穷。固定有限逆路时，只需逐点的倒数层极限。关键是剥离每段的单侧费用对全部段可和，不能把固定根的定性极限逐段累加。准备就绪。

## 62.6 每隔固定天数读一次准确奇次

**L227。** 固定整数 $z$ 暂态，即对一切 $i>0$ 有 $T^iz\ne z$。写 $P(z)$ 为最终到 $z$ 的前驱集合，$p(z)=d(P(z))$，要求 $p(z)>0$。根 4 满足条件且 $p(4)=d_1=d(G)$。记
$$
R_s(z)=\{x:T^s x=z\},\qquad
 \Pr(X_s=x)=p(x)/p(z)\quad(x\in R_s(z)),\qquad T X_{s+1}=X_s .
$$
这是同一条从 $X_0=z$ 往外读的随机逆路径。各点的前驱盆除一点外按直接前驱不交分割，所以分布相容。零密度前驱不取。记 $I_s=1_{X_s\ {\rm odd}}\ (s\ge1)$，$Q_s=\sum_{i=1}^s I_i=q_s(X_s)$。下文 $J_i$ 是公平独立 0、1 位，$B_s=\sum_{i=1}^s J_i$。概率总变差取半绝对值和。

有绝对整数 $d_0$，对任意固定 $d\ge d_0$，可在每个长 $d$ 的区间选**同一个相对位置** $e\in[1,d]$。把从根开始的读数记为
$$
\mathcal Z_j=(Q_{jd}, I_{(j-1)d+e}),\quad j\ge1,
$$
公平位的对应读数记为 $\mathcal Z_j^*$。则
$$
\boxed{\quad
 \lim_{k\to\infty}\sup_{l\ge k}
  {\rm TV}\left(\mathcal L\big(Q_{kd},(\mathcal Z_j)_{k<j\le l}\big),
          \mathcal L\big(B_{kd},(\mathcal Z_j^*)_{k<j\le l}\big)\right)=0 .
 \quad}                                                            \tag{62.16}
$$
任意固定的网格平移也成立，只把开始处不足一整段的位放进第一个累计数。在最后一个完整网格点以外，还可同时保留到某个指定 $N\ge kd$ 的总奇次 $Q_N$，适用于 $l=\lfloor N/d\rfloor$。在下文证明中直接从 $N$ 切开即可。这个结论的段数没有上限，末尾靠根处未读的天数只须趋向无穷。

### 62.6.1 固定根的两种取样

令
$$
A_{s,j}(z)=\sum_{x\in R_s(z),\,q_s(x)=j}1/x,\qquad
 D_{s,j}(z)=\sum_{x\in R_s(z),\,q_s(x)=j}g(x).
$$
首先有
$$
\sum_{s,j}|D_{s,j}(z)|<\infty,\quad
 \sum_{s,j}D_{s,j}(z)=\kappa p(z)-1/z,\quad
 \sum_j|A_{s,j}(z)-\kappa p(z)b_s(j)|\to0 .                           \tag{62.17}
$$
暂态保证一个源至多到一次。对充分高的 $k$ 壳，在 $t=\lfloor k/2\rfloor$ 日前绝不可能到 $z$。以后是否到、日期及奇次均由 $(T^t x,q_t)$ 确定。因此所有格的尾范数仍由 (54.12)–(54.13) 及 (55.11) 控制。对 $P(z)$ 使用 (61.15) 的调和恒等式，$T^{-1}P(z)=P(z)\setminus\{z\}$，即得第二式，密度存在用项目 L159。按 (62.10) 相同的偶奇两支计算，
$$
A_{s,j}(z)=b_s(j)/z+\sum_{r<s,\ i}D_{r,i}(z)b_{s-1-r}(j-1-i).
$$
固定移位的二项律在总变差下趋同，有限截断再放开即得第三式。此证明也适用于 $p(z)=0$。

设 $\delta=1/50$。由 [R39.1](R39_R40_signed_short_preimages.md) 同一简单路上的修正积界，
$$
\log_2 x=\log_2 z+s-\gamma j+O(1)
             \quad(x\in R_s(z),\ q_s(x)=j).                          \tag{62.18}
$$
故在 (62.17) 第三式加 $x\ge2^{\delta s}$ 截断仍成立，因 $\delta<\theta$。记 $\rho_s$ 为在这个高处取的测度，每点质量 $1/(\kappa p(z)x)$，它的总量趋于 1，暂不重新归一化。

用**不截断**的远层 $R_L(z)$ 上 $1/(\kappa p(z)x)$ 为源，沿途读回距根不超过 $N$ 的部分。固定 $N$，对每个 $u\in R_N(z)$，该柱质量为
$\sum_j A_{L-N,j}(u)/(\kappa p(z))\to p(u)/p(z)$。这里只有有限个 $u$，均暂态。删去低处总费用 $o_{L\to\infty}(1)$。因此对每个固定 $N$，远处 $\rho_L$ 投到根旁 $N$ 日后，确实给出上面的真逆路径律。这个极限只取一次，没有用到固定根收敛对移动根一致。

### 62.6.2 大量网格读数下的一位收缩

在正向长度 $h$ 的公平字 $w$ 上定义 $B_w$ 为仿射常数，$2^h T^h x=3^Q x+B_w$，这里 $Q$ 是该字的奇次。下标为字时 $B_w$ 与游走 $B_s$ 分开使用。任取网格相位，对该区间与所有网格段的交集分别记录准确奇次，另留每段预定的一位，越出区间者忽略。记整份读数为 $\mathbf J$，可求出 $Q$。这种读数允许在任意位置切开再合并。倒读时只将选定位置镜像。

对起始深度 $p\ge0$，给定 $\mathbf J$，比较 $B_w$ 与 $B_w+3^{Q+p}$ 模 $3^{Q+p+1}$ 的总变差，再平均，记为 $\eta_{p,h}$。只收取 $Q+p<\lfloor h/\gamma\rfloor$ 的部分记为 $c_{p,h}$。则
$$
\sum_{p\ge0}c_{p,h}^2
        \le C[\ln(2h)+(h/d+2)\ln(2d+2)].                             \tag{62.19}
$$
的确 $\mathbf J$ 的比特熵至多 $(h/d+2)\log_2(2d+2)$。已知 $Q,B_w$ 可按模 2 逐位恢复原字。又 $\mathbb E B_w=h2^h/4$，故除以 $3^{\lfloor h/\gamma\rfloor}$ 的整数商熵为 $O(\ln(2h))$，由给定均值的几何熵上界。低位三进字相对最大熵的亏损至多为这两项之和。逐位条件于更低位，循环平移与原律的距离至多为到均匀距离的两倍，Pinsker 后平方由该位条件熵亏损控制。给定读数时每一位只计一次，再用 Jensen，即 (62.19)。参见 [R55 (55.5)–(55.8)](R55_boundary_mass.md) 和 [R61 (61.2)](R61_prefix_cutoff.md)。

要得到与段数无关的强收缩，取 $p\le U$，字长 $16U$。在 $[U/2,U]$ 中任选 $d$ 的倍数 $r$，先完整给出前 $r$ 位，再取中间 $15U$ 位，余下 $U-r$ 位最后续接。把跨切点的段拆开，总变差只会因读得更细而上升。前字有 $j$ 个奇步，则中段起始深度为 $p+j$，乘以二的单位只可能改变最高位平移的方向。余段不增加距离。中段出预算费用至多
$\Pr\{{\rm Bin}(r+15U,1/2)+U\ge\lfloor15U/\gamma\rfloor\}\ll e^{-cU}$，因为 $9<15/\gamma$。

所有这些 $r$ 使中段网格相位完全相同。将上界对 $r$ 平均，得到同一列 $c_{p+j,15U}$ 按混合概率 $\pi_j=\operatorname{avg}_r b_r(j)$ 加权。当 $U\ge C d^2$ 时
$$
\max_j\pi_j\ll \frac dU\,U^{-1/2}
      \sup_j\sum_r e^{-c(j-r/2)^2/U}\ll 1/U .
$$
这里用二项点概率的高斯上界和间距 $d/2$。若只在一个固定 $r$ 处切开，就会损失这一步。Cauchy 和 (62.19) 给
$$
\max_{p\le U}\eta_{p,16U}\ll
   e^{-cU}+\sqrt{\ln(2U)/U+\ln(2d+2)/d}.                             \tag{62.20}
$$
绝对常数统一于相位及预定读位。先取 $d$ 足够大，再取 $U$ 足够大，使右端至多 $17^{-16}$。这是存在性论证，所给间距可能非常大。

### 62.6.3 真整数上可和的误差

在长 $s$ 的真路径上保留整张网格表 $\mathbf J_s$。令 $a_0=\lfloor\delta s/3\rfloor$。对于 $0\le u\le 4\sqrt s$，有
$$
\sup_{c\bmod 3^u}
 \sum_\lambda\left|\sum_{\substack{x\in R_s(z),\ x\ge2^{\delta s}\\
                     (\mathbf J_s(x),T^{a_0}x)=\lambda}}
             \frac{3^u1_{x\equiv c(3^u)}-1}{x}\right|
                     \ll_{z,d} s^{-6}.                               \tag{62.21}
$$
先处理一位平移。取 $U_0=\lceil4\sqrt s\rceil,\ U_i=17^i U_0$，在前 $a_0$ 日依次取长度 $16U_i$ 的最大可容段列，共 $m=\frac12\log_{17}s+O(1)$ 段。每一段都保留网格交段及规定读位，到最后再拼回去。此前总日数为 $U_i-U_0$，故第 $i$ 段开始时最高位深度始终 $\le U_i$。

具体的乘法理由如下。对一对起始剩余类差 $3^p$ 的质量，在模 $3^p$ 内相消。续字 $w$ 使之变为 $3^Q$ 倍旧值加同一单位倍的 $B_w$。给定这一段读数，同对的两个结果仍在同一个模 $3^{p+Q}$ 的类中。把不同字所得正负量在相同读数、相同低位类内重新配对，剩余绝对量由 (62.20) 控制。续接下一段仍可作同样配对。[R55 (55.6)](R55_boundary_mass.md) 的证明因此逐段相乘，单个被替换的三进位费用 $\le17^{-16m}=O(s^{-8})$。未用完的天数只作收缩。将指定模 $3^u$ 逐位换成均匀提升，从最高位起，已平均的更高位对输出也是均匀提升。每位比较同一低位类的三个提升，至多 $2u$ 倍上述费用。

最后按 (55.12) 还原实区间。对给定奇次数的字，真输出公区间长度为 $3^Q|I|/2^{a_0}$，仿射端点平移不超过 $3^Q$，按步距 $3^{Q+u}$ 补周期后每字只付 $O(1)$ 个端点。完整周期按读数和输出一起配对。故每个 $2^k$ 壳加权后的绝对误差
$$
O_d\big(u s^{-8}+3^u 2^{a_0-k}\big).
$$
终点 $T^{a_0}x$ 已可检查之后全部读数和恰于第 $s$ 日到 $z$。 $2^{\delta s}\le x\le 2^s z$ 只需 $O_z(s)$ 个壳，分部求和给 (62.21)。读数个数即使指数增长，因任意逐格符号已内含在配对内，不再乘一次格数。

### 62.6.4 只递推缺额

从一个远层 $s+a$ 取下正向头字，$\frac14\sqrt s\le a\le3\sqrt s$。给余下的 $y\in R_s(z)$ 加 $y\ge2^{\delta s}$ 限制。公平头字 $w$ 记奇次为 $q$，先只留
$$
a-\gamma q\ge (\theta+\delta)a/2 .
$$
删去的公平概率 $O(e^{-c a})$。给定 $w$，真前驱恰要求
$$
2^a y\equiv B_w\pmod {3^q},\qquad
     x=(2^a y-B_w)/3^q,\qquad
     x^{-1}=(1+O(e^{-cs}))\,3^q2^{-a}/y .                            \tag{62.22}
$$
因 $B_w/2^a\le(3/2)^a$ 且 $y$ 大，$x>0$，并且有余量使 $x\ge2^{\delta(s+a)}$。整数式按模 2 逐位反算保证要求的真字。用 (62.21) 去掉这一字对余段的唯一同余条件，收费 $O_{z,d}(2^{-a}s^{-6})$，各字求和不增阶。

写 $\mathcal R$ 为完整网格读数，允许在头尾切点多读一个部分段的奇次，$\mathcal R_\#$ 表示按这些读数汇总。令 $\Pi$ 把头尾读数合并成原网格。对非负有限表 $\nu,\xi$ 写 $\Delta(\nu,\xi)=\sum(\nu-\xi)_+$。由实际保留的前驱是原表的子集，得到
$$
\Delta\big(\Pi_\#({\rm Fair}_a\otimes\mathcal R_\#\rho_s),
                    \mathcal R_\#\rho_{s+a}\big)
       \ll_{z,d} s^{-6}+e^{-c\sqrt s}.                               \tag{62.23}
$$
**方向要紧。** $\rho_s$ 的总量有界。这里始终从较大的真正表中取子表来覆盖期望的公平乘积表，未取的部分无须逐层估计。若每一段都先把 $\rho_s$ 换成概率或换成前驱密度，定性误差可能不可和。缺额在合并下不增，有三角不等式，与概率取积也不增。

取 $m=kd$ 或带固定相位的网格点。从 $L$ 向下分段到 $m$。例如当前层 $t$ 满足 $t-m>2\sqrt t$ 时剥去 $\lfloor\sqrt t\rfloor$，否则一次到 $m$。对足够大的 $m$，若 $L$ 充分大，最后一段仍至少 $\sqrt m/4$ 且至多 $3\sqrt m$，因为进入末段前一次只减了 $\lfloor\sqrt t\rfloor$。各次余长互异，(62.23) 的费用总和至多 $O_{z,d}(m^{-5})$。在最靠根的 $m$ 天只留总奇次，按 (62.17) 成本为
$$
\epsilon_z(m)=\sum_j|\rho_m\{q_m=j\}-b_m(j)|=o(1).
$$
由于缺额在丢弃坐标下不增，把 $L$ 投影到所需的近根有限日数 $N\le L$。若 $N$ 不在网格点上，在 $N$ 多切一刀即可。为严谨起见，此时 (62.21) 的证明把这条额外切点单独处理，见下段。先固定 $m,N$ 令 $L\to\infty$，62.6.1 给出真概率。两侧都是概率后单侧缺额即总变差。总上界
$$
\epsilon_z(m)+O_{z,d}(m^{-5})                    \tag{62.24}
$$
与 $N$ 无关，从而证得 (62.16)。

**额外切点的细节。** 可在任意固定数目的非网格日多留累计数。在 (62.21) 内把每个碰到额外切点的整块 $16U_i$ 直接记作费用因子 1，仍可按读数和低位配对。每个切点最多牺牲一块，故只改变常数，不影响 $s^{-8}$。在首次 $a_0$ 日之后切开的读数由真终点给出。这样无需在 (62.20) 中对不齐的相位作平均。原网格若在根侧留有短残段，可一直保留其读数至最后一步再丢弃。

## 62.7 一整条无限逆路径上的同一串公平位

**L228。** 在 L227 的条件下，存在一个联合分布，两边分别为真逆路径与独立公平位序列，满足几乎必然
$$
\begin{split}
      Q_{jd}=B_{jd},\qquad I_{(j-1)d+e}=J_{(j-1)d+e}
          &\quad\text{对所有充分大的 }j,\\
 \sup_{s\ge0}|Q_s-B_s|&<\infty,\\
 \sup_{s\ge0}|\log_2 X_s-\log_2 z-s+\gamma B_s|&<\infty .              \tag{62.25}
 \end{split}
$$
这是一份耦合，日期上界不预定。随机界可以很大，不声称有有限期望。两边的序列之间有依赖，生成过程没有要求只用过去的信息。在同一固定网格的各段内，最后两式的误差最终分别至多 $d$ 和 $\gamma d+O(1)$。

**证明。** 固定 $l$，对每个 $k\le l$ 用 (62.16) 所列读数分组。随 $k$ 增大，分割变粗，因为下一网格处的累计数可从原记录中直接读到。先在最细分割的同名格中配对等量质量，再把两侧残余各自上送到父格，在父格内继续配对，最后在不读任何东西的总格完成。每一个层次中每个格内已配成的总量都恰是该格两边质量的较小者。这就是同时最大化各段一致概率的有限构造，参见 [Völlering](https://arxiv.org/abs/1608.01511)。将有限路径各自按原条件分布续至无穷。取 $l\to\infty$ 的对角子列，使所有有限柱上的配对概率收敛，有限字空间的相容性给出共同无限律，保留原边缘。

固定 $k$ 及 $L\ge k$，在 $k$ 至 $L$ 的全部要求相等的概率至少为一减 (62.24)，因为 $l\ge L$ 的较长要求已经有这个界。令 $L\to\infty$，再令 $k\to\infty$，得到第一行。网格内任意两串位的增量差至多 $d$，此前有限段取最大值即可，由 (62.18) 得高度结论。这里不能从每个 $j$ 单独的错误概率趋零直接推断最终同时相等。

**两个推论。** ① 以真逆链为边缘，$(\log_2 X_{\lfloor Nt\rfloor}-\theta\lfloor Nt\rfloor)/((\gamma/2)\sqrt N)$ 线性插值后在 $[0,1]$ 弱收敛到标准布朗运动。由独立位的迭代对数律，同一逆链几乎必然
$$
\limsup_{s\to\infty}\frac{\log_2 X_s-\theta s}
                   {(\gamma/2)\sqrt{2s\ln\ln s}}=1,\qquad
 \liminf_{s\to\infty}\frac{\log_2 X_s-\theta s}
                   {(\gamma/2)\sqrt{2s\ln\ln s}}=-1 .
$$
② 对根 4，把 $X_N$ 的路径改回正向读。它前 $j$ 日的奇次是 $Q_N-Q_{N-j}$，与倒读公平字在全部 $0\le j\le N$ 上之差，一致不超过 (62.25) 第二行随机界的两倍。这对所有 $N$ 同时成立。并不要求倒读后的公平字在不同 $N$ 间互相独立。

### 62.7.1 接回上轮的临界窗

仍取根 4，$t=\lfloor\theta N+u(\gamma/2)\sqrt N\rfloor$，$u$ 固定，$h\to\infty,\ h=o(\sqrt N)$，$E=\{X_N>2^{t+h}\}$。对正向头 $t$ 日，以 $t$ 为右端对齐网格，取所有段的准确奇次数及各段固定位置的奇偶，开头可有不足一段的余数。统记为 $D_t$，从它能得到 $q_t$。公平字给读数分布 $\pi_t$。设
$$
F_N(j)=\Pr_{Z\sim b_{N-t}}\{j+Z<(N-t-h)/\gamma\}.
$$
则
$$
\sum_a\left|\Pr(D_t=a,E)-\pi_t(a)F_N(q_t(a))\right|\to0,\qquad
 \sum_a(\Pr(D_t=a,E)-\pi_t(a))_+\to0.                                \tag{62.26}
$$
取距根 $N-t$ 为第一个网格点，相位只有 $d$ 种，(62.16) 同时给 $Q_{N-t}$ 和全头段各读数与公平律的总变差。由 (62.18) 把 $E$ 换成总奇次过线仅有常数宽的歧义带，二项最大原子趋零。在公平律中，靠根的 $N-t$ 日与头段独立，故得第一式，$F_N\le1$ 给第二式。允许依据这整张表的任意筛选。它解决 [R61 (61.9)](R61_prefix_cutoff.md) 的这个投影，仍未同时保留同一段内所有排列。

### 62.7.2 间距不能任意小

**L229。** 对长度 $N$ 真逆链，取从距根 $o(N)$ 处至 $N$ 的所有完整网格段。公平侧每段读数熵以比特计
$$
h_d=H(b_d)\quad\text{只取奇次},\qquad
      h_d=1+H(b_{d-1})\quad\text{另取一位}.
$$
对其中任一方案，若其 $h_d>d\theta$，对应的真表与公平表总变差趋 1。事实上 (62.17) 与远层投影，或已证的任一大间距 (62.25)，给 $X_N\le 2^{(\theta+\epsilon)N}$ 的概率趋一。给定 $X_N$ 决定整个真字，故上述读数至多有这么多种典型输出。公平侧各完整段独立，负对数概率的大数律给任意 $2^{(\theta+\epsilon)N}$ 个输出的总概率趋零，只要 $\epsilon>0$ 足够小。取两侧概率之差即得结论。即使假设只要求最终的逐段准确一致，若有这种耦合，取从 $\lfloor\sqrt N\rfloor$ 日之后的完整段就会产生矛盾。

[有理界计算](../../runs/R62_losses.md) 给仅取奇次时 $1\le d\le14$ 全部不可能，另取一位时 $1\le d\le20$ 全部不可能。$15,21$ 只表示此障碍已不再排除相应情形，未给最佳值。对完整真字，典型熵率的上限约 $0.20752$ 比特/日。不能从累计数的有界误差推出逐位都近似独立。

### 补查八，沿假想逃逸轨道移动根

查 moving roots inverse Collatz parity depth、random walk initial displacement total variation cutoff，对照 [R61 (61.20)–(61.22)](R61_prefix_cutoff.md)、[#207](https://rstation.ai/problems/collatz/papers/207/v1)、[#127](https://rstation.ai/problems/collatz/papers/127) 和[随机游走讲义](https://ocw.mit.edu/courses/18-366-random-walks-and-diffusion-fall-2006/2144e37dac6cbdfe73a59b77a46bfb36_lecture16.pdf)。新问题是 $z_j=T^ja$ 若沿逃逸轨移动，距根 $m=j+r$ 时的累计奇次及之后的整套网格读数究竟还需多久才接近公平律。核对 $r\ll j^2,\ r\asymp j^2,\ r\gg j^2$ 三个范围，尤其区分移动前已有的确定奇次与逆读的新波动。准备就绪。

### 补查九，同一整数在两天的首次到达

对单个整数 $z$ 的所有首次到达日和奇次找统一倒数质量估计。查 inverse exact first hitting large deviation arbitrary target，以及 [#12](https://rstation.ai/problems/collatz/papers/12)、[Individual first landings](https://hexagonmath.org/pdf/2612.01860v1)、[R51 (51.23)](R51_cross_prefix.md)、[R61 (61.30)–(61.31)](R61_prefix_cutoff.md)。过高度门槛、进入集合与首次到同一指定整数不同。改用同一 $z$ 的 $m,2m$ 两个首次层，同时要求奇次大于半数加超平方根偏差，不读未来回返条件。检查短到达对统一壳尾的代价和目标本身在逆算时恰须扣去的第一次回返。准备就绪。

## 62.8 如果存在逃逸，固定根结论有多不一致

**L230。** 设 $a$ 逃逸，$z_j=T^ja$，$c_j=q_j(a)$，$D$ 为其分量。$a$ 无须取极小者。只在 $j$ 充分大时使用真逆链，此时 $p(z_j)\to d(D)>0$，见 (61.21) 前后与 V005。取 $m=j+r,\ r\to\infty$。从 $z_j$ 逆读，记在第 $m$ 日的累计奇次和此后每 $d$ 日的新增奇次及一位为 $\mathcal T_{j,m}$，可一直读到无穷。则其分布在总变差下距离下列分布趋零
$$
\big(c_j+{\rm Bin}(r,1/2),\
               \text{此后独立公平位的分段读数}\big).                  \tag{62.27}
$$
因此，若比较对象从根开始就使用公平位，包含第 $m$ 日的累计奇次，则整表的总变差是
$$
\boxed{\quad
      2\Phi\left(\frac{c_j-j/2}{\sqrt{j+r}}\right)-1+o(1).
       \quad}                                                        \tag{62.28}
$$
$\Phi$ 为标准正态分布函数，$j,r\to\infty$。误差不随后续读表长度增长。仅比较当天的累计数也得到同式。

**证明。** 先在假想轨上固定较晚的 $z_i$，使 $p(z_i)>0$。在从 $z_j$ 出发的逆链中，以概率 $p(z_i)/p(z_j)$ 在第 $j-i$ 天到达 $z_i$。这段逆路完全确定，累计奇次 $c_j-c_i$。此后条件律恰为从 $z_i$ 出发的真逆链。余下 $r+i$ 日的累计奇次和再往后的全套读数由 (62.16) 给出，有限表的一致界延至无穷表可用递增有限柱逼近，或取 62.7 的同时配对。固定 $i$ 时，${\rm Bin}(r+i,1/2)-c_i$ 和 ${\rm Bin}(r,1/2)$ 的总变差趋零。先放 $r,j$，再放 $i$，遗漏概率的上极限至多 $1-p(z_i)/d(D)\to0$。得 (62.27)。这里必须先固定旧根。

由 (62.7) 的伸缩律，$\gamma c_j-j\to+\infty$，从而
$$
(1/\gamma-1/2)j\le c_j-j/2\le j/2
$$
最终成立。若均值差与标准差之比趋无穷，两个二项分布在均值中点两侧的错误概率趋零。若该比值有界，则 $j=O(\sqrt{j+r})$，$r/(j+r)\to1$。用 Stirling 在固定倍标准差内把两列概率换成各自正态的单位格积分，放开窗口后两方差可取相同。均值相差 $c_j-j/2$，共同标准差 $\sqrt{j+r}/2$，交点在均值中点，积分给 (62.28)。一般序列按这两种子列处理。共同的独立后段不改变距离。

**三个范围。** $r=o(j^2)$ 时距离趋 1，$r/j^2\to\infty$ 时趋 0，在中间尺度依赖真实的 $c_j/j$。当 $r$ 有界且 $m\to\infty$，同样先固定 $i$ 即知奇次集中在 $c_j+O_{\mathbb P}(1)$，距离趋 1。因而不能借助求得更快的固定根收敛速度，未经新论证就把它用于任一移动根。以下把这个偏移写成完全不使用未知 $p(z)$ 作权的整数试验。

## 62.9 两个首次层直接测出最大的逃逸分量

**L231。** 对任意正整数 $z$，包括在圈上的点，令 $\tau_z(x)=\inf\{i\ge0:T^ix=z\}$。取任意确定的阈值 $h_t/\sqrt t\to\infty,\ h_t/t\to0$，例如 $h_t=t^{2/3}$。置
$$
\begin{split}
 A^*_{t,q}(z)&=\sum_{\tau_z(x)=t,\ q_t(x)=q}1/x,\qquad
 H_t(z)=\sum_{q>t/2+h_t} A^*_{t,q}(z),\\
 K_m&=\max_{1\le z\le 2^{2m}}\min\{H_m(z),H_{2m}(z)\},\qquad
 p_*=\sup_{D\ {\rm 逃逸}}d(D).
 \end{split}
$$
空上确界为 0。则有
$$
\boxed{\lim_{m\to\infty}K_m=\kappa p_* .}           \tag{62.29}
$$
这是有限表的极限，来源至多 $2^{4m}$，只检验到达前的轨段。可把最大值改成对全部正整数取上确界，结论相同。取最小值的两个样本须在**同一目标**上，但来源分别首次在这两天到达，互不重复。与 (61.31) 相比，不用三角平均，不测未来的短回返，不用相邻日有符号源作最终观测。在 G001 中，$\liminf K_m=0$ 等价于排除逃逸，仍须另排额外圈。

### 62.9.1 一个目标上的全日期误差，可以统一于目标

记 $D^*_{t,q}(z)$ 为 $A^*_{t,q}$ 将 $1/x$ 换成 $g(x)$ 的版本。对所有 $z$ 有
$$
\sup_z\sum_{t,q}\left|\sum_{\substack{x>2^M\\\tau_z(x)=t,\ q_t(x)=q}}g(x)\right|
                          \le\Phi_M .                                \tag{62.30}
$$
取 $k$ 壳和 $l=\lfloor k/2\rfloor$。无论 $z$ 在哪里，前 $l$ 日到 $z$ 的源总数至多 $\sum_{i\le l}2^i$，绝对费用 $O(2^{l-k})$。略去早到限制，统一按 $T^lx$ 后的首次到 $z$ 来分组，日期与奇次加回 $l,q_l$。即使目标周期性回返，这个替代至多再次误计上面的早到源各一次。余下由 (54.12)–(54.13)、(55.11) 即得。这里对目标取上确界，未把不同目标的早到费用加在一起。

记 $\pi(z)$ 为正的首次回返日，不返回取无穷。这里不用筛选目标。由第一步反算，得到对所有 $n\ge0$ 的恒等式
$$
\begin{split}
 A^*_{n,q}(z)
   ={}& b_n(q)/z+\sum_{t<n,i}D^*_{t,i}(z)b_{n-1-t}(q-1-i)\\
    &-1_{\pi(z)\le n} b_{n-\pi(z)}(q-q_{\pi(z)}(z))/z .               \tag{62.31}
 \end{split}
$$
指示为零时整项省略。因为偶、奇前驱仍给 (62.10) 的递推，但若倒推的第一步来源就是 $z$，它在第零天已经命中，只在 $n=\pi(z)$ 的递推中须扣一次，此后按二项核传播这一项。故最后一项是单个校正。特别，在 (62.31) 中将 $D^*$ 截至 $x\le2^M$，每个 $n,z$ 的**整行**绝对误差均至多 $\Phi_M$。任意固定 $z$ 上 $H_n(z)\to0$，因为每一个固定源和回返项都是固定移位的二项核，而 $h_n/\sqrt n\to\infty$。先固定小源再放开即可，未对周期长度取一致速度。

### 62.9.2 移动目标上的未归一化奇次表

若 $z_j=T^ja$ 沿某条逃逸轨移动，则对任意 $j,r\to\infty$
$$
\sum_q\left|A^*_{j+r,q}(z_j)
           -\kappa d(D)\,b_r(q-c_j)\right|\to0 .                     \tag{62.32}
$$
证明与 (62.27) 的抽样不同。对有限 $x\le2^M$，属于 $D$ 者最终在 $j+u(x)$ 日到 $z_j$，奇次为 $c_j+v(x)$，其余永远不到。代入 (62.31)，每个留下的核相对 $b_r(\cdot-c_j)$ 仅有固定移位。$1/z_j\to0$，且无回返。用 (62.30) 放开小源，由 $\sum_{x\in D}g(x)=\kappa d(D)$ 得式。另一方面若 $n-j\to-\infty,\ j\to\infty$，则整行总质量趋零，因为每个固定小源尚未到达。

**下界。** 取 $j=\lfloor m/2\rfloor$。每个固定逃逸分量中的 $a$ 均给 $z_j\le(3/2)^j(a+1)\le2^{2m}$ 最终成立。对 $n=m,2m$ 同用 (62.32)。两行均值相对 $n/2$ 的位移为 $c_j-j/2\gg m$，超过 $h_n$ 加上任意固定倍标准差。故两项都趋于 $\kappa d(D)$。

**上界。** 若某个子列上的最小值超过固定 $\epsilon>0$，选相应目标，可假设它们趋于无穷，因为固定目标的超额尾趋零。取 $\Phi_M<\epsilon/3$。由 (62.31)，$H_m(z)$ 中必有一个 $x\le2^M$ 在 $t<m$ 日到 $z$，否则只余 $1/z+\Phi_M$ 的上界。再取子列固定这个 $x$。它访问无界多的不同整数，故必逃逸，且这些目标均为 $z_j=T^jx$，$j=t\to\infty,\ j<m$。这时 **第二日 $2m-j\ge m$** 有足够余量套 (62.32)，于是 $H_{2m}(z_j)\le\kappa d(D)+o(1)$。证明完成。若只看第一日，$m-j$ 可以有界，(62.10) 的有限行和未必已有正端极限，不可直接替换成 $\kappa d(D)$。

**对照。** 第二日也可以是 $\lfloor C m\rfloor$，固定 $C>1$。这说明需要的是第一日先锁定一个有限小源，再给第二日留出增长的余量。所有使用 (62.27)–(62.32) 的逃逸情形都是条件推论。两日读数分离了逃逸和周期，本身尚不提供 $K_m=o(1)$。

### 补查十，能否只看一天且恰好一个奇次

查 exact inverse local limit moving endpoint、[终端逆律 #127](https://rstation.ai/problems/collatz/papers/127)、[首次到 1 的奇次差 #211](https://rstation.ai/problems/collatz/papers/211/v1)，回看 [R52 (52.15)–(52.19)](R52_fork_survival.md)。目标改为任意终点、只看第 $m$ 日和 $q=\lceil11m/20\rceil$ 这一格，保留所有真实整数前驱。这个比例大于 $1/2$，小于 $1/\log_2 3$。对应的逆尺度本身已指数大。分别检验首次与允许重复访问的版本，尤其看非经典圈是否会在同一格上累积而经典圈不会。准备就绪。

## 62.10 一天、一个奇次数，同时检验两类反例

**L232–233，本轮主结果。** 下标 $m$ 表示快捷 $T$ 的天数，奇输入从第 0 天数到第 $m-1$ 天。固定
$$
k_m=\lceil11m/20\rceil,\qquad h(m,z)=\log_2 z+m-\gamma k_m .
$$
对 $m$ 充分大 $h(m,z)\asymp m$ 一致于 $3\le z\le2^m$。置
$$
\begin{split}
 J_m^*&=\max_{3\le z\le 2^m}\sqrt{h(m,z)}
           \sum_{\tau_z(x)=m,\ q_m(x)=k_m}1/x,\\
 J_m&=\max_{3\le z\le 2^m}\sqrt{h(m,z)}
           \sum_{T^m x=z,\ q_m(x)=k_m}1/x .
 \end{split}
$$
两者只相差是否要求首次到达。源都不超过 $2^{2m}$，每个 $m$ 均为有限整数问题。令 $\theta=1-\gamma/2$，$p_*$ 如 (62.29)。则
$$
\boxed{
 \lim_m J_m^*=\sqrt{2\theta/\pi}\,\kappa p_* ,\qquad
 \lim_m J_m=
 \begin{cases}
     \sqrt{2\theta/\pi}\,\kappa p_* &\text{没有额外圈},\\
     +\infty &\text{存在额外圈}.
 \end{cases}}                                                       \tag{62.33}
$$
后一情形实际上有 $J_m\gg_{\rm cycle}\sqrt m$。所以不必计算 $h$ 或判别首次，最终充分必要条件可写成
$$
\boxed{\quad
 G001\ \Longleftrightarrow\
 \liminf_{m\to\infty}\sqrt m\,
     \max_{3\le z\le2^m}
       \sum_{\substack{T^mx=z\\q_m(x)=\lceil11m/20\rceil}}\frac1x=0 .
       \quad}                                                       \tag{62.34}
$$
去掉 1、2 是定义的一部分。其余所有终点不作周期筛选。$55\%$ 只为选定单一有理数，满足 $1/2<11/20<1/\log_2(10/3)<1/\gamma$。这个判据不要求先解决额外圈，仍须证明左侧未知时右边的上界。下面的证明独立于 L225–230 及附录，只用 (62.30)–(62.31)、简单轨修正、分量恒等式与固定非三倍根的正前驱下密度等原有输入。

### 62.10.1 局部尺度的统一小源近似（L232）

令 $\lambda=1-(11/20)\gamma>0,\ \epsilon=\lambda/4$。看 (62.31) 的 $n=m,\ q=k_m$。首项指数小。对 $t>(1-\epsilon)m$，只有 $i\le k_m-1$ 可能贡献。首次到 $z$ 前的各点无重复，因此由 R39.1
$$
\log_2 x\ge\log_2 z+t-\gamma i-O(1)\ge \lambda m/2 .
$$
于是所有这些项连同其核的绝对贡献至多 $\Phi_{\lfloor\lambda m/3\rfloor}$，用 (62.30) 时每个涉及的格内**全部**来源均在截断以上。较早的核一致 $\ll_\epsilon m^{-1/2}$，故用 (62.30) 将其中的 $D^*$ 截至 $x\le2^M$，代价 $\ll_\epsilon m^{-1/2}\Phi_M$。保留回返项
$R_m(z)=1_{\pi(z)\le m}b_{m-\pi(z)}(k_m-q_{\pi(z)}(z))/z$，得到
$$
\begin{split}
 A^*_{m,k_m}(z)+R_m(z)
  &=\sum_{\substack{x\le 2^M\\t=\tau_z(x)\le (1-\epsilon)m}}
       g(x)b_{m-1-t}(k_m-1-q_t(x))\\
  &\quad + O(m^{-1/2}\Phi_M)+o(m^{-1/2}).                            \tag{62.35}
 \end{split}
$$
最后小量一致于 $z$，足够大 $m$ 后也可统一于 $M$。回返项非负，上界中直接舍掉。任一固定目标 $z$ 的右侧有限和在乘 $\sqrt m$ 后趋零，因每个固定源都有固定到达日或永不到，而 $k_m-m/2$ 线性增大。放开 $M$ 即得 $\sqrt m A^*_{m,k_m}(z)\to0$。

**锁定大值的来源。** 若沿子列有 $\sqrt{h(m,z)}A^*_{m,k_m}(z)>\eta>0$，则可令 $z\to\infty$。取固定 $M$ 使 (62.35) 截断误差乘 $\sqrt{h}$ 后低于 $\eta/3$。有限小源中必有一个在某个 $j\le(1-\epsilon)m$ 日到达，取子列固定这个源 $a$。因 $z\to\infty$，它逃逸，且 $z=z_j=T^ja,\ j\to\infty$。尤其此时 $R_m(z)=0$。

**移动根的单格精度。** 设 $r=m-j\ge\epsilon m$，$c_j=q_j(a)$。则
$$
A^*_{m,k_m}(z_j)
         =\kappa d(D)b_r(k_m-c_j)+o(m^{-1/2}).                       \tag{62.36}
$$
重做 (62.35) 时把早晚分界换成 $(1-\epsilon/2)m$，以便每个固定小源的偏移都在早段。属于 $D$ 的源在 $j+u$ 日以 $c_j+v$ 次奇步到 $z_j$，$u,v$ 固定。其核与显示核差 $O_{u,v}(1/m)$，用 (62.11) 后的相邻概率界。先固定更大的截断再放开，(61.21) 即给 (62.36)。仅有 (62.32) 的 $o(1)$ 不足以代替此论证。

由 (62.18) 的同一路径计算
$$
h(m,z_j)=r-\gamma(k_m-c_j)+\log_2 a+O(1).
$$
若 $|k_m-c_j-r/2|/\sqrt r$ 无界并沿子列趋无穷，乘 $\sqrt h$ 后的二项概率趋零。其余有界子列上 $h/r\to\theta$，且 $\sqrt r\,\max b_r\to\sqrt{2/\pi}$。所以所有正的上极限均至多 $\sqrt{2\theta/\pi}\,\kappa p_*$。

**反过来，每个充分大 $m$ 都能精确对中。** 固定逃逸分量中的 $a$。沿其轨道，整数 $2c_j-j$ 从 0 出发，每日增减 1。它在 $j=\lfloor m/2\rfloor$ 时至少为
$$
(2/\gamma-1)\lfloor m/2\rfloor-O_a(1)
                   > 2k_m-m
$$
对充分大 $m$ 成立，由 $T^ja\ge1$ 及简单轨修正积界即可。取第一次达到 $2k_m-m$ 的 $j$，则 $j\to\infty,\ j\le m/2$，且 $k_m-c_j=(m-j)/2$ **精确成立**。目标 $z_j$ 最终在所取范围内，(62.36) 给恰好所需的下界。再取分量上确界，证明 (62.33) 第一式。这里要用的是偏差穿过整数水平，不要求逃逸轨具有任何渐近奇次频率。

### 62.10.2 放开首次条件后额外圈的贡献（L233）

没有额外圈时，每个 $z\ge3$ 暂态，所以 $J_m=J_m^*$。反设有额外圈 $\mathcal C$，长 $l$，每周奇次比例 $\alpha$。圈上整数都至少 3。沿一周连乘得到
$$
2^l=\prod_{u\in\mathcal C,\ u\ {\rm odd}}(3+1/u)
           \le(10/3)^{\alpha l},\qquad \alpha>11/20 .
$$
取圈上一条奇前驱边进入 $y$。其另一个前驱 $b=2y$ 不在圈上，且 $3\nmid y$，故 $b$ 暂态且 $p(b)>0$。从 $b$ 开始的 $s$ 天奇次为 $q_s(b)=\alpha s+O_{\mathcal C}(1)$。

用 (62.31) 还需一个固定根局部式。对固定暂态根 $b$，一致于 $|i-n/2|\le C\sqrt n$，
$$
A_{n,i}(b)=\kappa p(b)b_n(i)+o_{b,C}(n^{-1/2}).            \tag{62.37}
$$
这里 $A=A^*$。证明与 (62.35) 同样，在晚段 $t>(1-\theta/4)n$ 有 $t-\gamma i\ge\theta n/2$，故由 (62.30) 收尾。早段截断有限源并作固定平移，这次要保留初项 $b_n(i)/b$。由 (62.17) 得系数 $1/b+\sum D_{t,j}(b)=\kappa p(b)$。这也给出 R52 固定根型局部式的另一证明。

令
$$
\xi=\frac{\alpha-11/20}{\alpha-1/2}\in(0,1).
$$
对每个 $|n-\xi m|\le\sqrt m$，从先在第 $n$ 日到 $b$ 的源中取奇次
$i=k_m-q_{m-n}(b)=n/2+O_{\mathcal C}(\sqrt n)$ 者。它们恰在第 $m$ 日以 $k_m$ 个奇输入到达圈上，且由 (62.37) 每个 $n$ 的倒数质量至少为 $c_b/\sqrt m$。各 $n$ 的源集合不交，因为 $b$ 暂态。约 $\sqrt m$ 个日期相加，分给固定 $l$ 个目标，至少一个目标的质量有正的常数下界。所有圈点最终均在最大值范围内，乘 $\sqrt h$ 得第二式。无需对圈长作统一上界。

**含义与缺口。** 当天所有奇偶字按公平模型看，恰有 $55\%$ 奇步是指数罕见事件。这里按指定真终点收集全部逆字，其合法性和源倒数权会改变比例，不能套用公平字的尾界。(62.35) 给首次层 $O(m^{-1/2})$，要解决 (62.34) 须把全部真实层压成子列上的 $o(m^{-1/2})$。把 $O$ 换成 $o$ 包含了全部未解内容。

### 补查十一，把 55% 的单格化成两个整数问题

查 inverse maximum multiplicity fixed odd count affine word offset，并对照 [R26 P2601–2604](R26_syracuse_harmonic_head.md)、[R52 (52.17)–(52.19)](R52_fork_survival.md)、[Valbuena 的有限导子估计范围](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/growing-deficit-lean-claims.md) 及 [T007](../../tasks/T007_cycle_arithmetic.md)。这次留的是从 0 开始的 $m$ 个位置中恰好 $k_m$ 个奇位置，终点 $3\le z\le Z_m$ 远小于 $3^{k_m}$。问能否只查一个剩余类的词数和一个整数差的最小值，且严格分开两种证据。准备就绪。

## 62.11 一个余数直方图和一个最小正差

**L234。** 写 $k=k_m,\ b=2k-m,\ Z_m=\lfloor m(3/2)^b\rfloor$。在 (62.33) 与 (62.34) 中均可把上限 $2^m$ 换成 $Z_m$。上界直接继承，额外圈固定。对逃逸的对中日 $j$，$2c_j-j=b,\ j\ge b$。故
$$
z_j\le C a\,3^{c_j}2^{-j}
      = C a\,3^{b/2}(\sqrt3/2)^j\le C a(3/2)^b\le Z_m
$$
最终成立。$C$ 来自 R39.1，$a$ 固定。对足够大的 $m$，$Z_m<3^k$，对数长度仅约 $0.0585m+\log_2 m$。

对每个字的奇位置 $0\le a_1<\cdots<a_k<m$，记
$$
B_w=\sum_{i=1}^k3^{k-i}2^{a_i},\qquad
 z_w=[2^{-m}B_w]_{3^k}
$$
其中括号取最小非负余数。仅保留 $3\le z_w\le Z_m$。每个保留字**恰好一个**终点和起点，且
$$
x_w=(2^m z_w-B_w)/3^k\in\mathbb N_{>0},\qquad
  x_w\le m(4/3)^{m-k}.                                               \tag{62.38}
$$
由末位倒读，每遇偶步取 $2z$，每遇奇步取 $(2z-1)/3$。同余式先保证末个奇步可整除，消去该步后同样递推。正整数上的合法逆步均保持正性并有规定奇偶性，故差必正。大小用 $2^m Z_m/3^k$ 化简。反向任一真路径都给这些整数，字与 $(x,z)$ 一一对应。仅在 $Z_m<3^k$ 时一个字不用再试其余提升。

置 $N_m(z)=\#\{w:z_w=z\}$，并记
$$
L_m=\min_{\text{保留字}}\frac{2^m z_w-B_w}{2^m z_w},\qquad
 D_m=\frac{\sqrt m\,3^k}{2^m}\max_{3\le z\le Z_m}\frac{N_m(z)}z .
$$
无字时取 $L_m=1,\ D_m=0$。与 R52 的中心量使用不同局部记号。则
$$
\begin{split}
  \text{没有额外圈}&\ \Longleftrightarrow\ \liminf_m L_m>0,\\
  G001&\ \Longleftrightarrow\
       \big(\liminf_m L_m>0\big)\ \text{且}\ \big(\liminf_m D_m=0\big).
                                                                    \tag{62.39}
 \end{split}
$$
**证明。** 没有额外圈时，终点在 1、2 外，整段没有重复。差的比例是修正积的倒数，R39.1 给统一下界。反之在假设的额外圈上从某个固定 $y$ 开始走，取第一次达到 $k$ 个奇输入的长度 $l_m=k/\alpha+O_{\mathcal C}(1)<m$。前置 $m-l_m$ 个偶步，从 $x=2^{m-l_m}y$ 出发。终点为圈上点，最终都在范围内。因 $\alpha<1/\gamma$（一周含正修正），这条路的差比例
$$
(y/z)\,3^k2^{-l_m}\le C_{\mathcal C}2^{-(1/\alpha-\gamma)k}
$$
指数趋零。所以最小差只有统一正下界和指数小这两种情形。最后在缩窄后的范围，(62.34) 中的量夹在 $D_m$ 与 $D_m/L_m$ 之间，证明第二式。特别可把第一条件弱化为无界多的 $m$ 满足 $L_m\ge 1/m$，仍等价。没有用最小差给出实际常数。

**一次反向检验。** 若有逃逸，即使同时有额外圈，在第一次对中的暂态根上仍由 (62.36)、R39.1 得 $D_m\gg_D1$。故抑制这些直方图峰可独立排逃逸。相反，单条轨道给 $D_m$ 的份额至多 $\sqrt m\,3^k/2^m$，指数小，不能借 (62.39) 中的计数测试省去小差问题。第一式单独处理 C002，第二个小量只需要压住一个形状确定的上界
$$
N_m(z)\le o(1)\,z\,2^m/(3^k\sqrt m)
                         \qquad(3\le z\le Z_m)                       \tag{62.40}
$$
在共同子列上一致成立。所有字在全部 $3^k$ 个余数上的平均为 $\binom mk/3^k$。相对这个平均，(62.40) 允许约 $z\,2^{m(1-H_2(11/20))}$ 倍的增长再乘 $o(1)$，这里 $H_2$ 为二元熵。平均值演算没有给指定小正余数的逐点上界。全模数的最坏峰也可能发生在不属于此区间的余数。应保留实际整数 $z$ 的权和范围。
