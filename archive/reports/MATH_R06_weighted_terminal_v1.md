# R06｜终末分支的加权调和界与原始证据复核

2026-11-28，Asia/Shanghai。接续 `collatz_workflow_starter` 的第五轮。`new-chat/work/collatz_update` 中的 `original` 和 `staged` 保存教学版与方案整理版，本轮以研究包现行 `02_STATE.md`、`07_WORK_GUIDE.md` 和 `research/line_a/HIGH_DESCENT_REMAINDER.md` 为依据。

## L018｜允许任意多次下降的终末分支估计

令 $C_1$ 为普通映射，$T_1$ 把奇步与紧随其后的一次除 2 合并，$S_1(v)=(3v+1)/2^{\nu_2(3v+1)}$ 迭代正奇数。令 $G=\{n\ge1:\exists k\ge0,\ T_1^k(n)=1\}$。以下 $J,D,A$ 只在 $G$ 中的非 2 幂起点上定义。取其奇数部分，沿 $S_1$ 迭代至第一次到 1。最后一个大于 1 的奇数为 $w_j=(4^j-1)/3,\ j\ge2$，记 $J(n)=j$。沿途在末次到 1 **之前**，令 $D(n)$ 数 $r=\nu_2(3v+1)\ge2$ 的奇数步，$A(n)$ 数 $r=1$ 的奇数步。两种计数均略去初始偶数步与最后一次到 1 的奇数步。

设 $t=33/32,\ z=9/32,\ \rho=\log(t)/\log(1/z)>0$。对每个整数 $j\ge2$，有全范围估计
$$
\boxed{\sum_{J(n)=j}\frac{t^{D(n)}z^{A(n)}}{n}\le560\,4^{-j}.}\tag{1}
$$
特别地，
$$
\boxed{\sum_{\substack{J(n)=j\\A(n)\le j+\rho D(n)}}\frac1n\le560(8/9)^j.}\tag{2}
$$
对每个固定 $p\ge0$，这个轨道子类的全体 $J(n)^p/n$ 可求和。结论是关于真实整数的无限级数，使用初等同余和正项几何级数。适用参数为 $b=1$。证明由本轮作者自查，独立审查与 Lean 形式化待做。

### [P0601] 逆边与相对权重

固定奇数 $v>1$。每条合法的 $S_1$ 逆边为
$$
v\longrightarrow w=(2^r v-1)/3,\qquad r\ge1,\quad 2^r v\equiv1\pmod3.
$$
该条件使 $w$ 为大于 1 的正奇整数，且 $3w+1=2^r v$ 保证赋值恰为 $r$。若 $3\mid v$，逆树在 $v$ 处没有奇数子点。若 $v\equiv1\pmod3$，合法 $r$ 是正偶数。若 $v\equiv2\pmod3$，合法 $r$ 是正奇数。

取 $f(v)=1/(v-1)$。沿逆边，
$$
\frac{f(w)}{f(v)}
=\frac{3(v-1)}{2^r v-4}
\le3\,2^{-r}\quad(r\ge2).
$$
这一步用 $2^r\ge4$。$r=1$ 要求 $v\equiv2\pmod3$，所以 $v\ge5$，比值 $3(v-1)/(2v-4)=\tfrac32(1+1/(v-2))\le2$。如果还要求 $3\nmid w$，则 $v=5$ 的子点 $3$ 被排除，故 $v\ge11$，比值至多 $5/3$。

### [P0602] 内部边的严格收缩

给 $r\ge2$ 的边乘权 $t$，给 $r=1$ 的边乘权 $z$。记 $L$ 为按这些权对全部合法子点求和的正算子，$K$ 为仅对 $3\nmid w$ 的合法子点求和的正算子。任何 $3\mid w$ 的子点可以作为起点被计入，且无法继续向逆向延伸。

当 $v\equiv1\pmod3$，模 9 的 $2^2,2^4,2^6$ 穷尽三个模 3 等于 1 的单位。因 $v^{-1}$ 也属于这三个单位，$r=2,4,6$ 中恰有一个使 $2^r v\equiv1\pmod9$，对应 $3\mid w$。按 [P0601] 控制保留边，且从正偶数 $r$ 的几何上界中删去相应的一项，故
$$
(Kf)(v)/f(v)\le t\left(\sum_{l\ge1}3\,2^{-2l}-3/64\right)
=t(61/64)=2013/2048.
$$
当 $v\equiv2\pmod3$，$r\ge2$ 部分只取 $r=3,5,7,\ldots$，其几何上界之和为 $1/2$。加入可继续的 $r=1$ 边，得到
$$
(Kf)(v)/f(v)\le t/2+(5/3)z=63/64.
$$
对 $3\mid v$ 两算子均为零。因此 $Kf\le qf,\ q=63/64$。末端算子 $L$ 把所有实际子点算回去。两种非零剩余类的上界分别是 $t$ 与 $t/2+2z=69/64$，所以 $Lf\le(69/64)f$。

这里利用的是模 9 在每一层都排除一个可继续的偶指数分支，以及奇指数分支基重较小。每层估计逐点成立，因而允许顶点的 3 进位置随整个逆路径变化。

### [P0603] 全路径求和与起点覆盖

对任意奇数根 $v>1$，长度 $m\ge1$ 的合法逆路径，除最后一边外，其子点均须能再延伸一边。因此，对长度 $m$ 的全部路径，将边权乘积乘以末端 $f$ 后求和，恰为 $K^{m-1}Lf(v)$。由正性，它至多为 $(69/64)\,q^{m-1}f(v)$。再将长度 0 的根计入，
$$
f(v)+\sum_{m\ge1}K^{m-1}Lf(v)
\le\left(1+\frac{69/64}{1-63/64}\right)f(v)=70f(v).
$$
全部项非负，可先按长度求局部和，再取单调极限。

取 $v=w_j$。终末分类来自 $S_1(u)=1$ 等价于 $3u+1=2^r$，而模 3 给出 $r=2j$，$r=2$ 只给 $u=1$。每个终末标签为 $j$ 的奇数起点到 $w_j$ 只有一次命中，命中后下一奇数为 1。逆路径穷尽这些奇数起点，且每条路径的权就是 $t^Dz^A$。比较 $1/u\le f(u)$，把奇数起点的所有偶数提升 $2^\ell u$ 算回去恰乘 $\sum_{\ell\ge0}2^{-\ell}=2$。因此左侧 (1) 至多 $140f(w_j)$。对 $j\ge2$，$f(w_j)=3/(4^j-4)\le4\cdot4^{-j}$，得 (1)。

### [P0604] 可消去的轨道子类与明确的剩余

当 $A\le j+\rho D$，由 $t z^\rho=1$ 得 $t^Dz^A\ge z^j$。将 (1) 除以 $z^j$ 即得 (2)。乘以 $j^p$ 后仍是可求和序列。以 $\mu_N(\{n\})=1/(nH_N)$ 抽样，$H_N=\sum_{n=1}^N1/n$，上述子类的 $J^p$ 加权质量为 $O_p(1/H_N)$。

这个区域包含确实发生的任意大 $D$。只要 $3\nmid j$，就有 $3\nmid w_j$，因为 $4^j\equiv1+3j\pmod9$。对每个不被 3 整除的奇数 $v$，合法的 $r\ge2$ 中只有一个模 6 的类会产生 3 倍数子点，总能另取合法 $r\ge2$ 继续逆路径。沿这类路径可实现每个 $D\ge0$ 且 $A=0$。

设 $a=\log(\log3/\log2)$，沿用 R05 的 $B_*(j)=(\log j-2\log\log j-\log(2/(a\log4)))/a$。把 R05 的预算类和本轮子类一并消去后，原终末尾量等于
$$
\lim_{L\to\infty}\limsup_{N\to\infty}\mu_N\!\left\{n\in G:
J(n)>L,\ D(n)>B_*(J(n)),\ A(n)>J(n)+\rho D(n)\right\}.\tag{3}
$$
两类被消去的总质量均为 $O(1/H_N)$，所以每个固定 $L$ 的内层上极限相同，无需交换极限。集合中只取非 2 幂起点。式 (3) 是否为零仍未知，当前也无法据此得到 B001 或 G001。

### [F0601] 用同一势函数直接取消上升步折扣

若令 $z=1$，在节点 $v=11$ 已有可继续的 $r=1$ 边 $11\to7$，其一项就使 $Kf(11)/f(11)\ge5/3$。因此，以 $f(v)=1/(v-1)$ 做逐点单步收缩，取消全部上升步折扣的路线有明确障碍。要继续推式 (3)，一个具体接口是联合控制较长的逆 $r=1$ 段和后续逆下降，保留 `HIGH_DESCENT_REMAINDER.md` 中模 $2\cdot3^k$ 的限制与不同层之间的状态依赖。

## 原始资料与 Lean 覆盖范围

### [E0601] Mazur 原稿与发布源

阅读了原稿 v1.0 的 Theorem 1.1、Corollary 1.2、Proposition 3.1 及第 4–5 节的计数和条件推导。原稿定理针对每个固定 $a>0,\ 3\nmid a$，允许 $c_a>0$ 和截点依赖 $a$，对每个充分大的整数 $X$ 计数互异的 $0<n<X$。普通映射 $C_1$ 与项目快捷映射的关系为 $P_C(2a)\subseteq P_T(a)\subseteq P_C(a)$，因此移植正下自然密度时应使用普通目标 $2a$。论文的解析重点仍是 Proposition 3.1 的加权逆路径输入和附录 A 所引的混合、保留质量及所有大尺度覆盖。Lean 主调用中混合项由 `explicitSyracuseMixing_six` 产生，从公开声明的类型看，混合估计并未作为调用者额外假设。底层混合证明未逐行通审。[Mazur 原稿](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf)

本地实际重算压缩包和公开清单的身份。附录源码 v1.1 为 55,103 字节，SHA-256 为 `55ceb4df0cca17ae728dc65b30bf5077000e1b47f2dc322454eea9f637ac75b3`。基线 v2.1 为 914,975 字节，SHA-256 为 `23f5cac4d66e696401144658752cf180a13ce70373a122f00693e1e1fe969c1f`。与发布页一致。对旧包保存的官方清单逐文件重算字节数与 SHA-256，组装目录中 388/388 条匹配。公开入口 `CollatzPredecessorDensity.lean` 的 SHA-256 为 `eb5aef151a767622d1a28ee0dce1473e8b85aafa30f434809462193fa1d383f9`，也与现行发布页一致。[ProofAtlas 源包与复现入口](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)

### [E0602] 三个公开 Lean 命题

阅读 `CollatzPredecessorDensity.lean`、`Verification/ReleaseAudit.lean` 及 `Reaches`、`collatzStep`、`natCount` 的定义。核对了正起点、严格上截点、零步可达和普通一步 $3n+1$ 的约定。

| 公开声明 | 核对所得 |
| --- | --- |
| `predecessors_positive_lower_density` | 对固定正的 $3\nmid a$ 有最终线性下界，允许每个目标有自己的常数和截点。 |
| `nonconvergence_positive_lower_density_of_counterexample` | 若存在正反例，所有正反例组成的集合有正下自然密度。 |
| `universal_reaches_one_of_arbitrarily_dense_convergence` | 若对任意 $\varepsilon>0$ 和任意截点下限，都能找到比例至少 $1-\varepsilon$ 的更大正截点，则全部正整数到 1。上自然密度为 1 即给出这个前提。 |

发布方报告过两个构建范围。早期补充材料记录重新编译 11 个扩展、支持及入口模块。现行页面另报告在提交 `c290ac229b379d2b51026d3e86140496870d6f39` 对 388 份本地导入闭包使用 Lake 构建并审计三个根，复用锁定的 Mathlib 等第三方编译依赖。记录中的逻辑公理为 `Classical.choice`、`Quot.sound`、`propext`，未报告 `sorryAx`。发布站列出的审查属于其发布审查。本机未找到 `lean`、`lake`、`elan`，本轮无本地内核构建、无独立 LeanChecker。源码身份与声明对齐已复核。项目中 V005 和由它给出的 H001/H004 仍保留外部输入条件。[ProofAtlas 精确声明与构建记录](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html)

### [E0603] 吸引域预印本和首次下降输入

Sultanow 现行 v3 标明尚未经同行评审。其 Theorem 2 的一般参数自然密度结论以 Allikvere 第 6 节分析为条件，原文第 2 节的机器核验小节明确将 Lean 覆盖限定于有限动力学，并列出不在覆盖内的 Theorems 1–2 和 Proposition 7 的无限密度结论。另核对 Prop. 7(a) 的独立步骤。对非周期目标，固定下降门槛 $x\ge a$ 且成功下降时，原文把指标传输可能失效的事件限制在落点等于目标的奇数部分，再引用 GGM 证明中的低落点估计。这个固定目标步骤不能拿来控制 $a$ 随 $X$ 增长的尾量。[Sultanow v3 原文](https://www.preprints.org/manuscript/202610.2552)

Allikvere v2 的本地 `paper.tex` 与 `README.md` 的字节数及 MD5 均匹配已保存的 Zenodo 记录，分别为 107,915 字节、`17a3eeaa7f2a47da78ff5fb5325e04dd` 和 1,454 字节、`ed68e895e199f48be018c6024acdacf3`。本轮在线 Zenodo 页面与 API 未能打开，所以在线最新版本未重新确认。读取本地第 6 节的 Theorem 6.1，验证它比较的是 $b=1,\alpha=1.001$ 的两个普通均匀奇数窗口，未将其视作 $b=5$ 的无条件输入。[Allikvere v2 原始记录](https://zenodo.org/records/21499244)

版本页显示 Tao 当前为 arXiv v7，Gonçalves–Greenfeld–Madrid 为 v2，Krasikov–Lagarias 的 arXiv 记录仍为 2002 年版本。本轮依赖链重点是上述预印本边界，L018 无需调用这些文献结果。未重审循环论文正文。[Tao 版本页](https://arxiv.org/abs/1909.03562) · [GGM 版本页](https://arxiv.org/abs/2111.06170) · [Krasikov–Lagarias 版本页](https://arxiv.org/abs/math/0205002)

## 可复核记录

- 数学证明步骤 P0601–P0604，适用范围 F0601。上一轮 R05 的低下降估计通过快速逐式复阅，未发现影响 (3) 的缺口。这次阅读仍记为局部复核。
- 证据文件位于原研究包 `evidence/2026-11-28_round2`。检查用 `Get-FileHash -Algorithm SHA256` 及 Python 标准库按官方清单逐项重算路径、字节数与哈希，没有覆盖原文件。Lean 审计读取源码和发布记录。源包脚本未运行。
- 用有理数核对了 q、末端权和 560 等常数。未进行轨道枚举、仿真或 $(3x+5)$ 复算，也未调整猜想状态。
