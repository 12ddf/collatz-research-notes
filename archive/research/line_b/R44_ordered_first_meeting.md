# Collatz R44｜指定晚会合的两源计数

2026-12-04（Asia/Shanghai）。续 [R43](R43_high_mass_branch_increment.md)。研究聚焦于配对法是否能从固定正质量的旧盆地推出沿同一真实轨道的新增质量。台账已有逐条登记实际使用的外部主结论、精确条件和用途的规则，见 [04_SOURCES](../../04_SOURCES.md#后续审计卡必填项)。本轮沿用。

## 文献开工检查

| 字段 | 实际核对 |
| --- | --- |
| 攻关目标与影响 | 取快捷映射 $T$。在同一无重复实际轨道上取先后出现的奇单位点 $a,b$，$b$ 非周期，$P(a)\subset P(b)$，新源为 $E=P(b)\setminus P(a)$。要比较这样的真整数源对：第一臂先访问 $a$，二者第一次实际公共状态在 $a$ 之后、不晚于 $b$，第二臂不经过 $a$。两臂以各自时钟首次到公共状态，先避免把同一来源多次计算，再问高质量 $d(a)\ge\varepsilon$ 是否提供足够新增比例。沿同一主轨的目标是可加总发散，见 R23、R38。 |
| 本题检索 | 实际查询 Collatz first meeting fixed after smaller protected late merger prescribed orbit source、site:rstation.ai first meeting source ordered anchor old branch avoidance、Collatz pair crossing predecessor merger old trajectory conditional paired arrivals。#178 已有对任意较小完整轨的异步首会合，#179 构造差四且两臂早期任何时刻均不相交的真源对；其固定指定目标在共同尾，方向与本目标相反。#180 的多访客钟按指定同余层和总体样本计；#219 对大多数原始起点列出所有真实远低源及最早接触时间，仍容许指定轨在例外集内。#215 给受限汇点树合流图案，#213 的峰分布基于可变代表。这些结果已覆盖一般首合流与择代表构造。只比较指定旧锚之后的真差集及给定同一轨的量词。[#178](https://rstation.ai/problems/collatz/papers/178/v1) · [#179](https://rstation.ai/problems/collatz/papers/179/v1) · [#180](https://rstation.ai/problems/collatz/papers/180) · [#219](https://rstation.ai/problems/collatz/papers/219/v1) · [#215](https://rstation.ai/problems/collatz/papers/215/v1) · [#213](https://rstation.ai/problems/collatz/papers/213/v1) |
| 按形式跨领域 | 初查不带题名，查询 two paths same directed tree first common ancestor weighted pair counts、coalescing random walk ordered first intersection boundary before designated site、Markov chain intersections loop erased weighted second moment。Tarjan 的最低共同祖先算法可作有限森林查重接口。Lyons–Peres–Schramm 的已刊 Theorem 3.1 给独立 Markov 路径指定交点集合的加权交集比较，要求可条件化的两链核；其讨论明确指出某些选择首交点的方式会破坏后续路径律。对实际整数映射，随机性来自起点、指定晚交条件是核心，不能用普通总交点或共同尾长度替代。R27 已有 Martin 容量接口，避免重推该工具。[Tarjan 原刊](https://doi.org/10.1137/0205011) · [Lyons–Peres–Schramm 原刊](https://archive.numdam.org/articles/10.1016/S0246-0203%2803%2900033-5/) |
| 近期 AI／Lean 核对 | 查询 AI Lean first meeting Collatz ancestor proportion December 2026、site:rstation.ai Collatz paired first meeting predecessor merge finite sources distinct anchor 04 Dec 2026。#265 v1 对固定锚点的选定实际首达者做同钟同奇数计数的二阶统计，且已说明平方计数趋零与该选集密度趋零等价；它允许两臂通过锚点之后同一纪录，未给旧新两侧的交叉下界。#287 v1 给固定差的择柱合流，不作指定锚后供给。Valbuena 已核验第 6、16、22 项的盆地密度及固定单位统一倒数下界继续使用；平台稿作先例对照。对同轨指定晚交的正下界未找到对应精确 Lean 声明。[#265](https://rstation.ai/problems/collatz/papers/265/v1) · [#287](https://rstation.ai/problems/collatz/papers/287) · [Valbuena 已核验声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) |
| 决策与开工状态 | **准备就绪。** 沿用已知首次合流和固定根质量结果。先检验两源统计在精确扣除旧前缀后还能否提供独立于新增质量的下界，特别区分独立抽样、同钟碰撞、真实首次交点。只有真正把一个正质量旧侧条件传到此前未知的另一侧，才算推进下界。 |

## 定向刷新：实际会合的时差与配对去重

- #180 v1 Theorem 1 是最接近的构造。设 $b=2^rm-1$ 落在 $[X,2X)$ 与原文给的 $r,t$ 及算术层。层内超过 99% 的 $b$ 的旧点 $T^{r+7}(b)$ 被所有更小起点的完整轨道绕过，首次会合恰在 $T^{r+8}(b)$，且每个指定范围的访客钟有 $\ge X^{1/60000}/4$ 个不同的真实较小访客。两个钟均保留。这已经解决特定层上的真旧点、下一点及多访客，未绑定固定正质量的同一主轨。避免重做这类择层构造。[#180 v1](https://rstation.ai/problems/collatz/papers/180/v1)
- 增量查找：Collatz conditional Gaussian first join anchor component joint attachment index first hit mixed、Collatz terminal laws fixed target clock branch difference。Leen 的 Every target 给定固定目标普通抽样的首达高斯钟；#175 给非空最低标签下的终值和倒读律；项目 R21 L074 已有真实刻度与首次入口标签的乘积律。固定稀疏入口的有限扩大沿用 R22 N2203。当前要做的只是把既有单臂律用于每层独立截止、扣除旧盆地并读真正首次相遇的两臂时差，重点核对绝对误差能否转成逐层相对误差。[Leen v2 引用位置 #265](https://rstation.ai/problems/collatz/papers/265/v1) · [#175](https://rstation.ai/problems/collatz/papers/175/v1) · [R21 原证明](../../reports/MATH_R21_joint_entrance_clock_clt_v1.md)
- 跨领域补查：Lyons–Peres–Schramm Theorem 3.1 在两独立可数 Markov 链的任意时空目标上，实际命中概率和最优加权交点二阶矩比相差至多 64 倍。它的时空标签可保留真实旧点，但加权交点仍要由真实输入提供。Mir–Rosselló–Rotger 已刊 Lemma 2 将所有叶对 LCA 深度和转成各节点后代叶数二项式和；组合转换为先例。Helfmann 等给非齐次有限链的带禁区首达分解，缺实际来路。查询 first intersection specified segment second moment capacity、rooted tree most recent common ancestor node pairs clade size。[双链原刊](https://www.numdam.org/item/10.1016/S0246-0203%2803%2900033-5.pdf#page=5) · [LCA 计量原刊](https://doi.org/10.1016/j.mbs.2012.10.005) · [禁区及终点可变的原刊](https://doi.org/10.1007/s00332-020-09652-7)
- 近期两项原稿。#276 Thm 1 对不超过固定次数的等奇步数替换块给长窗未会合的算术障碍，Claude 参与；仍缺要送入指定晚段的源。#283 v2 报告随机 Syracuse 原始三进特征函数的 $\exp[-c(\log n)^2\log\log n]$ 有效率，比 #269 严，待找到保留真实旧枝条件的用途。#233 §5 在 RH 等输入下已有两种早会合钟转化为加权访问密度，但它采样的是稀疏乘积源。都只作先例对照。[#276](https://rstation.ai/problems/collatz/papers/276) · [#283](https://rstation.ai/problems/collatz/papers/283) · [#233](https://rstation.ai/problems/collatz/papers/233)

## R44.1 各层独立截止的真实接入时差

设 $v_t=T^t(v_0)$ 是一条无重复真轨，任取依次出现的奇单位点 $b_i=v_{s_i}$，$s_i$ 为在主轨上的实际快捷钟。记 $P(b_i)$ 为实际前驱集，$\Delta_i=d(P(b_i)\setminus P(b_{i-1}))$，$E_i=P(b_i)\setminus P(b_{i-1})$（$i\ge1$）。可只取有限一列。设固定旧锚 $b_k$（$k\ge0$），并记 $p=d(P(b_k))$。以下只看 $i>k$。记 $\tau_b(n)$ 为首次见 $b$ 的快捷钟。

对 $y\in E_i$，它首次进入整条主轨的位置 $z_i(y)$ 属于 $\{v_t:s_{i-1}<t\le s_i\}$。任意 $x\in P(b_k)$，两臂的第一次实际公共点正是 $z_i(y)$。若 $y$ 先遇到 $x$ 去 $b_k$ 的旧前缀，则必到 $b_k$ 并到 $b_{i-1}$，矛盾。首次会合之后到 $b_i$ 的路两者完全相同。因此若 $u,v$ 是两臂各自到实际首交点的钟，
$$
v-u=\tau_{b_i}(y)-\tau_{b_i}(x)
     =(\tau_{b_i}(y)-s_i)-(\tau_{b_k}(x)-s_k). \tag{44.1}
$$
这在第一次相遇的两时钟不同以及首交点为偶数时也成立。记录点的时钟没有被用来替换首次公共点。

记 $K=2/\log(4/3)$、$V=2(\log3)^2/\log^3(4/3)$，$\Phi_V$ 是方差 $V$ 的中心正态分布函数。在普通源壳 $[Y,2Y)$（$Y$ 为整数）上，对所有 $i>k$ 定义
$$
F_{i,Y}(z)=Y^{-1}\#\{y\in [Y,2Y)\cap E_i:
       (\tau_{b_i}(y)-s_i-K\log Y)/\sqrt{\log Y}\le z\}.
$$
则
$$
\sum_{i>k}\sup_{Y\ge X,\ z\in\mathbb R}
       |F_{i,Y}(z)-\Delta_i\Phi_V(z)|\longrightarrow0. \tag{44.2}
$$
即各层可独立选择截止或时钟阈值，而其总绝对误差趋零。即使末端不是后缀最低点仍适用。

**证明。** 固定 $i$，在 R21 的稀疏入口 $B$ 中有限并入 $b_{i-1},b_i$（若需区分具体首交点，则并入该段全部有限状态；额外偶标签只会为有限个奇部在最初纯除二阶段产生 $O_i(\log Y)$ 个例外，其余继续按原固定稀疏入口处理）。按 R22 N2203 的固定稀疏扩大使用 R21 L074 的普通源壳联合高斯律。实际入口 $J$ 必不晚于命中任一被插入的目标；$E_i$ 因而是 $J$ 的后续测试。凡通过者首达 $b_i$ 的钟等于入口钟加从 $J$ 到 $b_i$ 的固定有限延迟。在保留有限个入口标签上，其最大延迟与固定 $s_i$ 都可除以 $\sqrt{\log Y}$ 后趋零。其余入口质量由联合入口律的紧性控制。壳内 $\log y=\log Y+O(1)$，故得到固定层的 $F_{i,Y}\to\Delta_i\Phi_V$。极限连续、全质量亦收敛，单调网格夹逼给全实轴上一致收敛。旧侧 $P(b_k)$ 的同一校准钟单独也得到 $p\Phi_V$。

跨层新增一步是用 R38.1 对所有 $Y$ 的普通有限比例上界，$Y^{-1}|E_i\cap[Y,2Y)|\le 2C\Delta_i$。故误差尾部统一受 $(2C+1)\sum_{i>J}\Delta_i$ 控制。先取 $Y\ge X\to\infty$ 处理有限前段，再让 $J\to\infty$，即 (44.2)。同理每层可先按有限多个真实首交位置分组，再对各分组的误差绝对值求和。误差尾仍由原层总质量支配。[R21 L074](../../reports/MATH_R21_joint_entrance_clock_clt_v1.md) · [R22 N2203](R22_escape_after_entrance.md#n2203-模型为什么能保留本轮使用的入口与同步信息) · [R38.1](R38_finite_sources_fresh_cuts.md#r381-把真实有限树中的点变为不交的正质量前驱集)

**对独立抽样的直接用途。** 每层分别用 $[X_i,2X_i),[Y_i,2Y_i)$ 对两臂独立抽样，旧侧限制 $x\in P(b_k)$，新侧 $y\in E_i$。将实际首会合时差 $v-u$ 减去 $K(\log Y_i-\log X_i)$，再除以 $\sqrt{\log X_i+\log Y_i}$。这个带实际首合流条件的子分布函数是 $p\Delta_i\Phi_V$ 加误差，所有层取独立 $X_i,Y_i\ge X$ 的误差上确界之和趋零。证明由 (44.1) 写成两个校准钟之差，按两独立子分布积分。逐个换成正态，第一项误差至多旧侧 Kolmogorov 误差乘新样本质量 $\ll\Delta_i$，第二项至多 $p$ 乘该层误差。两正态的方差系数平方相加为一。广义窗口筛选的极限携带的是 $p\Delta_i$；高质量参考臂和给定宏观钟窗均不能自动产生一个独立于真实 $\Delta_i$ 的新增下界。

## R44.2 去重后的同步配对

### 普通源壳中的近钟配对

在共同普通源壳 $[X,2X)$ 内，旧池为 $P(b_k)$，新池为 $\bigcup_{i>k}E_i$。令 $D=\sum_{i>k}\Delta_i$。若 $p\ge D$，则存在一对一配对，覆盖新池中除 $o(X)$ 外的所有源。每对都在新侧所在的实际晚段首次交汇，两臂的快捷时差统一为 $o(\sqrt{\log X})$。

先固定层截断 $J$、中央钟界 $U$ 及小格宽 $\delta>0$。两侧按 (44.1) 的校准钟，在该中央窗分入同一有限组格。各格的旧供给为 $p$ 乘同一高斯格质量加 $o(1)$，新需求则为 $\sum_{k<i\le J}\Delta_i$ 乘该格质量加 $o(1)$。因此逐格作一对一匹配，格内缺额之和为 $o(X)$。未匹配的尾层以 R38.1 计，中央窗以外以正态尾计。选阈值随 $X$ 逐渐放宽、格宽逐渐缩小，在每一固定参数档的绝对误差够小后再换档，得到所称同时性。没有给缩窗的有效速率。若 $p<D$，同一证明在整数容量 $l$ 满足 $lp\ge D$ 时可让每个旧源至多复用 $l$ 次。只在需要时使用容量版本。

### 后缀最低点的精确同钟

若所有 $b_i$ 是同一条无重复真轨的后缀最低点，则 $b_i\in B_\infty\subseteq B$。设 $p>2D$。在奇源二分壳 $(X/2,X]$ 中，可把除 $o(X)$ 外的全部新侧奇源一对一配给同壳不同旧侧奇源。随后每对至多把较快一臂乘以一个有绝对上界的 2 的幂。得到的两条实际轨道仍分别命中旧池与新池，在新侧所属真实晚段第一次会合时具有**完全相同的快捷钟和奇出发次数**。所有输出对的两侧整数源均互异，新的源截止至多放大绝对常数倍。这里允许输出源为偶数。

**精确分箱证明。** 令 $m_i$ 为从 $b_k$ 到 $b_i$ 的实际奇出发次数。旧源以首次到 $b_k$ 的奇出发数分箱。新侧 $y\in E_i$ 以首次到 $b_i$ 的奇出发数减 $m_i$ 分箱。固定 $J$，只计 $i\le J$。因为所涉锚点都在原 $B$，首次入口标签逐点决定旧、新侧成员资格，也给从入口到对应目标的固定奇步延迟。在保留有限个入口标签时，R32 (32.1) 的局部奇步律可平移这个固定延迟及 $m_i$；中心变量的变化趋零。其余标签用 R30 (30.5) 后逐标签一致的局部重标尾，误差在乘 $\sqrt{\log X}$ 后随截断趋零。于是每个中心箱 $r$ 的谐和质量，乘 $\sqrt{\log X}$ 后，旧侧为 $p\varphi(z_r)+o(1)$，新侧为 $(\sum_{k<i\le J}\Delta_i)\varphi(z_r)+o(1)$。在这一入口测试中，归属只依赖源的奇部，因此全源的密度 $p,\Delta_i$ 也是奇壳的普通、调和密度（奇源前缀用全前缀减半长前缀后再 Abel 求和）。这里 $\varphi$ 是 R32 (32.1) 的奇钟正态密度，$z_r=(r-\log X/\log(4/3))/\sqrt{\log X}$。误差对固定中央窗一致。

谐和权在二分壳内相差至多 2 倍，因此 $p>2D$ 使普通个数在任一固定中央窗的每箱都有足够旧源。逐箱匹配，放宽中央窗和层数，以上一节的截断论证得覆盖新池全部但 $o(X)$ 个。整套匹配只需原 $B$，避免假定普通源也有无相位的局部高斯律。若存在假想逃逸，选择足够晚的固定旧锚总能安排 $p>2D$，因为沿主轨的 $d(b_k)$ 递增趋分量质量，且该质量由 V005 为正。[R32 局部律](R32_local_clock_upcross.md#检查点-01真实入口权的极限与二分壳内的局部高斯) · [R30 局部重标尾](R30_late_overlap_clock.md#检查点-04去掉入口筛选得到逐目标的临界上界)

**对齐实际钟。** 匹配的两奇源到 $b_i$ 有相同奇出发数 $r$。对每个起点 $x$ 写
$$
\log b_i=\log x+r\log3-\tau_{b_i}(x)\log2+\Omega_x .
$$
首达段简单，R39.1 给 $0\le\Omega_x\le C$ 的统一界。两起点同壳，故 $|\tau_{b_i}(x)-\tau_{b_i}(y)|\le 1+C/\log2$。给较快一臂预补这个整数差的除二步，正好等效于乘相应 2 幂。该操作保留每个真实奇锚的命中与否。输出两臂到 $b_i$ 的钟及奇计数都相同，减去它们自首次共同状态至 $b_i$ 的同一后段，则首次会合本身就同两钟。补除二甚至保留原首次会合点。若另一条原奇源轨道在到 $b_i$ 前访问新增的偶点 $2^j u$（$u$ 是被提升的原奇源），则它随后到 $u$，并且在到 $u$ 前已经至少一次从初始奇源出发。它到 $b_i$ 的奇出发数必严格多于 $u$ 臂，与分箱条件矛盾。每个输出的奇部等于它自己的原始奇源，全族从始至终的源互异。因此有限证书可以把每对直接按一个新增源计数，无需按接触点再扣多重。[R39.1 的真实修正尾](R39_R40_signed_short_preimages.md#r391-正负两种简单轨均有一致的倒数尾)

**独立同奇钟的原子读数。** 在该后缀最低点情形，若不作匹配而从同一奇谐和壳独立抽两臂，记 $C_i(X)$ 为抽中旧侧及第 $i$ 新侧且两臂到 $b_i$ 奇出发数相等的概率。上述局部律相乘，对中心窗作黎曼和，得
$$
\sqrt{\log X}\,C_i(X)\ \longrightarrow\
 p\Delta_i\int_{\mathbb R}\varphi(z)^2\,dz
 =\frac{p\Delta_i}{2\sqrt{\pi V_{\rm odd}}},
 \qquad V_{\rm odd}=\frac{2(\log 2)^2}{\log^3(4/3)}.
 \tag{44.3}
$$
谐和壳中，旧侧任一奇时钟箱的质量由 R30 (30.5) 的普通界转移，统一为 $O((\log X)^{-1/2})$。平移到 $b_i$ 只移动箱而不改此界。因此中心窗外的积可用同一上界乘新侧钟尾来控制，并且 $\sqrt{\log X}\,C_i(X)\ll \Delta_i$，后者用 R38.1。像 (44.2) 一样，各层独立选截止时缩放误差的绝对值也可加总趋零。独立抽样的 $1/\sqrt{\log X}$ 相撞率和逐箱配对能保存的大部分新源，是两个不同计量。

## R44 接续

本轮去掉了一个可能的计数障碍。**只要实际新源被独立找出，足够晚的切分中，可以在常数倍高度成本内，把几乎所有新侧奇源配给不同的旧侧源，且使用精确同步证书。** 这并未给出 $D$ 或任一衰减层 $\Delta_i$ 的新下界。截断论证先固定层再取源尺度，对很晚移动层没有相对误差。把固定范围总误差除以正在趋零的 $\Delta_i$，或从同步配对存在推出独立新侧来源，都会越过已证量词。

后续优先找产生**可点名的真实新侧奇源**的输入。精确同步可作为已知新源的认证接口；固定正质量本身和更尖平均混合速率，仍无法构造该新侧。较近的外部构造是 #180 的可选同余层。若尝试移用，要问实际逃逸主轨为什么进入其保护域，以及进入频率、其窗内真来源比例能否覆盖所需求和。

- **核查。** 同轮独立推导核对了入口扩大、局部奇钟匹配和截断量词。内存脚本从四条实际路径的有限非周期锚点切分抽取 1,272 对互异奇源，逐点核对首交位置、时差恒等式及提升后的精确同钟和奇计数。样本最大只补一步，各首交点保持。有限核查只检验整数配对机制，未验证极限、未本地重构 Lean。
