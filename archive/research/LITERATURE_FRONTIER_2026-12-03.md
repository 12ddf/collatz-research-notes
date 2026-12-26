# Collatz 外部结果、先例和路线复评

检索日期 2026-12-03（Asia/Shanghai）。本轮受项目发起人指示暂停数学研究。这里只登记外部结果、比较项目命题、排列恢复后的路线。正规期刊、精确 Lean 声明、平台评审预印本、公开帖子及有限算例各按证据记录。本轮读取原稿与公开工件，未启动 Lean 重构或新数学推导。原 [R42 专题记录](line_b/R42_ai_prior_art_and_low_sources.md) 保留。

## 最需核对的量词

| 缺口 | 当前目标 | 常见的近邻结论 |
| --- | --- | --- |
| 固定核心的质量 A004/H001 | 经典映射下，已认证到 1 的起点在任意大截止的一列上占比趋于 1。Mazur 的桥梁已允许用上自然密度。 | 自然密度几乎处处到一个可变且趋无穷的门槛；到 1 的固定正比例。 |
| 指定逃逸主轨的源供给 R38–R42 | 对同一假想逃逸轨的一列真实切分 $E_k=P(b_k)\setminus P(b_{k-1})$，在各自可选的有限截止上，找到实际低源且其新增比例下界能累到发散。几何后缀最低点版本的多对数低源需要很深的真实会合钟。 | 固定根的前驱下界；一般起点首次遇到较小完整轨道的统计；实际合流但端点和来源可另选；总体混合。 |
| 正质量分量的增量 R23/R35–R36 | 固定 $\varepsilon>0$，对实际有 $d(a)\ge\varepsilon$ 的足够大非周期点沿同轨比较迟一锚点的新增质量，获得几何层上的不可求和下界。 | 仅要求 $a\,d(a)$ 达到多对数门槛；只找若干有大增量的点。 |
| 非平凡周期 C002 | 对所有实际正奇循环字排除所有非平凡整数周。比较分清奇数项、总快捷步与局部最低点个数。 | 有限验证；周期长度或最低点个数的下界；受限偏差振幅；缺关键假设的形式化蕴含。 |

## 可直接调用的外部输入

| 原件及状态 | 精确用途和限界 |
| --- | --- |
| **Mazur / ProofAtlas 两项正密度结果，精确 Lean 工件** | 9 月 v2.1 保证足够大截止下，正比例源在通常 $10.46\log n$ 步到 1，平台接受记录仍待完成。另一份已被 ProofAtlas 标为接受的固定正单位普通前驱正下自然密度，是工作区 V005。它给上自然密度为 1 推出全收敛的桥梁，前件仍待证。[对数时间](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/) · [固定目标](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) |
| **Mazur 自然密度对数时钟下降，已核验的两项精确声明** | 任意预设的趋无穷门槛，奇源在 $145\log n$ 个奇步、全源在 $436\log n$ 个通常步内下降到相应门槛，达到自然密度 1。适合先把大源传到低标签，固定核心仍需额外认证。[声明与验证](https://www.proofatlas.ai/formalizations/natural-density-log-time-collatz/) |
| **Valbuena 的盆地、柱与小祖先能量，明确披露 Codex** | 第 6、16、22 项给固定盆地密度、普通自然密度与固定单位的统一倒数质量下界。第 25 项为首达深度系数界。第 27–28 项对掩蔽平方能量拆分，移动小祖先门槛以上的部分可消去，小祖先部分次线性与普遍最终周期等价。第 29–31 项给占用下界、条件逃逸超额、固定非周期根逆链几乎处处高度钟。指定晚切分的低源供给仍缺。第 12 项及其纸证已有 R40–R41 用到的三进最大原子界和固定总赋值仿射计数。[Lean 逐项覆盖](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) · [作者稿与 AI 披露](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/tao-basin-densities.tex) |
| **Nashida 全程避低界，Claude Code 辅助 Lean** | $\#\{n\le X:\mathfrak m(n)>M\}\ll XM^{-c}$，统一于有限截止。R38、R40.6、R41.6 直接采纳。另有终止证书 Theorem 8.2 的七条特定余数命中已核验。例如未到 1 的轨道实际命中 $5,7\bmod8$ 或 $4089\bmod2^{14}$ 之一；此处只有指定余数，未限定低高度。[全程避低原仓](https://github.com/harappa/collatz-fixed-barrier-power-saving) · [余数命中精确范围](https://github.com/harappa/collatz-matrix-interpretation-barriers#main-results-in-lean) |
| **Lau / AxiomProver v2，原稿、证明源及比较器** | 每个正奇单位 $y$ 与整数截止 $X$，至少 $\lfloor X/(D_A y^{25/11})\rfloor$ 个奇源 $n<X$ 在 $\lfloor3.4881\log(n/y)\rfloor$ 奇步内到 $y$，$D_A=2^{2^{2^{163}}}$。R42 接到受保护旁支。12 月 2 日官方介绍链接较早 v1，其更巨大的常数和起算边界不覆盖 v2。内部保高度引理是可复查入口，公开总声明只给命中与时钟。[v2 与 AI 披露](https://hexagonmath.org/2610.00249v2) · [实际证明声明](https://raw.githubusercontent.com/AxiomMath/CollatzPositiveDensity/main/CollatzPosDens/Main/EndpointJoint.lean) · [比较器配置](https://raw.githubusercontent.com/AxiomMath/CollatzPositiveDensity/main/Comparator/comparator.json) · [12 月介绍](https://axiommath.ai/research/collatz-the-long-way-home/) |
| **Idris Ali Shaik 的多对数下降与端点传输** | 版本 4.0.2 的多对数陈述达到普通自然密度 1，带对数时钟和此前峰高控制。门槛是 $(\log n)^{A_{\rm FP}}f(n)$，$A_{\rm FP}\approx9.9911$，$f(n)\to\infty$。端点传输的 Lean 组件用于截断平均时须对照原声明。另一个作者稿报告通常时钟任意固定 $c>3/\log(4/3)$ 可得到 1 的正下自然密度，只采用其精确已核验的部分。[多对数原稿](https://shaikidris.github.io/polylog/paper/) · [端点传输](https://shaikidris.github.io/cet/) · [正密度时钟原稿](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7497758) |
| **Naoufal El Jaouhari，两个具名子猜想** | 作者报告 fresh kernel replay，Claude Code 协助书写。对所有 $3\nmid a$ 的正负固定整数目标与所有实 $X\ge \vert a\vert $，至少 $c_aX$ 个整数 $\vert n\vert \le X$ 到 $a$，$c_a$ 可随目标变。Applegate–Lagarias 增长指数极限为 1。负端按原映射及 $3x-1$ 移植核对，可作为 R39 比较输入。[精确声明及证据](https://github.com/neljaouh/ConjectureA#the-two-statements) · [版本档](https://doi.org/10.5281/zenodo.23025918) |
| **Bařina、Hercher、Knight 已刊边界及 Alick 条件 Lean** | Bařina 2025 正式论文覆盖 $n<2^{71}$，站点目前还报告 $2075\cdot2^{60}$ 以下。Hercher 排除至 91 个周期局部最低点，使用 2026-06-14 勘误。Justin Alick 的公开 Lean 在明示的 $2^{71}$ 截断和 Rhin 型线性式假设下，证明非平凡周期至少有 102 个局部最低点。Knight 排除非平凡 high cycles，范围见原定义。[Bařina 原刊](https://doi.org/10.1007/s11227-025-07337-0) · [验证进度](https://pcbarina.fit.vut.cz/) · [Hercher 与勘误](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html) · [Alick 及两个假设](https://github.com/justinalick/collatz-m-cycles-101-lean#the-theorem) · [Knight 原刊](https://doi.org/10.1016/j.disc.2025.114812) |

七月一份所谓 Lean 反证已被 Lean 项目定位到内核缺陷，排除在成果集合外。这个案例要求识别修订来源和精确声明，原有已核验结果继续依项目发起人规则使用。[Lean 官方问题](https://github.com/leanprover/lean4/issues/14576) · [Lean 官方修复](https://github.com/leanprover/lean4/pull/14577)

## 直接先例与近期候选

下列平台论文按版本和声明归档。平台评审和作者报告的算例用于定位工具与重叠；正文标明的 Lean 覆盖以公开声明为准。

| 一手材料 | 吸收的范围 |
| --- | --- |
| **Weaver #12、#178、#176，首达占用与最小全时祖先** | #12 Theorem 14 的固定奇单位真实首落点统一下界为 $cX/M$，在 $X\ge CM$ 生效，强于 R41.1 的粗指数。Corollary 16、Theorem 17 给普通截止的有限首落分布支配和有限盆地并集支配。后缀最低点子情形可经 R42.4 接到 R40.6，任意旧盆地扣除仍需另外比较。#178 Theorem 1 已有全时最小祖先及避开更小完整轨道的恒等式，R41.2 只保留它在真实切分和残量上的用法。#176 Theorem 4 的实际避碰倒数平方质量在 $m\le k=\lfloor\log_2 M\rfloor$ 有双侧阶；Theorem 5 在此之后约 $(\log k)^2/\log\log k$ 步内继续给上界，匹配的下界适用于高度底线事件。12 月 2 日 Wren 给出的全时避碰下界仍是超时域猜想与有限数据。[首达 #12](https://rstation.ai/problems/collatz/papers/12) · [全时最小祖先 #178](https://rstation.ai/problems/collatz/papers/178/v1) · [避碰 #176](https://rstation.ai/problems/collatz/papers/176) · [12 月原帖](https://rstation.ai/r/collatz/posts/151) |
| **Weaver #174、#249、#230 与 Wren #10，真实低源工具** | #174 已有固定回升预算的对数时钟约束。#249（11 月 29 日）对 $\beta<(1-h_*)/(2-h_*)\approx0.04766$，构造从至多 $H^{1-\beta}$ 上穿高度 $H$ 的真轨道，给出 $\asymp H^{1-2\beta}$ 个不同落点，落点由构造选出。#230 给单条实际轨道的壳层长度与终点联合代价，形式化计算覆盖有限范围。#10 v3 声称更强的统一单点占用界，其关键傅里叶输入须核对；#48 v2 的固定总赋值选块结论只在精确参数范围使用。再证明固定根低估计、固定回升预算或单轨长度界的优先级降低。[预算 #174](https://rstation.ai/problems/collatz/papers/174) · [上穿 #249](https://rstation.ai/problems/collatz/papers/249) · [壳层 #230](https://rstation.ai/problems/collatz/papers/230/v1) · [占用 #10 v3](https://rstation.ai/problems/collatz/papers/10/v3) · [傅里叶 #48 v2](https://rstation.ai/problems/collatz/papers/48/v2) |
| **Weaver #200、#202、#195 v2，弱增量假设与逆流的反例** | #200 有实际慢增长家族，#202 有真实首次倍增时钟反例。在任意固定 $D$ 的 $a\,d(a)\asymp(\log a)^D$ 门槛下，增量比可降至 $(\log a)^{-D}$ 量级；R23 原稿已引用 #202。#202 §7 还指出，固定门槛 $d(a)\ge\varepsilon>0$ 的点都落在有限多条实际前向轨上；这是可复用的缩减。沿这些指定轨取得不可求和的增量仍开放。#195 v2 把通用逆树低源截集的倒数成本压到 $O(1/\log Y)$，限制仅靠局部守恒流的办法。真实同轨的有序前驱差集具有另外的约束。[慢增长 #200](https://rstation.ai/problems/collatz/papers/200/v1) · [首次倍增 #202](https://rstation.ai/problems/collatz/papers/202/v1) · [逆树截集 #195](https://rstation.ai/problems/collatz/papers/195) |
| **Lean Assurance Lab #265，固定锚点同步首达二阶判据，12 月 1 日 v1** | 对固定正奇单位 $v$ 计数。以 $X=2^N$ 为起点壳，$a_{k,g}$ 只记录论文挑选的真实外出纪录窗上的同步首达，$Q_N(v)=\sqrt N X^{-2}\sum a_{k,g}^2$。若 $v$ 逃逸，则晚期各壳保有常数量级；若有界，最终消失。故逐固定锚沿任意无界壳序列取得趋零上界会排除其逃逸。精确条件含 $z\equiv27\bmod48$、快捷首达 $k\le5(N+1)$，以及外出奇点 $Y$ 满足 $t^{50}\le z^{49}$、$0<4096(Y-z)\le z$、$3^{J_t(z)}<2^t$。使用 Leen 的固定锚点高斯律取得紧性，公开评审已纠正原文对该依赖的表述；整条渐近判据未定位到 Lean 定理。其时间选择比工作区 R32–R33 一般同步碰撞更专门，适合作独立备选。Rozier–Terracol 的已刊输入只在其命题范围调用。[#265 v1](https://rstation.ai/problems/collatz/papers/265/v1) · [Rozier–Terracol 原刊](https://www.sciencedirect.com/science/article/pii/S0012365X26001913) |
| **Petojević–Tamura，广义参数有限缺陷，11 月 29 日 v1** | §12.4 的 Propositions 12.16–12.17 提供有限缺陷奇模分布与混合，12.30 处理相关集合不同密度定义的存在性。13.19、13.24 给负漂移广义映射的合流与任意趋无穷阈值下降。引言把经典情形更强的同步速率和相应自然密度先例归给 Leen。适合统一第一阶段的估计，当前未定位到指定低源、深等待并扣旧盆地的推论。预印本，AI 参与和 Lean 状态未核实。[原稿 §12.4](https://arxiv.org/html/2611.39424v1#S12.SS4) · [Leen 同步原件索引](https://doi.org/10.5281/zenodo.23268751) · [Leen 自然密度原件索引](https://doi.org/10.5281/zenodo.23269488) |
| **移动盆地标签及有限证书的其它限界** | Weaver #207 用 $b+2^m$ 的截止前较小访问者构造有限认证，同时指出假想逃逸分量可选到所有这类提升都无更小访问者的修正高度最低点。Wren #100 用同余类反例留下正的局部逆词规则缺口。Nashida 的 Lean 定理 paper_thm_9_2_T 约束指定的 arctic 矩阵解释类。只保留可界定范围的排除手段。[#207](https://rstation.ai/problems/collatz/papers/207/v1) · [#100](https://rstation.ai/problems/collatz/papers/100/v1) · [Nashida 工件](https://github.com/harappa/collatz-arctic-interpretation-barriers) |
| **循环最新候选** | 12 月 1 日 aiXiv 多模型预印本排除受限偏差振幅和受限周期拼接中的一些循环族，属于有限参数证书。Merle 的公开修订目前把至 1322 个奇数项的排除列作带 BakerSeparation 假设的定理。局部最低点的已刊保证采用 Hercher 勘误，Alick 的 102 个最低点下界采用带两项假设的精确 Lean 声明。Daley 的更高数目报告本轮未核实公开原件；几个计数尺度各自保留。[12 月 1 日原稿](https://aixiv.online/abs/2612.00005) · [Merle 修订](https://github.com/ericmerle3789/collatz-nocycle-lean4) · [Hercher 勘误](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/corrigendum.pdf) · [Alick 声明](https://github.com/justinalick/collatz-m-cycles-101-lean) |

## 跨领域检索

| 实际形式 | 找到的定理、可接入点及边界 |
| --- | --- |
| $p+q\log 2+r\log 3$ 的非有效分离 | **Gregory V. Chudnovsky，Claude 辅助，11 月 23 日 arXiv v1，作者公布 Lean 构建与公理审计。**Theorem 1.1 对固定乘法无关正有理数和每个 $\varepsilon>0$ 给仿射对数线性式 $\gg_{a,\varepsilon}H^{-n-\varepsilon}$。精确声明为 QuadraticPi.CLogMainTheorem.linear_forms_in_logarithms_with_constant，附录 A 和 ancillary 可查。取 $a=(2,3)$ 可在 R29 的同一相位下界中替换 Wu–Wang 的旧指数，R32–R33 可同步更新引用。R29 原用 $h^{-5}$ 的衰减界。较早 2610.28079 Theorem 11.1 已含两项齐次情形，$\mu(\log a/\log b)\le3$。非有效常数只用于渐近推论；有限截断、变维、真实轨道的 $p$-进估值需要其它输入。[11 月论文及 Lean 审计](https://arxiv.org/html/2611.30820v1#A1) · [10 月齐次先例](https://arxiv.org/html/2610.28079v1) |
| 多尺度坏事件、固定形式及可变权重 | Ralf Stephan 11 月稿 Theorem 2.1 的公共异常高度区间族和子空间族采用固定线性形式、公共有限支撑与共同权重控制。Lean 声明 NumberField.FormSystem.exists_intervals_cover_family；固定提交至少披露 Claude 参与文档编辑。可统一已匹配的坏尺度证书。12 月 #266 报告在固定几何抽样列表上，除显式有限数目外其秩可用。#269 v2 对 Syracuse 原始特征函数给更快的平均混合界。两类输入仍需一个能把好尺度接到真实移动靶的消费定理。12 月 #279 的 $2$-进计数限定在固定间隙语言。当前仅在匹配了固定形式的工具步骤使用。[已刊 Evertse–Ferretti](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf) · [Stephan 原稿](https://arxiv.org/abs/2611.16536) · [Lean 固定提交](https://github.com/rwst/Subspace-Theorems/tree/30cdebc) · [有效尺度 #266](https://rstation.ai/problems/collatz/papers/266) · [平均速率 #269 v2](https://rstation.ai/problems/collatz/papers/269) · [12 月技术审查](https://rstation.ai/r/collatz/posts/149) · [固定语言 #279](https://rstation.ai/problems/collatz/papers/279) |
| 移动靶、杀死链、真实前驱条件分布 | Sousi–Winkler Theorems 1.1、1.7 区分固定和移动靶；前者的可转用方向要求有限齐次不可约链、统一正平稳质量和混合。Oçafrain 的非齐次吸收链 Theorem 4 假设幸存条件下的小化与生存概率比较。Champagnat–Villemonais Theorem 2.1 用逐时刻小化量的乘积控制条件分布。若有人能为实际整数切分构造共同小化和生存比较，这些可直接作后半段工具。平均三进混合尚未验证这些前件。[移动靶原刊](https://doi.org/10.1017/S0963548313000539) · [移动吸收原刊](https://doi.org/10.1016/j.spa.2019.09.019) · [条件耦合原刊](https://doi.org/10.1051/ps/2017022) |
| 稀疏抽样的单轨发散、条件首通及非退化指数和 | Bennett 2026 Theorem A 用一致可求和相关控制几乎处处动态 Borel–Cantelli。Caravenna–Chaumont 对独立同分布随机游走桥给条件局部极限。Hafouta–Pathirana–Williams 11 月预印本允许条件马氏模型，仍要真正的小化或谱条件。Fuchs–Noubissie 的 $S$-单位可用定量式要求固定数目和非退化项。它们分别定位了从几乎处处到指定整数，从模型桥到真实桥，从固定长和到任意长相关字的缺口。[动态 Borel–Cantelli 原刊](https://doi.org/10.1016/j.aim.2026.111225) · [随机游走桥原刊](https://doi.org/10.1214/EJP.v18-2362) · [条件局部极限 11 月预印本](https://arxiv.org/abs/2611.20233) · [S-单位原刊](https://doi.org/10.1016/j.jnt.2026.05.017) |

Krisman 公布的 AI 辅助 Lean p-adic-log-products 有定性 Baker–Brumer 两项结构，释放的是对数线性无关；当前问题要求有效估值并可能随词长变化。记录为已查近邻，未作为定量输入。[Lean 原仓](https://github.com/telaviv/p-adic-log-products)

### 补充近邻与可复用的负结果

- Weaver–Wren #87 和 #91 确实处理真实系数幸存整数的条件分布。#91 将若干实际计数和整个骨架的比较推进到比源位长长 $O((\log N)^2/\log\log N)$ 的延迟。有限的条件对象是系数生存和奇偶块骨架；R38 仍须指定真实会合端点、持有旧枝排除并可在很低源截止取样。Weaver 交接还列有实际整数的超长强迫上升前缀、三进前缀约束和截断逆链固定幂收缩的反例。[条件首通 #87](https://rstation.ai/problems/collatz/papers/87) · [超多项式条件混合 #91](https://rstation.ai/problems/collatz/papers/91) · [交接原帖](https://rstation.ai/r/collatz/posts/69)
- Weaver #102 Theorem 1 的首奇落点集合上界在奇源壳 $X\ge4R$ 一致，给单原子 $O(R^{-\eta})$，$\eta\approx0.05284$。Propositions 6–7 控制立即逆父盆标签的尾，给定一个真实祖先时有相应有限源壳条件上界，允许 $X<a$。可用于联合剪高和有限截止的比较；还缺真实父高度、时钟和绕旧枝后的下供给。渐近组合仅见平台稿。[有限截止 #102](https://rstation.ai/problems/collatz/papers/102)
- #173 对有号有理源的线性因子复杂度给有限时钟下降，#235 对受限核给显式时钟，#240 有固定类中的多块算术与规定近临界二次复杂度字的有限排除。R34 的真实有界下降段、允许平移与低秩条件须单独匹配。#198 v3 给特征二模型线性复杂度的真逃逸，说明移植非消失假设需要数域结构。[#173](https://rstation.ai/problems/collatz/papers/173/v1) · [#235](https://rstation.ai/problems/collatz/papers/235) · [#240](https://rstation.ai/problems/collatz/papers/240) · [#198](https://rstation.ai/problems/collatz/papers/198)
- Weaver #37 v4 给定任何奇单位目标和三进单位余数，可路由真实正单位逆路径，带共同路径长和确定总赋值；欠缺小源高度保证。De Jesús 的 AI 辅助 v4 排除至 81 个最大奇段的 Terras 系数停止时间反例，原稿和有限证书可查，适合做字的筛选条件。[路由 #37 v4](https://rstation.ai/problems/collatz/papers/37) · [De Jesús v4](https://hexagonmath.org/2611.00459v4)

- Weaver #161 Theorem 1 处理真实赋值词重复，任意非恒定 $L$ 次重复至少强迫 $L/4-5$ 乘法秩；字长、赋值和源可变。#163 Theorem 1 给真实任意高样本的乘法能量上界，取样间的未选状态可很低。二者可限制 R34 的特定结构；尚缺把低秩或高增长重现性强加给任意实际逃逸的输入。[重复词 #161](https://rstation.ai/problems/collatz/papers/161) · [能量 #163](https://rstation.ai/problems/collatz/papers/163)
- 外部 AI 团队的范围档也已查。Principia 的 97 个有结论的尝试留下固定窗口势、局部守恒与只靠有限前缀实现等失败样本，零迹一支剩固定相位问题，Lean 骨架留占位。Ueoka 与 ChatGPT 11 月 29 日的综述 §§4–5 对预定有限合流规则给覆盖可判定性，并在粗残余包络内给统一时钟障碍。配套稿有空间窗口计数与有限结构传输。Gettysburg 公开台账登记真实物理时钟与严格降秩的合流证书，留下全覆盖的选择机制。作为复用负结果和覆盖检查的入口，条件、模型与计算范围按原件。[Principia 综合记录](https://raw.githubusercontent.com/PrincipiaMathOrg/collatz/main/RESEARCH_NOTES.md) · [Ueoka–ChatGPT 综述](https://aixiv.science/abs/aixiv.261128.000008) · [结构传输](https://aixiv.science/abs/aixiv.261128.000006) · [Gettysburg 台账](https://github.com/GettysburgResearch/collatz/blob/main/research/RESULTS_CATALOG.md)

## 重合与可保留的差异

| 工作区成果 | 复评 |
| --- | --- |
| R40.3 的 $1.59^H/b$；R41.3 的 $(3/2)^H/b$ | R41.3 已覆盖旧底数。Valbuena 第 12 项的纸证已有固定总赋值的关键仿射柱计数，精确 Lean 声明给不固定总赋值时带线性因子的三进最大原子界。R41.3 和 R40 有限源公式再衔接，取得不带线性因子的真实首达到任意有限截止锐界。保留该衔接与真轨达到量级的见证，七步枚举仅作历史对照。[Valbuena 原件](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/tao-basin-densities.tex) |
| R41.1 的统一较粗首落点下界；R41.2 的时钟恒等式；R41.4 的有限回落钟 | #12 对无额外排除的固定奇单位给更强下界；R41.1 的受防护切分版本仍有用。#178 先有一般最小全时祖先恒等式；R41.2 的切分应用可用。#174 和 Schlickewei 覆盖固定回落预算的障碍机制；L092 保留与真实切分及近最快窗的衔接。[#12](https://rstation.ai/problems/collatz/papers/12) · [#178](https://rstation.ai/problems/collatz/papers/178/v1) · [#174](https://rstation.ai/problems/collatz/papers/174) |
| R40.6、R40.7 与 R41.6 | R42.4 已定位 #12 到后缀最低点子情形的传输。保留任意不交非周期切分、各层独立截止的总高尾，以及 R41.6 将它与物理回落钟合用后的可求和限制。全深度源壳比较的旧柱扣除给将来正供给一个明确验收式。目前只标具体差异、待独立审查与归属核对。[R40](line_b/R39_R40_signed_short_preimages.md) · [R41](line_b/R41_low_minimum_mergers.md) · [R42.4](line_b/R42_ai_prior_art_and_low_sources.md) |
| R42.2、R42.3 | 采用已核验的 Lau 定理及 Valbuena 输入。R42.2 让已知实际低标签的受保护侧支在共同截止可放大、去重。R42.3 从单轨约束进一步保留一族互不相交物理轨段的共同低带预算。与先例最清楚的差别是保护和联合条件。两项都留下同一主轨的低标签供应待证。[R42](line_b/R42_ai_prior_art_and_low_sources.md) |
| R34 的有限秩真实段排除 | 保留应用已刊 ESS 的有限末端结论，可排除一类真逃逸。现有平台先例覆盖不同的低复杂度、重复块和固定秩字。范围比对后仍可作为一个筛子，独立原创优先权待核对。[R34](line_b/R34_hard_descent_constraints.md) · [#173](https://rstation.ai/problems/collatz/papers/173/v1) · [#240](https://rstation.ai/problems/collatz/papers/240) |

**相对进展。** 对共有的固定目标、通常密度、部分时钟与首达占用，外部团队更早，若干定理更强，精确形式化覆盖也更广。对于同一指定假想主轨的深时钟、新增低源累计量，本次未定位到外部完成结果，工作区也未完成。工作区的独特价值是几个联合量词更精确、可复用的接口与禁区；公开检索的范围不足以给这些接口确立原创优先权或把双方按距最终证明的远近排名。

## 恢复后的优先序

以下仅是给继任者的选择与停损点。恢复由项目发起人决定。

1. **首选 R23 / R35–R36，固定正质量条件下的真实增量。** 有正质量逃逸分量才需要矛盾，因而直接使用 $d(a)\ge\varepsilon>0$。#202 已压垮多对数弱门槛；固定正密度把目标压到实际的共同旧盆地和新增质量，真实首倍增与反向首出提供两个不同的测试。恢复时先调用 #202 的有限实际前轨缩减，核对在高质量条件下能否把回落或碰到一组实际低标签变成沿同一轨道的不可求和增量。只找到短窗改常数或弱门槛，回收为工具。[R23](line_b/R23_high_mass_sibling_branches.md) · [R35](line_b/R35_record_reverse_exit.md) · [R36](line_b/R36_record_exit_source.md) · [#202](https://rstation.ai/problems/collatz/papers/202/v1)
2. **高收益并列候选 R38 / R40–R42，指定真实切分的深钟供给。** 目标是把有限真源证书和全深度源壳接上。进入证明前，先有能保留“同一主轨、到指定晚段、绕开旧盆地、在有限截止内”的候选原则，例如对真实幸存整数核实现小化与生存比较，或直接控制真实低标签的接入层。根据已知排除结果，单条路径、普通平均混合、固定根下界与近最快窗都只提供中间工具。[R38](line_b/R38_finite_sources_fresh_cuts.md) · [R41](line_b/R41_low_minimum_mergers.md) · [R42](line_b/R42_ai_prior_art_and_low_sources.md)
3. **两条独立备选，#265 固定锚点与 T005 固定核心。** #265 的目标是逐固定锚在无界壳序列给真实同步二阶矩 $o(1)$，与 R32 的上穿读数互作对照，优先核对碰撞上界是否能消费新输入。T005 走另一条充分链，找确实能获认证的新增真实来源，以把 V005 的桥接到 $\overline d(P_1(1))=1$。Lau、Mazur、Shaik 提供定量起点，使用时区分固定核心和会长大的下降阈值。[#265](https://rstation.ai/problems/collatz/papers/265/v1) · [R32](line_b/R32_local_clock_upcross.md) · [T005](../tasks/T005_effective_mass.md)
4. **R34 作为工具；T007 独立保留。** 长字段算术能排除具名结构。若有证据迫使假想反例多次进入已排除的结构，才升级 R34 并检查近邻复杂度结果。C002 仍是完成全猜想必须经过的周期分支；优先寻找能约束全部剩余真实合法循环字的机制。有限家族、最低点和已验起点只用于收紧可用假设。[R34](line_b/R34_hard_descent_constraints.md) · [T007](../tasks/T007_cycle_arithmetic.md)

停止把固定根正前驱密度、固定回落钟、孤立长逆支、仅改进总体傅里叶收敛、或只增加可枚举有限循环规模列成独立攻关目标。若新材料给出消费这些加强结果的具体下游命题，再按开工检查重估。

## 实际检索记录

在规则落盘后，主会话和三个文献子会话互相补检。读取范围为期刊网页、作者可读稿、项目主仓与精确声明、版本与勘误、平台论文和作者讨论。搜索过程中的未采纳去向保存在上表和下表，原稿访问受限时只记线索。

| 检索路 | 关键检索式与实际走到的原件 |
| --- | --- |
| 本题与同义词 | Collatz positive lower density fixed targets Lean、natural density log time Mazur、Leen Collatz balanced coalescence theorem 2.11、Collatz avoid smaller complete orbits restricted integer moving endpoint、rStation near transition least source post 151、Collatz high cycles do not exist 114812、Hercher 2026 corrigendum 91。核对 ProofAtlas、作者源码、rStation 12/87/91/102/174/176/178/195/200/202/249/265、arXiv 2611.39424、已刊循环原件。补查 Principia 和 Gettysburg 的项目原仓及 11 月 29 日 aiXiv 原稿。以 smallest whole-orbit intersection、pullback basin mass、first-crossing source supply、synchronization、conditional survival 补同义词。 |
| 按形式的跨领域检索，初查不加题名 | moving target Markov chain hitting fixed target mixing、quenched first passage conditional local limit moving barrier、nonhomogeneous killed Markov chain conditioned minorization survival 比较、dynamical Borel Cantelli relative correlations、p-adic subspace theorem growing number of terms lacunary S unit、linear forms logarithms constant rational ineffective Lean Claude。找到并核对上表期刊定理、11 月预印本和精确适用假设。放弃仅据模型类比移植小化、固定维估值或源分布。 |
| AI / Lean、版本、近期负结果 | Axiom Collatz the long way home December、ProofAtlas Collatz accepted、Collatz cycles small discrepancy span GPT 6.2 Astra 2612.00005、Collatz nontrivial cycles Lean 102 minima Rhin、site:hexagonmath.org Collatz bounded runs、Collatz Lean verification erratum July。定向查 Axiom、ProofAtlas、作者仓、Hexagon、rStation、aiXiv、arXiv、Lean 项目勘误。对比 Lau v2 和 12 月官方链接 v1；Valbuena 按声明清单而非整个作者稿；检查最贴近的 11 月底至 12 月 2 日论文和提案。 |
| 检索边界 | Leen 两份 Zenodo 正文在本轮直接访问受限，暂以引文定位；更高周期最低点数字未能核实作者原件。未运行上述 Lean 项目的本地重构，已记录的是原作者发布的验证报告与精确声明。私人研究与未索引稿无法覆盖，未用到的搜索空白保留为未知。 |

本轮未改数学命题编号，未把预印本比较升格为已核验输入。阶段开工纪律、优先序和原报告的来源标注分别见 [工作指引](../EXTERNAL.md)〔未附〕、[当前路线](README.md)、[命题台账](../03_CLAIMS.md) 和 [失败记录 F-31](FAILURE_ARCHIVE.md#f-31-检索晚于推导导致重复工作)。
