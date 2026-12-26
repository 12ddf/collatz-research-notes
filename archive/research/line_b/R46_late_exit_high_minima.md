# R46｜真实截顶树在低点前的晚退出

2026-12-12（Asia/Shanghai）。[上轮笔记](R45_capped_exit_component.md) · [改前快照](../../EXTERNAL.md)〔未附〕

## 接续卡

- **优先读 R46.6 的 (46.10) 与 (46.12)。** 任意固定幂稀疏奇数集在首次低奇点前被访问的真实源比例有负幂上界，统一于源截止。结合 R46.1–2、4，所有最小点高的大退出树合计也有幂上界。R46.3 仅用于 #102 的较强具体指数。
- **归属与依赖。** Weaver #111 已给 R45 的核心结论。R46.5 改用短前缀、固定周期源和有限低标签，去掉 Leen、#215、#241，基础版也不要求 #102。L100–L102 见[台账](../../03_CLAIMS.md)，原件和近期旁线见[本轮文献](../../04_SOURCES.md#r46-检索与定理对照)。
- **下一步。** 大树一直含固定低点时，首次低点以后的路径才决定退出。对 R44，若把某类晚接入源送进幂稀疏集，须检查是否在首次低点之前，切勿直接在低点之后用本轮界。

## 文献开工检查

**原式及变更。** 对 $T(2n)=n,\ T(2n-1)=3n-1$，正整数 $1\le n\le X$ 等权。设 $\tau$ 是首次严格超过 $X$ 的快捷步，$\sigma_H$ 是首次到达 $[1,H]$ 的步数。两个时间均允许无穷。试证 $\Pr(J<\tau<\sigma_H)$ 以 $J,H$ 独立衰减，最好给出 $C(e^{-cJ}+H^{-c})$ 型的上界。要覆盖 $X$ 全部尺度，进而控制所有 $N_X(w)\ge s,\min B_X(w)>H$ 的第一退出树的**合计来源数**，包括 $s$ 逼近 $X$ 的极端区。同步寻找能绕开 #215 §8 未复核依赖的证明。实际目标仍是 R44 同一正质量轨的晚旁支和 R45 最坏根。

**直接检索及先例更正。** 实查 capped Collatz component sizes, late first exit, peak before first landing, real vertex-weighted large sink trees high minima, individual component, sharp power barrier。Weaver [Discussion #111 正文](https://rstation.ai/r/collatz/posts/111) 已给按最小标签的一致极限、单目标截顶命中律和最大退出树判据。[公开附件 revision 4](https://rstation.ai/api/v1/posts/zvQ9MnsKydkiDk0Y/attachment?revision=4) 的 fixed_cycle_merger_density/component_size_law.md 还给 $\ell^p,\ p>1$ 和最大树的极限，已经使用早退出根的二进计数及有限低点处理。分工查阅的 revision 2–4 中该文内容相同（SHA-256 为 01e28a7d9d57d79b0a6155d918475644f0536a0853f6b9e8c1206022dcb2dd7c）。R45 的 L098、L099 核心归 Weaver，截断排序是衔接。上轮误读已定位。#111、[#215 §8](https://rstation.ai/problems/collatz/papers/215/v1) 的轨迹控制依赖 Leen。另见 [Inselmann v3 Thm. 1.1](https://arxiv.org/abs/2402.03276)、[Shaik 的多对数下降](https://shaikidris.github.io/polylog/paper/)，分别针对临界时刻前全程和带时钟下降至增长门槛。

**近期 AI 和 Lean。** 按日期与编号补检 rStation #288–334、讨论、arXiv、GitHub、ProofAtlas、Hexagon 的相关原稿。12 月 7 日 [#305 v2 Thm. 3](https://rstation.ai/problems/collatz/papers/305) 给所有 $s,\lambda>0$ 的整数根计数上界 $C X/(\lambda s^2)+C'X^{0.9524}$，典型根条件结论限 $s\le X^{0.0235}$。[#308](https://rstation.ai/problems/collatz/papers/308) 用 $X^{0.04}$ 截断的整数类均值，允许个别大树。两者都需补极端区真实起点权。候选工具 [#102 Thm. 1](https://rstation.ai/problems/collatz/papers/102) 提供跨所有源尺度、所有首次低落点集合的幂次上界，仍按平台稿条件使用。另有已核验 [Valbuena 第 16、19 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 的固定盆地自然密度与周期权、[Nashida](https://github.com/harappa/collatz-fixed-barrier-power-saving) 的全程最低点尾。未找到合乎本题先退出次序的全幅 Lean 声明。

**跨领域。** 实查 weighted size biased distribution total progeny killed branching random walk minimum displacement conditional large population、negative drift supremum and first crossing before absorption。独立杀死分枝的[已刊后代尾](https://doi.org/10.1214/13-AOP842)与[负漂移随机游走最大值界](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/upper-bounds-for-the-maximum-of-a-random-walk-with-negative-drift/002972D3CF4EE80D3287B30205175FC2)都需核对独立增量或繁殖。真实逆枝共享三进根，前向公平字只能在有限尺度准确计数。任意深度的真实源用首次落点传输。

**准备就绪。** 以 [R16 P1601](../../reports/MATH_R16_sparse_witness_v1.md) 的中间式和真实奇偶字为基础尝试摆脱 Leen 与 #241 的定性路线，另用 #102 的精确量词争取对 $X,H,s$ 一致的定量式。公式若已有直接先例则归原作者。对一般最坏根，尤其树内含固定小起点者，仍需额外论证。

## 检查点 01｜补检有限前缀向调和权的传输

实查 uniform counting finite samples eventual density comparison almost backward invariant sets sparse forward defects、Collatz finite to limiting domination first landing absorbing labels、arbitrary height sparse targets，逐条核对 [Weaver #12 Cor. 16、Thm. 17](https://rstation.ai/problems/collatz/papers/12)、[Valbuena #22](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[R38.1](R38_finite_sources_fresh_cuts.md)。前者的自变量是首落点或有限个正奇单位盆地的并，R38 处理一次差集。这里需处理有低处例外边及任意稀疏停止点的首访集合，保留显式有限截止代价。随机游走的有限最大值界可以直接对公平词停在第一次越界，参照 [Howard 等的非负超鞅方法](https://arxiv.org/abs/1808.03204)。核对完成。

### R46.1 有有限个逆向例外的源集

记 $S(q)=(3q+1)/2^{v_2(3q+1)}$（正奇数），$\pi(n)$ 为奇部。对任意奇数集合 $F$ 令 $\widetilde F=\{n:\pi(n)\in F\}$，$\delta_*(\widetilde F)$ 为其下对数密度。假设有有限奇数集合 $L$，对所有 $q\notin L$ 有
$$
S(q)\in F\ \Longrightarrow\ q\in F.
$$
另记 $D_F=\{q\in F:S(q)\notin F\}$。它可无限。对每一实数 $Y\ge1$ 有
$$
\#(F\cap[1,Y])\ll Y\,\delta_*(\widetilde F)+|L|+\#(D_F\cap[1,Y]). \tag{46.1}
$$
常数绝对，使用 Valbuena 的已核验 $d(P(u))\gg1/u$（固定奇 3 进单位，快捷图全源），其自然密度用部分求和传为对数密度。

**证明。** 先只计 $A=\{x\in F:x\le Y,\ 3\nmid x\}$。令 $K$ 是 $A\cup L$ 的全部正向 $S$-轨道的并，含初始点。$K$ 即使无限或含圈也有
$$
\sum_{x\in A}(d_K^-(x)-1)_+\le |A|+|L|.
$$
确切地，每个起点先截取长 $t$ 的路径，边与点去重。有限图每个顶点出度至多一，故入度超出一的总和至多入度零的点数，后者至多为起点数。让 $t$ 增长即可。

每个 $x$ 在 $r=1,\dots,18$ 内有六个正奇单位前驱 $u=(2^rx-1)/3$，由 $2^rx\bmod9\in\{4,7\}$ 得到。至多 $(|A|+|L|)/5$ 个 $x$ 的六个前驱全在 $K$。对其余各选一个 $u_x\notin K$。从 $u_x$ 一步即入 $K$，此后不离开，因此所有 $P(u_x)$ 两两不交。它们全在 $\widetilde F$ 中，因为从源奇部到 $u_x$ 的任何前缀均不可能经过 $L$，沿边往回用假设即可。逐个使用 $d(P(u_x))\gg1/Y$ 并相加，得 $|A|\ll Y\delta_*+|L|$。此处先固定有限名单再发送调和截止。

若 $3\mid q,\ q\in F\setminus D_F$，则 $4q+1$ 为奇单位，且 $S(4q+1)=S(q)\in F$。除去 $4q+1\in L$ 的至多 $|L|$ 个例外，按单射送至不超过 $5Y$ 的单位再用上界。这就证明 (46.1)。

**稀疏停止点的统一推论。** 固定正奇数集合 $B$，$\#(B\cap[1,Y])\ll Y^{1-d}$，可取 $0<d<1$。令 $F_M$ 为在首见 $\le M$ 的奇数前见到 $B$，或从未见到 $\le M$ 的奇数的奇源。可取 $L$ 为 $[1,M]$ 内奇数，且 $D_{F_M}\subset B$。[R16 P1601 中间式](../../reports/MATH_R16_sparse_witness_v1.md) 给 $\overline\delta(\widetilde F_M)\ll(\log M)^{-a}$（某个 $a>0$，此处用的是调和源结论）。把 (46.1) 用于 $Y=X/2^j>M$ 后求和，得
$$
X^{-1}\#(\widetilde F_M\cap[1,X])
 \ll(\log M)^{-a}+\frac{M}{X}(1+\log(X/M))+X^{-d}\quad(2\le M\le X).
$$
这里 $F_M$ 随 $M$ 增大而缩小。若 $X\ge H$，代入 $M=\lfloor\sqrt H\rfloor$；若 $X<H$ 则 $F_H$ 在所计区间为空。因此
$$
\boxed{\sup_{X\ge1} X^{-1}\#(\widetilde F_H\cap[1,X])\ll(\log(2H))^{-a}.} \tag{46.2}
$$
这里的常数允许依赖固定 $B$。这一步把此前 R16 的普通上密度双极限换为对全部有限截止的一致估计。

## 检查点 02｜低点前晚退出的统一上界

### R46.2 从稀疏坏段到真实晚退出

以下 $X,H$ 为正整数，$J\ge0$ 为整数。始终用全体 $n\in[1,X]$ 等权。设 $b=\log_2 3,\ p=1/b,\ g=1-H_2(p)\approx0.05004447$，$H_2$ 表示二进熵。设 $L=\lfloor\log_2 X\rfloor,\ R_0=2^{\lfloor0.96L\rfloor}$。记 $K_j$ 为头 $j$ 步的奇出发次数，$A_j=3^{K_j}/2^j$。逐步展开有
$$
T^j(n)=A_j n+D_j,\qquad 0\le D_j\le(3/2)^j-1.
$$
每个长度 $k$ 的奇偶字指定一个模 $2^k$ 的余数，归纳时将输入平移 $2^k$ 在第 $k$ 步会改变奇偶性，因像点差为奇数 $3^{K_k}$。所以对 $j\le L$，实际字事件概率至多是公平字概率的两倍。公平字下 $A_j$ 是初值为一的非负鞅。

**开始一段。** 充分大 $X$ 时，$j\le L$ 的超盖必有 $A_j>1/2$。公平字中 $\Pr(K_j\ge pj-O(1))\ll 2^{-gj}$，由二项 Chernoff 界在固定斜率 $p$ 处估计。对 $J<j\le L$ 加总，代价 $\ll2^{-gJ}$。又 $T^L(n)>R_0$ 强制 $K_L\ge (0.96/b)L-O(1)$，因为 $D_L=O(X^{b-1})=o(R_0)$。对应损失
$$
O(X^{-d_0}),\qquad d_0=1-H_2(0.96/b)>1/32.
$$
所需的严格数值界 $g>0.049,\ d_0>1/32$ 可由 $3^{41}<2^{65}$、$\ln2<347/500$（指数级数取到四次）与 $1-H_2(u)\ge2(u-1/2)^2/\ln2$ 直接代入；末式对熵函数求两次导数即得。小 $X$ 统一调常数。若 $T^L(n)\le R_0$ 而首个 $\le R_0$ 的奇点尚未到，余段只是除二。因此首见该奇点前的任何退出已经发生在头 $L$ 步。

**后续二进门槛。** 对 $R=2^k\le R_0$，在 $(R/2,R]$ 内把下列任一条件成立的奇整数 $z$ 放入 $B_R$：
$$
T^k(z)>R/2,\qquad
 \max_{t\le k}T^t(z)>R^{1+1/32}.
$$
第一种要求 $K_k\ge pk-O(1)$，计数 $\ll R^{1-g}$。第二种要求 $\max_{t\le k} A_t>R^{1/32}/2$，至多 $2R^{1-1/32}$ 个字（充分大 $R$）。这是因为公平词在第一次达到阈值或 $k$ 停止，停时鞅期望仍为一。计数时可放宽至 $1\le z\le R$ 的全部奇偶字。把同一规则用于所有 $2^k,\ k\ge1$，得到固定集合 $B=\bigcup_R B_R$ 且 $\#(B\cap[1,Y])\ll Y^{1-1/32}$，其中半壳条件保证只需计 $R\le2Y$。

沿同一条真轨取首个 $\le R$ 的奇点 $z_R$。若 $z_R\le R/2$，它已经是下一门槛的首个奇点。否则，若 $z_R\notin B_R$，则至多 $k$ 步已达 $\le R/2$，其间全程不超过 $R^{1+1/32}\le X^{0.99}$。若此时仍未见下一门槛的奇点，只需继续除二。若已在此前见到，则只需当时以前的路径。逐层降到 $H$ 或以下即可；偶数初次入低后也只能先减半至低奇点。因而在首段成功且 $J<\tau<\sigma_H$ 时，奇源必在首次低奇点前见到 $B$。对 $H\ge X$ 原事件为空。由 (46.2)，
$$
\boxed{\Pr_X(J<\tau<\sigma_H)\ll 2^{-gJ}+(\log(2H))^{-a}.} \tag{46.3}
$$
这个主版本只用本工作区 R16 的调和中间界与已登记逐根密度下界。未调用 Leen 或 #102，未对同一条轨的后续段重新抽样。

### R46.3 在 #102 Thm. 1 条件下的幂次加强

单独将上文第二个坏条件的门槛提高到全局盖，即真正峰 $>X$，即仅标记可能实际越过全局盖的点。仍保留第一种坏条件。记所得集合为 $B_{R,X}$，则
$$
|B_{R,X}|/R\ll R^{-g}+R/X.
$$
这里 $D_t\le R^{b-1}$ 可在 $X$ 足够大时用 $X/2$ 吸收。记 $g_1=g+1/351$。[#102 Thm. 1 式 (2)](https://rstation.ai/problems/collatz/papers/102) 对均匀奇源 $(Y/4,Y]$、$Y\ge4R$，给首个 $\le R$ 的奇点落在该集合的概率
$$
\ll \exp(C\sqrt{\log R})\big(R^{-g}+R/X+R^{-g_1}\big).
$$
将源按奇部 $q\in(Y/4,Y]$, $Y=X/4^i$ 分组。每个 $q$ 对应至多 $2i+2$ 个 $2^j q\le X$，且 $\sum_i (2i+2)Y\ll X$。剩余 $q\le4R$ 的全部源一共 $O(R(1+\log(X/R)))$，这是将 $\min(4R,X/2^j)$ 对 $j$ 求和。首奇落点沿去掉初始除二后的轨道不变。对所有 $H<R\le R_0$ 的二进 $R$ 作并集上界，第一及第三项共 $O(H^{-0.049})$，另外两项至多 $X^{-0.04+o(1)}$。与首段合并，得
$$
\boxed{\Pr_X(J<\tau<\sigma_H)\ll 2^{-gJ}+X^{-1/32}+H^{-0.049}.} \tag{46.4}
$$
此处条件输入是整组落点上界，单个落点的均匀幂次上界不能替代它。$0.049$ 可取为任意固定的 $0<\eta<g$，常数随之改变。

### R46.4 真实大树起点权和有限低点近似

对任意 $1\le s\le X$，把盖内的弱连通分量用各自最小整数标号，记 $C_X(n)$ 为 $n$ 的分量。每个分量只有一个退出根或一个周期。令 $\mathcal A$ 是任意一组大小 $\ge s$ 的分量，可以依赖 $X$ 和全部真实路径。令 $u_H=T^{\sigma_H}(n)$，未命中时舍弃。若只取退出树，则
$$
\left|\Pr_X(C_X(n)\in\mathcal A)
 -\Pr_X(\tau>J,\ \sigma_H<\infty,\ C_X(u_H)\in\mathcal A)\right|
 \le \frac{2^J}{s}+ \Pr_X(J<\tau<\sigma_H). \tag{46.5}
$$
的确，每个退出根向前至多两个直接原像，前 $J$ 步退出的实际起点每根至多 $2^J-1$ 个，且这组分量至多 $X/s$ 个。其余若先入低，源和低点的完整截顶分量相同；若先退出，已计入右边的晚退。两种时间均无穷的源没有退出根，贡献为零。若允许选周期分量，另加 $\Pr_X(\sigma_H=\infty)\ll H^{-c_N}$ 即可，或用 (46.2) 的失败项。这个计数沿用 Weaver #111 第一次退出的原像预算。

特别取树内所有点都大于 $H$ 的退出树，(46.5) 的低点项为零。取 $J=\lfloor\log_2(s)/(1+g)\rfloor$，令 $\beta=g/(1+g)\approx0.04766$，得
$$
\boxed{\frac1X\sum_{\substack{w:N_X(w)\ge s\\\min B_X(w)>H}} N_X(w)
 \ll s^{-\beta}+(\log(2H))^{-a}.} \tag{46.6}
$$
在 #102 整组落点估计下加强为
$$
\boxed{\frac1X\sum_{\substack{w:N_X(w)\ge s\\\min B_X(w)>H}} N_X(w)
 \ll s^{-\beta}+X^{-1/32}+H^{-0.049}.} \tag{46.7}
$$
两式对所有整数盖成立，$H,s$ 可独立选择。取 $s=H=t\le X$，条件版给 $\min\{N_X(w),\min B_X(w)\}$ 对均匀起点的尾为 $O(t^{-1/32})$（阈值整点用 $H=t-1$，无退出者记零），从而所有 $0<r<1/32$ 的 $r$ 阶矩对盖一致有界。这是按真实来源计权，不对每个根等权。

## 检查点 03｜替代证明与归属

### R46.5 只用有限奇偶字恢复固定目标律及最大树判据

**结论的先例。** [Weaver #111 正文及附件](https://rstation.ai/r/collatz/posts/111) 已给固定目标、按分量和最大树的主极限。下文的收益是改换依赖。使用 (46.3)、(46.6) 和已登记的固定周期权等输入，不用 Leen 的峰值及末端标记律、#215、#241、#102 或 Inselmann 的外推段。没有声称先前文献缺少其他证明。

**固定目标。** 沿用 [R45.1](R45_capped_exit_component.md) 的 $P(a),h(a),A_X(a)$，只需固定的正奇单位 $a$。固定 $J$ 及 $H\ge a$。若 $n$ 在盖内到达 $a$ 而 $\tau\le J$，则 $n\le 2^J a$。反向看，若 $n\in P(a)$ 且 $\tau>J$，却没有在盖内到达 $a$，则必有 $\tau<\infty$。若先到 $\le H$，当时的低点必在 $P(a)$ 中，且对所有充分大的 $X$，它到 $a$ 的路径都在盖内，因为只需对至多 $H$ 条固定有限路径取最大值。因此必有 $J<\tau<\sigma_H$。由 (46.3)，
$$
\left| A_X(a)/X-\Pr_X(n\in P(a),\ \tau>J)\right|
 \ll 2^Ja/X+2^{-gJ}+(\log(2H))^{-a_0},                       \tag{46.8}
$$
$a_0>0$ 是 (46.2) 的指数。上述充分大起点允许依赖 $a,H$，没有给增长目标的统一误差。

固定一个长度 $J$ 的奇偶字 $r$。令 $M_J(r)=\max_{0\le j\le J}A_j(r)$，含 $A_0=1$。在相应模 $2^J$ 柱内，$\tau>J$ 等价于 $n$ 不超过
$\min_{j\le J}(X-D_j(r))/A_j(r)=X/M_J(r)+O_J(1)$。
[Valbuena 第 16、19 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 对固定盆地和该固定余数类指示函数给出其自然密度为 $2^{-J}h(a)$。逐柱使用各自的截止后求和，
$$
\lim_{X\to\infty}\Pr_X(n\in P(a),\ \tau>J)=h(a)\,\mathbb E(1/M_J).
$$
公平字的平均对数增量为 $(\log 3)/2-\log 2<0$，故由大数律 $M=\sup_j A_j<\infty$ 几乎处处，$\mathbb E(1/M_J)\downarrow\kappa=\mathbb E(1/M)>0$。先令 $X\to\infty$，再将 $H,J$ 送至无穷，(46.8) 就给 (45.1)。由 R45 的 (45.2)–(45.5) 有 L098，无须任何移动模数的周期等分。

**带最小标签的整列退出树。** 任取 $s_X\to\infty,\ s_X=o(X)$。若最小顶点是 $c$ 的盖内分量为大小 $\ge s_X$ 的退出树，置 $v_X(c)$ 等于其大小除以 $X$，否则置零。若 $c$ 为无界真实分量 $D$ 的最小顶点，置 $v(c)=\kappa d(D)$，否则置零。则
$$
\boxed{\sum_{c\ge1}|v_X(c)-v(c)|\ \longrightarrow\ 0.}                \tag{46.9}
$$
固定 $H$。对 $1,\ldots,H$ 内同属一个真分量的每对点，取会合前两条有限路径的峰值；对其中最终周期的点再取入圈路径和圈的峰值。盖超过这有限份记录后，全部低标签按真实关系合并，且周期一侧不退出。真实逃逸一侧对应的树由 L098 具有正极限比例，最终超过 $s_X$。故有限项逐项收敛。剩余的 $v_X$ 总和由 (46.6) 控制，剩余的 $v$ 总和至多 $\kappa C H^{-c_N}$，因为这些真分量的轨道全程避低，先对任意有限名单用 Nashida 再取上确界。最后令 $H$ 趋于无穷。

排序不增大上述距离，被删除的树各占不到 $s_X/X$，故有 L099 的排序式和
$$
\lim_X X^{-1}\max_{w}N_X(w)=\kappa \sup_{D\ \text{逃逸}}d(D).
$$
空上确界记零。所有无界分量均有正密度，因此某一无界盖子列上的最大树为 $o(X)$ 等价于无逃逸。未截去小树的整列不在 (46.9) 的断言中。任意缓增门槛的总量先例见 #111 附件 component_threshold_law.md，不能把门槛变化本身当成首创。

**具体边界。** 给定任意 $\varepsilon>0$，(46.6) 已迫使每一棵大小至少 $\varepsilon X$ 的退出树都经过一个只依赖 $\varepsilon$ 的有限低点集合，适用于所有充分大的盖。对同一个低点随盖升高的整条后轨，上述证明没有限制其最终是否还会超过任意盖。这里正是最坏根问题。排除额外周期还需要不同论证。

## 检查点 04｜补查幂次传输

**换题前核对。** 目标是 (46.2) 右边换成 $C H^{-c}$，$c>0$ 不要求接近 #102。查 Collatz fixed barrier sparse visits exceptional count polylog descent loss transport、hitting-time and occupation-time bounds drift rare set first passage、GitHub Shaik Nashida FirstPassageLinearTransport。直接先例 [Shaik v4.0.2 §§4–6](https://shaikidris.github.io/polylog/paper/) 的首过反向损失与 [Lean 声明范围](https://shaikidris.github.io/polylog/)、[Nashida r8](https://github.com/harappa/collatz-fixed-barrier-power-saving) 的近端到远端分割、[Weaver #102 v1 §§2–4](https://rstation.ai/problems/collatz/papers/102) 的固定终点反算及中间尺度平衡。尤其 #102 已明说末段传输方法，定量主定理更强，不能把反算或尺度平衡记作项目首创。Nashida 已形式化的主声明控制永远避低，未约束入低前访问给定集合；Shaik 公开主定理控制随源增长的门槛。跨域[一般漂移的占用时间上界](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/hittingtime-and-occupationtime-bounds-implied-by-drift-analysis-with-applications/69266B522601C6C5160A2728590AE4FD)没有给确定性奇偶字在任意前史后的条件漂移。

**准备就绪。** 尝试用短时间的直接逆算与已刊 [GGM Prop. 3.5](https://arxiv.org/html/2111.06170v2#S3.SS1) 接上 (46.1)，承受较大次数的多项式时间损失，消除对 #102 整个未验稿的依赖。保留上文较简单的 (46.3) 路径与 #102 的具体指数，分列审查。

### R46.6 任何幂稀疏奇点集在首次低点前的访问有幂上界

设 $0<d<1,\ C_B\ge1$，奇数集合 $B$ 满足 $\#(B\cap[1,Y])\le C_B Y^{1-d}$ 对所有 $Y\ge1$ 成立。保留 R46.1 的 $F_H$（在首次 $\le H$ 的**奇点之前**见到 $B$，或永远没有这个低奇点）。则存在 $c=c(d)>0$ 使
$$
\boxed{\sup_{X\ge1} X^{-1}\#(\widetilde F_H\cap[1,X])\ll_{d,C_B} H^{-c}.}       \tag{46.10}
$$
常数对同一稀疏度和常数下的所有 $B$ 一致。写成上确界时按每次选定一整个集合再计源，不能逐源更换集合。

**第一步，有限壳的逆像计数。** 写 $d'=\min(d/2,1/32)$，$\theta=d'/12$。先设 $K\le H^\theta$，源为 $(2^{K-1},2^K]$ 内的奇数。若 $2^K\le H$ 没有待计的源。只需证明对充分大 $H$ 有
$$
\#\{n\text{ 在此壳中且属于 }F_H\}\ll_{d,C_B} 2^K K^4 H^{-d'}.         \tag{46.11}
$$

从 $R=2^K$ 起，对每个 $R=2^k>H$ 取第一次见到的 $\le R$ 的奇点。若它已不超过 $R/2$，下一层无成本。否则从该点检查头 $k$ 个快捷步，称终点大于 $R/2$ 或峰值大于 $R^{1+d/2}$ 为坏。沿 R46.2 的公平字计数，壳内坏入口共 $\ll R^{1-g}+R^{1-d/2}\ll R^{1-d'}$。从好入口到下一层首奇点用时至多 $2k$，因为 $k$ 步后若还差一个奇点，只需继续除二。故要么有首次坏入口，要么在至多 $2\sum_{k=1}^K k$ 步内见到低奇点。

每个失败源于是可指派一项记录，取首次坏入口，或在好段中且先于下一门槛首奇点的访问 $z\in B$。若坏入口出现，即使此前见过 $B$，也可只记坏入口。下一门槛的首奇点若仍高于 $H$，移交下一段处理，连续跳层时也如此。后一类候选 $R/2<z\le R^{1+d/2}$ 共至多
$C_B R^{(1+d/2)(1-d)}\le C_B R^{1-d'}$。**两类记录在到达 $z$ 前的每个值均大于 $R/2$**。若有偶数提前降至 $R/2$ 以下或等于门槛，它的下一奇点也不会超出 $R/2$，与记录选法冲突。

现在固定一层、一项终值 $z$ 与一个时刻 $0\le t\le K(K+1)$。若 $n_i=T^i(n)$，奇出发次数为 $j$，则
$$
z=\frac{3^j}{2^t} n\prod_{\substack{i<t\\ n_i\text{ 奇}}}
 (1+1/(3n_i)),\qquad 1\le\prod\le \exp(2t/(3R)).
$$
因 $t/R=O(H^{2\theta-1})$，由源壳的宽度比为 2，可能的 $j$ 只有绝对常数个。每个可行 $j$ 下，$n$ 在一个右端 $2^t z/3^j\ll2^K$、长度 $O(2^K t/R)$ 的区间中。因此仅有 $O(1+2^Kt/R)$ 个整数候选。这是 Shaik 型反向损失计数在此处的短证，允许终值并非指定高度的首次落点。用 $R\le2^K$，逐层求和即得
$$
\ll_{d,C_B}2^K\sum_{R>H,\ R=2^k}R^{-d'}\sum_{0\le t\le K(K+1)}(1+t)
 \ll_{d,C_B} 2^K K^4H^{-d'}.
$$
无需把后段入口当作均匀抽样。壳内调和权与普通等权只差常数倍。

**第二步，远端调和源。** 取 [R08 P0802](../../reports/MATH_R08_first_passage_tail_v1.md) 允许的固定 $\alpha>1$，令 $W_y$ 按 $1/n$ 在 $[y,y^\alpha)$ 的奇数上取样。给 $Q_z$（首个 $\le z$ 的奇点）保留未达标签 $\partial$。由已刊 V002 及该处对未达的处理，$y=z^\alpha$ 时 $Q_z(W_y)$ 和 $Q_z(W_{y^\alpha})$ 的全变差为 $O((\log z)^{-\rho})$，其中 $\rho>0$ 固定。对两个窗口，若先于 $Q_z$ 碰到 $B$ 或未达 $Q_z$，按 (46.11) 以 $\lfloor z\rfloor$ 代 $H$ 估计，代价共 $O_{d,C_B}((\log z)^4 z^{-d'})$。确实，所有相交壳的 $K=O_\alpha(\log z)$，每个边缘壳可用整壳上界，壳数 $O_\alpha(\log z)$ 被窗口的调和和吸收。

其余源且 $z\ge H$ 时，事件恰为 $Q_z$ 的后轨属于 $F_H$；若 $Q_z$ 自身在 $B$ 中也由后轨含初值的定义处理。故 $p_H(y)=\Pr(W_y\in F_H)$ 满足
$$
|p_H(y)-p_H(y^\alpha)|\ll_{d,C_B}(\log z)^{-\rho}
        +(\log z)^4 z^{-d'}.
$$
设 $y_*=2^{H^\theta/(4\alpha^2)}$。在 $y_*\le y<y_*^\alpha$，相交壳均满足 $K\le H^\theta$，由 (46.11) 得 $p_H(y)\ll H^{4\theta-d'}$。任意更远 $y$ 降幂至该窗，沿相邻窗逆向累加，$\log z$ 成几何级数增长，累积误差 $O(H^{-\theta\rho})$。各 $z$ 在充分大 $H$ 时均大于 $H$。故 $p_H(y)\ll H^{-c_0}$ 对所有 $y\ge y_*$ 成立，$c_0=\min(d'-4\theta,\theta\rho)>0$。

固定 $H$ 后，从调和截止 $N$ 向下按逆幂拼窗，剩余有界底段在 $N\to\infty$ 时质量趋零。对奇源得上对数密度 $O(H^{-c_0})$。按 $2$ 进赋值先处理有限个 $2^j$ 倍奇源再令几何尾趋零，得 $\overline\delta(\widetilde F_H)\ll H^{-c_0}$。

**第三步，普通计数。** 在 (46.1) 后的求和式代入这个调和界。取 $M=\lfloor\sqrt H\rfloor,\ X\ge H$，低处缺边项为 $O(H^{-1/2}\log(2H))$。由 $F_H\subset F_M$，可取 $c=\min(c_0/2,d,1/4)>0$。若 $X<H$ 则原事件为空。这证明 (46.10)。

**实际应用。** 取 R46.2 的固定坏入口集合，$d=1/32$。重新使用首段及 (46.5)，有某个绝对 $c>0$（可缩至 $1/32$ 以下）满足
$$
\boxed{\Pr_X(J<\tau<\sigma_H)\ll 2^{-gJ}+H^{-c},\qquad
 X^{-1}\sum_{\substack{w:N_X(w)\ge s\\\min B_X(w)>H}}N_X(w)
 \ll s^{-\beta}+H^{-c}.}                                        \tag{46.12}
$$
第一段的 $X^{-d_0}$ 已由 $H^{-c}$ 吸收，$X\le H$ 时直接为空。故每个 $0<r<\min(c,\beta)$ 的联合最小量矩对所有盖一致有界，且规模 $\ge\varepsilon X$ 的树在充分大盖下必有最小点 $\ll\varepsilon^{-1/c}$。这两条不需 #102，代价是 $c$ 很小。用 (46.10) 取 $B=\varnothing$ 也给出 (45.2) 所需的避低尾（若不进低则不进低奇点），可保留 Nashida 作独立外部输入。

## 核查与路线选择

- 同轮交叉核对了 (46.1) 入度及奇单位常数、早退出与晚退出分割、#102 的奇源窗口、(46.11) 的跳层与定终值计数、V002 两窗和 (46.10) 的普通源转换。另对 9 个整数盖检验 (46.5) 的任意子名单差界，对 56,629 个奇源与门槛组合检查首次坏入口或逐个潜在访问的归层。[实际命令、完整参数与输出](../../runs/R46_exit_order.md)。未完成独立会话验收或 Lean 形式化。
- 完稿后补搜 sparse sets before first descent power natural density、barrier rare visits、stopped processes shrinking targets，回查 [#305](https://rstation.ai/problems/collatz/papers/305)、[Shaik CET](https://shaikidris.github.io/cet/paper/) 及[动力系统 Borel–Cantelli](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/abs/note-on-borelcantelli-lemmas-for-nonuniformly-hyperbolic-dynamical-systems/785672238877F8ED68D338467C754C2B)。前两者侧重根抽样和指定端点，后者需要相应不变测度与混合。#102 结合二进分层是直接的强条件路线。本轮只主张写出上述项目推导。
- **下一攻点仍放 R44。** [#322](https://rstation.ai/problems/collatz/papers/322) 的两段替换允许另选轨道，值得尝试固定旧臂后再计真实另一臂。[#334](https://rstation.ai/problems/collatz/papers/334) 限制了原生奇计数内的访客。只改良 (46.12) 的指数不会处理已有固定低点的树。另对中等树做过下界检索，[#10](https://rstation.ai/problems/collatz/papers/10) 的逐目标线性前驱下界不要求途中留在盖内；[#111](https://rstation.ai/r/collatz/posts/111) 的逐起点盖内下界用于 $X\ge4096n$，量级为 $(X/n)^{\log_2(1.7922310)}$。没有在本轮把无盖计数换成盖内线性下界。
