# Collatz R36｜纪录反向首出质量的真实来源

2026-12-02（Asia/Shanghai）。续攻 [R35 (35.1)](R35_record_reverse_exit.md)。沿用 $S,P,d,F(b),J(b)$ 和 $L(b)=\lceil2\log b\rceil$ 的定义。以下是研究检查点。目标下界仍开放。

## [R36.1] 短连接端点只有幂次多，整窗相加的倒数仍趋零

任取固定 $C>1$ 和 $0<\lambda<1/\log(3/2)$。令 $H=\lceil\lambda\log b\rceil$，
$$
A_{b,H,C}=\{u\text{ 为正奇数}:u\le Cb,\ S^s(u)=b \text{ 对某 }0\le s\le H\}.
$$
对充分大正奇 $b$，一致有
$$
|A_{b,H,C}|\ll_{C,\lambda}(3/2)^H . \tag{36.1}
$$
证明：真实 $s$ 步的仿射式是 $b=3^s2^{-R}u+B$，$R\ge s$ 为总赋值。由每步斜率至多 $3/2$、平移至多 $1/2$，有 $0\le B\le(3/2)^s-1$。这个上界对所有 $s\le H$ 均小于 $b/2$。因此 $A=3^s2^{-R}\ge 1/(2C)$。同一 $R$ 的起点 $u$ 落在长不超过 $A^{-1}((3/2)^s-1)$ 的一个实区间。合法 $R$ 为一个整数区间的子集，$\sum_R A^{-1}\le4C$ 由几何和得到，其个数 $O_C(s+1)$。按各区间最多「长度加一」枚举整数，再对 $s$ 求和，给 (36.1)。整个证明未使用首出、留低、单位或非周期条件。

对 R35 的 $F(b)$，取 $C=100,\lambda=2$ 即有
$$
|F(b)|\ll b^{2\log(3/2)},\qquad
 \sum_{u\in F(b)}\frac1u\ll b^{-\kappa},\qquad
 \kappa=1-2\log(3/2)>0. \tag{36.2}
$$
因此，就算将形如 $c/u$ 的逐目标密度下界在整组单位出口上全部累加，得到的保证仍趋零，乘固定对数幂也一样。它是对有限端点算术的限制，不是 $J(b)$ 的上界。所有长至 $L(b)$ 的连接上的状态还满足
$$
x+1\ge (b+1)(2/3)^{L(b)}\gg b^\kappa,
 \tag{36.3}
$$
因为 $S(x)+1\le(3/2)(x+1)$。故每个连接是完整的高段。

## [R36.2] 真实调和源几乎不会在首入高度层后立刻命中这批出口

令 $Q_y$ 为真实轨道首见 $\le y$ 的正奇数，失败值为 $\partial$。固定 $0<\theta<1/\log(3/2)-2$。若源在 $Q_{100b}$ 后 $\lfloor\theta\log b\rfloor$ 个实际奇步内命中 $F(b)$，再加至多 $L(b)$ 步便命中 $b$。所以 $Q_{100b}$ 落在 $A_{b,H,100}$，其中 $H=\lceil(2+\theta)\log b\rceil$。事件的源上极限调和概率为
$$
O_\theta((\log b)^{-c})\qquad (b\to\infty). \tag{36.4}
$$
这是 R10 L026 整组首落点上界的直接应用。集合 (36.1) 在高度 $100b$ 的计数比例按固定正幂下降。约定 $Q_{100b}=\partial$ 不计作命中。这里的计数比例只作用于真实的首次落点，未替换任意后期相交的来源权重。[R10 L026](../../reports/MATH_R10_landing_certificates_v1.md)

## [R36.3] 正比例目标可化为固定低种子的真实到达

由 (36.2)，从 $b$ 变化得到的全部 $F(b)$ 都满足同一条 $\#(F(b)\cap[1,Y])\ll Y^{1-\kappa}$ 界。对于 $Y<b$ 左边为零，$Y\ge b$ 则直接用 (36.2)。单点集 $\{b\}$ 同样有一致的稀疏界。

R16 P1601 在转普通计数以前证明了如下调和上界。固定 $M$ 和任一集合 $B$ 后取源截点 $X\to\infty$，则
$$
\limsup_{X\to\infty}\mu_X\{Q_M=\partial
     \text{ 或在 }Q_M\text{ 前访问 }B\}\ll(\log M)^{-a}. \tag{36.5}
$$
此处常数对有共同幂次稀疏指数和常数的 $B$ 统一。R16 第一段只通过短步各物理高度带中的稀疏计数使用 $B$，界是给定稀疏包络后统一的；下移尺度使用对一切有界落点测试统一的总变差。偶源的初始除二对固定有限 $F(b)$ 可直接忽略，或用幂次稀疏给出的倒数和统一界。先固定 $M,b$ 再取源极限，所得常数与 $b$ 无关。这里使用的是 R16 证明内的调和估计，普通时间结论并不涵盖此事件。[R16 P1601](../../reports/MATH_R16_sparse_witness_v1.md)

记 $\pi_M(q)$ 为全体源的调和 $Q_M=q$ 极限，$q\le M$ 为正奇数。存在性也可直接照 R17 P1703：当 $n>z\ge M$，$Q_M=q$ 的指标是 $D_z(Q_z(n))$ 的有界测试，失败读作零；窗口、两宽度及恢复偶源步骤照用。于是
$$
\begin{aligned}
 J(b)&=\sum_{\substack{q\le M,\ q\ {\rm odd}\\
             q\ \text{的真轨命中 }F(b)}}\pi_M(q)
       +O((\log M)^{-a}),\\
 d(b)&=\sum_{\substack{q\le M,\ q\ {\rm odd}\\
             q\ \text{的真轨命中 }b}}\pi_M(q)
       +O((\log M)^{-a}) . \tag{36.6}
\end{aligned}
$$
这些正向续跑事件的来源始终是真整数。访问发生在入低以前或根本未入低时，全部由 (36.5) 支付。若 $M=\lfloor b^{1/10}\rfloor$，命中 $F(b)$ 的源除 $O((\log b)^{-a})$ 的调和质量外，先到 $\le b^{1/10}$ 的奇点，再上到出口 $u>b$，最后在 $L(b)$ 步内到 $b$。爬升段至少有 $(0.9/\log(3/2))\log b-O(1)>2\log b$ 奇步，末段全在 (36.3) 的高处。这刻画的是实际源的时序。

在 R35 原来的合格条件与 $d(b)\ge\varepsilon$ 下，(35.1) **等价于**每个充分高的 $b$ 都有某个 $\le M_\varepsilon$ 的正奇单位 $q$ 命中 $F(b)$，其中 $M_\varepsilon$ 与 $b$ 无关。

- 若 (35.1) 成立，选固定 $M$ 使 (36.6) 误差小于 $\eta_\varepsilon\varepsilon/2$。必有一个低奇点命中 $F(b)$。若它是 3 的倍数，先走一次 $S$ 便得到单位点，放大固定上限至 $2M+1$ 即可。低种子本身不在 $F(b)$。
- 逆向，$P(q)\subseteq P(F(b))$ 故 $J(b)\ge d(q)$。按已采用的 V005，有限单位种子有一个正的最小密度。又 $d(b)\le1$，得 (35.1)。

特别地，若 $b$ 是同一条逃逸射线上的越来越晚的纪录，固定一批低种子不可能供给所有这些旁支。凡能命中任一 $F(b)$ 的种子都会并入逃逸射线，其首次会合之前的路径只有有限高度。会合之后到任何较晚纪录的过程中，没有一个状态超过那个纪录。由此看出在固定规模入口上搬运源权，须构造独立的低种子真路径，局部逆枝存在性没有给出这种路径。

## [R36.4] 重叠纪录窗的可求和预算

较弱的下界也能产生矛盾。假设 $a_j=S^j(a_0)$ 为逃逸射线，取 $a_0$ 为奇单位。令 $m_j=\max_{0\le i\le j}a_i$、$W_j=1+\lceil2\log(m_j+1)\rceil$，$\Delta_i=d(a_{i+1})-d(a_i)\ge0$。在足够晚的严格纪录 $j$ 上，R35 (35.2) 的有限差给出
$$
J(a_j)\le\sum_{j-L(a_j)\le i<j}\Delta_i.
$$
设 $\beta=2\log(3/2)<1$。对所有 $j\ge i$，由 $m_j+1\le(3/2)^{j-i}(m_i+1)$ 得 $W_i\le W_j\le W_i+\beta(j-i)+1$。固定 $i$，如果 $\Delta_i$ 出现在纪录 $j$ 的窗中，则 $j-i\le L(a_j)\le W_j$，从而 $(1-\beta)(j-i)\le W_i+1$。这样的 $j$ 至多 $O(W_i)$ 个，各带权至多 $1/W_i$。对非负项交换求和，得到
$$
\sum_{j\ \text{充分晚的严格纪录}}\frac{J(a_j)}{W_j}
    \ll \sum_{i\ge0}\Delta_i\le1. \tag{36.7}
$$
这个界允许同一旁支源被几个重叠纪录窗计入。若 $j_k$ 是第 $k$ 个严格纪录，则 $a_{j_k}+1\le(3/2)(a_{j_{k-1}}+1)$，因为新纪录的上一步不超过旧纪录。故 $W_{j_k}\ll_{a_0} k+1$，且 $\log\log(a_{j_k}+10)\ll_{a_0}\log(k+2)$。对足够晚的纪录若有
$$
J(b)\gg_\varepsilon 1/\log\log(b+10)
       \qquad\text{在 R35 合格条件及 }d(b)\ge\varepsilon\text{ 下}, \tag{36.8}
$$
则 (36.7) 的左侧由发散的 $\sum_k((k+1)\log(k+2))^{-1}$ 下界，矛盾。这里固定 $\varepsilon$ 可由 V005 给的逃逸轨正质量选取。条件 (36.8) 允许 $J(b)$ 趋零。

用已在 Lean 覆盖表中明确证明的 Valbuena 第 22 项，存在绝对 $c>0$ 使每个正 3 进单位的快捷前驱密度 $d(q)\ge c/q$。第 6 项将其对象识别为相同的调和盆地密度，且 22 项的常数是固定正选择常数。故一种足够的纯算术证明是：对每个固定 $\varepsilon$，每个充分高的 R35 合格根中，存在 **$q\ll_\varepsilon\log\log(b+10)$** 的正奇单位，实际命中 $F(b)$。如果有这条路径，$P(q)\subseteq P(F(b))$ 与统一倒数下界给 (36.8)。这与 (36.2) 的障碍相容：用这条路径可把倒数下界用于远低于 $b$ 的实际来源，而 (36.2) 数的是高度 $>b$ 的有限出口。[Valbuena 覆盖表第 6、22 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) · [统一倒数下界 Lean 声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/formal-periodic-census/source/ActualBasinPolynomialFloor.lean#L44-L60)

## [R36.5] 搜索实际种子时的首个缺口

若 $b=a_j$ 是一条真实射线的严格纪录，且有低种子 $q$ 走到某个 $u\in F(b)$，则首次与 $a_0,\ldots,a_j$ 会合必须在 $u$ 之后，否则从会合到 $b$ 的真实主轨不会超过 $b$。又因 $u$ 后至多用 $L(b)$ 步到 $b$，首次会合的主轨索引至少为 $j-L(b)+1$。同时从 $q$ 到 $u$ 至少需 $\log((b+1)/(q+1))/\log(3/2)$ 个奇步。任何在固定主轨前缀就会合的搬运都无法供应远纪录的旁支。这把缺口定位为同时保证低种子尺寸、真实先上穿和真实晚会合的构造。固定低点的逆行高度律只在固定根且深度趋于无穷下有效，不能用于移动纪录点的此类短逆窗。仅构造形式良好的近邻高旁支仍会落回 (36.2)。[Valbuena 覆盖表第 31 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)

可以继续攻 (36.8) 或其他发散的加权下界。本轮没有证明对数对数大小的种子证书，也没有闭合 R35。算术计数和重叠预算经过同轮子代理核对，未作独立会话验收或本地 Lean 构建。
