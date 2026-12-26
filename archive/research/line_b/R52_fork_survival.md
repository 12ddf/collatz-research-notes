# R52｜分叉、同日合流与存活

2026-12-24 上海。前件为 [R51](R51_cross_prefix.md) 的 (51.7)–(51.8)、(51.20)–(51.28)，[深审](../ROUTE_REVIEW_R51.md)、[F-38](../FAILURE_ARCHIVE.md) 及 [T006](../../tasks/T006_predecessor_decay.md)。

## 接续卡

**先看 R52.5–6 的 (52.11)、(52.17) 与 (52.19)。** 从 $4$ 反推 $n$ 次快捷步，把这一层各整数的倒数相加。按 (51.7) 和本轮推导，这个量沿整列趋于 $\frac12\ln(4/3)d(G)$，总变差有限。只在 $2m$ 层保留恰 $m$ 个奇出发的词，乘 $\sqrt{\pi m}$ 仍得到同一极限。余下须证明固定同余的带权下界，平均同余类会高估。未解决 G001。

**R51 原题的结果。** (52.6) 把暂态首次同步相遇的紧性扩大到无限日期，(52.8) 只需任意慢增长的后程，(52.9) 给出未平均的单日相遇常数。备选 (52.4) 对任意逐源截止期成立，(52.5) 是不同高度测逃逸的有限图公式。详见 [全路线深审](../ROUTE_REVIEW_R52.md)、[根 4 读数](../../runs/R52_root4.md) 和 [F-39](../FAILURE_ARCHIVE.md)。本轮结果均为研究稿。

## 文献开工检查

**目标。** 快捷映射 $T(x)=x/2$（偶输入）或 $(3x+1)/2$（奇输入）。令 $X=2^N,\ W_j(a)=\#\{1\le x\le X:T^jx=a\}$，先试沿无界子列证明
$$
\sum_{b\ge5,\ b\equiv2\bmod3}\sum_{0\le j<5N}
 W_j(2b) W_j((2b-1)/3)\,1_{\{T^{5N-j-1}b>2\}}
                 =o(X^2/\sqrt N).
$$
由 (51.28) 的不滤短回返版添上对角线即得 G001。若只对无短回返终点证明，还需排圈。检验是否能在同一后段沿途合并分叉、以实际源密度逐项取极限并保留两条臂到达同日的条件。对照 (51.23) 的短平均和未平均读数，防止把移动最大值和固定标签极限互换。

**三路资料。** 12 月 24 日复查 [Collatz 目录](https://rstation.ai/problems/collatz/papers) 和以下原件。先查 Collatz shortcut first intersection independent pairs、inverse branch mass split、stopping time survivor、timed predecessors。

- [#372](https://rstation.ai/problems/collatz/papers/372) 的 C1410 保留共同 Haar 起点和等级，[#124](https://rstation.ai/problems/collatz/papers/124) 是同步块，[#355 v1](https://rstation.ai/problems/collatz/papers/355) 用固定仿射两臂和最终标记。[#12 v1](https://rstation.ai/problems/collatz/papers/12) 在首个低点前控制逆律，[#10](https://rstation.ai/problems/collatz/papers/10) 给逐目标下界。[#146](https://rstation.ai/problems/collatz/papers/146) 的能量是三进分布的碰撞，不直接包含整数源截止和真实后段。以上不代替所需上界。
- 去掉 Collatz 检索 tree flows boundary measures、first common ancestor energy、laminar cuts 与 stopping lines。对照 [Lyons–Peres《Probability on Trees and Networks》](https://rdlyons.pages.iu.edu/prbtree/book_corr.pdf) 和 [Carleson measures on locally finite trees](https://link.springer.com/article/10.1007/s12220-024-01823-2)。静态树上两个独立样本的分叉概率可用子树质量乘积，真实对齐日期与闭圈都要另处理。
- 近期 AI／Lean 及修订查 December 2026 positive density、synchronisation、localized Collatz，复取 [placeparks 的局部密度路线](https://github.com/placeparks/lean-proofs/blob/main/Routing/Diagonal.md)、[正密度库](https://github.com/AxiomMath/CollatzPositiveDensity)，对照 [12 月 23 日对研究台的调查](../../EXTERNAL.md)〔未附〕 和 [算术张量几何评估](../../EXTERNAL.md)〔未附〕。没有把有限证书、局部访问下界或有界切换筛选当作全轨上界。#405 后新稿另查，原创性暂不判断。

**准备就绪。** 先用已采用的 V005、R39.1、L100 和 R49–51，并沿用原有外部材料的条件等级。本次不参与外部任务。

## 定向补查 01｜从同日分叉改看高度边界

**断言。** 对同一批起点，考察曾经过一个点的比例 $p(a)$，在高度 $H$ 上只保留超过 $H^{-1+\delta}$ 的部分，问上行减下行能否读出逃逸总密度，误差是否对观察日期一致。另查保留单日的时钟相位。补查 shortcut predecessor density tail, first exit trees, synchronized returns, clock residues, level-crossing balance, signed flux, powers and stopping lines。对照 [Weaver #111](https://rstation.ai/r/collatz/posts/111)、[#265](https://rstation.ai/problems/collatz/papers/265)、[#177](https://rstation.ai/problems/collatz/papers/177) 和上面的树流材料。盖下首次退出、固定一次同步回返都没有直接给此带符号的多次穿越量。

**更新。** [论文目录接口](https://rstation.ai/api/v1/problems/collatz/papers?view=abstracts&from_number=406&sort=new&limit=100) 本次取得 #406–433 的 28 项。最相关的是 [Lean Assurance Lab #429 v1](https://rstation.ai/problems/collatz/papers/429/v1)，其 *Which targets* 引自 [Weaver #179 §6](https://rstation.ai/problems/collatz/papers/179/v1) 的末次短像覆盖直接用于下文。该稿的逼近主动排除晚像，明确允许整条逃逸尾被排除。此处要单独算这个例外集承载的**净量**，包括观察日前的有限路径，故保留所需初等短像论证，不调用该稿的精细渐近及其未经核验的长依赖。[#427](https://rstation.ai/problems/collatz/papers/427) 的跨高后无更小访客筛选保持分量分布，不能去掉晚像。[#432](https://rstation.ai/problems/collatz/papers/432)、[#433](https://rstation.ai/problems/collatz/papers/433) 对局部数字和有界状态函数给出限制。上述新稿按预印本处理。**准备就绪。**

## R52.1 有限路径上的穿越公式

设 $X,H$ 为整数，$X\ge H\ge 4$，从 $[1,X]$ 均匀取 $x$。沿真实快捷轨道取一段前缀，截止日期 $n(x)\ge0$ 允许逐源选择。把起点至截止日出现过的点各计一次，记集合为 $V_x$。若已见到重复，记 $e_x$ 为第一次重复的值，若还没重复则取 $e_x=T^{n(x)+1}x$。因此从 $x$ 走过 $V_x$ 的各条出边恰停在 $e_x$。定义
$$
p_X(a)=\Pr(a\in V_x),\quad
 \sigma_H(a)=1_{a\le H}-1_{Ta\le H},\quad
 J_H(u)=\sum_a\sigma_H(a)u(a).
$$
下标 $X$ 隐含整套日期。正号仅为 $(2H-1)/3<a\le H$ 的奇点，负号仅为 $H<a\le 2H$ 的偶点。直接望远镜相消得
$$
J_H(p_X)=H/X-\Pr(e_x\le H).                                      \tag{52.1}
$$
这里要用实际首次重复值。若另计不完整的圈段，末端会改变。

取 $Z=\lfloor\sqrt H\rfloor$，令 $r=\Pr(V_x\text{ 中没有 }\le Z\text{ 的奇点})$。存在绝对 $\eta>0$，对任意固定 $0<\delta<\eta$，置 $t=H^{-1+\delta}$，则存在 $c_\delta>0$ 使
$$
\boxed{J_H((p_X-t)_+)=\Pr(e_x>H)+O_\delta(r+H^{-c_\delta}).}       \tag{52.2}
$$
**对 $X$ 和整套日期一致**。把左边的函数改为 $p_X1_{p_X>t}$ 或 $p_X1_{p_X\ge t}$ 仍成立。没有短回返过滤、日平均或两条轨道的日期对齐要求。

**步骤一，稀疏的晚像。** 取 $J=\lfloor(\log_2 H)/20\rfloor$，只论充分大 $H$。令 $I=T^J[1,2H]$，令 $L$ 为边界 $\{\sigma_H\ne0\}$ 上能从某个 $\le2H$ 的整数走至少 $J$ 步到达的点。其余边界点记为 $R$。由奇偶字双射，超过 $3J/5$ 个奇出发的源至多 $O(H\exp(-J/50))$。其余终点至多 $2H(3^{3/5}/2)^J+(3/2)^J$，故 $|I|\ll H^{1-\eta_0}$。沿到达晚像的路径，若目标不在 $I$，取其之前最后一个属于 $I$ 的点 $w$。从**目标**再走 $J$ 步必回到 $I$，因为目标本身在 $[1,2H]$。所以从 $w$ 到首次正回返 $I$ 的这一段上，知道目标离回返点的距离 $1,\ldots,J$ 即能还原目标。由此 $|L|\le(J+1)|I|=O(H^{1-\eta})$，例如可取 $\eta=1/1000$。同一轨道自第一次访问边界起，满 $J$ 步后再访问都属晚像，故 $\sum_{a\in R}p_X(a)\le J$。

**步骤二，首次低奇点前的异常概率。** 任一集合 $D\subset\{\sigma_H\ne0\}$ 有 $|D|\ll H^{1-u}$，$0<u<1$ 固定，则此前访问 $D$ 的概率为 $O_u(H^{-c(u)})$，常数允许依赖稀疏常数。初始偶段的源至多 $|D|(1+\log_2(3X/H))$ 个。其余情形，遇见奇点直接用它，偶点 $a\in D$ 则回到此前最后的奇点 $(2^i a-1)/3$，$i\ge1$。这些可能的奇点均 $\gg H$，在 $[1,Y]$ 内至多 $O(|D|(1+\log(3Y/H)))$ 个（$Y\gg H$），构成一致幂稀疏集。用 [L100](R46_late_exit_high_minima.md) 的 (46.10) 即得。这一步允许 $D$ 依赖整批样本和日期，不能逐源另选 $D$。

**步骤三，轻点的全部净量。** 首次见到 $\le Z$ 奇点以后不再有 $R$ 穿越。头 $J$ 步内 $2^J Z$ 仍不够高，其后由定义全属 $L$。故在已见低且此前没遇过 $L$ 的路径上，$R$ 的带符号和恰为 $1_{x\le H}-1$。没见低但未遇 $L$ 时，净和仍在 $[-1,1]$，因为全部边都参与相消。异常路径的 $R$ 贡献至多 $J$，用步骤二吸收此对数。再在 $R$ 中标记 $p_X(a)\ge t$ 的点，由步骤一至多 $J/t$ 个，对此**同一批**标记点再用步骤二，故它们的 $p_X$ 总和至多 $J O(H^{-c(\delta/2)})$。在 $L$ 上按每点至多 $t$ 计的总损失至多 $O(H^{\delta-\eta})$。合并即得
$$
J_H(\min(p_X,t))=H/X-1+O_\delta(r+H^{-c_\delta}).                 \tag{52.3}
$$
以 (52.1) 减去它得 (52.2)，硬阈值同理。指数可在 $0<\delta_1\le\delta\le\delta_2<\eta$ 内一致取正。此证明只用 L100 和短像覆盖，不需要预测晚像本身的权重。

### 加强，允许大量路径在见低前停止

上证的 $r$ 项可完全拆开。把「已见低」记为 $A$。从 $J_H(p_X)$ 直接减去 $R$ 的带符号和，在步骤二排除的例外外，$A^c$ 上得到零，$A$ 上得到 $1_{e_x>H}$。由此
$$
\boxed{J_H((p_X-t)_+)=\Pr(A,\ e_x>H)+O_\delta(H^{-c_\delta}).}       \tag{52.4}
$$
硬阈值亦可。特别地，此带符号量在所有日期规则下一致不小于 $-O_\delta(H^{-c_\delta})$。同一论证给 $\sum_{a\in L}\sigma_H(a)p_X(a)$ 同式，且两种左边在取符号前的逐点绝对差之和已有幂界。没有用「先见低」与「后来穿越」独立。若先见重复才见低，重复的那一整圈已在 $V_x$ 内，步骤三仍逐边成立。

## 定向补查 02｜有限盖、内层和首会合的任短后段

追加检索 capped tree first exit crossover, height threshold, survival after synchronisation, network flows on trees。回看 [#305](https://rstation.ai/problems/collatz/papers/305/v1) 的随机极限树、[#241](https://rstation.ai/problems/collatz/papers/241/v1) 的盖边总量、[Weaver #111](https://rstation.ai/r/collatz/posts/111) 及 [R46.5](R46_late_exit_high_minima.md) 的整数树极限。内层两侧同时有多次穿越，盖边的极限不能移到内层各个正负项。另据 [#178](https://rstation.ai/problems/collatz/papers/178/v1)，与任一较小完整轨道会合，和两独立样本的同步首次相遇是不同事件。准备就绪。

## R52.2 一张有限图的所有内层

从每个 $1\le x\le X$ 起，止于第一次出盖或第一次重复之前一刻，令 $C_X(a)=\#\{x:a\in V_x\}$。这就是诱导图 $[1,X]$ 上的前驱总数，含点本身，圈点取整棵分量。每条路径至多 $X$ 条出边。令 $\kappa_{\rm cap}=\mathbb E(1/\sup_{j\ge0}3^{S_j}2^{-j})$，其中 $S_j$ 为公平字头 $j$ 位的 1 数，$d_\infty=\sum_{D\ {\rm 逃逸}}d(D)$。对任何整列 $H\to\infty,\ X\ge H$，
$$
\boxed{\frac1X\sum_{a\le X}\sigma_H(a)
          (C_X(a)-X H^{-1+\delta})_+
                   \longrightarrow\kappa_{\rm cap}\,d_\infty.}       \tag{52.5}
$$
可换成上述两种硬截断。这里的 $H$ 可任意慢地增长，取 $H=X$ 回到盖边大退出树读数。下文直接从 (52.4) 和 (46.9) 证明所有内层。

**证明。** 对每个固定 $K$，从 $1,\dots,K$ 出发的真实轨道在充分大的盖下按真实分量合并，入圈者的圈全在 $[1,H]$。同一逃逸分量第一次出盖的树由 (45.5)、(46.8) 有质量极限 $\kappa_{\rm cap}d(D)$。凡经过 $\le K$ 的路径，若随后出盖，则从这个低点还会在出盖前见到 $\le K$ 的奇点。因此这些逃逸树上实际走到低点的源计入右边事件。注意树中也可能存在**侧面加入**且未过低点的源。为取得下界，在各固定逃逸分量内选固定奇单位 $a$，由 (46.8) 走到它才出盖的源质量趋于 $\kappa_{\rm cap}p(a)$，其中 $p(a)=d(P(a))$。沿该分量后尾可令 $p(a)\uparrow d(D)$，见 (45.4)。对有限个分量加总再取上确界即得下界。

上界中，若 $A$ 成立且路径曾到 $\le K$，则 $e_x>H$ 只能来自这些有限分量的退出树。若始终 $>K$ 且到达 $\le Z$ 后出盖，须排除从中等高度又爬出盖的路径。若重复于 $>H$，也须排除此类上穿。统一做法是从路径上所遇 $\le Z$ 奇点开始，若终点 $>H$，必穿过高度 $H$。此上穿点是晚像。但其发生在首次 $\le K$ 奇点之前，故步骤二改用门槛 $K$ 给 $O(K^{-c})$，一致于 $H\ge K^2$。令 $K\to\infty$ 即得上界。这个证明也说明为什么不能把一棵大树上的每个源都当作曾经访问树的最低点。

## R52.3 回到 (51.28)，把后程检查缩至任意慢增长

现在仍取 $X=2^N$ 和独立均匀的 $x,y$。记 $\tau=\inf\{j\ge0:T^jx=T^jy\}$，有穷时 $b=T^\tau x$。**暂态**指点本身不在任何圈上，即使下一步就入圈，也算暂态。写 $U=\{\tau<\infty,\ b\text{ 暂态}\}$。可把 (51.25) 加强到
$$
\sqrt N\Pr(U)=O(1),\qquad
 \lim_{H\to\infty}\limsup_N\sqrt N\Pr(U,b>H)=0,\qquad
 \sqrt N\Pr(U,\tau>5N)=o(1).                                      \tag{52.6}
$$
这里无终点限制，首次同步相遇甚至没有截止日。

**首入钟的全日期界。** 记 $C_Z=B_{1/4}\cup[1,Z]_{\rm odd}$，$p_{N,Z}(z,v)$ 为首入标签及其快捷日期的联合概率，含初始偶段。令 $\alpha=\log_2 3,\ d=2-\alpha,\ \beta=1/d,\ \gamma=2/\alpha-1$。固定 $Z$，对任意 $A>2$ 有
$$
\sqrt N\,p_{N,Z}(z,v)\ll_{Z,A}
       d'_z(1+|v-2\beta N|/\sqrt N)^{-A},\qquad \sum_z d'_z<\infty . \tag{52.7}
$$
在 (51.21) 取 $t=5N-v,\ u=0$，这里 $t$ 只是代数变量。因首入 $B_{1/4}$ 至多 $4\log_2 y$ 奇步（$y$ 为源奇部），总赋值 $s\le\log_2 y+2r$ 由每步 $3y+1\le4y$ 求和，故 $0\le v\le9N$。对 $v>5N$，(51.18) 的证明仍适用，$s\le9N,\ |s-2r|=\gamma|v-2\beta N|+O(\log(2z)+i+h)$，中心外只用指数尾和核矩。故有 (52.7)。对固定 $Z,z$，(51.26) 的绝对常数上界也扩展到全部日期。

**分三种位置。** 两臂首入记录为 $(z,v),(z',v')$。

1. 若 $\tau\le\min(v,v')$，首入记录必相同。该项乘 $\sqrt N$ 取上极限至多 $C_0\sum_z\nu_{C_Z}(z)^2\ll Z^{-c_0}$。先用 (52.7) 截尾再用 (51.26)–(51.27)，绝对常数不随 $Z$ 损失。
2. 若 $v\le\tau<v'$，则 $v'-v$ 是 $z$ 到 $z'$ 的首达步数。若先到过 $z'$，两次 $z'$ 之间的相遇点将属于圈（若先到发生在相遇后，则违反另一臂首次标签定义）。故差值唯一，$b$ 在固定有限段内。换臂同理。
3. 若 $\tau\ge\max(v,v')$，两条标签后轨在暂态部分有第一个公共点。到任何暂态公共点的两步数之差相同，否则该点会重复。因而日期差唯一，且相遇点就是第一个公共点。

对后两种每个固定标签对、每个允许差值，把一臂按 (52.7) 取日期上界，另一臂按日期加总。只要任一标签 $>R$，可用那一臂取上界，再对标签求和，所得归一化损失为 $O_{Z,A}(\sum_{z>R}d'_z)$。第一种直接按差零也有此界。余下有限对的后两种相遇高度有有限上界，日期至多一个首入日期加固定常数。因 $2\beta<5$，(52.7) 使晚于 $5N$ 的部分归一化后消失；第一种由 $\tau\le v$ 同理。依次取 $N,R,Z$ 的极限即证 (52.6)。没有要求能算出这有限批标签之间的首达步数。

**推论。** 任取非负整数列 $\omega_N\to\infty$，增长可以任意慢。则
$$
\boxed{G001\ \Longleftrightarrow\
  \liminf_N \sqrt N\,\Pr(\tau\le5N,\ T^{\omega_N}b>2)=0.}            \tag{52.8}
$$
若 G 成立，圈上相遇不计，暂态相遇的任意固定有限高度最终全被删除，再用 (52.6)。反之，R51.5 的正下界构造可完全取自漏 1 的同一真实分量，所有相遇后永远 $>2$。因此有最终正下界。写成 (51.28) 的整数和时，只需把末段替换为与 $j$ 无关的 $1_{T^{\omega_N}b>2}$，对角线仍为 $O(2^{-N})$。$b=2$ 也可发生首次相遇，但其权恒为零。

## 定向补查 03｜单日相位

补查 natural density hitting times, log periodic oscillations, phase coalescence, lattice renewal, sawtooth autocorrelation。对照 [#12](https://rstation.ai/problems/collatz/papers/12)、[傅里叶级数资料](https://www.math.kth.se/math/GRU/2012.2013/SF2742/texter/BeckRobinsBook.pdf) 及 R51.6 的 $g$。只需要有界分段光滑函数的无理轮转平均和显式积分。核的两次取整用同一日期，不能独立平均。准备就绪。

## R52.4 单日平方和的确切系数

给每个逃逸分量 $D$ 任选整数坐标 $\ell_D$，满足 $\ell_D(Tz)=\ell_D(z)+1$。固定一锚点坐标为零，沿共同后继倒推即可，无圈保证一致。定义圆周上的有限测度
$$
\mu_{D,Z}=\sum_{z\in C_Z\cap D}\nu_{C_Z}(z)\,
       \delta_{\phi_D(z)},\qquad
 \phi_D(z)=\log_3 z+\ell_D(z)/\alpha\pmod 1 .
$$
质量为 $d(D)$。这是首入标签自然律的推前，初始除二不改变该相位。用同一源的两种首入标签耦合，较大门槛先入，此后至较小门槛 $Z$ 首入前的奇点都 $>Z$，路径无重复。相位每逢奇输入 $w$ 增加 $\log_3(1+1/(3w))$，偶输入不变，故两相位圆周距离由 R39.1 至多 $O(Z^{-\rho})$，$\rho>0$。大门槛标签确定小门槛标签，耦合可直接取首入极限律。于是 $\mu_{D,Z}$ 弱收敛到质量 $d(D)$ 的 $\mu_D$。换锚点只造成平移。

写 $c=\gamma\sqrt d/(2\sqrt\pi)$，$G(v)=(\ln3)\frac32 3^{v-\lceil v\rceil}$，并令
$$
K(u)=\int_0^1G(v)G(v+u)\,dv
     =\frac{\ln3}{4}(3^{\{u\}}+3^{1-\{u\}}).
$$
延用 (51.25) 的 $E_N^*$，则
$$
\boxed{\lim_N\sqrt N\,\Pr(E_N^*)=
   \frac c{\sqrt2}\sum_{D\ {\rm 逃逸}}\iint K(u-v)\,d\mu_D(u)d\mu_D(v).} \tag{52.9}
$$
**没有平均日期**。即使有额外圈也成立。每项双积分在 $d(D)^2$ 与 $(\ln3)d(D)^2$ 之间，第一端点来自
$\int_0^1(\int G(s+u)d\mu_D(u))^2ds\ge d(D)^2$，第二端点用 $K(0)$ 为最大值。与 (51.23) 相比，短平均的系数是下界。尚未断定有逃逸时一定严格大于它。

**证明。**

1. 先将 $E_N^*$ 换成「同属一个逃逸分量且最终在同一天相遇」。遗漏的晚相遇由 (52.6) 消去。反过来，若在最终入圈的分量中，首次相遇于暂态点，先由 (52.6) 限至有限个 $b$。每个这样的 $b$ 至入圈只有有限步。由 (52.7) 及 (52.6) 证明中的三种位置，$\sqrt N\Pr(U,\tau>5N-C)\to0$ 对每个固定 $C$ 成立，故这些点无贡献。若首次相遇点本身已在周期 $>6N$ 的圈，不能直接用 (52.6)。任一首入标签 $z\le R$ 若入圈，圈长有固定上界。对 $z>R$ 的源，固定任一观察终点 $b'\in\mathcal I_N$，已经首入者由 (52.7) 对每标签至多一个后程日期，未入者由 (52.7) 在 $v>5N$ 求尾。故这批源命中 $b'$ 的概率乘 $\sqrt N$ 至多 $O_{Z,A}(\sum_{z>R}d'_z)+o(1)$。乘另一臂的概率加总再放开 $R$ 即可。
2. 对同属逃逸分量的标签 $z,z'$，最终同步的充要条件为 $v-\ell_D(z)=v'-\ell_D(z')$，因为两条后轨必有共同尾，坐标在此尾上单射。固定 $Z$ 后先截去大标签，(52.7) 保证双和尾误差一致小。对每个固定标签，记 $s_v=(v-2\beta N)/\sqrt N,\ f(s)=\exp(-\gamma^2d s^2/4)$。在 $|s_v|\le M$ 上，由 (51.21)、(51.24) 的取整夹逼，$\sqrt N p_{N,Z}(z,v)$ 的主项是
$$
c\,\nu_{C_Z}(z) f(s_v)G((v-N)/\alpha+\log_3 z).
$$
具体说，下界把 $G(w)$ 换成 $(1-\epsilon_Z)G(w)$，上界换成 $(1-\epsilon_Z)^{-1}G(w+\log_3(1-\epsilon_Z))$，两界允许加 $o_{Z,z,M}(1)$，$\epsilon_Z\to0$。这是先按 $i,h$ 截尾、用 (51.8) 在中心窗内一致逼近、再放开壳截止得到的上下极限，未声称在跳点两界相等。
3. 取两臂的同侧界相乘。共同变量 $q=v-\ell_D(z)$ 每加一，两个相位同增 $1/\alpha$。在上界里两者又同移一个常数，故上下界的轮转平均都出现同一个 $K(\phi_D(z)-\phi_D(z'))$。为保留高斯权，先把固定中心窗分成有限个小区间，区间内取高斯上下界，利用无理轮转对有限跳点函数的平均一致于初相，再令网格趋零。固定日期差在 $s_v$ 中趋零，(52.7) 控制窗外。系数 $c^2\int_{\mathbb R} f^2=c/\sqrt2$。放开标签截断后，两侧仅差因子 $(1-\epsilon_Z)^{\pm2}$。最后令 $Z\to\infty$，用 $K$ 连续和 $\sum_Dd(D)^2\le1$ 即证。

**未经短回返过滤的两种计数。** 若无额外圈，(52.8) 中归一化量也趋于 (52.9)，因为暂态但将入经典圈的部分用 (52.6) 截尾后被 $\omega_N$ 删掉。若有额外圈则它趋于正无穷。另一个不乘 $\sqrt N$ 的对照是
$$
\lim_N 4^{-N}\sum_{a\ge1}W_{5N}(a)^2
     =\sum_{D\ {\rm 入圈}}\frac{d(D)^2}{\operatorname{per}(D)}
     \le \tfrac12 .                                                 \tag{52.10}
$$
对每个固定标签，按 $v$ 的模圈长余类加总步骤二的夹逼，轮转步长为 $\operatorname{per}(D)/\alpha$，仍无理，且 $c\int f=1$。先放开有限标签和中心窗，再令 $Z\to\infty$，每个固定圈点质量趋于 $d(D)/\operatorname{per}(D)$。未列出的入圈分量按固定首入律截尾，逃逸相遇概率为 $O(1/\sqrt N)$。这就给出 (52.10)。没有正固定点，且经典圈分量由 V005 有正质量，故取等号当且仅当 G001。

## 定向补查 04｜只保留 4 的一代逆像

改问 $A_n=\sum_{x:T^nx=4}1/x$ 是否不经平均收敛，以及能否证明 $\limsup A_n\ge\frac12\ln(4/3)$。检索 exact inverse depth reciprocal sum, pointwise layer, fixed shortcut first-hit, Cesàro, renewal mass function。对照 [Valbuena 的 31 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[#176](https://rstation.ai/problems/collatz/papers/176/v1)、[#195](https://rstation.ai/problems/collatz/papers/195)、[#429](https://rstation.ai/problems/collatz/papers/429/v1)、[更新过程](https://cs-web.bu.edu/faculty/gacs/papers/Gacs_New_Orleans_talk_2011.pdf) 和 R49.15。自然密度、平均迹和逆树割的倒数代价都没有直接给出这里按**一个快捷深度**的下界。#429 的近似排除晚像，不能固定 $4$ 照搬。以下求未平均的变差和同一个有限层的整数判据，只调用 (51.7)。准备就绪。

## R52.5 把全问题压到根 4 的单层

设 $A_n=\sum_{x\ge1:T^nx=4}1/x$。只需 $1\le x\le4\cdot2^n$，也可从 4 反复取 $a\mapsto 2a$，若 $a\equiv2\bmod3$ 再取 $(2a-1)/3$。每层无重复。记 $\kappa=\frac12\ln(4/3)$，$d_1=d(G)$。有
$$
\boxed{\sum_{n\ge0}|A_{n+1}-A_n|<\infty,\quad
       A_n\longrightarrow\kappa d_1,\quad
       G001\iff\limsup_n A_n\ge\kappa.}                            \tag{52.11}
$$
特别地，若有任何反例，最终每一层都比 $\kappa$ 小一个固定正数。这里 $\kappa_{\rm cap}$ 与 $\kappa$ 是两个不同的常数。

**证明。** 设 $C=B_{1/4}$，它含 1。按初始偶段后首次到 $C$ 的快捷日期 $v$ 和奇标签 $z$ 分组，令 $H_v(z)$ 为该组**全部正整数源**的倒数和，$H_{-1}=0$。固定 $v$ 和 $z$ 时和式有限。用 (51.7) 中的 $D_k(z,s)$ 得到精确消去
$$
\boxed{H_v(z)-H_{v-1}(z)=\sum_{k\ge0}D_k(z,v)=:E_v(z),\quad
  \sum_{v,z}(1+v+\log(2z))^A|E_v(z)|<\infty,\quad
  \sum_v E_v(z)=\kappa\nu_C(z).}                                   \tag{52.12}
$$
事实上，初始偶段 $i$ 的权为 $2^{-i}$，后续奇步的总赋值就是快捷步数。把 (51.11) 在 $k$ 上求和，再按总赋值与初始偶段卷积。几何步长 $p_1(s)=2^{-s},s\ge1$ 的更新核恰好满足
$$
\left(\sum_{i\ge0}2^{-i}w^i\right)
 \left(\sum_{j\ge0}(w/(2-w))^j\right)=\frac1{1-w}.
$$
按系数比较即得第一式，余下两式来自 (51.7)。不需要渐近正态近似。

令 $t_z$ 为 $z$ 到 1 的首次快捷日期，允许无穷。首次到 1 的日期 $m\ge2$ 当且仅当在日期 $m-2$ 位于 4，因为 1 只有前驱 2，2 的另一前驱 1 会违反首次，4 也不可能从圈中到达。因此
$$
A_n=\sum_{z:t_z\le n+2}H_{n+2-t_z}(z),\qquad
 A_{n+1}-A_n=\sum_{z:t_z\le n+3} E_{n+3-t_z}(z).                    \tag{52.13}
$$
取绝对值后按 $n$ 求和，每个 $E_v(z)$ 至多用一次。用 $\sum_v|E_v(z)|$ 支配，逐标签取极限得到 $\kappa\sum_{z:t_z<\infty}\nu_C(z)=\kappa d_1$。最后用 V005。此证明甚至给
$$
\sum_{n\ge0}\left|A_n-\kappa\sum_{t_z\le n+2}\nu_C(z)\right|
          \le\sum_{v,z} v\,|E_v(z)|<\infty.                          \tag{52.14}
$$
因为每个尚未补入的增量至多拖欠 $v$ 次。特别地，这里不能把 (52.12) 的任意阶矩直接当作 $t_z$ 的矩。

## 定向补查 05｜试从逆树本身给下界

补查 harmonic subsolution, reciprocal cut, critical Krasikov–Lagarias weight, exact parity binomial layer。参照 [#195 的 Theorem A](https://rstation.ai/problems/collatz/papers/195)、[#420](https://rstation.ai/problems/collatz/papers/420)、[#19](https://rstation.ai/problems/collatz/papers/19) 和 [#10](https://rstation.ai/problems/collatz/papers/10)。任意深度的割与统一日期一层不同。以下先试单点证书，再试把整个层按真实奇出发数分开，不借用 #195 的定理作为必要前件。准备就绪。

## R52.6 只看奇偶次数相等的词

令 $A_{n,k}$ 为 $A_n$ 中头 $n$ 步恰有 $k$ 个奇输入的部分。对每个固定 $M$，一致于 $|k-n/2|\le M\sqrt n$，有
$$
\sqrt n A_{n,k}=\sqrt{2/\pi}\,\kappa d_1
          e^{-2(k-n/2)^2/n}+o_M(1).                                \tag{52.15}
$$
**证明。** 从 $z$ 首达 1 时的奇输入数记为 $j_z$。把 (52.12) 的奇步数留下，利用
$\sum_{i=0}^v2^{-i}p_q(v-i)=2^{-v}\binom vq=:b_v(q)$，这是前 $v$ 次掷币恰 $q$ 次成功的概率，含 $q=0$。非法下标取零。因从 4 至 1 的最后两步都是偶输入，精确有
$$
A_{n,k}=\sum_{z:t_z<\infty}\ \sum_{l,u\ge0} D_l(z,u)
          b_{n+2-t_z-u}(k-j_z-l).                                 \tag{52.16}
$$
固定各指标，用 Stirling 得 (52.15) 中高斯因子。说明为什么允许加总。若 $n+2-t_z-u\ge n/2$，二项概率乘 $\sqrt n$ 一致有界。否则，先把 $u+\log_2(2z)>\epsilon n$ 的总项用 (51.7) 任意阶矩消去，代价已含 $\sqrt n$。余下 $t_z\ge(1/2-\epsilon)n$，而首次路径简单，由 R39.1
$$
t_z=\alpha j_z+\log_2 z+O(1).
$$
故 $k-j_z-l-(n+2-t_z-u)/2\le -(1/\alpha-1/2)t_z+O_M(\sqrt n)+O(\epsilon n)$。取充分小的 $\epsilon$，所得负线性偏差给指数小，或直接不可行。此处必须保留真实标签到 1 的时间与奇步数关系，单有标签紧性不足以乘 $\sqrt n$。最后用 (51.7) 的绝对可和性及总质量，得证。

**一条固定同余。** 令
$$
\begin{split}
 \mathcal W_m&=\{0\le a_1<\cdots<a_m<2m:\ 
       B(a):=\sum_{i=1}^m 3^{m-i}2^{a_i}\equiv4^{m+1}\pmod {3^m}\},\\
 L_m&=\sqrt{\pi m}(3/4)^m\sum_{a\in\mathcal W_m}
                   \frac1{4-B(a)/4^m}.
 \end{split}
$$
这里 $a_i$ 是奇出发位置，从零起算。仿射式给 $x=(4^{m+1}-B(a))/3^m$。合式保证每次逆奇步均可整除，亦可从正向看：对形式关系 $2^n b=3^k x+B$ 先模 2，确定第一位正是字中给定的一位，执行此步再归纳。反读时所有合法整数前驱都为正，因从正整数逐次取 $2y$ 或 $(2y-1)/3$。不同字给不同源，且终点 4 暂态，路径必简单。因此 $4-B(a)/4^m=4w_m(x_{\rm odd})$ 中的修正积按路径中 $m$ 个奇输入计算（首个奇输入为源奇部），由 R39.1 一致远离零。由 (52.15)
$$
\boxed{L_m=\sqrt{\pi m}\,A_{2m,m}\longrightarrow\kappa d_1,\qquad
 G001\iff\limsup_m L_m\ge\kappa.}                                   \tag{52.17}
$$
所以先前最大原像和移动目标的判据可以换成**一个指定同余类的下界**。这里只保留一个日期、一种奇步数和固定末值，不再有存活条件。没有把指定剩余类换成平均类。

**权重只需任意慢增长的末尾。** 对任取 $s_m\to\infty,\ s_m\le2m$，把 $B$ 只在分母内截成 $a_i\ge 2m-s_m$ 那几项，记为 $B^{\rm end}$。同余条件仍用完整的 $B$。则截断后的 $L_m$ 仍有 (52.17) 的极限，且逐项是下界。事实上，从 4 反读 $s$ 步以后的全部点一致趋向高处。否则有某个固定低整数以无界多个步数到达 4，迫使 4 循环。R39.1 的倒数尾于是使被删的整段修正积一致趋于 1。最后 $s$ 步的修正积正是 $(4-B^{\rm end}/4^m)/4$，故上述相对误差一致趋于零。没有声称已知这个误差的有效收敛速度。

**量级和方向。** 若仅把 $\binom{2m}m$ 个词平均分给 $3^m$ 个类，且分母一律用 4，会预测 $L_m\to1/4>\kappa$。由 (52.17) 反而严格得到
$$
\limsup_m\frac{\#\mathcal W_m}{\binom{2m}m/3^m}\le4\kappa
       =2\ln(4/3)<0.576.                                            \tag{52.18}
$$
所以把全体剩余类的平均当作固定 4 的答案会严重高估。在末值不被 3 整除的类上作平均，这个相对上界还要乘 $2/3$，因 $B(a)\bmod3=2^{a_m}\bmod3$ 必为单位。仅用 (52.18) 的上界不能朝猜想所需的方向推进。

### 再向前一步，非加权计数也有极限

在 4 的逆树上，以 $p(y)=d(P(y))$ 为经过节点 $y$ 的质量。根质量 $d_1$（仅忽略起点 1、2），每个节点的子质量和等于父质量，因为此前驱盆只差单点且前驱间不交。故有总质量 $d_1$ 的射线测度 $\Lambda$。沿射线 $\omega=(4,y_1,\ldots)$ 写
$$
W_s(\omega)=\prod_{1\le i\le s,\ y_i\ {\rm odd}}\frac{3y_i}{3y_i+1},
 \qquad W_\infty=\lim_s W_s.
$$
上文已经证明 $W_s$ 一致趋向 $W_\infty\ge c_*>0$。实际有
$$
\boxed{\lim_m\frac{\#\mathcal W_m}{\binom{2m}m/3^m}
       =4\kappa\int W_\infty\,d\Lambda
       \le 4\kappa(d_1-p(5)/16)<4\kappa.}                            \tag{52.19}
$$
证明时先固定逆读深度 $s$ 和节点 $y_s$。在 (52.16) 中只保留首次到达该节点后再到 4 的来源。为保证首入不晚于该节点，把首入集合改为 $B_{1/4}\cup I_{y_s}$，定义见 (51.17)。若在初始偶段就访问目标，来源只能是 $2^i y_s$，这部分在中央奇数次上最终为空。对于余下来源，按新集合首入后只保留后轨会到 $y_s$ 的标签。它们的自然总质量恰为 $p(y_s)$，同样的 (52.15) 证明给出该柱内 $\sqrt{\pi m}A_{2m,m}\to\kappa p(y_s)$。以整条路径的 $4W_{2m}$ 乘每个归一化倒数项，正好变成 $\sqrt{\pi m}(3/4)^m$ 每源。先一致换成 $4W_s$，再逐柱取极限，最后放开 $s$，用中心二项式渐近即得等式。经过 $5\to8\to4$ 的柱有质量 $p(5)>0$ 且 $W_\infty\le15/16$，故有严格缺口。特别是只用无权计数追到 $4\kappa$ 这一朴素充分界本身已被否定。

### 两个限制与下一步

1. 若想逐点找 $0\le f(y)\le C/y,\ f(4)>0,\ f(y)\le\sum_{Tx=y} f(x)$，会撞到小代价的割。逐层按子权归一可分出质量 $f(4)$ 的守恒流，每个有限截断所有射线的反链都须有倒数和至少 $f(4)/C$，与 [#195 Thm A](https://rstation.ai/problems/collatz/papers/195) 的割结论矛盾。此项按该稿结论作条件排雷，不用于上列证明。对同日单层的合计下界仍可研究。
2. [整数区间读数](../../runs/R52_root4.md) 中 $A_0=1/4,\ A_1=1/8,\ A_2=21/80$。到第 44 层共 375129 个不同源，$0.10920631<A_{44}<0.10920632$。单层未必在极限上方。式 (52.14) 给的是可求和偏差，不能据此假定 $A_n$ 最终单调，也不能用某个小层的读数代替极限。

目前最直接的攻点是对每个 $\epsilon>0$ 找任意大的 $m$，使 (52.17) 的和在**只用末尾 $s$ 步计权**后至少为 $\kappa-\epsilon$。允许先依 $\epsilon$ 选固定 $s$，再找任意大的 $m$。此表述由一致截尾与 (52.17) 等价于 G001。实试应在各固定末尾的三进同余类之间相加，允许某一类偏少。假如只得到各柱正下界而总系数不够，仍缺同一问题。备选 (52.4)–(52.5) 仅判逃逸，(52.8) 和 (52.11) 都同时判两类反例。
