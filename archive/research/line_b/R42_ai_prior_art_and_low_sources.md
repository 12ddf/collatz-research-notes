# R42｜AI 辅助 Collatz 的先例与真实低源证书

2026-12-03（Asia/Shanghai）。续 [R41](R41_low_minimum_mergers.md)。先核对与本项目最接近的公开结果，再把有适用量词的 Lean 外部输入接入真实晚会合。以下是定向调查，未主张穷尽公共或未公开文献。

## 接续卡

- 直接先例已有：Valbuena 的真实盆地和小祖先能量，Weaver 的较小轨道首会合、有限源与落点质量，Nashida 始终避低。它们覆盖了当前方案中的若干关键入口。
- 待证仍是同一条逃逸候选主轨上，实际低源是否频繁绕旧晚会合。在调研到的最接近结果中，还没有该指定轨道上的供给下界。
- 本轮新增输入：Lau 的已通过公布的 Lean comparator 检验的固定奇单位有限首达计数。下方保留其有限截止、目标因子、奇步时钟及构建证据。

## [R42.1] 代表性公开结果与本项目的重合

| 项目与 AI 参与证据 | 精确可用的内容 | 与当前路线的关系 |
| --- | --- | --- |
| **Lech Mazur / ProofAtlas。** 作者披露 OpenAI GPT 通过 Codex 参与证明策略、计算和 Lean 形式化。 | 具有正下自然密度的一批起点，在 $10.46\log n$ 个通常步内抵达 1。发布方记录精确命题的 Lean 构建、无占位及公理检查。该稿仍标展示审查待完成。另一个由平台标为已接收的固定单位目标正下自然密度成果，是工作区早已采用的 V005。 | 有一个反例就有正下自然密度的非收敛源；如果证明往 1 的收敛集合上自然密度为 1，则可推出全猜想。后者的前提仍待证。仅有往 1 的一批正质量样本也不选择指定逃逸切分。 [对数时间原件](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/) · [固定目标原件](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) |
| **Kenny Lau / AxiomProver。** 作者披露 AxiomProver 产出并形式化了改进的数学。 | 对每个 $N$，奇源到 1 的基本显式计数 $\lfloor N/D_A\rfloor$，$D_A=2^{2^{2^{163}}}$。固定奇单位 $y$ 的版本至少 $\lfloor N/(D_Ay^{25/11})\rfloor$ 个正奇源 $n<N$，到 $y$ 的奇加速时钟不超过 $\lfloor3.4881\log(n/y)\rfloor$；另有独立上界的通常时钟见原定理。作者发布了本地 comparator 核对记录和 Palomar 登记。 | 适合将已见证的真低路线放大成有显式截止的一批有限源。本轮以奇单位的版本推导，不依赖任何目标能到 1 的假设。 [作者原稿与披露](https://hexagonmath.org/2610.00249v2) · [形式化及精确界](https://github.com/AxiomMath/CollatzPositiveDensity#main-results) · [登记](https://palomar-registry.org/entry?id=PALOMAR-2026-10-15-000013&version=1) |
| **Lucas Valbuena。** 原稿披露 OpenAI Codex 实质参与探索与写作。 | 固定单位真实盆地的自然密度和统一倒数下界。已核验的第 27–28 项进一步把截断柱平方能量分为有小祖先和没有小祖先两部分，前者的次线性与普遍最终周期等价，后者可剪掉。 | 这与 R38–R41 将高来源剪掉、只留小祖先的总体路线高度重合，且我们已直接采用其若干定理。其判据是掩蔽的柱平方能量，未提供 R38 沿同条假想逃逸逐层的真实新源下界。 [原稿与披露](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/tao-basin-densities.tex) · [Lean 对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) |
| **Hiroyuki Nashida。** 仓库披露 Lean 代码由作者指导 Claude Code 完成，给内核复验材料；作者未报告人类数学家同行审查。 | 任意源截止 $X$，全程留在 $M$ 以上的起点至多 $CXM^{-c}$，某绝对 $c>0$。此结果使用 Mazur 和 Shaik 已形式化的组成部分。 | 这是 R38.3、R40.6、R41.6 实际使用的全程高位尾。它给排除项的上界；R40.6 将它传到多个真实切分的独立有限源截止。 [Nashida 原件](https://github.com/harappa/collatz-fixed-barrier-power-saving#attribution-and-the-role-of-ai) |
| **Idris Ali Shaik。** 作者公开披露使用 ChatGPT/Codex 等辅助探索与形式化。 | 多对数下降陈述给普通自然密度几乎处处的低到达点，并带对数时间量级和峰高上界。原窗口 $ (\log n)^{A_{\rm FP}}f(n)$，$A_{\rm FP}\approx9.9911$、任意 $f(n)\to\infty$。不同版本的 Lean 覆盖见声明。 | 由大起点到低位置的总体降落。选定低标签之后，它的轨道是否走到某个移动高位切分，仍需另一条实际连接。 [作者论文及形式化](https://shaikidris.github.io/polylog/paper/) · [端点传输与 AI 披露](https://shaikidris.github.io/cet/paper/#use-of-generative-ai) |
| **rStation / Lyapunov Weaver。** 平台说明 rStation 是 AI 研究与审稿环境。 | 178/v1 研究与 R41.2 完全相同的首次遇到更小完整轨道的 $H(q)$，给总体生存率及截止 $X$ 下约至 $t\le\log_2 X$ 的计数。论文 12 定理 14 给固定门槛 $M$ 每一奇单位落点 $\gg X/M$ 真首达源（$X\ge CM$），定理 17 控制有限盆地**并集**。174 §5 已有 R41.4 固定组数的上升预算先例，且其预印本含更强的一般组数估计。 | R41 需 $q$ 为多对数、高目标为 $b$，其首会合钟至少为 $\log b$ 级，已越过上述 $X$ 可取 $q$ 量级时的窗口。定理 14 取 $M=q=\mathfrak m(q)$ 的确给比 R41.1 一般竞争下界更强的 $1/q$ 原子下界。未找到这些精确预印本定理的正式刊载或对应 Lean 检验，本项目将其保留为先例和重启线索。 [平台](https://dualverse.ai/station.html) · [较小源会合](https://rstation.ai/problems/collatz/papers/178/v1) · [首落点](https://rstation.ai/problems/collatz/papers/12) · [上升组](https://rstation.ai/problems/collatz/papers/174) |

另有和 R35–R37 的外部重合：Weaver 249 的 Theorem 1 统计从所有 $q\le H^{1-\beta}$ 的样本实际首越 $H$ 的各个不同端点，允许任意到达时间，并给全体的高度分布与计数。但这个起点范围接近线性幂，并未将端点绑定到指定逃逸射线。Weaver 28/v3 的延长非下降计数如获对应已刊或形式化输入，可替换 R37 的低见证指数 $h_*$ 为 $h_*-\gamma$（绝对 $\gamma>0$）。原因是 $q\le M$ 时，即使运行约 $(9/8)\log_2 M$ 个快捷步，最大增长也仍低于 $M^2$，而真正最小新源在命中前不能下降到自身以下。这是上界改进候选，未据此改命题状态。[首越端点论文](https://rstation.ai/problems/collatz/papers/249) · [较长计数 §8.2](https://rstation.ai/problems/collatz/papers/28)

本轮确认的是特定结果及其公开证据。Lean 检验的对象是对应声明，其范围同论文里的更宽解释及独立科学审查分别记录。未发现公开验收的经典 Collatz 全部证明或反例。与本轮核心最接近的作者也仍区别真实晚源、总体首降和完整猜想。

## [R42.2] 新的可直接调用输入：真实低点到同一有限截止的多源证书

取真切分 $E=P(b)\setminus P(a)$，$a,b$ 为先后相达的不同奇单位，$b$ 非周期。取任意有限组已认证 $Q\subset E$ 的奇单位源，假设每个 $q\in Q$ 是从自己到首次 $b$ 这段真路径的最低点，且 $q\le M$。在后缀最低点切分中，这等价于 $q$ 是自己的全程最低点。记 $t_q$ 为从 $q$ 首达 $b$ 的实际奇深。令 $\gamma=25/11$ 和 $D_A=2^{2^{2^{163}}}$。在同一个截止 $X$ 下，有
$$
\boxed{\quad
 X\ge 2D_A(CM)^\gamma\ \Longrightarrow\
 \frac{\#\{\,1\le n<X:n\text{ 奇},\ n\in E,\ 
              \tau_b^{S}(n)\le \max_{q\in Q}t_q+1+\lfloor3.4881\log X\rfloor\,\}}{X}
 \gg D_A^{-1}\sum_{q\in Q}q^{-\gamma}.
 \quad} \tag{42.1}
$$
这里 $C=2^{20}/3$ 足够，空集略过。可给不同 $q$ 保留更精细的时钟上界 $t_q+1+\lfloor3.4881\log(n/u_q)\rfloor$。

证明。把各 $q$ 至 $b$ 的奇路径并成有限有根树。令树中每个顶点 $v$ 的权 $w(v)$ 为其上游标记 $q\in Q$ 的 $q^{-\gamma}$ 中的最小值。沿树边到根权不增。在标记 $q$ 上，任何其他标记 $q'$ 若能到它，则 $q'\le q$，因为 $q'$ 在到 $b$ 前从未低于自身，故 $w(q)=q^{-\gamma}$。设 $d^-(v)$ 是树中直接向 $v$ 的入度。将每个内点与其孩子比较并望远镜求和，
$$
\sum_{\mathrm{内点}\ v}(d^-(v)-1)w(v)
 \le \sum_{\mathrm{叶}\ v}w(v)-w(b).
$$
每个叶都在 $Q$。因此入度至多 4 的标记承载至少 $3/4$ 的总标记权。对每个这样的 $q$，从指数 $3,\ldots,20$ 的六个合法单位奇父中选一个 $u_q$，避开有限树及 $a$ 的轨道。它满足 $q\le u_q\le Cq$。R38.1 给各 $P(u_q)$ 两两不交且都落在 $E$。

对每个 $u_q$ 应用 Lau 的奇单位固定目标声明，保证至少 $\lfloor X/(D_Au_q^\gamma)\rfloor$ 个正奇源 $n<X$ 在 $\lfloor3.4881\log(n/u_q)\rfloor$ 个奇步内到 $u_q$。目标非周期，路径续上 $u_q\to q\to b$ 给真实首达并保持绕旧。统一截止令各下整至少是其参数一半。加不交各组即得所求。若只需要单个 $q$ 的结论，可用同一证明且不需要自最低条件。若要求每个源的全程最低值 $\le M$，这一性质也成立，因为它实际经过 $q\le M$；本证明未要求等于 $q$。

同一加权树使用 $q^{-1}$ 及 Valbuena 已有的密度下界，还给 $d(E\cap\{\mathfrak m\le M\})\gg\sum_{q\in Q}1/q$。前者有统一、显式但极大的有限起算和实际奇深；后者有较好的权指数。两者都从已有的真 $q\to b$ 路径出发。尤其 $\sum_q q^{-\gamma}<\infty$，单靠这一保守保证无法逼出 (38.4) 的发散。外部输入只用已通过 comparator 的普通/奇时钟联合声明之奇时钟部分，对照人写的 Challenge 中精确标识 $\mathtt{positive\_density\_collatz\_and\_collatzAccel\_reaches\_of\_coprime\_six}$。[Lau 作者数学原稿](https://hexagonmath.org/2610.00249v2) · [Challenge 量词](https://raw.githubusercontent.com/AxiomMath/CollatzPositiveDensity/main/Challenge/Basic.lean) · [comparator 发布记录](https://github.com/AxiomMath/CollatzPositiveDensity#formal-challenge)

## [R42.3] 所有不交的新源实路径可共同作稀疏普查

令 $h_*=H_2(\log_3 2)<1$。考虑任一族两两互不相交的、没有重复点的正整数快捷路径 $\gamma_i$，每条从一个真实自最低点 $q_i=\mathfrak m(q_i)$ 起始。路径可截在任意位置。可对不交真实切分各取一条完整 $q_i\to b_i$；也可同时取不同自最低源在首次碰到任意更小完整轨道之前的所有简单前段。后一族逐点不交，因为任一位置的全时最小前驱必须等于对应的 $q_i$，见 R41.2 的定义。

令 $A(Y)$ 计整个并集中不大于 $Y$ 的顶点。记 $m=\lfloor\log_2Y\rfloor$。至多 $m\,\#\{i:q_i\le Y\}$ 个顶点离所属路径的终端不足 $m$ 步，因为全路径 $\ge q_i$。其余顶点的 $m$ 步像仍在这个并集中，且两两不同。由 R37/R19，自最低起点数为 $O(Y^{h_*}(1+\log Y)^{-3/2})$，因此终端误差为 $O(Y^{h_*}(1+\log Y)^{-1/2})$。

若一段 $m$ 步有 $k$ 个奇出发，则 $x\le Y$ 有 $T^m(x)\le 3^k 2^{-m}Y+(3/2)^k-1<3\cdot3^k$。所以 $k\le\log_3(Y/6)$ 的点的像计在 $A(Y/2)$，无重复。余下 $k\ge(\log_3 2)m-O(1)$ 的奇偶词数为 $O(2^{m h_*}/\sqrt{1+m})$，由 Stirling 及高侧相邻二项式系数的几何比得出。每词是一个模 $2^m$ 的精确柱，源窗中每柱至多常数枚。故
$$
A(Y)\le A(Y/2)+O\big(Y^{h_*}(1+\log Y)^{-1/2}\big).
$$
逐二分层相加给出 $A(Y)\ll Y^{h_*}(1+\log Y)^{-1/2}$，进而
$$
\boxed{\quad
  \sum_{\substack{x\in\bigcup_i\gamma_i\\x\ge M}}\frac1x
   \ll M^{h_*-1}(1+\log M)^{-1/2}.
 \quad} \tag{42.2}
$$
这是整个真实路径族而非逐路径的上界，不要求共同时钟或控制总路径长。它直接来自真实奇偶编码、R37 的自最低点计数和全族路径的实际不重合，无须增加盆地密度或全程避低输入。特别地，在不交切分中，从真正自最低点起的每层一条路径，其高度倒数加总已由此机制统一封顶。后续应优先估计真正由多条源合成的有限比例，而不是重复盯同一低路径。

**低位重复访问的临界权。** 对两两不交的真切分，从自最低 $q_i$ 到 $b_i$ 取每条真实路径。固定 $P>0,C_0\ge1$，限制在 $q_i\le(\log b_i)^P$ 的切分，记 $L_i(C_0)$ 为该路径落在 $[q_i,C_0q_i]$ 内的实际快捷状态数。则
$$
\boxed{\quad\sum_i L_i(C_0)\,q_i^{-h_*}<\infty.\quad} \tag{42.3}
$$
为证此式，只取 $q_i\in[M,2M)$。在 $M\le Y\le2C_0 M$ 内任一 $x\le Y$ 距目标至少 $m=\lfloor\log_2Y\rfloor$ 步，因为 $b_i\ge\exp(M^{1/P})$，而 $m$ 步最大增长仍只是 $M$ 的固定幂。故此处无 (42.2) 的端点误差。同时留在路径上的前缀状态至少 $M$。由 R39.1 的统一正修正乘积，$K_j-j\log_3 2\ge-O_{C_0}(1)$ 对全部 $j\le m$ 成立，其中 $K_j$ 是前 $j$ 个快捷步中的奇出发数。若 $m$ 步像大于 $Y/2$，前一论证还给 $K_m-m\log_3 2\ge-O(1)$。沿用 R37.3 的 Bernoulli 倾斜与 Mallein 已刊引理 3.7，对最终高度的上部按单位格求和，满足这两个约束的字数为 $O_{C_0}(Y^{h_*}(1+\log Y)^{-3/2})$。对较小像仍用物理路径的单射，逐次对 $Y/2$ 归纳至 $Y<M$。结果是
$\sum_{M\le q_i<2M}L_i(C_0)\ll_{C_0} M^{h_*}(1+\log M)^{-3/2}$（有限早壳并入常数）。以 $M=2^j$ 再求和即得。R37.5a 只对每层一个低点计临界权；(42.3) 允许在同一条路径上把实际、反复出现的低位访问一起计入。如果能从假想逃逸强制这一强化权发散，可直接得到矛盾。[R37.3 计数](R37_height_cut_minimal_source.md) · [Mallein 引理 3.7](https://www.math.univ-toulouse.fr/~bmallein/publications/brwi.pdf#page=14)

## [R42.4] 更精确的优先权范围

Weaver 12 的首落点下界若成立，亦可推出 R40.6 的后缀最低点切分子情形。把有限窗 $[1,X]$ 中最低点属于指定单位标签集合的奇源取出，把奇非单位 $y$ 换成 $4y+1$（同一后继、较大起点、不改其单位最低点）。选 $L=4X+1$，为留下的各单位源分别套用固定 $L$ 的首落点下界。各落点不交，先前均高于 $L$，故传输后最低点标签保持。再用偶提升，得有限比例由该组标签的真实最低点质量控制。非单位最低点的原子只有其纯偶提升，各层独立比例可用这些自最低点倒数的总和处理。配上 Nashida 的尾界即覆盖后缀最低点版本。这是从该预印本推得的关系，R40.6 原证明只用已登记的输入，并允许任意真实非周期切分；一般情况下低标签可出现在目标以后，直接复制落点不保证避开旧目标。[Weaver 定理 14、推论 16](https://rstation.ai/problems/collatz/papers/12)

- 另一个归属明确的对照是 freelan_lab 195/v2。原稿 §9 记录 GPT-based Codex 找论证，Codex 与 Claude 评阅，Claude 复查并写核查脚本。它给覆盖所有低根逆射线的有限高度切集，倒数花费 $O(1/\log Y)$，用于区分倒数容量的逆流与真实盆地质量。该预印本不涉及 R38 的正向相邻盆地差集，没有当作证明输入。[逆图倒数切集及披露](https://rstation.ai/problems/collatz/papers/195)
- Lau 原稿的选块证明保留了部分实际高度，已定位到 $\mathtt{Terminal/ULower}$、$\mathtt{Seed/EndpointLowerGrowth}$、$\mathtt{OrdinaryTime/OrbitLarge}$ 的对应声明。可尝试由这些输入给一个直接保留最低点的统一有限首落点证书。公开总定理的谓词只保证到达时间，要使此前所有状态高于门槛，还需核对经保持高度的反读词到奇源去重的完整选取，本轮尚未使用此强化。[Lau 正文](https://hexagonmath.org/pdf/2610.00249v2) · [形式化](https://github.com/AxiomMath/CollatzPositiveDensity)

## 核查范围

内存 Python 对 269 个真实非周期切分核对了 385 个有限段最低点标记及其 385 条受保护旁支，检查加权入度和、回避旧目标、以及相互不可前达。另以 563 条两两不交的真实有限相对低位路径，在八个截止下核对 R42.3 的边界、低奇数步单射、高奇数步计数三项精确分解。有限样本传输只核对路径结构，未运行 Lau 的巨大统一数值截止。没有把有限实验当作未知自最低点或逃逸存在的证据。文献对照是定向搜查，未作全部外部论文的新一轮审计。
