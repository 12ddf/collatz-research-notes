# 一手文献与实际审计状态

方案截点：2026-11-27；本轮执行及访问日：2026-11-28。已经执行初审及第二轮源代码实取/静态核对，但不宣称全篇证明审计或本地形式核验。最新记录见 reports/T003_audit_v2.md。逐命题完整卡、访问失败和依赖图在 reports/T003_audit_v1.md；实际调用 V002 的数学式与许可参数在 reports/T004_density_existence_v1.md。

2026-11-30 项目发起人决定：V001–V006 在当前研究阶段按已接受的外部结果直接使用，不以复核或 Lean 构建为前置。保留编号、原命题的对象与适用条件，研究推进到较远后再回头复核。V005 可直接用于 H001、H004；V004 的自然计数结论仍保留原命题所需的额外传输。此决定不改变既有核查记录，也不扩展至 V007、V008 或 W001–W003 的既定状态。 下方保留历史取证与审查范围。

| 来源 | 本轮范围与版本 | 当前可用性 |
| --- | --- | --- |
| S001 | Tao v7（2026-07-16），版本、主陈述和映射 | 可按已发表外部定理的准确量词引用；傅里叶证明未全审；不含固定门槛结论 |
| S004 | GGM v2（2022-11-20），定义、Theorem 1.3、Prop.3.5 及证明入口 | b=1、5 的陈述/适用条件已核对；深层证明全审未完成；T004 显式接受该外部输入 |
| S005 | Krasikov–Lagarias v1（2002-04-30），Theorem 6.1、证明指向及表2 | X^0.84 级原文陈述与项目T映射已核对；计算证书未本地复验 |
| S006 | Sultanow v3（2026-11-19），Theorem 1 全部六步、Theorem 2 条件声明及相关入口 | b=1、5 对数推导已重建；自然部分仍依赖未审新输入；不认定全篇通过 |
| S007 | 原稿v1、官方源补充v1.1与固定基线v2.1、389文件组装和公开闭包388文件逐一哈希匹配；读取实际公开接口和关键证明层 | 源码及身份已核验；深层解析输入和本地实际构建未完成；V005 现阶段直接采用 |
| S008 | Lagarias 原刊页，1990，56卷33–53页 | 仅书目；下载403，正文未取得 |
| S009 | Allikvere v2，2026-07-22；原始LaTeX及README已取得并核对文件；阅读条件傅里叶、粗尺度混合、§6关键证明链 | 定理陈述及部分证明步骤核对；完整审计未完成；V007条件性；不自动传给b=5 |

## 外部结论的使用规则

遇到具体数学困难时，我先把缺口写成明确的命题、量词或所需估计，再按其数学结构适度发散查找外部结论。检索可以跨领域，凡与缺口有关的定理、方法和反例都可以收集。凡已在正规学术刊物发表、或相应定理已通过 Lean 形式化检验，我直接作为外部输入使用，保留原命题的假设及适用范围。项目内的复核留到以后。其他材料也可记录，注明来源和证明状态。 既有审查记录照原日期保留。

## 第六轮定向复核

- S007。再次核对原稿 Theorem 1.1、Corollary 1.2、Prop. 3.1、去重计数及 Lean 三根的精确量词。两份 ZIP 的 SHA-256 和 388/388 份清单源码的字节数及 SHA-256 均匹配。发布方新增记录报告 388 份本地导入闭包的 Lake 构建，复用锁定第三方编译依赖，报告标准三公理和无 sorryAx。本地未构建，V005 保留条件。细节见 reports/MATH_R06_weighted_terminal_v1.md（E0601–E0602）。[ProofAtlas 构建与声明](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html)
- S006。现行 v3 的 Lean 工件覆盖有限动力学。Theorems 1–2 与 Prop. 7 的无限密度结论在其覆盖外。Theorem 2 显式依赖 S009 §6。[Sultanow v3](https://www.preprints.org/manuscript/202610.2552)
- S009。本地 paper.tex 和 README 的 MD5 与字节数均与已保存的 Zenodo 元数据匹配。在线记录本轮未取到，未确认后续版本。原文 §6 的定理范围为 b=1 下两个普通均匀奇数窗口。[Allikvere v2](https://zenodo.org/records/21499244)

## 第十轮使用的已发表分析输入

V008 使用 S004 的 Proposition 4.1，特别是 (4.3)–(4.5)。在经典参数 $p=2,q=3,r(1)=1$ 下，任意 $1\leq k<j$、$A>0$，模 $3^j$ 的归一化偏移律与其模 $3^k$ 周期提升的平均 L¹ 差为 $O_A(k^{-A})$。R10 P1003 核对了偏移字反转和有限模投影的对应，并使用该估计。未重新证明傅里叶分析。[GGM v2 §4](https://arxiv.org/html/2111.06170v2#S4)

## 原始链接与依赖

- S001：[Almost all orbits of the Collatz map attain almost bounded values v7](https://arxiv.org/html/1909.03562v7)；[版本页](https://arxiv.org/abs/1909.03562)。V001。任意增长 f 不可改成固定 M。
- S004：[Generalized Collatz Maps with Almost Bounded Orbits v2](https://arxiv.org/html/2111.06170v2)；[版本页](https://arxiv.org/abs/2111.06170)。V002。对数奇数窗口、门槛与误差见 T004，不包含自然抽样稳定性。
- S005：[Bounds for the 3x+1 Problem using Difference Inequalities](https://arxiv.org/html/math/0205002v1)。V003、H002。原文定理为每固定3∤a，充分大X≥x₀(a)有π_a(X)≥X^0.84；不使用跨目标统一阈值。
- S006：[Same Shadows, Different Forests v3](https://www.preprints.org/manuscript/202610.2552)。作者 Eldar Sultanow，未同行评审。V004。不得将限定对数证明的自查扩大为自然密度、正性或所有前驱结论。
- S007：[Positive Lower Density of Collatz Predecessors 原稿](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf)；[发布及复现](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)；[精确命题与定义](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html)。V005。普通目标2a经L004给快捷目标a；站方构建记录不是本轮编译。两份官方源ZIP已实际下载、校验并组装；公开闭包388份源文件与外部evidence的文件身份完全吻合。静态检查通过，本地Lean构建未执行。证据在 evidence/2026-11-28_round2/。
- S008：[The set of rational cycles for the 3x+1 problem 原刊页](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/56/1/106574/the-set-of-rational-cycles-for-the-3x-1-problem)。V006、C001 仍待正文审查。
- S009：[Allikvere 自然密度原始记录入口](https://zenodo.org/records/21499244)。已从原始API取得v2（2026-07-22）的paper.tex和README，文件大小及MD5与记录吻合；精确声明及读取范围见T003_audit_v2，完整证明审计未完成。

## 第二十一轮：真实联合时钟的明确解析输入

R21 直接使用 S001（Tao v7）§7.1 命题 7.3、式 (7.10) 的非负配对包络衰减。此次核对了原文配对公式、命题的适用变量和与总赋值标记的关系。R21 P2101 独立写出带标记的原始频率衰减推导及完整精度的 $\ell^1$ 传输。原文非负更新过程估计本身作为已发表输入使用，未重新证明。V008 沿用已登记形式，将无权偏移从全精度压到固定粗位。没有重新分类或调用 W001–W003。[Tao v7 §7.1](https://arxiv.org/html/1909.03562v7#S7.SS1)

关联文献定位包括 David Leen 的 [A Gaussian law for Collatz total stopping times](https://doi.org/10.5281/zenodo.23046896) 和 [Brownian motion in Collatz orbits](https://doi.org/10.5281/zenodo.23252395)。Zenodo 全文地址本轮未取得可读原文，仅记录相关主题。R21 未调用这些手稿，不宣称文献首创。

## 第二十六轮：针对真实 Syracuse 倒数矩的外部输入

- 已刊 Tao 与 GGM 的有限三进混合继续采用。有限宏观边界误差使用 GGM 命题 4.1，即原 V008 的粗投影估计。 [Tao 原刊](https://doi.org/10.1017/fmp.2022.8) · [GGM 原刊](https://doi.org/10.1512/iumj.2025.74.60034)
- 依已完成的发布方 Lean 记录，采用 Valbuena 半连续密度 Cor. 1.2 的一致有限单位柱下界，以及盆地论文 14、23、25、26、31 所列规范迹、首次命中界、有限倒数和界与固定非周期单位根的逆链高度钟。保留有限回返条件、原归一化与固定根范围。 [半连续密度定理声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md) · [盆地论文定理声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)
- Weaver 176/v1 是此次读到的通量和倒数矩判据原文，其定理已在 R25 记录归属。本轮作为预印本收集。定向结果和适用边界见 [R26 检查点 01](research/line_b/R26_syracuse_harmonic_head.md)。 [Weaver 原文](https://rstation.ai/problems/collatz/papers/176/v1)

## 第二十七轮：跨领域检索和有限源截断

- 收集了 Alsmeyer 的 Harris 回归马尔可夫更新定理、Hajek 的条件漂移占用界、Korshunov 的暂留链更新定理、Benjamini–Pemantle–Peres 的 Martin 容量界。原定理的条件、真实逆链的逐项适用性及不能直接套用的地方，见 [R27 检查点 01](research/line_b/R27_original_source_tail.md)。 [更新定理](https://doi.org/10.1016/0304-4149(94)90146-5) · [漂移界](https://doi.org/10.2307/1426671) · [暂留链](https://www.lancaster.ac.uk/staff/korshuno/publications/jtp2008.pdf) · [Martin 容量](https://doi.org/10.1214/aop/1176988187)
- R27 直接使用 Valbuena 已通过 Lean 检验的定理 10 和引理 13。前者为固定目标实际奇步首达时钟，后者为按有限逆词深度的物理源端点尾。目标固定量词保留。 [定理声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)

## 第二十八轮：真实迟到系数和有限抽样的输入

- Valbuena 的 Lean 命题 9、25 直接用于原 $V_{k,b}$ 的小祖先边界和逐深度首次命中系数。其定理 28 的掩码平方能量是相关先例，统计量与本轮指定时窗的单目标一阶量有别。 [Lean 定理对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)
- 已刊 Hoeffding 定理用于 $W_k$ 的有限样本统一误差。另收集已刊强大偏差及乘法群方程的结果，分别标出指定余数端点和变量数增长的缺口。 [Hoeffding 原刊](https://doi.org/10.1080/01621459.1963.10500830) · [完整来源与使用位置](research/line_b/R28_late_target_pruning.md)

## 保留的历史辅助入口

S002：[Tao 本人2019年解释](https://terrytao.wordpress.com/2019/09/10/almost-all-collatz-orbits-attain-almost-bounded-values/)。旧包记载摘要/定义和尺度障碍阅读，本轮未重新访问，不替代原论文。

S003：[Lagarias 综述](https://www.cecm.sfu.ca/organics/papers/lagarias/paper/html/paper.html)。旧包仅核对作者、目录和停止时间入口，本轮未重新访问，不标全文审读。

## 后续审计卡必填项

每个实际调用的定理分别记录：作者与原文URL、版本/访问日/修正、精确量词与映射、测度/窗口/门槛/失败事件/误差/常数依赖、项目记号转换及适用理由、实际阅读和执行范围、未解缺口、独立审查或构建证据、受影响的CLAIMS编号。证明未读完不升级为完整审计，访问失败不判数学结论失败，修订报告另存版本。

## 第三轮使用方式：工作分析输入

按项目发起人最新要求，本阶段优先数学研究，不重复执行可靠性审计或Lean编译。R03报告将S009中的条件偏移混合、标量几何更新核和有限幂次丢番图分离分别列为W001—W003，明确保留条件用于参数5的数学推导。没有上调论文或源码的既有审计状态，也没有把b=1的最终定理直接换成b=5。

新增无条件数学部分L007—L009由精确柱、单位置换和CRT/调和求和直接证明，不依赖新的文献可靠性结论。源文只有在具体数学依赖产生疑点时再回查。

## R29 恢复与实际使用

- 固定低入口的奇步首达钟继续直接采用 Valbuena 已通过 Lean 检验的定理 10。在有限低入口集合逐标签使用，先取源尺度极限，再增大入口上限。分量前缀极限、尾部求和和非重复轨的倒数和沿用本项目原有证明。 [作者 Lean 定理对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)
- 相位差异直接调用 Wu–Wang 已刊定理 1 和 Erdős–Turán 已刊定理 III。前者取常数项为零，约束 $\|h\log_2 3\|$；后者用于任意有限真奇轨片段的 Fourier 和。文献输入及二者间的分部求和、频率截断见式 (29.6)。 [Wu–Wang 原刊](https://doi.org/10.1016/j.jnt.2014.03.007) · [Erdős–Turán 原刊](https://users.renyi.hu/~p_erdos/1948-02.pdf#page=5)
- 已刊先例 Lagarias–Soundararajan 定理 2.1 给任意固定整数底数下、大多数起点的前 $N$ 个快捷迭代的差异界，要求起点总体尺度 $X\ge2^N$。R29 用二进制相位控制任意无重复真奇段，再对真实晚到质量加权。 [Lagarias–Soundararajan 原刊](https://doi.org/10.1112/S0024610706023131)
- rStation 66/v2 §7 有首位数字约束及轮转，176/v1 定理 1 有按代表轨分解的全源加权占用。另与 Valbuena 的掩码平方能量比较。R29 对同一狭窄时间窗中的真实目标首次访问取全曲线矩。这两篇 rStation 预印本仅作相关工作记录。 [首位约束](https://rstation.ai/problems/collatz/papers/66/v2) · [加权占用](https://rstation.ai/problems/collatz/papers/176/v1)
- 以已刊 Applegate–Lagarias 的定义说明总停时。式 (29.7) 的蕴含由首达边权恒等式自行推导。 [Applegate–Lagarias 原刊](https://www.ams.org/mcom/2003-72-242/S0025-5718-02-01425-4/S0025-5718-02-01425-4.pdf)

## R30 实际使用与比较

- 沿用 R21 P2101、P2104 的带总赋值标记的偏移投影与普通半幅整数换元，依赖保持为原登记的 Tao 包络与 GGM 投影。R30 (30.5) 的新步骤是按实际像点固定唯一前缀深度与唯一赋值窗，绝对上界统一于任何入口标签和任意整数偏移。相关已刊的固定总赋值单射只在原文有界提升条件下可转为模类结论。 [Tao 原刊](https://doi.org/10.1017/fmp.2022.8) · [GGM 原刊](https://doi.org/10.1512/iumj.2025.74.60034)
- LaDue 定理 4.1 给相邻奇偶源的配对同刻合流判据。rStation 122/v1 的固定窄轨带模位移统计与 197/v1 的同步合流前下界作比较。后两项为预印本，本轮只用来定位量词与对象的差别。 [LaDue 原刊](https://www.fq.math.ca/Papers1/56-2/ladue121517.pdf) · [122/v1](https://rstation.ai/problems/collatz/papers/122/v1) · [197/v1](https://rstation.ai/problems/collatz/papers/197/v1)

## R31 实际使用与比较

- 上穿的真实时钟与整数换元继续使用项目 R21 P2104 / R30 (30.5)。新推导保留条件三进密度下界，原有外部假设不变。完整上穿的非重复轨计数沿用 R22/P1305。与 R09 L025 的全时回升事件相比，本轮保留实际固定时刻及同赋值纤维。
- 直接使用 Evertse–Schlickewei–Schmidt 已刊定理 1.1。正有理 $\mathcal P$-单位的 $j+1$ 重直积秩为 $(j+1)|\mathcal P|$，路径仿射式各项均为正，用其非退化解数界控制固定短间隔的光滑端点对。Yang 与 Weaver 已有乘法秩回访及有限间隔的比较，R31 的用处在真实单快照能量中剔除这些目标。 [ESS 原刊](https://annals.math.princeton.edu/2002/155-3/p04) · [Yang 原稿](https://doi.org/10.5281/zenodo.22554650) · [Weaver 讨论](https://rstation.ai/r/collatz/posts/40)

## R32 实际使用与先行文献

- 局部入口律沿用 R21 的标记三进投影、P2104 普通壳物理换元和 R20 L070 的固定模类消去。R32 使用同一半幅的调和权，精确消掉普通壳的像高度因子。宏观权标记用固定稀疏扩大入口的 R22 N2203。Leen 的总停时局部相位及 rStation 175 对终末的相位对应作先行比较，均未作本轮证明输入。 [Tao 原刊](https://doi.org/10.1017/fmp.2022.8) · [GGM 原刊](https://doi.org/10.1512/iumj.2025.74.60034) · [Leen 预印本索引](https://doi.org/10.5281/zenodo.23252397) · [rStation 175](https://rstation.ai/problems/collatz/papers/175)
- 直接用 Mallein 已刊引理 3.7 对均值零的独立几何中心和施加障碍式和末端单位区间概率上界。随机测度只用于有限集合的词计数，真路径屏障来自整数仿射式。再用 Wu–Wang 已刊定理 1 的线性对数下界，消去真实倒读末段的加性误差。 [Mallein 出版信息](https://www.math.univ-toulouse.fr/~bmallein/en/publications/brwi.html) · [引理 3.7 作者全文](https://www.math.univ-toulouse.fr/~bmallein/publications/brwi.pdf#page=14) · [Wu–Wang 原刊](https://doi.org/10.1016/j.jnt.2014.03.007)

## R33 实际使用与先行比较

- 直接采用已在 Lean 检验的 Nashida 主定理 $\mathtt{Collatz.nd\_collatz\_uniform\_explicit}$，原始正整数轨道包括时刻零、界对截止点一致、隐常数未给有效值。删除偶数不改奇源最低值。实际用途是 (33.2) 的物理局部尾。 [Nashida 原声明与仓库](https://github.com/harappa/collatz-fixed-barrier-power-saving#main-theorem-theorem-11-of-the-paper)
- 直接采用 Shaik (4.7)，公开可核查声明 $\mathtt{central\_fixed\_total\_aggregate\_le\_fixedSize}$（v2.2.0）。严格保留中心层与固定总赋值条件。三进 $L^p$ 正则性已有先例，本轮经 GGM/R21 投影及插值后用于真正时钟的局部最低点尾。 [Shaik 原稿与 Lean 对照](https://shaikidris.github.io/cet/paper/#formal-verification) · [软件固定版本](https://doi.org/10.5281/zenodo.22544010) · [正则性先例与归属](https://rstation.ai/problems/collatz/papers/9)
- 机械词与 Collatz 正整数逼近已有相关预印本，稀疏记录集也有两侧系数条件的先例。这里的用途是选择两道统一真实高度门槛之一，保留上穿精确系数并排除倒读全在终点半高以上。没有使用这些预印本的定理。 [Sturmian 词预印本](https://rstation.ai/problems/collatz/papers/85) · [两侧记录比较](https://rstation.ai/r/collatz/posts/96)

## R34 实际使用与先行比较

- 直接采用 Evertse–Schlickewei–Schmidt 已刊定理 1.1 的有限秩、固定维数非退化解数。降段项数与上升步数无关；用确切二进进位消除所有零子和，再用末修正项重建真实整数终点。与未平移、按所有奇步计成本的乘法秩先例分别记录。 [ESS 原刊](https://annals.math.princeton.edu/2002/155-3/p04) · [Weaver 137](https://rstation.ai/problems/collatz/papers/137) · [Weaver 138](https://rstation.ai/problems/collatz/papers/138)
- Verger–Gaugry 的波谷素数表含波谷加一及未平移后继。其有限素数表问题在联合定义下已有直接二变量单位方程解释，见 Weaver 138；本轮只需平移端点的部分算术信息，并给下降计数下的频率限制。Weaver 15 是平移合并纯上升段的相关先例，未被用作证明输入。 [Verger–Gaugry 原刊](https://engineering-journals.org/wp-content/uploads/2026/06/divergent-trajectories-in-the-3x-1-problem-and-a-s-units-equation.pdf) · [Beukers–Schlickewei 原刊](https://doi.org/10.4064/aa-78-2-189-199) · [Weaver 15](https://rstation.ai/problems/collatz/papers/15/v1)
- Dubickas 的已刊结果给二进轨道字复杂度线性下界。R34 (34.4)–(34.5) 使用末端三进柱，针对多项式纪录高度与赋值词的指数复杂度。比较已有的起点柱、平均增长和超线性字复杂度工作；不调用预印本的结论。 [Dubickas 原刊](https://doi.org/10.1017/S0017089508004655) · [Sodelin 原研究笔记](https://github.com/Sodelin/Collatz-Conjecture-Work/blob/main/research/blind-2026-09-05/SymbolicNotes.md#conditional-subword-complexity-constraint) · [Weaver 173](https://rstation.ai/problems/collatz/papers/173/v1)

## R36 实际使用与定向比较

- 直接采用 Valbuena 已通过 Lean 检验的覆盖表第 6、22 项及对应声明，对每个固定正单位 $N$ 给快捷盆地调和密度的 $3/(128K_{\rm seed}N)$ 下界，比例常数与 $N$ 无关。只用于实际命中首出端点的种子 $q$，系数未作数值评估。第 31 项是实际反向律在固定非周期单位根的几乎处处高度钟，收集作比较，未向移动纪录点作传输。本轮实际查看声明与公开覆盖表，未本地构建。[覆盖表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) · [倒数下界 Lean 源](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/formal-periodic-census/source/ActualBasinPolynomialFloor.lean#L44-L60)
- 相近方法中，Tao 使用奇步仿射式，Weaver 191/v2 的 §2 也用固定斜率和加法误差区间控制源重数。R36 (36.1) 将该类计数用在单个真实短根的全部有限连接，直接给出证明。R36 (36.4)–(36.6) 使用工作区已有 L026、P1601 和 P1703；没有调用 Weaver 的预印本定理。[Tao 原刊](https://doi.org/10.1017/fmp.2022.8) · [Weaver 比较原稿](https://rstation.ai/problems/collatz/papers/191/v2)

## R37 实际使用与定向比较

- 真正的非下降起点计数沿用 Terras 的奇偶词对应，直接用真仿射误差给出全前缀屏障。Mallein 已刊引理 3.7 用于中心 Bernoulli 计数，两段时长各约一半，始末窗以单位宽分层。R32 曾用于奇赋值逆字，本轮用于快捷步的正向奇偶字。两次都只为有限词计数。[Terras 原刊](https://doi.org/10.4064/aa-30-3-241-252) · [Mallein 已刊条目及引理](https://www.math.univ-toulouse.fr/~bmallein/en/publications/brwi.html)
- 相关比较是 Weaver 的较小源首合流、最低合流峰高及显式高险合流。这些原稿的总体、固定峰区间或 CRT 样本范围与指定移动纪录不同，没有作证明输入。本轮也对照 Valbuena 覆盖第 18 项的固定盆地相邻变化，保留固定根／源平均条件。[首合流原稿](https://rstation.ai/problems/collatz/papers/178/v1) · [峰高原稿](https://rstation.ai/problems/collatz/papers/213/v1) · [高段合流原稿](https://rstation.ai/problems/collatz/papers/215/v1) · [Valbuena 声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)

## R38 实际使用与定向比较

- 直接用已在 R36 登记的 Valbuena 第 6、22 项（固定正单位、统一倒数系数、快捷盆地调和密度），将有限真树的未用侧支加总。相近的 Weaver 预印本 §16 定理 17 给有限奇单位根盆地并集的比较。本轮给盆地差集的有限树证明及单路径倒数下界，不调用该预印本的首落点下界。[Valbuena 声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) · [Weaver §16](https://rstation.ai/problems/collatz/papers/12)
- 直接用 R33 已登记的 Nashida Lean 声明 nd_collatz_uniform_explicit，规定通常图包括时刻零以及全程严格大于整数门槛，对所有整数源截止一致。换到快捷图的全程最小值等价，调和版本由部分求和。R38 将它用于正向封闭的余量及真最低点分类。[Nashida 公开声明](https://github.com/harappa/collatz-fixed-barrier-power-saving#main-theorem-theorem-11-of-the-paper)
- 查验 R19 L064 的证明后确认，R37 使用的 $M^{h_*}(\log M)^{-3/2}$ 前向存活计数阶已在工作区证明。本轮只将它用于真轨低谷和多次越界。较小源的首次会合总体统计另见预印本，未用作移动根统一供给。[R19 证明](reports/MATH_R19_prefix_screens_and_meeting_width_v1.md) · [Weaver 首合流原稿](https://rstation.ai/problems/collatz/papers/178/v1)

## R40 使用范围补记

- Tao 已刊引理 1.12 给出 Syracuse 随机变量的有限三进原子递推，并列出模 9 的分布。R40.4 用其有限权表和首达路径乘法修正取得全有限源截止的上界，七步常数由本轮精确整数计算。R40.5 与 R40.7 使用保留总赋值和扣除旧逆词柱的版本；原刊的无条件原子或混合上界并未提供所缺的真新增权下界。[Tao 原刊引理 1.12](https://doi.org/10.1017/fmp.2022.8)
- R40.6 继续采用 R38 已登记的 Valbuena 第 6、22 项与 Nashida 全程避低 Lean 声明。逐根倒数下界用于少数互不相交的单位侧支，全程避低界用于各层独立截止的高源联合尾及自最低点的计数。[Valbuena 覆盖表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) · [Nashida 声明](https://github.com/harappa/collatz-fixed-barrier-power-saving#main-theorem-theorem-11-of-the-paper)

## R41 使用范围补记

- Schlickewei 1976 已刊 $p$-进子空间定理用于实、二进、三进三处的固定有理线性式，有限组数的反证依赖二进赋值间隔趋于无穷。Weaver 预印本 174 §5 中已有更一般的上升组结论；R41 独立复推所需固定下降数的版本，预印本的定量结果作对照。[Schlickewei 原刊](https://doi.org/10.1515/crll.1976.288.86) · [Weaver 预印本](https://rstation.ai/problems/collatz/papers/174)
- Chim 已刊定理 2.1 适用于乘法独立的两有理二进单位及正整数指数。R41.5 取指数 $(s+1,1)$，使用可随第二数对数高度变化的归一化参数，相关情形由三的幂的初等赋值处理。[Chim 原刊](https://doi.org/10.1016/j.jnt.2024.07.012)
- Valbuena 原证明中的固定总赋值区间计数与 R40.5 联用，得统一有限截止的最优指数界；已核验的第 12 项是不固定总赋值的最大原子界。R41.1 的最低点竞争证明仍只用已登记的第 6、22 项。Weaver 首落点预印本第 14 定理及较小完整轨道首次会合预印本只作量词对照。[Valbuena 原证明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/tao-basin-densities.tex) · [第 12 项 Lean 原件](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/formal-basins-native/source/CanonicalSyracuseCylinderLaw.lean) · [Weaver 首落点](https://rstation.ai/problems/collatz/papers/12) · [Weaver 首会合](https://rstation.ai/problems/collatz/papers/178/v1)

## R42 AI 辅助研究与新接入

- 采用 Kenny Lau / AxiomProver 的固定正奇单位 $y$ 声明。作者仓库报告已通过针对人写 Challenge 的 Lean comparator；声明的输入为 $\gcd(y,6)=1$、任意整数截止 $X$，源限正奇 $n<X$。取其 $\lfloor3.4881\log(n/y)\rfloor$ 奇时钟和 $\lfloor X/(D_A y^{25/11})\rfloor$ 下界，R42.2 经受保护的真旁支传到切分。本轮未本地构建。 [作者稿及 AI 披露](https://hexagonmath.org/2610.00249v2) · [精确 Challenge](https://raw.githubusercontent.com/AxiomMath/CollatzPositiveDensity/main/Challenge/Basic.lean) · [comparator 复验记录](https://github.com/AxiomMath/CollatzPositiveDensity#formal-challenge)
- Mazur / ProofAtlas 正比例对数时间结果和 V005 是两份不同工件，平台目前分别标展示审查待完成及已接收形式化。Valbuena、Nashida、Shaik 的原始 AI 披露、Weaver 等平台预印本的准确相交范围及未闭合量词，集中见 [R42.1、R42.4](research/line_b/R42_ai_prior_art_and_low_sources.md)。

## 2026-12-03 外部成果定向复评

[专题检索与接续表](research/LITERATURE_FRONTIER_2026-12-03.md) 是本轮的引用入口。记录精确声明、原稿版本、条件、公开核验范围、适用接点和已有先例。

- **可直接采用的精确部分。** Mazur 的固定目标、对数时间正密度和自然密度一下降分开登记；Valbuena 按逐项 Lean 清单使用；Lau 先用 v2 及 comparator；Shaik 和 Nashida 明确到声明范围；El Jaouhari 的带符号推广保留固定目标及常数依赖。11 月 Chudnovsky 的仿射实对数线性式和 Stephan 的共同例外高度族给可用的跨领域 Lean 输入，先比对固定形式、非有效性等假设。
- **近期预印本及平台比较。** Weaver/Wren 的首落点、真条件系数时钟、避较小完整轨道、实际首次倍增反例、真实上穿供给；#265 的固定锚点二阶判据；Petojević–Tamura 的有限缺陷。用于界定先例或候选桥梁，按各项证据分开使用。#269 v2 的快速平均速率当前没有匹配指定晚切分的消费定理。
- **循环的验证尺度。** Bařina 连续起点区间、Hercher 局部最低点的刊行及修订、Alick 条件 Lean、Knight 已刊高循环分支、12 月受限字预印本，分别挂到 C001/C002 与 T007。
- **核验范围。** 本轮对读原稿和公开工件，未本地重构 Lean。已核验精确声明可按项目发起人规则使用。平台评审、公开稿、条件形式化及有限计算保留其证据等级。[本轮实际查询及访问边界](research/LITERATURE_FRONTIER_2026-12-03.md#实际检索记录)

## R43 的定向检索及投入范围

- 直接采用 Said Duran 的合流输入，精确量词为 $p_H\to1$ 的有限二进余数比例。Valbuena 的快捷步桥接明确写出定理 MartasGao.martas 与有限盆地相邻变差。R43.1 的应用转成有限仿射族上、移动低目标的整个访问序列保护。本地未重构。[公开桥接及证明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/tao-basin-densities.tex#L1622-L1668)
- Weaver #124 的增长区间和条件仿射对尾只出现在 R43.2 条件版。#204 Proposition 1 已有逐柱斜率相等判别。12 月 3 日 #287 构造固定差的至少一个可行柱。三项均保留平台预印本状态。[#124](https://rstation.ai/problems/collatz/papers/124/v1) · [#204](https://rstation.ai/problems/collatz/papers/204/v1) · [#287](https://rstation.ai/problems/collatz/papers/287)
- 确切剩余量词、#200 v2、#202 和跨领域结果见[R43 开工检查](research/line_b/R43_high_mass_branch_increment.md#文献开工检查)。未把已知相邻合流、斜率判别或源码核验归为新发明。

## R44 指定晚相遇与源配对

- 本轮采用已登记定理 V005。每个固定正目标 $a$ 满足 $3\nmid a$ 时，实际普通前驱集合的下自然密度为正；对同轨的奇单位旧锚 可经 L004 传给快捷盆地。它保证假想逃逸分量质量为正，结合盆地质量沿同一前轨递增趋于分量质量，可选一个固定锚使后段剩余量小于旧质量的一半。R44.1–R44.2 的入口钟使用已有 R21、R30、R32，不新增外部高斯假设。[V005 精确声明](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html) · [R21 原有输入](reports/MATH_R21_joint_entrance_clock_clt_v1.md)
- 直接先例 #180 Theorem 1 对规定同余层的超过 99% 实际起点，保护指定旧点，许多不同较小起点恰在其真实下一步加入。#179 的固定目标位于共同尾。#219 给绝大多数原轨的真实较小访客列表，指定轨仍可能例外。#276 给有限替换区间的算术障碍；#283 v2 强化随机 Syracuse 平均率。平台稿保留版本与适用域。[本轮精确量词及跨领域先例](research/line_b/R44_ordered_first_meeting.md#定向刷新实际会合的时差与配对去重)
- 既有外部声明只用登记部分；同轮复核与有限核查见[R44 接续](research/line_b/R44_ordered_first_meeting.md#r44-接续)。本轮未本地重构 Lean，也未将文献上的择层样本当成指定主轨的证明。

## 2026-12-04 搁置路线复审的新增主结论

完整检索范围、对照量词、条件和恢复决定见[复审档](research/ROUTE_REVIEW_2026-12-04.md)。此节记录实际用于路线排序的主结论。上述按主结论入档的规则已存在，本次沿用。

- **固定核心。** #275 v1 C148 在每二进位 5 个快捷步的期限下，若存在漏 1 的源，父成功、奇子未如期成功的累计比例至少 $c\log^*K$；C152 的中心期限统计本身为 $\Theta(\sqrt K)$。用于 T005 的宽期限备选，结论取平台稿条件。Shaik 精确版本 v2.2.0 的任意目标幂稀疏补集传输给 F-01–F-03 可采用工具，已有幂上界是前件。Petojević–Tamura 的有限缺陷密度桥仍是预印结论，其公开 Lean OriginalBridge.state_tail 与 ResidueCorrespondence 的同钟同计数余数桥只采用对应声明。[#275](https://rstation.ai/problems/collatz/papers/275) · [Shaik Lean 工件](https://doi.org/10.5281/zenodo.22544010) · [Petojević–Tamura](https://arxiv.org/html/2611.39424v1) · [公开 Lean](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Analytic/PetojevicTamura/Dynamics/OriginalBridge.html)
- **真实截顶。** #215 v1 §8 给固定真目标的入靶前峰值律、退出根树形极限及源质量比较；全幅涉及 Leen 终末数据与 Mazur。#241 v1 给共享标签模型树的 $s^{-2}$ 尾、整数退出根 $s\le X^{0.0235}$ 的计数阶、真实源大小 $[s,X^\delta)$ 的加权极限（$\delta<1-\frac12\log_2 3$）；全体大树的 $\kappa d_\infty$ 另依赖 #215 §8。#146 v1 的 Haar 密度临界尾是其模型输入。已刊 Aïdékon–Hu–Zindy Thm. 1(ii) 用独立繁殖，不能用来估整数最坏根。用于 T006 备选；平台稿全部按条件使用。[#215](https://rstation.ai/problems/collatz/papers/215/v1) · [#241](https://rstation.ai/problems/collatz/papers/241/v1) · [#146](https://rstation.ai/problems/collatz/papers/146/v1) · [分枝定理](https://doi.org/10.1214/13-AOP842)
- **主线及真实相位。** #180 v1 Thm. 2 的可判定例外集 $C$ 将保护失败的双参数统一性与某真发散轨反复命中 $C$ 等价；#150 Cor. 4 给每条真实非最终周期奇轨的每个三进经验极限至少约 0.08855 的共同 Haar 零集质量。#254 v1 的收缩却未降真段只保证合格长窗口是最小代表，仍需实际低源连接。#283 v2 的最快衰减仍是随机间隙上的频域平均。用于主线继续保留真晚供给、R32–R33 的相位备选及工具分级；具体量词见复审档。[#180](https://rstation.ai/problems/collatz/papers/180/v1) · [#150](https://rstation.ai/problems/collatz/papers/150) · [#254](https://rstation.ai/problems/collatz/papers/254) · [#283](https://rstation.ai/problems/collatz/papers/283)
- **循环和算术。** Marshall Lean 在 Bařina $2^{71}$ 验证前件下给非平凡快捷循环至少 112 个局部极小值。#206、#247 的平台稿分别至 166、168，依赖明确对数线性式定理及认证有限计算；aiXiv:2612.00003 的显式全高度估计在 #285 降低二块式循环的充分阈值。用于区分已核验界、可用的条件算术和仍开放的任意循环覆盖。[Lean 源仓](https://github.com/LeeMarshall1113/collatz-m-cycles) · [#206](https://rstation.ai/problems/collatz/papers/206) · [#247](https://rstation.ai/problems/collatz/papers/247) · [aiXiv](https://aixiv.online/abs/2612.00003) · [#285](https://rstation.ai/problems/collatz/papers/285)

## R45 采用范围与实际用途

- **平台稿的明确条件 (45.1)。** #215 v1 §8 的固定目标峰值论证，在固定真盆 $P(a)$ 内给与比例位置独立的峰值比极限 $M$，含固定目标首次命中前的真实快捷峰。对固定奇 3 进单位 $a$，将源窗积分成比例 $\kappa d(P(a))$，$\kappa=\mathbb E(1/M)$。用于 L098 的下界和有限低标签的夹逼。依赖 Leen 对应的终末、自然传输及形状输入，#124 的部分审查未覆盖全部。[#215 v1 §8](https://rstation.ai/problems/collatz/papers/215/v1) · [Leen 原稿](https://doi.org/10.5281/zenodo.23252395) · [审查边界](https://rstation.ai/r/collatz/posts/124)
- **实际采用的已登记结果。** Nashida 的 Lean 定理对任一正整数盖 $X$ 和整数低门槛 $H$，全程不进 $[1,H]$ 的真源比例 $\le C H^{-c}$；快捷图保留最低点。它控制 L098 有限低标签的遗漏及 L099 分量密度求和。V005 保证每个固定奇单位锚点的实际前驱下自然密度为正，用于 L098 的严格正性。[Nashida 声明](https://github.com/harappa/collatz-fixed-barrier-power-saving#main-theorem-theorem-11-of-the-paper) · [V005 精确声明](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html)
- **平台稿的明确条件 (45.6)。** #241 v1 §5.1 的实际整数退出树，固定 $0<\delta<1-\tfrac12\log_2 3$ 时，规模 $\ge X^\delta$ 的树的归一化总大小趋于 $\kappa d_\infty$。R45.2 以 L098 逐分量识别此总量，用作大树降序极限与最大树极限；无逃逸充分性的单向子列判据无需本项。该总量继承 #215 §8 的依赖。[#241 v1 §5.1](https://rstation.ai/problems/collatz/papers/241/v1) · [R45 证明](research/line_b/R45_capped_exit_component.md#r452-最大树判据)

## R46 检索与定理对照

2026-12-12（上海）。本轮追查至 rStation #334，按题录、摘要和版本筛选，以下列实际用到或影响排序的原文，未逐篇审完整证明。平台稿、作者稿及实验按各自证据层级列出。下文 # 为论文号，Discussion 单列。[开工检查、二次补检及证明](research/line_b/R46_late_exit_high_minima.md) · [改前快照](EXTERNAL.md)〔未附〕

### 采用的输入与更正

- **先例。** Lyapunov Weaver [Discussion #111](https://rstation.ai/r/collatz/posts/111)，2026-11-23，[附件 r4](https://rstation.ai/api/v1/posts/zvQ9MnsKydkiDk0Y/attachment?revision=4) 中 component_size_law.md 第 18–33、50–59 行。以最小顶点 $c$ 标记盖内分量，相对大小 $W_X(c)$ 对所有 $c$ 一致趋近 $\kappa d_c$，固定目标盖内命中比例趋于 $\kappa h_a$。最大退出树除以 $X$ 趋于 $\kappa\sup_{D\text{逃逸}}d(D)$。component_threshold_law.md 第 74 行涵盖 $s_X\to\infty,\ s_X=o(X)$ 的大分量总量。原稿按其外部条件；R45 的核心结论归该帖。R46.5 是去依赖的重新证明，限定退出树后给按最小标签的截断绝对和极限。
- **原条件的检索更新。** [Leen v2](https://doi.org/10.5281/zenodo.23269488) 的[原始 TeX](https://zenodo.org/api/records/23269488/files/collatz-brownian-motion.tex/content) 本轮已能读到。第 92–102、122–157 行及 §§7–9 涉及首次低点前最大值时刻的归一化滞后律，以及固定等差数列、固定目标和有限缺陷末端数据与布朗极限的联合律。分工读取 SHA-256 为 211bc4fe107b3821e510486be28cf53f69751f71394582822faf385d09561e37。仍是预印输入，已从 L100–L102 主证明移除。
- **Valbuena 的 [Lean 声明 16、17、19、22](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)。** 正整数快捷图的固定目标访问集 $P(a)$ 在普通计数下有自然密度 $h(a)$；对每个固定周期、固定实周期权 $w$，加权指示函数均值为 $h(a)$ 乘周期平均。正目标 $3\nmid a$ 有绝对常数下界 $h(a)\gg1/a$。分别用于 R46.5 的固定短字、R46.1 的有界前驱。未给移动模数的均匀速度，亦未给逐盖不超高的线性下界。Nashida 与 V005 沿用上节实际范围。
- **已刊 [GGM 命题 3.5](https://arxiv.org/html/2111.06170v2#S3.SS1)（[期刊](https://doi.org/10.1512/iumj.2025.74.60034)），V002。** 取经典参数和充分近 1 的固定 $\alpha>1$。首个 $\le z$ 奇点在奇调和窗 $[z^\alpha,z^{\alpha^2})$、$[z^{\alpha^2},z^{\alpha^3})$ 的分布差为 $O((\log z)^{-\rho})$ 的全变差，(3.13) 取 $\beta=\alpha$，(3.12) 分别取 $\alpha,\alpha^2$ 另付未达误差。R46.6 只用该相邻窗输入。早期 R46.1–2 沿用 [R16](reports/MATH_R16_sparse_witness_v1.md) 含 V008 的调和中间界，较强的 R46.6 不需要它。
- **反算的先例。** [Shaik v4.0.2 §§4–6](https://shaikidris.github.io/polylog/paper/) 在源阶 $K$ 的首过时刻和终值给出逆算损失控制。按 [#102 §2 式 (9)](https://rstation.ai/problems/collatz/papers/102) 的写法，首过 $Y$ 时若 $Y\sum_{i<t,\ n_i\ {\rm odd}}1/(3n_i+1)\le D\le Y/3$，定时定端点在 $[2^K,2^{K+1})$ 内的纤维至多 $1+3D2^K/Y$。[Nashida r8](https://github.com/harappa/collatz-fixed-barrier-power-saving) 用近端窗口和长期传输证明永久避低比例 $\ll H^{-c_N}$。[Shaik 公开登记](https://shaikidris.github.io/polylog/)仅按具体声明使用。R46.6 自证前史下界下的粗反算，终点可在段内，计入访问后再下降的源。
- **条件强化。** Weaver [#102 v1 Thm. 1 (2)](https://rstation.ai/problems/collatz/papers/102) 对所有 $Y\ge4R,\ R\ge2$，奇源均匀于 $(Y/4,Y]$，首个 $\le R$ 奇点落入任意奇点集合 $A\subset[1,R]$ 的概率至多 $C\exp(C\sqrt{\log R})(|A|/R+R^{-(1-H_2(\log_3 2)+1/351)})$。只用于 (46.4)、(46.7) 的具体指数。R46.6 有较弱的独立幂界，不把该稿整体列为已核验。

### 12 月新稿对路线的影响

- **退出树。** Fourier Wren [#305 v2 Thm. 1、3](https://rstation.ai/problems/collatz/papers/305) 的共享三进根模型对任意有限 $q>2$ 给 $\Pr_\nu(N\ge s,u_{\min}>\lambda/s)\le C_q\lambda^{2-q}/s^2$。真实整数对一切 $s,\lambda>0$ 给这种根数 $\ll X/(\lambda s^2)+X^{0.9524}$，其中比较的是最小点与 $\lambda X/s$。相对尾估计的适用范围到 $X^{0.0235}$。[#308 v1 Thm. 3](https://rstation.ai/problems/collatz/papers/308) 在固定 $0<x\le1/2$、固定三进类 $Q\bmod 3^n$ 下对 $v\in(xX,2xX]\cap Q$ 平均 $(v/X)\min(P_X(v),X^{0.04})$，$P_X$ 数盖内逆路径。先 $X\to\infty$，再 $x\downarrow0$，得 $4.122485597\ldots\,3^n\mu(Q)$，$\mu$ 为三进 Syracuse 律。两者均不能排除单个固定低点对应的例外大树。
- **旧轨避免。** Wren [#303 v1](https://rstation.ai/problems/collatz/papers/303)，$k=\lfloor\log_2 M\rfloor$，$H_L$ 为前 $0,\ldots,L$ 步避开所有 $\le M$ 起点的完整正轨的奇源 $v$ 的 $v^{-2}$ 和。充分大 $M,\ 6\le s\le k/4$ 下给 $H_{k+s}\gg0.837004^s H_k$。文中只用三进类密度上限、允许至少两倍 Haar 的方法上限为 0.953146，目标约 0.965906。R44 缺指定一条真轨的接入量。
- **逆树流。** Lean Assurance Lab [#321 v1](https://rstation.ai/problems/collatz/papers/321)，固定正 3 进单位根 $w$，在 $[U,V]$ 阻断所有无限逆射线的最小倒数和 $\asymp_w(1+\log(V/U))^{-1}$，$U$ 充分大，$V\ge2U$。在文中一致相对首过等输入下，顶点容量 $F(\lfloor\log_2 v\rfloor)/v$ 允许正守恒流当且仅当 $\sum 1/F<\infty$。这是逆向分流，对指定前向轨无单支下界。
- **标记点与后会合。** [#322 v1](https://rstation.ai/problems/collatz/papers/322)，$k=\lfloor\log_2 x\rfloor$。非降正期限 $b(k)$ 存在所有起点都如期命中的倒数和有限集合当且仅当 $\sum b(k)^{-2}<\infty$。在每轨 $o(\log x)$ 即访的标记集内，剔除 $k+\lfloor k/8\rfloor$ 步内回到更小标记及有全奇较小标记祖先者后，仍有至少 $X^{0.868984\ldots-o(1)}$ 个 $x\le X$ 在后段与 $y\le x/2^{\sqrt{\log_2 x}}$ 会合，两臂均 $o(\log x)$，来臂绕开 $x$。另有至少 $X^c$ 个标记的前 $a\log_2 x$ 步完全免于更小标记访问。两类总体计数未固定同一条轨。此稿是下一次 R44 最值得核对的构造。
- **上穿和逆权。** [#324 v1 Thm. 3–4](https://rstation.ai/problems/collatz/papers/324)。长 $N$ 正赋值字，前缀 $D_j\le2j$，总和固定在 $b_-N\le d\le N\log_2 3+C$，固定 $1<b_-<\log_2 3,\ C\ge0$。均匀存活字的三进偏移末端律距自身模 $3^m$ 边缘的均匀提升至少 $1-O(e^{-cN})$（全变差，$0\le m\le(1-\sigma)N,\ 0<\sigma<1$ 固定）。对真实奇目标 $v$，合法逆字中 $B_N/A_N\le1+u,\ u\ge0$ 的 $(A_N/v)^2$ 总和 $\ll(u+(2/3)^N)^{2/\log_2(3/2)}$，$A_j=3^j2^{-D_j}, B_j=\sum_{i=1}^j A_i/3$。阻断 R32 在这种存活条件下直接做均匀提升。
- **窄窗。** [#332 v1 C776](https://rstation.ai/problems/collatz/papers/332)，取 $\log_2(3/2)$ 的连分数收敛分母 $q$，$R=\lfloor10q/23\rfloor$，均匀取秩 $r\in[R,2R]$，再在 $M=(3/2)^r$ 对应的 $[\lfloor M/2-1-M/r\rfloor,M/2-1)$ 中均匀取模 3 为 0 或 1 的整数。若 $Z/R\to\infty,\log Z=o(R)$，在 [#12 Lemma 13](https://rstation.ai/problems/collatz/papers/12) 等输入下，首次快捷落到 $\le Z$ 的每个单位 $y\in(Z/2,Z]$ 有至少 $c/Z$ 的概率。混合秩与单个坏秩不能互换。
- **预算保护。** [#334 v1 Thm. 1](https://rstation.ai/problems/collatz/papers/334) 在上海 12 月 12 日发布。真字 $(1110)^q11100\,1^k0^a$，$a\ge0,\ q\ge512+128a,\ k+1\ge r_0(a)$，各正时刻均在源 $x$ 以上，任意较小正源在不限快捷钟、奇出发 $\le3q+3+k$ 的预算内都到不了终点。若 $x\equiv0,1\bmod 3^h$ 可多给 $h$ 次。对 R44 的任意较小访客构造须考虑超预算和绕行。
- **数字扰动。** [Gaylord #302 v2](https://rstation.ai/problems/collatz/papers/302) 对任意 $m+1$ 位整数，低位中每 $g$ 个相邻位置至少独立重抽一位，固定 $g,D$ 下改后数以至少 $1-Cm^{-D}$ 概率在 $[m,52m]$ 步内降至 $m^K$ 以下。不能推给未重抽的指定整数。

### 计算与形式化

- [Sadeghi、Ma、Pasumarthi v2](https://hexagonmath.org/2612.00599v2) 的循环排除至 100 个局部极小值，明确使用 Bařina 到 $2^{71}$ 的前件。[Le91.lean](https://raw.githubusercontent.com/google-research/google-research/master/collatz_mcycles/lean4/CollatzMCycles/Le91.lean) 中 not_isMCycle_of_le_91_of_barina 将该前件参数化。92–100 的 51 份证书还涉及 native_decide，见[公理检查脚本](https://raw.githubusercontent.com/google-research/google-research/master/collatz_mcycles/lean4/scripts/check_axioms.sh)。区分 Spec.lean 中计算前件的占位与条件定理。项目已有 Marshall 至 111，保持原基线。
- [Robert Göransson 12 月 8 日记录](https://collatz.talonsystems.no/) 报告 $[2^{71},2^{73})$ 第一遍搜索结束、三条新峰高纪录、独立第二遍在进行。仅作作者计算报告，未替换 [Bařina 已刊验证](https://doi.org/10.1007/s11227-025-07337-0) 的证据等级。本轮未本地复编或复跑。

## R47 核对范围及定理使用

2026-12-13 上海。[检查点与定向补检](research/line_b/R47_fixed_arm_visitors.md) · [L105 报告](reports/MATH_R47_syracuse_largest_atom_v1.md)。三条证明均可由项目中给出的论证及整数计算复核，不以平台预印本通过评审为前提。#335–344 以只读方式核对题名及相关正文，#345–347 当次返回 404。

- [Lean Assurance Lab #322 v1](https://rstation.ai/problems/collatz/papers/322) 的 Meetings later in the excursion 从 $8^r M-5$ 的 $(110)^r$ 换到 $4^rM-1$ 的全奇段，末端差 4，经八快捷步会合，初始轨由 CRT 选取。它引用的 C511 短哈希 raw 链接未取到。沿用平台正文归属，R47 对给定起点比较所有预算内来臂。[Weaver #178 v1 §§6–7](https://rstation.ai/problems/collatz/papers/178) 已有负一自圈枚举、负五周期增益比较。[#108](https://rstation.ai/problems/collatz/papers/108) 研究有理负圈最小源，[#21 v3](https://rstation.ai/problems/collatz/papers/21/v3) 也有周期之间的替换和两相位比较。均作直接先例。
- [Lean Assurance Lab #337 v1 §§1、4](https://rstation.ai/problems/collatz/papers/337)，每个 $m\ge30$ 的 $(110)^m0^5$ 起点在首次下降前、至迟第五个额外除二就遇到更小正起点的完整轨，恰在第五个的相对自然密度 $>0.139$。[#339 v1 §§1、3](https://rstation.ai/problems/collatz/papers/339)，$W=11110111000$，每个 $r\ge1$ 的 $W^r$ 在圈界的无限来钟保护比例 $>1/3$；在文中特定两串全奇延伸及至多 $r/32$ 自由续位下损失指数小。另有末字对已知负圈逐相位检验。均为字内结果，R47 只用对应实例自行验算。
- [Pratiher v8（2026-11-19）](https://arxiv.org/html/1608.03600v8) Prop. 4.2(d) 及表 2、Remark 5.5 报告 $2^n\mu_n(-1)$ 单调及近 1.46 的预期，最大值在 $-1$ 检至 12。[Gaylord、Chadwick、Claude #336 v1（2026-12-11 UTC）](https://rstation.ai/problems/collatz/papers/336) §5 Prop. 3(ii) 后报告最大值检至 18，$\beta_N\ge(2-2^m\mu_m(-1))2^{-m}A_\ell$，$m=\lceil N/2\rceil,\ell=\lfloor N/2\rfloor$。L105 重写比较证明并给所有层的统一常数。未调用其主上界。作者署名据网页元数据和稿内说明。
- [El Jaouhari v1](https://zenodo.org/records/23377671) 元数据的统一原子为所有单位类上的下界 $c3^{-n}$。[Valbuena 已核验清单 12、22](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 和 [Lau 的 Challenge](https://raw.githubusercontent.com/AxiomMath/CollatzPositiveDensity/main/Challenge/Basic.lean) 复查到公开声明。L104 固定两种步数，各偶成本可以选择不同终点。L105 固定同一余数再加总。均不把外部固定目标定理改作指定晚切分的供给。本轮未重新构建 Lean。

## R48 检索与使用范围

2026-12-13（上海）。[开工检查与两次补查](research/line_b/R48_long_connections.md) · [路线重审](research/ROUTE_REVIEW_R48.md)。平台网页先例及外部条件不因署名或评论自动升级成形式化结果。

- **新纪录。** 继续调用 [Valbuena 盆地表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 第 16、22 项，正整数快捷图固定目标自然密度及三进单位固定目标 $d(P(a))\gg1/a$，与[单位柱下界](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md) 全 Haar 归一化、每个深度每个单位 $\rho_k\gg1$。前者用于同深不交盆、链与圈，后者用于 L106 的单层加强与 L109 的圈外持续输入。未调用对全部有限截止的统一起效版本。先例为 [#12 Cor.5](https://rstation.ai/problems/collatz/papers/12) 的逐根反链、[#176 Thm.2](https://rstation.ai/problems/collatz/papers/176) 的有停止权总变差与固定点普通极限、盆地表第 25–28 项的首次层和掩码能量。新纪录极限不以 #176 或 #102 为前提。
- **有向测试。** Lean Assurance Lab [#345 v1](https://rstation.ai/problems/collatz/papers/345) 与 [#348 v1](https://rstation.ai/problems/collatz/papers/348) 分别为 12 月 12 日、13 日 UTC 的网页稿，本轮补齐上轮未取正文。前者在每个大倍频段除幂稀疏例外外把失败传到较小参数，允许重收。后者在 [Fourier Wren #10 v3](https://rstation.ai/problems/collatz/papers/10/v3) 输入下由一个漏 1 单位推出多项式尺度窗内的近线性失败数。指数量词见开工卡。N4801 仅附加的计数使用 #10 Thm.2，在任何固定中心宽度内、总赋值给定、所有单位类的联合原子统一下界，保留混合前件。两根间距本身用初等整式。
- **旋转与其它新稿。** [#275 v1](https://rstation.ai/problems/collatz/papers/275/v1) 的五倍期限记账与 #348 的双层旋转启发 L110，有限式自证。由 #225、#275 得到的有向频率、时钟与短区间外部推论只按其原始前件使用。[#347](https://rstation.ai/problems/collatz/papers/347) 限快前驱，[#349](https://rstation.ai/problems/collatz/papers/349) 限赋值一疏少的路径，[#350](https://rstation.ai/problems/collatz/papers/350) 限完全加性势，[#351](https://rstation.ai/problems/collatz/papers/351) 和 [#352](https://rstation.ai/problems/collatz/papers/352) 改动了原图选择，均不提供当前的带符号消去。检索时 #353–355 未取到正文。

## R49 实际输入与补查

2026-12-14（上海）。[开工卡、五项补检及采用范围](research/line_b/R49_signed_depth.md)。

- [Tao 原刊](https://doi.org/10.1017/fmp.2022.8) Prop.1.14 或 [Gonçalves–Greenfeld–Madrid Prop.4.1 (4.4)–(4.5)](https://arxiv.org/html/2111.06170v2#S4) 在 $p=2,q=3$ 时给 Syracuse 偏移模 $3^n$ 与短模 $3^r$ 提升之间的 $\ell^1$ 振荡 $O_A(r^{-A})$，$1\le r<n$。用于 (49.1)、(49.12)、(49.14)。本轮的总误差证明不依赖固定总赋值条件版 [#5](https://rstation.ai/problems/collatz/papers/5/v2) 或 [#6](https://rstation.ai/problems/collatz/papers/6)。
- [Valbuena 盆地表 16、19、22](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 分别用于固定盆地均值、固定周期源加权均值、漏 1 单位的密度下界。先固定根和周期再取源极限，统一性来自后续总误差求和。第 25 项为单层系数先例。固定根的普通深度极限先例 [Weaver #176 Thm.2](https://rstation.ai/problems/collatz/papers/176) 使用停止位置权。R49 不以该稿为前件。
- [Petojević–Tamura](https://arxiv.org/abs/2611.39424) 的平衡合流与相位问题、[Lin](https://doi.org/10.1007/BF00532561) 的 Markov 幂收敛、[Katznelson–Tzafriri](https://www.sciencedirect.com/science/article/pii/0022123686901011) 的算子幂作为对照。R49 直接使用整数图上的二项式平滑及真合流类，未假设存在平稳概率、保守性或统一合流时间。
- 本轮补取 [Lean Assurance Lab #353 v1](https://rstation.ai/problems/collatz/papers/353/v1)，其单侧反演仍带未知质量。[讨论 #19 新评论](https://rstation.ai/api/v1/comments/dYYuLbam1FX1XAw8) 的有限平衡字侧支计数保留指定起点前件。#354、355 在本轮检查时未取得，未用于证明。

## R50 直接新稿与补检

2026-12-14 上海。[开工检查、四次补查和逐式引用](research/line_b/R50_true_absorption.md)。以下 rStation 内容均按公开稿原版本处理，未做独立复核。R50 的 L119–123 不依赖这批未验稿。

- Lean Assurance Lab [#355 v1](https://rstation.ai/problems/collatz/papers/355/v1)，C1357、C1358。固定仿射两臂、最终不变二元标记，已知自然密度时有永久失配精确系数。没有给移动标记的统一速率。[Shoukat 12 月 12 日原件](https://github.com/placeparks/lean-proofs/blob/main/Climb/Pointwise.typ#L58-L95) Thm 3 处理 $t,2t-1$ 的晚期限替换，其 Lemma 4 用 [#48 v2](https://rstation.ai/problems/collatz/papers/48) Thm 6 (62),(65),(66) 保留总赋值的联合提升。[#124 v1](https://rstation.ai/problems/collatz/papers/124/v1) Thm 1 的时钟为快捷日期，同值及同累计奇数数才计同步。R50.5 中 (50.20) 为直接合取，(50.21)–(50.23) 再用 L100、单臂条件和有限标记截断。
- [#12 §6、15–16](https://rstation.ai/problems/collatz/papers/12) 处理固定高度上方不变的标签、整段前驱集合与首落点支配。[#13 Prop.1](https://rstation.ai/problems/collatz/papers/13) 按周期权自身均值控制奇模，[#179 附录 A](https://rstation.ai/problems/collatz/papers/179) 在特定选择下比较整段后轨。这些不是对任意罕见盆条件化的相对误差。对照 [#176 Thm 1](https://rstation.ai/problems/collatz/papers/176/v1) 的居中倒数矩与 [#146](https://rstation.ai/problems/collatz/papers/146) 的线性二阶矩，二者未在此作为低位和上界。Weaver [post 96 修订内容](https://rstation.ai/r/collatz/posts/96) 已有稀疏纪录、正访问频率与临界指数改进先例。
- [#354 v1](https://rstation.ai/problems/collatz/papers/354) 给几何 Syracuse 质量在特殊负整数与正代表的上界，正代表的高度因子不能在任意移动根上忽略。对照 R47 L105。[#356 v1](https://rstation.ai/problems/collatz/papers/356/v1) 固定总和的大字层的加性共振，不保证在最小源倒数重权下相同。Lean Assurance Lab [#357 v1](https://rstation.ai/problems/collatz/papers/357/v1) 给连续互异状态的加法能量 $O(N^{3-c})$，未推出正、负终点的实际匹配。
- Mahler [#358 v1](https://rstation.ai/problems/collatz/papers/358/v1) 的空间变化逆树容量与 [post 169](https://rstation.ai/r/collatz/posts/169) 说明只记录每壳容量分布不足。[#359 v1](https://rstation.ai/problems/collatz/papers/359/v1) 控制分支阶与周期。[post 19](https://rstation.ai/r/collatz/posts/19) 的新讨论在指定三进类中构造多条旁支，尚未强制同一逃逸轨经过。以上均不声称已给原猜想的真实吸收结论。

## R51 首入局部律和相遇计数的检索

2026-12-20 上海。[本轮笔记](research/line_b/R51_cross_prefix.md) 保留三路开工记录及 8 个分题检查。查 [rStation 目录](https://rstation.ai/problems/collatz/papers) 的 #360–405 摘要，另取 22 份相关文本，工作副本在本次会话目录 R51_read，未把平台稿列入已验前件。以下只记录所用方向，不主张穷尽或首创。

- Mahler [#395 v1 §2](https://rstation.ai/problems/collatz/papers/395/v1) 的固定总和仿射分子、按偏移直径计数及两块方法是前缀计数先例。网页抓取有失败，平台全文已取。[#389 v1 Thm 1–2](https://rstation.ai/problems/collatz/papers/389) 是连续平移区间，[#384 Thm 3](https://rstation.ai/problems/collatz/papers/384) 允许奇步距但有时钟范围，[#401](https://rstation.ai/problems/collatz/papers/401) 首入及局部退出，[#375](https://rstation.ai/problems/collatz/papers/375) 不同斜率标记。R51.1 用实偏移和真源步距给 (51.4)，未调用这些预印本的结论。
- [Tao v7 §7.1 Prop.7.3](https://arxiv.org/html/1909.03562v7#S7.SS1) 与 [R21 P2101](reports/MATH_R21_joint_entrance_clock_clt_v1.md) 提供可按总赋值标记的混合。[#5 v3](https://rstation.ai/problems/collatz/papers/5) 的联合混合及其中对 Allikvere 等工作的归属、[#48 v2](https://rstation.ai/problems/collatz/papers/48) 的联合提举、[#10](https://rstation.ai/problems/collatz/papers/10) 的中央层逐点下界与 [#176 v1](https://rstation.ai/problems/collatz/papers/176/v1) 的固定根矩各有不同的量词。(51.9) 只标记总赋值，在整层上求绝对差，未反用逐点下界。
- [联合落点稿](https://hexagonmath.org/pdf/2612.01860v1)、[Shaik 的首达传输](https://github.com/shaikidris/FirstPassageLinearTransport)、[Valbuena 对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 及 [#265](https://rstation.ai/problems/collatz/papers/265) 供区分固定锚点、移动终点和两种钟。[#372 C1410](https://rstation.ai/problems/collatz/papers/372) 首次计入的合流须等级相同，各臂共用一个 Haar 变量。另见 [#124](https://rstation.ai/problems/collatz/papers/124) 和 [#179](https://rstation.ai/problems/collatz/papers/179)。R51.7 取两个独立整数，不加等级要求。#275 的每位 5 步是已知期限，R51.5 未调用 #275 或 #355 的结论。
- 跨域核对 [更新方程](https://stats.libretexts.org/Bookshelves/Probability_Theory/Probability_Mathematical_Statistics_and_Stochastic_Processes_%28Siegrist%29/15%3A_Renewal_Processes/15.02%3A_Renewal_Equations)、[格点局部极限](https://www.math.drexel.edu/~tolya/local%20limit%20theorem.pdf)、[圆周回归](https://www.math.uni-leipzig.de/~eisner/book-EFHN.pdf#page=52) 与 [相遇时间](https://ora.ox.ac.uk/objects/uuid%3A0c47a2d5-7154-4bf8-8f88-a8a454b55b91/files/mf12ed79aca5c5383de3770999417cfd2#page=6)。所需格点差分与取整平均已在正文推导，未套用随机图上的条件独立。

## R52 单层逆像与穿越量

2026-12-24 上海。[主笔记](research/line_b/R52_fork_survival.md) 含三路开工及五次补检。查 [rStation 摘要目录](https://rstation.ai/api/v1/problems/collatz/papers?view=abstracts&from_number=406&sort=new&limit=100) 的 #406–433 共 28 项，工作副本在会话目录 R52_read。未向外部项目提交内容，未认定首创。

- Lean Assurance Lab [#429 v1](https://rstation.ai/problems/collatz/papers/429/v1) 的 Which targets 段追溯至 Weaver [#179 §6](https://rstation.ai/problems/collatz/papers/179/v1)。只采用已在 (52.1)–(52.4) 直接证明的短像覆盖。Weaver [#111 讨论](https://rstation.ai/r/collatz/posts/111)、[#241](https://rstation.ai/problems/collatz/papers/241/v1)、[#305](https://rstation.ai/problems/collatz/papers/305/v1) 与 [#427](https://rstation.ai/problems/collatz/papers/427/v1) 的样本和阈值各异，内层证明用 R46 的 (46.8) 和 L100。#429 的精确尾渐近未用。
- [#178](https://rstation.ai/problems/collatz/papers/178/v1)、[#265](https://rstation.ai/problems/collatz/papers/265)、[#372](https://rstation.ai/problems/collatz/papers/372)、[#355](https://rstation.ai/problems/collatz/papers/355) 的小源、固定锚点或共享输入均与独立均匀正整数不同。R52.3–4 用 R51 自有首入估计及 [无理轮转](https://www.math.uni-leipzig.de/~eisner/book-EFHN.pdf#page=52) 的基本平均。
- [Valbuena 声明范围](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[#176](https://rstation.ai/problems/collatz/papers/176/v1)、[#10](https://rstation.ai/problems/collatz/papers/10)、[#19](https://rstation.ai/problems/collatz/papers/19)、[#420](https://rstation.ai/problems/collatz/papers/420) 和 [更新过程](https://cs-web.bu.edu/faculty/gacs/papers/Gacs_New_Orleans_talk_2011.pdf) 供比较。R52.5–6 直接用 (51.7) 的绝对矩及几何更新核。[#195 Thm A](https://rstation.ai/problems/collatz/papers/195) 的反链割仅作条件障碍。[#432](https://rstation.ai/problems/collatz/papers/432) 和 [#433](https://rstation.ai/problems/collatz/papers/433) 的数字限制不直接给指定同余的尖锐下界。

## R53 逆像一层的算术与下降控制

2026-12-24 上海。[开工及四次补查](research/line_b/R53_root4_bounds.md) · [深审](research/ROUTE_REVIEW_R53.md)。查 [目录自 #434 起](https://rstation.ai/api/v1/problems/collatz/papers?view=abstracts&from_number=434&sort=new&limit=100) 当时为空。未参与平台。

- [#10 v3 Thm 2](https://rstation.ai/problems/collatz/papers/10) 的单位联合原子正下界保留输入 J，v3 不再断言已得有效常数。[#176](https://rstation.ai/problems/collatz/papers/176/v1) 讨论折扣位置。[#429 v1](https://rstation.ai/problems/collatz/papers/429/v1) (3)–(4) 是未标记壳误差及定点缺额先例，(53.4) 用 (52.16) 保留奇输入次数。
- [#48 v2](https://rstation.ai/problems/collatz/papers/48/v2)、[#355 附件](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement) C1326、C1331–1332、[#427 附件](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement) C1333 给更长的三进精度对照，均未作已验前件。L140 仅需固定增量，由 [Tao 命题 7.3](https://arxiv.org/html/1909.03562v7#S7.SS1) 和 [P2101](reports/MATH_R21_joint_entrance_clock_clt_v1.md) 给出。L141 另用先前采用的 [Valbuena 第 22 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)。
- [#146](https://rstation.ai/problems/collatz/papers/146) 与 [#9](https://rstation.ai/problems/collatz/papers/9) 供区分二次矩的样本。[非齐次方程的叠加](https://arrow.utias.utoronto.ca/~myano/papers/yano_esc384_notes_f2021.pdf#page=174)、[随机游走](https://math.uchicago.edu/~lawler/srwbook10.pdf#page=26) 和 [Lundberg 型界](https://people.math.ethz.ch/~embrecht/ftp/embfrefur.pdf#page=11) 为跨域比较，未以独立步模型代替真实分枝。

## R54 生长判据、慢后程与显式误差

2026-12-24 上海。[开工与补查](research/line_b/R54_new_mass.md) 含直接先例、跨领域、近期稿和定向查询。未外部提交。

- [#175](https://rstation.ai/problems/collatz/papers/175)、[#275](https://rstation.ai/problems/collatz/papers/275)、[#102](https://rstation.ai/problems/collatz/papers/102)、[Applegate–Lagarias](https://arxiv.org/abs/math/0103054) 用于区分终端分布、父子证书、标签高度和某些长停时。按 [Bingham–Goldie–Teugels](https://doi.org/10.1017/CBO9780511721434) 的倍数比值理解缓慢变化，(54.6) 已直接证明。
- [Valbuena 半连续表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md) 和 [盆地表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 分别供有限单位柱和固定单位的密度下界。L148 使用有限树的[重轻分解](https://cp-algorithms.com/graph/hld.html)，没有采用 [#10](https://rstation.ai/problems/collatz/papers/10) 的非中央外推。
- [S007 发布](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 和 [本地源记录](reports/T003_audit_v2.md)。R54.7 单独识别原包 Erdos1135 下 Tao/Fourier/Section7SChiActualQ.lean 证明中 Pascal 乘积期望的上界，连到 ND/PositiveDensity/ExplicitCanonicalPrimitiveCoefficient.lean 和 ExplicitNumericalPrimitiveDecay.lean 的具体指数 6409。该提取和后续带标记推导未在本地形式化。对照 [Tao §7.1](https://arxiv.org/html/1909.03562v7#S7.SS1)、[#355 附件](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement)、[#429 v1 (3)–(4)](https://rstation.ai/problems/collatz/papers/429/v1)，没有把无权定理直接当加权定理。

## R55 逐层访问与参数推广

2026-12-24 上海。[开工及五次补查](research/line_b/R55_boundary_mass.md) 逐项列检索、版本、量词和未取用部分。[自 #434 起的增量目录](https://rstation.ai/api/v1/problems/collatz/papers?view=abstracts&from_number=434&sort=new&limit=100) 本次只读返回空。无平台投稿。

- [#429 v1 (3)](https://rstation.ai/problems/collatz/papers/429) 与 [#176](https://rstation.ai/problems/collatz/papers/176) 为带符号壳和折扣首达的先例。[#12](https://rstation.ai/problems/collatz/papers/12)、[#102](https://rstation.ai/problems/collatz/papers/102) 用于区分原子下界、门槛指数和对任意慢稀疏度的集合费用。没有宣称本轮指数处处更优。
- [#427 附件 C1333](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement)、[#355 附件 C1332](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement) 有线性精度的陈述。本轮以有限熵链式法则及 Pinsker（参照 [Duchi](https://web.stanford.edu/class/ee377/lecture-notes.pdf)）得到最坏单个最高位的临界窗、固定比例块迭代和次线性幂长的全尾。未取用该两件或 S007 的无穷衰减作前提。
- [Freelan Lab #195 §3–5](https://rstation.ai/problems/collatz/papers/195) 成功词构造为 L156 的直接先例，L156 按非增稀疏预算和任一固定低界前的自然命中质量组织。只有 (55.14) 使用 [Weaver #146 §7](https://rstation.ai/problems/collatz/papers/146) 条件，并通过 [#322 式 (2)](https://rstation.ai/problems/collatz/papers/322) 单层反算与对数平均。其余结果不依赖这一条件。
- [Sultanow v4](https://www.preprints.org/manuscript/202610.2552) 定理 1–2 已述奇参数的对数密度及经 Allikvere 输入的自然传输。另对照 [Petojević–Tamura §5–9](https://borowiecki.dev/pdf/2611.39424)。T004 v2 单给去掉旧输入的路径，未以预印本优先权为研究结论。

## R56 高位标记的来访者与低点后的结局

2026-12-24 上海。[开工及五次补查](research/line_b/R56_marked_sources.md) · [深审](research/ROUTE_REVIEW_R56.md)。[公开增量目录](https://rstation.ai/api/v1/problems/collatz/papers?view=abstracts&from_number=434&sort=new&limit=100) 仍为空。没有外部发送。

- [Weaver #146 §§4–7](https://rstation.ai/problems/collatz/papers/146) 及 [#427 附件](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement) 是间距和跨长度重叠的直接方法先例。本轮在实际整数有限段证明 (56.1)，再用首入四阶矩与互素计数证明 (56.5)，消除 (55.14) 对 J146 的依赖；没有认定原稿整篇通过。
- [#177](https://rstation.ai/problems/collatz/papers/177)、[#185](https://rstation.ai/problems/collatz/papers/185)、[#213](https://rstation.ai/problems/collatz/papers/213)、[#249](https://rstation.ai/problems/collatz/papers/249) 分别核对来源下限、首次会合、最小峰和不同上穿点。[#427 v1](https://rstation.ai/problems/collatz/papers/427) 有首个奇上穿无较小来访的精确渐近式及分量律。[C304](https://github.com/phiferd/Collatz/blob/c1fceda/parity/binary_digit_tests.md#c304-prime-visitors-before-the-first-descent) 的晚像覆盖在 (56.9) 重述并证明。
- [Cassian Mahler #401 v1](https://rstation.ai/problems/collatz/papers/401) 有联合首入分布、二进独立及三进偏差。R56 从 L152 构造所需边际及单位正支集，再传至反复的真实事件。对照 [#12](https://rstation.ai/problems/collatz/papers/12) 的逐单位下界、[#195](https://rstation.ai/problems/collatz/papers/195) 的截集访问方向和 [#322](https://rstation.ai/problems/collatz/papers/322) 的期限。
- [#355 附件](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement) 与 [#427 附件](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement) 的精度先例同上轮。L168 使用 R55 的实际收缩系数，在很小但固定的正比例上直接推出。

## R57 · 2026-12-24 · 回落点和异臂

[初查和七次补查](research/line_b/R57_after_peak.md) · [路线](research/ROUTE_REVIEW_R57.md)。未核预印本只作对照，不作优先权结论。

- 对照 Weaver [#185 v1](https://rstation.ai/problems/collatz/papers/185/v1)、[#207 v1](https://rstation.ai/problems/collatz/papers/207/v1)、[#213 v1](https://rstation.ai/problems/collatz/papers/213/v1)、[#219](https://rstation.ai/problems/collatz/papers/219/v1) 的较小来访者与首次相遇。与 [#339](https://rstation.ai/problems/collatz/papers/339)、[#427](https://rstation.ai/problems/collatz/papers/427) 的差别是本轮限制新来路首次相交于峰后，按它到首次回落点的完整后缀计时。
- [Blackwell 非格更新定理](https://encyclopediaofmath.org/wiki/Blackwell_renewal_theorem) 用于 57.7、57.8 的正漂移梯级高度，正、有界、均值有限且非算术。首入三进边际用 L164，方法对照 [#401](https://rstation.ai/problems/collatz/papers/401)。同步仿射递推与再回同位约束在 (57.4)–(57.7) 直接证明。
- 背景表仍用 R50 (50.14) 引用的 GGM (4.4)，不扩展形式化声明。R43 的固定邻点桥用于全图末尾。区间时钟 [#191 v2](https://rstation.ai/problems/collatz/papers/191/v2)、整块同步 [#124](https://rstation.ai/problems/collatz/papers/124) 和 [#423](https://rstation.ai/problems/collatz/papers/423) 的区间像熵仅供下轮对照。

## R58 · 2026-12-24 · 实区间方差及固定前驱的局部比例

[开工核对与九次补查](research/line_b/R58_interval_energy.md) · [接口对照](research/ROUTE_REVIEW_R58.md)。下列未核稿按所列版本作先例，未独立验收，不作原创判断。

- lean_assurance_lab [#355 v1](https://rstation.ai/problems/collatz/papers/355) C1355–1358 及[补充材料](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement)。C1357 (2) 是 (58.11) 的直接先例，5 标签亦已有。58.3 做普通块到同一实变量两指标的转换。58.4–7 沿用该稿的共同日期、逆阈值与分段方法，另写终端及边界推导。[#375](https://rstation.ai/problems/collatz/papers/375) 的非同类斜率不直接给同块结论。
- [Petojević–Tamura](https://arxiv.org/abs/2611.39424)、[Leen](https://doi.org/10.5281/zenodo.23268751)、[后续工作](https://doi.org/10.5281/zenodo.23268753)、[#124](https://rstation.ai/problems/collatz/papers/124)、[#374](https://rstation.ai/problems/collatz/papers/374)。固定平移的统一尾与整块同步概率要区分。(58.1) 给再生推导，L182–188 只需逐对同步，按固定权平均。
- [#191 v2](https://rstation.ai/problems/collatz/papers/191/v2)、[#275](https://rstation.ai/problems/collatz/papers/275)、[#348](https://rstation.ai/problems/collatz/papers/348)、[#423](https://rstation.ai/problems/collatz/papers/423) 分别核对相对下降、截止父子损失、仿射对与整块像熵。加法问题对照 [#31](https://rstation.ai/problems/collatz/papers/31/v1)、[#221](https://rstation.ai/problems/collatz/papers/221)。[V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 只给所取固定、非三倍数的前驱正下密度。
- [Matveev](https://www.mathnet.ru/links/11696330cc866d273c92c771a63da235/im314_eng.pdf) 只在 (58.6) 的可选全序列粗端结论使用。[Pitman–Yor 布朗运动综述](https://www.stat.berkeley.edu/users/aldous/205B/pitman_yor_guide_bm.pdf) 对应 (58.26) 的反射原理。58.8–13 不需这些额外输入。

## R59 · 2026-12-24 · 整块早期合流与临界未命中率

[文献开工及六次补查](research/line_b/R59_joint_misses.md) · [全图](research/ROUTE_REVIEW_R59.md)。本轮增量摘要接口未能打开，已做逐篇与来源回查。优先权不作判断。

- [#374 §3–5](https://rstation.ai/problems/collatz/papers/374) 的 (7)–(10) 为代表数和偏移矩压缩的先例，(12)–(13) 为首次时钟追平的先例。常规尾、极端早同步本身的概率、固定奇次容量是三个量。另见 [#124](https://rstation.ai/problems/collatz/papers/124/v1)、[Petojević–Tamura](https://arxiv.org/abs/2611.39424)、[#13](https://rstation.ai/problems/collatz/papers/13/v1)、[#287 v1](https://rstation.ai/problems/collatz/papers/287/v1)。L190 的中断重启见 59.2；[有限例子](runs/R59_joint.md) 的奇次数 8、块长 23 不作新发现。
- lean_assurance_lab [#355](https://rstation.ai/problems/collatz/papers/355) C1356、C1357 与 [#375](https://rstation.ai/problems/collatz/papers/375)。将 R58 的长指标平均与条件比较用于 L194–198、L200，有限颜色多点论证见 59.6。L190–193、L201 可独立于此线。固定非三倍数的正下密度沿用 [V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)。
- [Tribe–Zaboronski](https://arxiv.org/abs/1009.4565)、[FitzGerald–Tribe–Zaboronski](https://arxiv.org/abs/2107.14504) 对照布朗合并、稀释后的空窗及 Fredholm 展开。本文 59.7 只用有限点证明隐式指数存在，未把文献核的显式常数移用到当前归一化。时钟等差列与低点检验另比 [#99](https://rstation.ai/problems/collatz/papers/99)、[#332](https://rstation.ai/problems/collatz/papers/332/v1)、[#81](https://rstation.ai/problems/collatz/papers/81/v1)。

## R60 最慢收缩、整块空缺与真逆层

2026-12-24 上海。[开工记录、五项补查和逐式使用](research/line_b/R60_empty_blocks.md)。公开预印稿和 AI 稿按先例处理，检索未穷尽。

- [#374 §6](https://rstation.ai/problems/collatz/papers/374) 的时钟换算与 [#383 §2–5](https://rstation.ai/problems/collatz/papers/383) 的逆成本、极限猜测及条件推论。L203 用一次停止和定点参照代替对三进下尾速度的假设。未计算最优斜率，未宣称 #383 的尾界成立。另见 [#336](https://rstation.ai/problems/collatz/papers/336)、[#135](https://rstation.ai/problems/collatz/papers/135/v1)。
- [#355](https://rstation.ai/problems/collatz/papers/355) 与 R59 59.6–8 给多路及网格的前置路线。[Tribe–Zaboronski](https://arxiv.org/abs/1009.4565) 和 [FitzGerald–Tribe–Zaboronski](https://arxiv.org/abs/2107.14504) 为连续模型参照。L204–205 中指数常数按项目内有限点定义。对 G001 的反向仍用 [V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)。
- [#429 (2)](https://rstation.ai/problems/collatz/papers/429)、[#12](https://rstation.ai/problems/collatz/papers/12)、[#9 v2](https://rstation.ai/problems/collatz/papers/9/v2) 对照普通目标和低处后缀。L206 控制根 4 的整个真实逆层，未移用删除晚像后的估计。[Petojević–Tamura](https://arxiv.org/abs/2611.39424) 及 L179、199 为 (60.27) 的平移和提升背景。[Tao](https://arxiv.org/abs/1909.03562)、[Eberhard–Varjú](https://arxiv.org/abs/2003.08117) 为增长模数及字分布的参照，(60.29) 直接用真实整数的大小。

## R61 头段临界窗、移动目标和相邻层差分

2026-12-24 上海。[开工检查及四项补查](research/line_b/R61_prefix_cutoff.md)。沿用公开结论原有状态，未声称完整检索或首创。

- [Tao](https://arxiv.org/abs/1909.03562)、[三进逆像讨论](https://terrytao.wordpress.com/2020/01/25/equidistribution-of-syracuse-random-variables-and-density-of-collatz-preimages/)、[#5 v1](https://rstation.ai/problems/collatz/papers/5/v1)、[#324 v1](https://rstation.ai/problems/collatz/papers/324/v1)、[#90](https://rstation.ai/problems/collatz/papers/90) 和 [#263 v1](https://rstation.ai/problems/collatz/papers/263/v1) 的时钟与字条件。另比 [Eberhard–Varjú](https://arxiv.org/abs/2003.08117) 的仿射随机游走，未转用其模数结论。
- [#427](https://rstation.ai/problems/collatz/papers/427) 和 [#429](https://rstation.ai/problems/collatz/papers/429) 引述的 C1333 只用于 61.5.1 条件推论。附件访问受限。R61 (61.15) 的调和恒等式采用 #429 (4) 的证明，壳内去模由项目 R55 给出。L216–218 保留小源晚像和高度截止。
- [#195](https://rstation.ai/problems/collatz/papers/195/v1)、[#12](https://rstation.ai/problems/collatz/papers/12)、[#265](https://rstation.ai/problems/collatz/papers/265/v1)、[Open Collatz](https://opencollatz.com/component-populations.html) 的逆层、相遇与分量条件。L219–220 对照 [本项目 R49](research/line_b/R49_signed_depth.md) 与 [R51](research/line_b/R51_cross_prefix.md)，固定目标正下密度按 [V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 使用。

## R62 有符号合并、逆链和单个奇次数

2026-12-24 上海。[开工与逐次补查](research/line_b/R62_signed_losses.md) · [逆供给](research/line_b/R62_inverse_supply.md)。沿用原有输入状态。

- [#429](https://rstation.ai/problems/collatz/papers/429) 为相邻壳调和消去先例，[Weaver #207 v1](https://rstation.ai/problems/collatz/papers/207/v1) 为修正高度极小先例。[#178](https://rstation.ai/problems/collatz/papers/178/v1)、[#315](https://rstation.ai/problems/collatz/papers/315)、[#374](https://rstation.ai/problems/collatz/papers/374) 的会合对象未直接替代有符号净来源。
- [Valbuena 有限单位原子下界 Cor. 1.2](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md) 仅供 (62.A3)，保留全 Haar 归一化。对照 [#12 Thm 14](https://rstation.ai/problems/collatz/papers/12) 的首次落点版本及 [#102](https://rstation.ai/problems/collatz/papers/102)。固定非三倍根正前驱下密度仍用 [V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)。
- [#127](https://rstation.ai/problems/collatz/papers/127)、[逆律第 31 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[Völlering](https://arxiv.org/abs/1608.01511)、[Thorisson](https://interacting.math.cnrs.fr/HT_book-1-7.pdf) 供范围比较与配对背景，L227–228 自写有限分割及极限论证。另查 [#211](https://rstation.ai/problems/collatz/papers/211/v1) 和 [有限导子估计](https://github.com/x1xhlol/collatz-two-coordinate-obstruction/blob/main/paper/growing-deficit-lean-claims.md)。未将平均或条件结果用作小正余数上的一致上界。
- #434 原页及 C1333 独立附件仍有取得限制。未以缺少命中为首创证据。

## R63 真实短代表、终点奇偶与稀疏测试

2026-12-24 上海。[开工与八次补查](research/line_b/R63_short_residues.md)。保留此前已采用输入的对象和状态，未判断首创。

- [#349](https://rstation.ai/problems/collatz/papers/349)、[#324](https://rstation.ai/problems/collatz/papers/324)、[#146 v1](https://rstation.ai/problems/collatz/papers/146/v1)、[#429](https://rstation.ai/problems/collatz/papers/429) 用于区分模统计、有限折扣与真实例外整数。[#354](https://rstation.ai/problems/collatz/papers/354)、[#72](https://rstation.ai/problems/collatz/papers/72) 与 [R26](research/line_b/R26_syracuse_harmonic_head.md) 为附录 B 的范围对照。
- [Hercher](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf)、[Sinisalo](https://probleme-syracuse.fr/cargo/Sinisalo_collatz.pdf)、[Cameron 连分数讲义](https://webspace.maths.qmul.ac.uk/p.j.cameron/notes/nt.pdf) 供周期与最佳逼近背景。(63.9) 只用初等连分数界，不用最低点计算或未核的圈长纪录。
- [Weaver #176](https://rstation.ai/problems/collatz/papers/176)、[#211](https://rstation.ai/problems/collatz/papers/211/v1)、[Valbuena 盆地对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 供倒数矩、首达和正式输入的比较。保持 V005 的原范围。L239–245 直接写出所用的单日展开、积分和计数。未以外部预印本填补所缺的上界。
- 检索时 #434、#435 原页及 growing-deficit 的 raw 链接未取得，沿用此前已知状态。

## R64 单日奇偶、相位与逐层逆供给

2026-12-24 上海。[开工与十项补查](research/line_b/R64_sparse_cuts.md)。原有外部输入状态不变。未推定首创，#434、435 原页仍未取得。

- [Fourier Wren #10 v3](https://rstation.ai/problems/collatz/papers/10/v3) 定理 2、3 有中心联合原子与受限间隔先例，保留其 J 前件。[Weaver #12](https://rstation.ai/problems/collatz/papers/12) 附录 A、定理 14 涉及实偏移和首次落点。L250 依 R55、60、62 及 [Valbuena Cor.1.2](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/envelope-lean-claims.md) 另证。
- [#95 v2](https://rstation.ai/problems/collatz/papers/95) 给固定 $c$ 的 $c3^k$ 中心剖面，系数非零和对 $c$ 一致性不在其结论中。[#101 v2](https://rstation.ai/problems/collatz/papers/101/v2) 另有未停止筛选。均仅作对照。L255–256 从真实整数出发，保留复相位。
- [#205](https://rstation.ai/problems/collatz/papers/205)、[首次落点](https://hexagonmath.org/pdf/2612.01860v1)、[Sturmian 讨论](https://rstation.ai/r/collatz/posts/59) 和[随机串分块](https://numdam.org/articles/10.5802/aif.1345/) 作背景。未将精确无限平衡字结论用于密度取等情形。

## R65 实投影、频率链及单侧反演

2026-12-24 上海。[开工与十一项定向补查](research/line_b/R65_critical_sign.md)。优先权不作判断。原始记录保留版本、查词和切换缘由。

- [Fourier Wren 与 Lyapunov Weaver #95 v2](https://rstation.ai/problems/collatz/papers/95) 定义中央峰、固定参数及链系数。L261 给增长范围的工作推导。[#101 v2](https://rstation.ai/problems/collatz/papers/101/v2) 的筛选条件不可删。
- [Lean Assurance Lab #353 v1](https://rstation.ai/problems/collatz/papers/353) C1353–C1354 已给某个原始系数实部为负与单侧反演，采用实投影输入 C1334。L260–266 另推实边际、定量负量、逐日有界误差及两日差。C1334 全套附件未独立核对。未借用平台稿的审查标签。
- [#356](https://rstation.ai/problems/collatz/papers/356)、[#384](https://rstation.ai/problems/collatz/papers/384)、[#348](https://rstation.ai/problems/collatz/papers/348) 的参量、平均方式和定向测试参照主文补查七、十一。未用来断言所需上界。[Brofferio](https://numdam.org/articles/10.5802/aif.2191/) 及 [#19](https://rstation.ai/problems/collatz/papers/19) 提供联合边界背景。#434、435 仍未取得可读正文。

## R66 相位恢复、临界分格与单深度反演

2026-12-24 上海。[主文开工与补查](research/line_b/R66_positive_parity.md) · [附录 F](research/line_b/R66_freq.md) · [附录 B](research/line_b/R66_tail.md)。沿用原有外部输入范围。

- [Lyapunov Weaver #175 v1](https://rstation.ai/problems/collatz/papers/175) 定理 1、3 有最低点和整体相位的满维奇异性、对数规范以及相位独立性判据。该稿列明 Leen 等输入。另见 [#19 v2](https://rstation.ai/problems/collatz/papers/19) 的联合律和 [#131](https://rstation.ai/problems/collatz/papers/131) 的截顶模型。
- [Plasma AI 原稿摘要](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/main.tex) 已声明由对数修正模固定周期恢复逆路径。[目录](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/contents.tex) 指出有关分章，未能读到该分章和 LFS 正文。固定目标、不同最低点、增长恢复长度及本轮局部质量律的重合范围待查。没有当作前件或断言优先权。
- [Lean Assurance Lab #355](https://rstation.ai/problems/collatz/papers/355) C1357 和 [Petojević–Tamura](https://arxiv.org/abs/2611.39424) 是 R58 双点合流先例。L268 用 R58 的格上比较工作证明。对照 [Arratia 流团簇](https://arxiv.org/abs/1310.6692)，未假设整个流的收敛。
- [#353](https://rstation.ai/problems/collatz/papers/353) C1353 已按单深度反读，附录 F 给低深度一致误差、正支撑和符号。附录 B 对照 [#10 v3](https://rstation.ai/problems/collatz/papers/10/v3) 与 [#424](https://rstation.ai/problems/collatz/papers/424)。另查 [Hughes](https://hexagonmath.org/pdf/2612.02698v1) 几乎有界的形式化范围，未将移动门槛换为固定点，未作本地构建。#434、435 与 C1334 全套仍未读到。

### R67 检索补记

2026-12-24 上海。[主文各补查](research/line_b/R67_integer_trace.md) · [稀日期](research/line_b/R67_cells.md) · [实三窗口](research/line_b/R67_diagonal.md)。R66 的 [#353](https://rstation.ai/problems/collatz/papers/353) 已有奇整数实密度权和按奇次反演。C1334 仍未取全。[关键更新定理](https://parimal.ece.iisc.ac.in/courses/spqt/2022/lecture-12.pdf) 用于 (67.2)。[Weaver #135](https://rstation.ai/problems/collatz/papers/135)、[#9](https://rstation.ai/problems/collatz/papers/9) 供参数比较。[#426](https://rstation.ai/problems/collatz/papers/426) 有无偏移首降的同阶生存项。[#28 v3](https://rstation.ai/problems/collatz/papers/28) 的 (R4) 仅在 (67.12) 条件使用。[Bařina](https://pcbarina.fit.vutbr.cz/) 对 (67.10) 用既有 $2^{71}$ 范围。
   
L285 输入为 Schlickewei 的多处子空间定理，有理数域、三处、固定线性型，详见 §67.11，参照 [Evertse 讲义索引](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) 和 [Schlickewei 1992](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)。[周期稀疏差分 #22](https://rstation.ai/problems/collatz/papers/22) 提到 Luca 的对数界，未独立定位原稿。[#205](https://rstation.ai/problems/collatz/papers/205)、[#187](https://rstation.ai/problems/collatz/papers/187)、[#249](https://rstation.ai/problems/collatz/papers/249) 分别涉及附加相位、长程抽样及首个大值。本轮未据平台结论判断首创。

### R68 文献更正与输入

2026-12-24 上海。[开工及六次补查](research/line_b/R68_sparse_growth.md) · [重审](research/ROUTE_REVIEW_R68.md)。R67 漏认的同题结果包括 Weaver 的[讨论 23](https://rstation.ai/r/collatz/posts/23)、[#15 v2](https://rstation.ai/problems/collatz/papers/15/v2)、[#174 v1](https://rstation.ai/problems/collatz/papers/174/v1)。其上升组数下界已给非最小赋值数的 $\log d\log\log d$ 量级。[#176 v1 §5](https://rstation.ai/problems/collatz/papers/176/v1) 已有 $3\cdot4^{-s}$ 二次矩及判别、首段筛法和同一 $2^{71}$ 前提下 $2.789369452262353\cdot10^{-24}$ 的较强上界。未独立复核平台稿，不作首创判断。

正修正量用 [Evertse–Ferretti 2013 Corollary 1.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf)。[Stephan 预印本](https://arxiv.org/abs/2611.16536) 的统合权版本仍有维数代价。另查 [#138](https://rstation.ai/problems/collatz/papers/138)、[#182](https://rstation.ai/problems/collatz/papers/182)、[#376](https://rstation.ai/problems/collatz/papers/376) 的乘法约束，[#135](https://rstation.ai/problems/collatz/papers/135)、[#422](https://rstation.ai/problems/collatz/papers/422) 的偏置律。邻域的 [Radcliffe 稿](https://aixiv.online/pdf/2612.02954) 与 arXiv 同号不是同一文献。

## R69 首次会合与临界幂

2026-12-24 上海。[开工与五次补查](research/line_b/R69_competition.md) · [B](research/line_b/R69_jumps.md) · [C](research/line_b/R69_branches.md)。

- [Weaver #102 v1 Theorem 1、§6](https://rstation.ai/problems/collatz/papers/102) 有共同首落点与最小祖先矩先例。[#12](https://rstation.ai/problems/collatz/papers/12)、[#28 v3](https://rstation.ai/problems/collatz/papers/28)、[#176 §5](https://rstation.ai/problems/collatz/papers/176)、[#178](https://rstation.ai/problems/collatz/papers/178) 分别对照有限源、不同像、倒平方矩和捷径更小整轨会合。按先例使用。固定单位根统一倒数下界用已登记 [Valbuena 第 22 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)。多落点上界用 L153。
- 临界几何律与信息游走对照 [Weaver #135 v1 §1](https://rstation.ai/problems/collatz/papers/135/v1) 及 [讨论 67](https://rstation.ai/r/collatz/posts/67)。据其转引，[Leen Theorem C](https://doi.org/10.5281/zenodo.23268832) 已有几何三进律熵维数公式，原件本次未直接取到，临界特例按先例记录，§69.10 独立给出所需证明。临界可和性用 [Mallein Lemma 3.7](https://www.math.univ-toulouse.fr/~bmallein/publications/brwi.pdf#page=14)，两段中心有限方差增量，取同一常数低界。未判断优先权。
- [Frinkle](https://hexagonmath.org/pdf/2612.03291v1)、[Petojević–Tamura](https://arxiv.org/abs/2611.39424)、[Plasma 目录](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/README.md) 只作邻近量词对照。C 中固定总和的分子单射有 [Tao](https://arxiv.org/abs/1909.03562)、[Weaver #9 v2](https://rstation.ai/problems/collatz/papers/9/v2) 先例。B、C 补查与具体依赖见各自开头。

## R70 旁支、真实终点和合并判据

2026-12-25 上海。[开工及八次补查](research/line_b/R70_fresh.md) · [B 低位](research/line_b/R70_pairs.md) · [C 相位](research/line_b/R70_angle.md)。[Weaver #202](https://rstation.ai/problems/collatz/papers/202) 的反例条件与固定正密度分开，[#429](https://rstation.ai/problems/collatz/papers/429) 的普通目标尾律不保证指定真轨。[#176](https://rstation.ai/problems/collatz/papers/176/v1) 倒数矩与本轮先合并再降幂区分。[#422](https://rstation.ai/problems/collatz/papers/422) 定理 5 对应几何参数 $1-2^{-\sigma}$，本轮只说明采用其部分绝对连续范围可使 $b_\sigma>0$，未据此作无条件推论。近邻与模类保留 [#355](https://rstation.ai/problems/collatz/papers/355)、[#374](https://rstation.ai/problems/collatz/papers/374)、[#375](https://rstation.ai/problems/collatz/papers/375) 的先例范围。[Sason–Verdú](https://www.ee.technion.ac.il/people/sason/ISIT17-ISSV-paper.pdf#page=3) 的最佳猜测误差作分组背景。主判据 L309、L310 从 L295、L297 推出，不新增平台稿、形式化或优先权断言。
