# T003：首轮文献初审与可用依赖图

执行日期：2026-11-28（Asia/Shanghai）。方案截点为 2026-11-27；本轮访问的是执行日可见记录。状态：初审完成，任务全部验收未完成。本报告不是六篇论文全篇证明审查或形式化重建。

## 阅读和能力

已阅读工作区当前主文件、十项任务、DEMO、历史更新说明及原始 Markdown 快照。可读写项目、运行 Python 任意精度计算、检索原始网页；当前命令环境未发现 lean 或 lake。未安装工具链、未编译外部形式化、未运行独立审查会话。下列“原文核对”仅指写明的范围，网站的通过记录仍属于外部证据。

## V001 / S001：增长门槛定理

- [Tao v7 原文](https://arxiv.org/html/1909.03562v7)、[版本记录](https://arxiv.org/abs/1909.03562)。页面显示 v7，2026-07-16；修订说明提到 Lemma 7.9 的中等排印错误修正。
- 已读：版本、摘要、导论中的映射和主要结论。精确输入是对每个 f:N→R 且 f(N)→+∞，例外集 {N:C_min(N)>f(N)} 对数密度零。
- C 为普通映射；本项目 T 的最小值相同，因为删去的奇数后偶数中间项比前一奇数大。到达 1 的关系相同，步数不同。
- 状态：陈述与版本已核对；首次下降证明、完整傅里叶估计及 Lemma 7.9 修正影响未逐行审计。不用于固定核心结论。V001 不能替代 A004、A006。

## V002 / S004：首次下降稳定性

- [GGM v2](https://arxiv.org/html/2111.06170v2)、[版本记录](https://arxiv.org/abs/2111.06170)。正式题名 Generalized Collatz Maps with Almost Bounded Orbits；作者 Felipe Gonçalves、Rachel Greenfeld、Jose Madrid。版本记录显示 v2，2022-11-20。
- 实读 Definition 1.2、Theorem 1.3、§3.1 Proposition 3.5，及 §4 的证明入口。奇数加速对象对应 p=2、q=3、r(1)=b；b=1、5 均满足互素、负平均对数漂移条件 q<4、模 2 条件和正性。
- 抽样为奇数窗口 [x^β,x^{αβ}) 上权重 1/n。停时首次≤x；失败概率 O(x^{-ε})；相邻幂窗口落点 TV 差 O((log x)^{-ε})；α、β 在固定的近 1 许可区间，x≥2。常数依赖固定映射和选定参数，未数值提取。
- 以上输入的完整数学式和应用核对见 T004。状态：定理陈述及 b=1、5 的适用性已核对；深层混合证明未完成全审。下游重建明确接受它为外部定理，不能称本项目重新证明了 V002。

## V003 / S005：经典前驱计数

- [Krasikov–Lagarias 原文 §6 Theorem 6.1](https://arxiv.org/html/math/0205002v1#S6)，Bounds for the 3x+1 Problem using Difference Inequalities；arXiv v1，2002-04-30；记录列 Acta Arithmetica 109 (2003), 237–258。
- 原文使用恰为项目 T_1 的快捷映射。对每个固定正 a、3∤a，存在 x_0(a)，所有 x≥x_0(a) 满足 π_a(x)≥x^0.84。这里阈值依赖目标，系数 1 是该定理较弱指数吸收常数后的陈述；不宣称目标统一阈值。
- 实读定义、Theorem 6.1、证明指向和表 2。证明调用 k=11、λ=1.7922310 的计算可行解；未取得或独立重算其完整精确线性规划证书。不能把表内约 0.84175 直接作为本项目已认证指数。
- 状态：经典已发表定理的原文陈述及映射可引用；本项目计算证明未复验。H002 的逻辑链已写入 T006，保留外部定理依赖。

## V004 / S006：密度存在预印本

- [Eldar Sultanow 原站 v3](https://www.preprints.org/manuscript/202610.2552)，Same Shadows, Different Forests: Cycles and Basin Densities of Collatz-Type Maps。页面显示 v3 于 2026-11-19 发布，为当前最新且未同行评审。
- 实读 Theorem 1 的完整六步证明、Theorem 2 的条件声明、Proposition 7(a) 的入口及自然计数附录入口；没有审完全部附录或全参数归约。
- Theorem 1 中 b=1、5 的完全不变集合推导由本项目重新展开于 T004，并补出误差传输。未发现该限定推导的缺口；它依赖 GGM。
- 自然密度 Theorem 2 明确依赖 Allikvere 的 uniform-measure first-passage analysis（其 §6）。这条新增输入没有在本轮被审计通过，A002 保持待证。正性、数值值及有效证书均不得沿用对数存在标签。
- 状态：限定参数的对数推导通过本会话自查，未独立审查；自然部分条件性。不能将此状态扩展到任意目标前驱密度或全篇其他声明。

## V005 / S007：正下自然密度与形式化边界

- [Lech Mazur 原稿 v1](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf)，2026-09-06；[发布与复现页](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)。执行日页面给出 source supplement v1.1。
- 实读 Theorem 1.1、§2 的非周期种子、Proposition 3.1、§4 去权重与计数、§6 形式化范围、Appendix A 的关键依赖；未逐行重建前篇所有解析估计。
- 定理为普通 C_1 前驱：∀固定 a>0、3∤a，∃c_a>0,X_a，∀整数 X≥X_a，#{0<n<X:n 轨道到 a}≥c_aX。不假定 a 收敛或非周期，不给跨目标常数、密度极限或一般目标时间界。
- 项目 T_1 版本须经 P_C(2a)⊆P_T(a)⊆P_C(a) 转换；完整证明见 T006 §3。其余主线的条件链不遗漏这一步。
- [精确形式命题页](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html) 已核对目标假设、ordinaryPredecessorSet、零步可达与 countBelow 定义；未读完整源文件。页面关联三条公开根定理，记录 Lean 4.30.0-rc2、提交 c290ac229b379d2b51026d3e86140496870d6f39，并报告只用 propext、Classical.choice、Quot.sound。
- [外部 evidence JSON](https://www.proofatlas.ai/sources/positive-lower-density-collatz-predecessors/commits/c290ac229b379d2b51026d3e86140496870d6f39/artifact.collatz.predecessors_positive_lower_density.v001.evidence.json) 的开头记录 buildStatus=passed、hasSorryAx=false 和三根命题。此为站方记录，非本地重现。
- 已定位源 ZIP，但当前网页读取工具返回不支持 application/zip；本轮未下载解包。原稿 Proposition 3.1 的聚合解析输入并非单独同名形式命题，必须继续追踪其前篇输入及 388 文件导入闭包，不能以门户的通过标签代替。
- 状态：论文局部证明和形式陈述对应已部分核对；完整输入、源码和构建未审计通过。V005 暂不作为本项目无条件输入；H001、H004 保留条件。这不是反驳或判定论文有误。

## V006 / S008：循环文献

- [Lagarias 原刊页](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/56/1/106574/the-set-of-rational-cycles-for-the-3x-1-problem)，The set of rational cycles for the 3x+1 problem，Acta Arithmetica 56 (1990), 33–53，DOI 10.4064/aa-56-1-33-53。
- 已核对书目信息。原刊下载入口本轮返回 403，未取得全文，故 V006 文献证明未审。没有因访问失败否定命题。
- 本轮只在 T008 直接核验已发现的有限循环边；一般 q|b 定理、旋转整性及 C002 未完成。

## 新增来源 S009（未审计）

[Allikvere 原始记录入口](https://zenodo.org/records/21499244) 由 S006 参考文献 22 定位。本轮未打开原稿或核查版本；只登记其角色为自然密度所需额外输入，不调用其结论。T003 续审必须补此项。

## 修正与撤回查询边界

检查了 arXiv 版本页、S006 最新版提示及 ProofAtlas 发布页；另检索了题名加 correction、GGM 编号加 erratum。有限查询未定位到需要撤销本轮限定调用的更正或撤回。它不构成不存在后续更正的证明；搜索结果里的其他新声明没有作为定理输入。

## 依赖图和可用性

```text
GGM Prop 3.5（接受为经典外部定理；深层证明未全审）
  └─ T004 完整传输 L003 ─→ A001：b=5 的两个吸引域对数密度存在
                     └─→ b=1 的 G 对数密度存在；尚不知值

上述输入 ─X─→ A002；需要自然抽样落点传输和失败界（S009 未审）
N001：长幂窗口对数稳定 + 二倍不变，不足以单独产生自然密度

S007 普通目标正密度（未完成全审）+ L004 映射包含
  └─[条件]→ V005 的项目版本
      ├─ A004 + H001 ─→ G001
      └─ B001 + H004 ─→ 无逃逸（C002 仍缺）

经典 KL Thm 6.1 + A005 + H002 ─→ G001
固定已证核心 + A006 + H003 ─→ A004
L005：若上对数密度(G)>0，统一幂上界的指数 η>1 不可能
```

已获得可逐行检查的传输推导、一个明确的计数传输反例和局部尺度约束；没有完整解决自然密度、V005 输入审查、B001 或 G001。首轮总体验收仍未完成，下一轮优先解包核对 S007 源码闭包并复查其解析输入，之后审计 S009；T004、T006 同时交独立审查者检查。
