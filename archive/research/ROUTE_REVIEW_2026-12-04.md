# 搁置路线复审与主线选择

2026-12-04（Asia/Shanghai）。项目发起人要求先重新检索、复审搁置路线并更新状态，再推进研究。本文以 R44 收工时的排序为基准。每项核对实际缺口是否被公开结果填上；已刊或对应 Lean 已核验的陈述按原范围使用；平台稿按条件和证据登记。历史失败编号保留。

## 复审范围和判断准则

| 审查组 | 工作区原卡点 | 最少需要的外部结论 |
| --- | --- | --- |
| A 固定核心、第一次下降与自然密度 | T001–T005、F-01–F-04、F-08–F-12 | 已知下降、首降传输或总体失败上界能进入真正未认证的固定核心前驱，或能对已筛幸存源做可迭代收缩。 |
| B 终末树、倒数矩与低源连接 | T006、F-05–F-07、F-15–F-23 | 对真实移动根或带旧枝删减的实际核给来源权；或给能直接排除逃逸的独立固定锚上界。 |
| B 真实旁支与低种子 | R23–R24、R35–R44、F-13–F-14、F-25–F-30、F-32 | 对同一实际轨道的一族时窗给不可求和新源量，或能用非例外化的真路径构造给出这样的量。 |
| 算术、循环与参数对照 | R34、T007–T009、F-24 | 强制未知实际轨道进入已排除的结构类，或对真实循环字给全局覆盖条件；参数模型保留为检验独立性。 |

F-31 为历史检索失误与流程规则。T003、T010 是审计和验收任务，随实际数学路线走。表中“复活”指已有可执行的较窄数学任务；若核心前件仍空，不提升为已能闭合。

## 已落盘检查点

### 真实晚切分与严格负例

- **#180 v1** Theorem 1 已给真实绕旧、在下一点首次加入和每钟多来源，但只在规定增长算术层、对超过 99% 的原始点。Theorem 2 还给一个可判定 $C$，$\#(C\cap[1,Y])=O(Y^{\log_3(171/100)})$，并把两参数层的保护失败比例不统一趋零等价于**某一真逃逸轨反复命中 $C$**。该等价讨论保护失败，并未说明任何指定轨必进 Theorem 1 的层。不能用集合稀疏替代禁止某条真轨复访。未来可分支研究 $C$ 的回访机制；若仅补符号论的稀疏上界，仍缺主线所用的点态必经性。[#180 §1、§5](https://rstation.ai/problems/collatz/papers/180/v1)
- **#195 v2** Theorem A / Corollary B 的逆树公共割集倒数费用 $O(1/\log Y)$ 继续压掉仅靠逐顶点 $o(\log v)/v$ 容量和守恒的路线。Corollary C 的可判定薄集可让每个源在次对数快捷步内命中，但集合成员的归宿未分类。同一个结论也适用于多种参数，不能用薄性替代固定核心。**#202** 在任意固定多对数 $xd(x)$ 门槛上确证弱增量假设失败，固定 $d(x)\ge\varepsilon>0$ 压缩到有限实际前轨，沿这些轨的增量仍开放。**#207** 依赖复制目标的访客比较可作个别认证；证明也给假想逃逸分量内所有这种复制均无更小访客的最小者。已有实际负例覆盖部分广义构造，当前主线要保留固定正质量条件。[#195](https://rstation.ai/problems/collatz/papers/195) · [#202](https://rstation.ai/problems/collatz/papers/202/v1) · [#207](https://rstation.ai/problems/collatz/papers/207/v1)
- **近期刷新 #283 v2** 的快速衰减针对随机间隙的原始三进特征函数；尚无能同时保留实际整数源、指定移动靶和绕旧枝的下游估计。**#258 v2** 在 Vasilyev 可任意选择上/下边的图中给真发散射线与无穷多个不交循环。该结果强化「只依赖一出边和大小上升、下降」无法得到经典结论的诊断，模型的奇偶规则与经典整数不同。[#283](https://rstation.ai/problems/collatz/papers/283) · [#258](https://rstation.ai/problems/collatz/papers/258/v2) · [原问题](https://arxiv.org/abs/2611.20344)
- **此前未入路线表的 #150 v2 Corollary 4** 给每条真正非最终周期的正奇轨道一个定点的算术必要条件：其每个三进经验极限至少给一个共同 Haar 零测集 $(a_*-\log_2 3)/(a_*-1)\approx0.08855$ 的质量。原文先以固定深度最小逆成本的 clopen 事件给频率及 Haar 上界，再取极限。它可筛查「轨道末段仍像模数均匀随机」的猜测。还缺从正源质量或真实低点回升推出指定逃逸轨的绝对连续部分足够大。该结果用于恢复一个具体检验项，无须重做逆成本计数。[#150 §6.3](https://rstation.ai/problems/collatz/papers/150)
- **按形式复查。** 查询 dynamical Mordell Lang sparse moving neighborhoods powers smooth coefficients piecewise affine、directed tree first entrance conditioned stationary minorization flow prescribed moving target。Xie 的弱 DML 及相对 étale 系统的近期结果仍要求代数映射与代数靶。#180 的 $C$ 是可变长度整数词构成的薄集，且实际符号词不能换成单一代数自映射。目前无直接传输。实测度上的最大流最小割可控制给定容量的模型流，若容量本身不知道如何对应真实源，仍与 #195 的负面边界相容。[Xie 原稿](https://arxiv.org/abs/2307.05885) · [相对 étale 原稿](https://arxiv.org/abs/2609.15121) · [可测流原刊](https://link.springer.com/article/10.1007/s00039-021-00561-9)

## 各组复审结果

### A 固定核心、降点和自然密度

- **T005 恢复为独立备选：宽期限父子损失。** Lean Assurance Lab #275 v1 C148 对快捷图使用 $I_k=(2^k,2^{k+1}]$、$D_k=5k$ 和 $U_k=\Pr_{t\in I_k}(\tau(t)\le D_k,\ \tau(3t-1)>D_{k+1}-1)$。文稿中任意反例强制累计 $\sum_{k<K}U_k\ge c\log^*K$（充分大 $K$，$c$ 可依赖反例），因此无界子列上 $o(\log^* K)$ 足够；C152 证明中心期限下累计为 $\Theta(\sqrt K)$，此障碍在全收敛时也存在。C148 使用固定根正密度、粗时钟和很短相对区间内的实际前驱下界。它把无逃逸和无额外周期同时变成有限层统计。真正欠缺的是宽期限下的累计上界，逐层趋零仍不够。暂无对应全幅上界或 Lean 声明。[#275 v1](https://rstation.ai/problems/collatz/papers/275)
- **F-01–F-03、F-09–F-12 保留原边界。** Shaik 的公开 Lean v2.2.0 声明 quantitativeArbitraryTargetEndpointTransportRefined 控制有幂稀疏补集之真实目标的端点拉回，时间为 $\lfloor\log_2 n\rfloor$，指数按固定因子衰减，要求已有稀疏补集。它可取代部分无条件统一平方界，填不上 T005 的固定核心稀疏补集首证，也不能把第一轮覆盖结论反复施到幸存者上。#226 v1 给漏掉 1 的真实有限段一条严格真高度上界，#207 v1 给平移复制的可计算访客认证。二者尚无对真正未认证源的覆盖率。#187 v1 确实在相对于本源定义的有限首降幸存者中得到较小访客的终点正比例，但固定接受集和各层筛过的真实幸存总体没有该估计。小步模数凑齐、入口时钟改进和有限后验认证都只作工具。[Shaik v2.2.0](https://doi.org/10.5281/zenodo.22544010) · [#226](https://rstation.ai/problems/collatz/papers/226) · [#207](https://rstation.ai/problems/collatz/papers/207/v1) · [#187 v1](https://rstation.ai/problems/collatz/papers/187/v1)
- **F-04、F-08 缩小适用障碍。** Petojević–Tamura 预印本 Prop. 12.26–12.30 在标准图的有限缺陷不变集上给固定比例窗平缓性与自然／对数密度桥；对应早期任意稀疏集合的振荡反例仍有效。已公开 Lean 标准公理声明把整数关系状态的吸收尾接到真实同钟同奇步数的余数失败率，限于同初始偏移关系对应的余数抽样。指定移动靶和扣旧盆地后的幸存者条件仍无估计。参数 5 的 Sultanow v4 Thm. 2、App. E 有一个密度传输的条件性链，依赖 Allikvere §6。Petojević–Tamura §13.13 只直接给 $3x+5$ 在相应 5 倍数位移的合流范围，有限缺陷传输的其它前件仍须满足。[原稿 §§12–13](https://arxiv.org/html/2611.39424v1) · [Lean 原桥](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Analytic/PetojevicTamura/Dynamics/OriginalBridge.html) · [Sultanow](https://www.preprints.org/manuscript/202610.2552#sec6)
- **跨领域实际对照。** Bassols Cornudella–Castro 2026 v2 Thm. D 及 §10 的 Lean 工件给紧空间上有 $L^1$ 连续转移密度、不可约性等条件的吸收链，逐存活起点的条件指数集中；Champagnat–Villemonais 的正规刊物定理控制有共享下界与存活概率比的惩罚型时变半群。二者所需条件没有为真实整数幸存总体建立。Móricz 的已刊 Tauber 型条件解释慢振荡为何可传对数均值，仍需先证实际窗口平缓。[吸收链原稿](https://arxiv.org/html/2609.22499v2#S10) · [Lean](https://github.com/Manzatto/conditional-stable-laws) · [时变半群](https://doi.org/10.1051/ps/2017022) · [慢振荡](https://doi.org/10.4064/sm219-2-2)

### B 截顶树、移动根与真实上穿

- **T006 新增一条截顶备选。** #215 v1 Theorem 1 给正整数快捷截顶图的均匀随机退出根整棵树形状极限。§8 另借 Leen 的最小值、固定目标终末标签和形状紧性及 Mazur 正性，推得实际留在周期分量的源比例 $\kappa(1-d_\infty)$，其中 $d_\infty$ 是无界轨道源的自然密度，$\kappa=\mathbb E(1/M)$，$M$ 是公平奇偶乘法随机游走的最大值。借入部分 #124 已核查若干关键估计，尚未覆盖 Leen 的终末与自然密度转移。#241 v1 Theorems A/C 给依赖树模型 $s^{-2}$ 的大小尾（故二阶矩无穷）；整数根计数仅在 $2\le s\le X^{0.0235}$ 有同阶。Cor. D 对每个固定 $s$ 与 $0<\delta<1-\frac12\log_2 3$ 给真实起点落在 $[s,X^\delta)$ 大小树中的极限 $\frac16\mathbb E[N;N\ge s]$。依赖 #215 §8 的扩展才将 $\ge X^\delta$ 的树质量写成 $\kappa d_\infty X+o(X)$。故明确的欠项是极端真实树的起点权；可先研究指定逃逸分量是否必在一棵线性规模的树里显现，从而缩短所需估计。[#215 v1](https://rstation.ai/problems/collatz/papers/215/v1) · [#241 v1](https://rstation.ai/problems/collatz/papers/241/v1) · [#124 核查范围](https://rstation.ai/r/collatz/posts/124)
- **F-05–F-07、F-15–F-18 维持降级。** #146 v1 给 Haar 三进 Syracuse 密度 $\rho$ 的二次尾 $m_3(\rho>u)\sim c u^{-2}$，逐级平方能量为线性量级，用于 #241 的依赖树模型。此前只登记相近均值，现补入此精确重尾。它没有物理源截断、指定移动根或扣旧枝；局部守恒、长尾截断和忽略仿射余项的原反例仍有效。Aïdékon–Hu–Zindy 已刊 Thm. 1(ii) 在具有独立繁殖的次临界杀死分枝随机游走给精确幂尾，#241 §7 已指出 Collatz 同一根的三进标签使各枝共享数字，不能直接传入整数最坏根。[#146](https://rstation.ai/problems/collatz/papers/146/v1) · [分枝定理](https://doi.org/10.1214/13-AOP842)
- **F-19–F-23、#265/R32–R33 维持有条件并列。** #254 v1 Thm. 1 已给真快捷段 $N\ge500000$、总乘子收缩而实际终点不低于起点时，长度 $\ge0.37N$ 的内部字，或长度 $\ge0.27N$ 且自身扩张的字，必由其最小非负奇偶代表实现。作者公开 Lean bundle 并报告构建，本轮未执行。适合压缩已经具有同一真实低源连接的反常段，所需合格窗口及真实源总权仍待推出。Atnip 等有谱隙和规定密度下的条件极限定理也没有这类指定低源和终点标记。原主备选 #265 还欠归一化真实同步碰撞二阶矩的小量上界。[#254](https://rstation.ai/problems/collatz/papers/254) · [#265](https://rstation.ai/problems/collatz/papers/265/v1) · [开系统条件极限](https://arxiv.org/html/2611.23662v1)

### 真实晚旁支、算术和循环

- **F-13–F-14、F-25–F-30、F-32 保持原硬边界。** 随机同词、固定有限改源、近最快窗、固定数目下降块与只追一枚低根都受原真实负例或定量禁区约束。上面的 #180 可判定例外集和 #150 的非 Haar 频率是两个可独立检查的新触点。#283 v2 和真实有限层 #287 的等钟块有用，但其抽样条件不保留同一实际轨的晚绕旧入口。最有意义的重启是强迫同一真实逃逸落入某个能提供旁支的层，或用正质量的低点推出 #150 所禁止的同轨均匀性。现有外部结果没有这些结论。[#180 v1](https://rstation.ai/problems/collatz/papers/180/v1) · [#150](https://rstation.ai/problems/collatz/papers/150) · [#283](https://rstation.ai/problems/collatz/papers/283) · [#287](https://rstation.ai/problems/collatz/papers/287)
- **T007 更新可核验基线。** Lee Marshall 的公开 Lean 定理 Collatz.Gelfond.main_statement_111_barina_only 在 Bařina 的 $2^{71}$ 验证前件下，排除快捷图非平凡循环 $\le111$ 个局部极小值，无另加显式 Rhin 假设。#247 v1 在 #206（至 166）的平台稿方法上补排 167、168，靠下界、严格有理根区间、有限搜索及检查表；继承 #206 §9 的 Bařina、Rhin 和 Bugeaud–Laurent 等前件。全幅未见 Lean；#247 明列 m=169 的首根区间约 $4.95\cdot10^{18}$。该界是局部极小值个数，与总周期长度分开。未得到无限覆盖，因此 T007 持续独立必需。[Marshall 源仓](https://github.com/LeeMarshall1113/collatz-m-cycles) · [#247](https://rstation.ai/problems/collatz/papers/247)
- **R34、T008–T009、F-24：保留结构排除和任意参数对照。** 12-01 aiXiv 的多模型原稿给 $k\log2-m\log3$ 全高度显式下界，已在 #285 用于降低 $(1,2)^u(2)^v$ 块串接为整圈的 dimer 周期深谷排除的待证指数，仍未覆盖更深的一般谷。有限秩的近期已刊 $S$-单位/递推范数方程类结果要求固定形式，没有提供真实变长进位的统一控制。原稿按预印本保留；#235 的有限低复杂度界及原工作区的有限秩可真排除特定类，尚无任何真实逃逸必须属于该类的结构定理。#258 v2 对任意奇偶选择有明确逃逸和周期，支持参数/改图用于独立性检验，不能当经典图反例。[全高度原稿](https://aixiv.online/abs/2612.00003) · [#285](https://rstation.ai/problems/collatz/papers/285) · [#235](https://rstation.ai/problems/collatz/papers/235) · [有限秩邻域](https://doi.org/10.1016/j.jnt.2026.05.017) · [#258](https://rstation.ai/problems/collatz/papers/258/v2)

- **细分工具的版本更新。** #276 的编辑下界限于同长度、同奇计数且出岛状态尚不同的同步配对，不能产生真正指定合流。#161 仅在连续重复同一赋值块且块边非定值时给秩线性增长。T009 的 #259 Thm. 1.5 分类 $3x+d$ 正周期中跨度 $\le4/3$ 的一类；$d=5$ 仍有跨度更大的已知循环。Merle 的 Seifert 工件按更正后的赋值向量准则形式化。Brox 工件给 $\delta(\Gamma)<2\log|\Gamma|$ 的有限性，其中 $\delta$ 数下降奇步，对正快捷循环与局部极小值数相等；这个随奇项数变化的结构条件和常数排除界分开使用。[#276](https://rstation.ai/problems/collatz/papers/276) · [#161](https://rstation.ai/problems/collatz/papers/161) · [#259](https://rstation.ai/problems/collatz/papers/259) · [Merle 工件](https://collatz-lab.org/papers/)

## 路线选择

1. **保留 R44 主线。** 直接核心仍是固定正质量的同一轨道，必须给足真实绕旧源。已知 #180 的真层构造能供源但未把任一指定轨送进去；#202 的反例留下的正质量条件仍使本路线明显更有针对性。
2. **恢复两条可限量投入的独立备选。** 截顶树先验证最坏单树能否代替全体大树加权尾，给出严格来源标签；宽期限父子损失只做能量化 $5k$ 真累计上界的办法，窄中心期限已被排除。截顶树有最清楚的下一项可检验工作，先安排一次短攻。只有出现可用的最坏树上界或父子累计上界，再重评是否换主线。
3. **保留指定低源与周期的独立职责。** #265 和 #150 供特定论证使用；额外周期仍是单独缺口。无逃逸结果本身不解决 C002。
4. **其它旧机制继续搁置。** 已知反例的假设不能靠较新的同量词平均界消除。针对候选工具所需的非例外真路径、条件分布或统一量词见上表。

本次搜索覆盖作者及评审版本、公开 Lean 声明和三类非 Collatz 形式查询（分枝/吸收过程、Tauber 型迁移、代数稀疏复访）。本轮未运行 Lean。平台外的未索引内容不能据此排除。复审至此落盘，以下的数学推进另设开工卡。

## 复审完成后的首次推进

2026-12-12 补正。[Weaver #111](https://rstation.ai/r/collatz/posts/111) 开篇和附件已给逐分量极限与最大树判据。[R46](line_b/R46_late_exit_high_minima.md) 给不使用未复核峰值律的推导。下文保留原路线判断。

[R45](line_b/R45_capped_exit_component.md) 在明确的外部峰值律条件下，复得每个固定真逃逸分量的第一退出树比例趋于其自然密度乘 $\kappa$。结合已有总质量式，可把这条备选的充分目标改写为：在某个无界盖子列上，最大退出树大小是 $o(X)$。从全体大树加权尾到最坏根的转换已完成，最坏根估计依然缺失。R44 仍为主线。
