# T003：源代码实取、388文件身份核验及自然密度输入定位

执行日期：2026-11-28（Asia/Shanghai）。本报告接续 T003_audit_v1，不覆盖旧报告。V005 的完整解析证明审计与本地形式构建仍未完成。G001 未解决。

## 1. 本轮实际执行

取得两份 [ProofAtlas 官方源包](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)，先核对整包大小与 SHA-256，再解包。解包前检查路径和符号链接；未直接执行下载包内的证明构建脚本。

| 源包 | 大小 | SHA-256 |
| --- | ---: | --- |
| positive-lower-density-collatz-predecessors-v1.1-source.zip | 55103 | 55ceb4df0cca17ae728dc65b30bf5077000e1b47f2dc322454eea9f637ac75b3 |
| positive-density-log-time-collatz-v2.1-source.zip | 914975 | 23f5cac4d66e696401144658752cf180a13ce70373a122f00693e1e1fe969c1f |

阅读并检查 assemble.py 后，使用本地已认证基线运行其静态组装程序；它没有调用编译器。组装得到 377 份基线、10份扩展、1份公开接口、1份审计程序，共389份 Lean 文件。实际公开接口的传递导入闭包是388份。

再运行源包 verify-assembly.py，并用本项目独立编写的静态检查脚本比较文件身份与官方 evidence JSON：**388/388 文件路径和 SHA-256 均匹配**；所有记录的本地导入均解析完成。证据见 evidence/source_audit.json、evidence/sources/acquisition.json、evidence/assembled/assembly.json。

静态扫描在去除嵌套注释和字符串后未发现 sorry、admit、sorryAx 或 axiom 声明；公开闭包未发现所扫描的原生/元编程入口。额外审计文件有一个 run_cmd，用于读取环境和列出依赖，已人工阅读；它不在公开接口的388文件闭包内。此类词法检查不证明任意元程序都被排除，也不能代替内核检查。

命令环境仍未发现 lean/lake/elan。本轮没有安装工具链，没有运行 Lean 编译、#print axioms 或 LeanChecker。外部 Mathlib 等122条不同导入不在上述388份本地源码身份检查范围；版本锁定文件保留，但外部依赖没有重新下载或构建。

## 2. 实际形式命题与数学依赖

已读公开接口 CollatzPredecessorDensity.lean 全文和 Verification/ReleaseAudit.lean。三个公开根命题与上一轮页面陈述对应；前驱定理的全部显式目标条件确为 a>0、¬3∣a，没有要求 a 收敛、非周期或额外密度假设。计数为不同的正整数 n<X，普通映射，允许零步到达。

重点阅读的调用链如下（路径均在 evidence/assembled/）：

```text
CollatzPredecessorDensity.predecessors_positive_lower_density
  → GeneralTargetPositiveDensity.generalTarget_predecessors_positive_lower_density
     ├─ GeneralTargetFrozenSeed.exists_generalTarget_uniform_twoThirds_seed
     │   ├─ GeneralTargetResidueCoverage：任意规定3进剩余类中的大非返回前驱
     │   └─ ExplicitUnitSupportedFrozenSeed：保留标记质量
     ├─ GeneralTargetTerminalCensus：非返回种子下去掉重复计数与辅助权重
     ├─ GeneralTargetPredecessorCount.generalTarget_publicCount_from_mass
     │   └─ 覆盖全部充分大截点的物理尺度区间
     └─ ExplicitNumericalSyracuseMixing.explicitSyracuseMixing_six
         → ExplicitNumericalPrimitiveDecay
         → ExplicitCanonicalPrimitiveCoefficient 等基线解析证明
```

源码将混合输入 hmix 从 explicitSyracuseMixing_six 构造出来，未把它留作公开主定理的假设。本轮只追踪和阅读上述关键层，并未逐行审完基线的全部更新过程、傅里叶估计和更新过程常数证明。

在主证明中，种子 R 先固定，m=132RC+1，质量下界 η=9(2/3)/(16·3^m)，最终系数 η/(32R)=3/(256R·3^m)，与纸面公式一致。R 的选择含一般非返回前驱的存在论证，因此不能据源码存在巨大显式表达式就宣布目标到常数的全程有效算法。

非返回计数层先证明相同起点到同一非返回祖先的命中深度唯一，再证明“祖先标签、起点”的配对可注入；多个祖先标签通过有限乘积求和处理。它没有直接假定不同深度产生不同起点。另已阅读纸面对应的种子/去权重部分；未发现这些局部接口的反例或额外隐藏前提。

普通到快捷前驱的 L004 仍必须使用。源码主定理是普通映射结果，本项目对目标 a 的 V005 需调用普通目标2a；不能以当前目标 a 的普通前驱集合直接等同快捷前驱集合。

**可用性结论**：源码已取得、整包及388文件身份已认证、三个公开陈述与关键调用层已核对；全解析证明和本地形式构建仍未通过本项目完整审计。因此 V005 不上调为无条件已核验输入，H001/H004 继续保留条件。没有发现足以否定 V005 的错误。

## 3. S009 已取得原始 LaTeX

通过 [Zenodo 原始 API 记录](https://zenodo.org/api/records/21499244) 取得 Jaan Allikvere，Almost all Collatz orbits attain almost bounded values in natural density v2，记录发布日期2026-07-22，并显示为该记录的最新版本。

从记录给出的文件链接下载 paper.tex（107915字节）与 README；与记录的 MD5 和大小比对通过，并另存 SHA-256。paper.tex 的 SHA-256 为 23d9cb265a4fccd4e60827b584f92e7d192ac643fe577657f515a3d54f4ad28a。原始记录、源文和下载日志均保存在 evidence/sources/，保留 CC BY 4.0 记录。对本轮实际取得的文件，不再标“原稿未读”。

实际阅读：§3 条件傅里叶衰减；§4 条件混合的陈述、粗尺度望远镜及条件/无条件粗律比较；§6 的参数、主定理、均匀起点估计、纤维事件转换、E′ 剩余类计数、边界替换、主核计算及结尾归一化。§4 接近尺度混合的完整技术证明、§5 丢番图输入的原始引用及§7 时间常数没有逐行全审。

该文 §6 Theorem 6.1（标签 thm:D）固定 b=1、α=1.001，声称普通均匀奇数窗口 [x^α,x^{α²}] 和 [x^{α²},x^{α³}] 的首次下降落点 TV 差 O((log x)^−c)，以及失败概率 O(x^−c)。这属于两个**普通均匀起点窗口之间**的比较；不能把陈述直接改写为普通与对数起点落点之间的比较。

一个已经核对清楚的测度区别：原文专门延长首次下降时间区间的上端点。对数抽样中可删去的顶部薄层，在普通均匀抽样中承载几乎全部质量；直接沿用 Tao 的顶部裁剪不成立。当前源文对此给出独立处理，后续审查必须保留该步骤。

## 4. 新的分析接口与反例

[L006 完整证明](L006_natural_density_transfer_v1.md) 给出：已有对数密度时，只需一个固定幂尺度的普通前缀比例稳定性 O((log X)^−c)，就可推出自然密度；无需先证明跨抽样测度的更强接口。把上述普通均匀首次下降定理用于完全不变指标，恰可导出该充分条件。

因此 b=1 的自然密度存在性可以登记为：接受 GGM 及 S009 Theorem 6.1 后，L006 给出完整分析传输。对 b=5，S009 定理未直接陈述参数版本，仍须核对偏移 b 的纤维同余、混合律和边界替换迁移。A002 保持待证；没有把固定参数1的定理自动用于5。

[N002 完整构造](N002_weak_power_stability_counterexample_v1.md) 更进一步否定弱化：存在真实整数集合，其对数密度1/2且 |D(X^e)−D(X)|=o(1)，自然比例却沿两列趋于1/4和3/4。故新增稳定性不能只写成未给强度的趋零误差。

## 5. 本轮依赖与下一步

```text
S007 已认证源包 + 388文件身份/接口静态核查
  └─ 仍缺：基线深层解析论证核查及本地实际内核构建
       └─ V005 仍条件性 ─→ H001/H004 仍条件性

GGM ─→ 已重建的对数密度
S009 §6 普通均匀窗口稳定（新预印本输入，完整审计未完成）
  └─ 完全不变指标传输 ─→ 普通幂尺度稳定
       + 对数密度 ─[L006]→ 自然密度

N002：把 L006 的可求和误差削弱成任意 o(1) 会失败
b=5：还缺 S009 型估计的参数迁移证明
```

下一项数学任务应对 b=5 逐项重建普通均匀首次下降估计，优先检查固定偏移的纤维同余和边界替换；形式任务则是配置固定工具链与依赖后真正构建公开源码闭包。独立审查和本地形式化均未执行，不能将本轮自查包装为独立审查。
