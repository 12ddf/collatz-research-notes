# R70 真实旁支的新增来源

## 接续卡

2026-12-25 上海。[全图复盘](../ROUTE_REVIEW_R70.md) · [低位选源 B](R70_pairs.md) · [相位格 C](R70_angle.md) · [有限检验](../../runs/R70_fresh.md)。工作证明，未独立复核。

**先读 §70.13 的 (70.31)–(70.32)，再读 §70.12。** 每个正奇起点 $u$ 带 $1/u^2$ 的权。观察一段真实奇步，去掉段首已在 1 的所有起点。先按段首位置合计权，段末到 1 的全算，其他每组只去掉最重的一支。用所得的权除以段首尚存总权。证明这些比例取 $0.475$ 次幂后相加发散，就能同时排除逃逸和额外圈。只统计第一次到 1 也足够。可以用任意相接日期，源截止例如取 $2^{n_i+1}-1$ 保证表不空。证明的关键是 (69.23) 的对数日压缩和合并损耗对新增一次权的单调控制。没有证明比例有足够下界。

**其他入口。** (70.27) 允许所有父点分别降幂，需用沿途扣掉的量。(70.24) 指出主轨上的单点如何冒充新旁支。(70.28)–(70.29) 能指定一个二进与三进混合类寻找真实新源，仍需认证后续路径。若读倾斜三进表，§70.1–4 的 $b_\sigma$ 允许为零。若查附录 C，$J_d$ 依 R68 单独定义。各节的时间均显式区分 $T$ 与 $S$。

## 文献开工检查

2026-12-25 上海。对照 [STATE](../../../open/README.md)、[L295–301](../../03_CLAIMS.md)、[F-56](../FAILURE_ARCHIVE.md)、[T006](../../tasks/T006_predecessor_decay.md)、[R69](R69_competition.md)。取 $T(2n)=n,T(2n+1)=3n+2$，$Sx=(3x+1)/2^{e(x)},e(x)=v_2(3x+1)$ 作用于正奇数。$P(b)$ 指全体正整数中快捷轨真实命中 $b$ 的源，$d(b)$ 为其自然密度。固定假想逃逸奇轨 $x_j=S^ja$。主攻 (69.11)：能否在任意这样的轨上找两两不交的奇步区间 $[i_k,j_k)$ 和独立有限源截止 $X_k$，使 $N_k=\#([1,X_k]\cap(P(x_{j_k})\setminus P(x_{i_k})))$ 满足 $\sum_k(N_k/X_k)^{19/20}=\infty$。特别试在 $e(x_i)=1,\ d(x_i)\ge\epsilon$ 处找 $(\log(2x_i))^{-20/19}$ 量级的真实供给，允许各源时间不同，须绕过旧轨。备选 [R69.B](R69_jumps.md) 的二阶差。只排逃逸，额外周期另计。

**同题与版本。** 查 Collatz first odd doubling、sibling mass fixed positive predecessor density、affine coalescence、avoiding smaller orbits。对照 [R43 开工档](R43_high_mass_branch_increment.md)。[Weaver #202 v1，Cor. 2 及 §7](https://rstation.ai/problems/collatz/papers/202) 已排除仅假定 $xd(x)$ 大于对数幂的普遍相对下界，固定正质量另论。其所接的 [#200](https://rstation.ai/problems/collatz/papers/200) 和 [#12](https://rstation.ai/problems/collatz/papers/12) 沿先例处理。[#102](https://rstation.ai/problems/collatz/papers/102) 控制祖先标记，[#178](https://rstation.ai/problems/collatz/papers/178) 计首遇任何更小整轨，[#124 v1](https://rstation.ai/problems/collatz/papers/124) 计同步；没有据此直接得到绕过指定旧点的实源下界。

**邻域。** 查 harmonic measure on trees sibling ratios、coalescing walks hitting probability、atomic flows antichains。[Lyons–Peres](https://rdlyons.pages.iu.edu/prbtree/book_corr.pdf) 的流分解可用于分配总权，[Roch 耦合讲义](https://people.math.wisc.edu/~roch/mdp/roch-mdp-full.pdf) 的共同未来可控两分布的差。缺口在同样起点或联合抽样的两条路何时第一次真正相遇，及相遇前是否命中旧点。单边边际律和无限树上一致非退化都不能预设。

**AI、Lean 与近期更新。** 查 December 2026 Lean positive predecessor density、affine shifts、Plasma AI、site:rstation.ai first landing。查到 [#429 v1](https://rstation.ai/problems/collatz/papers/429) 的普通大目标尾律可能删掉晚像，不能套指定逃逸轨。[Plasma 目录](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/README.md) 涉及同步和命中分布，未见同一指向的下界。[Mazur 的核验范围](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 是固定非三倍目标。用 V005、已采用的 Valbuena 盆地第 22 项及 L295–301，保留 R43 的斜率限制。平台稿只作先例，不判首创。准备就绪。

### 补查一，有限源和整表能否分出真实旁支

查 Collatz first visits, conditional ancestor labels, harmonic shifted reciprocal, tilted Syracuse laws fractional powers。复读 [R36.3](R36_record_exit_source.md)、[R48.3](R48_long_connections.md)、[R49.4](R49_signed_depth.md)、[R55.1–2](R55_boundary_mass.md)、[R56.9](R56_marked_sources.md)。[Weaver #176 v1](https://rstation.ai/problems/collatz/papers/176/v1) 的倒数矩按来源线性相加，含 $1+\xi/n$ 的过渡。这里先按终点合并再取 $r<1$ 的幂，另在同一条真实轨上标记首次并入位置。[#427 v1](https://rstation.ai/problems/collatz/papers/427) 的高峰与无更小来访者条件可与分量同分布，但分量不指定首次并入哪条边。[#429](https://rstation.ai/problems/collatz/papers/429) 对普通大目标的删点需另计。[#135](https://rstation.ai/problems/collatz/papers/135)、[#422](https://rstation.ai/problems/collatz/papers/422)、[讨论 194](https://rstation.ai/r/collatz/posts/194) 的熵维数与正则性不预置为无条件输入。邻域查 cylinder Radon–Nikodym differentiation dyadic martingale singular part、Lebesgue decomposition，参照[密度与导数](https://www.cambridge.org/core/books/abs/users-guide-to-measure-theoretic-probability/densities-and-derivatives/3F51D587E6F7D658)，只需非负鞅的几乎处处极限。

**改变尺度的理由。** 固定高度的倒数下界取 $19/20$ 次幂仍可和。原拟用 R43 的少数未合流源，必须保留其条件下的实际标签，见 [B](R70_pairs.md)。另一试验是改变 R69 的来源权，在一次幂和平方之间使真实密度和常驻来源同阶。求整张表在这条临界线上究竟能否提供未计入旧点的独立正质量。保留奇步日、首个代表、同日合并与小目标的额外项。准备就绪。

## 70.1 换到真实密度也能出现的尺度

[上轮 §69.8–11](R69_competition.md) 的平方权在临界处也只留下固定来源的同日合并类。现在让临界处的普通目标也有机会留下。给定固定 $1<\sigma<2$，设
$$
Q=2^\sigma-1,\quad B=3Q,\quad r=\frac{\ln3}{\ln B},\qquad
  \lambda=\sigma r<1.
$$
这里 $0<r<1$。最后一个严格不等式等价于 $3^{\sigma-1}<2^\sigma-1$，因为 $\ln(2^\sigma-1)-(\sigma-1)\ln3$ 严格凹且在 1 和 2 都为零，所以成立。用 $Y_n=\{1,3,\ldots,2\cdot3^n-1\}$，奇输入的实际校正积 $D_n(u)=\prod_{i<n}(1+1/(3S^iu))$。按 [R67 (67.14)](R67_integer_trace.md)，独立间距取概率 $Q 2^{-\sigma s}$，记
$$
\begin{split}
  Z&=\sum_{i\ge1}3^{i-1}2^{-s_1-\cdots-s_i}\ \in\mathbb Z_3,\quad
  f_n(b)=3^n\Pr(Z\equiv b\bmod 3^n),\\
  L_n(y)&=\sum_{u\in\mathcal O:S^nu=y}(uD_n(u))^{-\sigma}
   =B^{-n}(y/3^n)^{-\sigma}f_n(y),\qquad
  H_n(F)=\sum_{y\in Y_n} F(y)L_n(y)^r .
 \end{split}                                                       \tag{70.1}
$$
$\mathcal O$ 为正奇数集。于是 $L_n(y)^r=3^{-n}(y/3^n)^{-\lambda}f_n(y)^r$。选择 $r$ 的依据就是这个等式。该直线上的平衡与 R69 平方权的 $r_*$ 不同，二者不作同一个阈值。设 $m$ 为三进 Haar 概率，
$$
b_\sigma=\frac{2^{-\lambda}}{1-\lambda}
      \lim_n\int f_n^r\,dm .                                      \tag{70.2}
$$
积分随深度不增，因为 $f_n$ 为非负鞅。允许 $b_\sigma=0$，不假设偏置律的绝对连续性。

**同日类。** $\mathcal E$ 为逃逸正奇起点，按曾在同一奇步日到过同一奇点分成类 $C$。任取 $u_C\in C$，写
$$
a_C=\left(\sum_{u\in C}(u D_\infty(u))^{-\sigma}\right)^r .
$$
以下将直接证明 $\sum_C a_C<\infty$。给定任意一条或固定有限条真快捷轨的并 $R$，取任意实值 $|F|\le1$ 满足 $F(x)=F(Tx)$ 对 $x\notin R$ 成立。例如真轨上的任意不交切分 $E_i$ 给 $F=\sum_i c_i1_{E_i}, |c_i|\le1$。本轮需要的统一式是
$$
\boxed{\displaystyle
     H_n(F)=b_\sigma\,d(F)+\sum_{C} a_C F(S^n u_C)+o(1).
       }                                                         \tag{70.3}
$$
这里 $d(F)$ 是在所有正整数上的自然均值。误差一致于轨道地点和 $F$，可每个深度重选标签，类的代表预先固定。公式中两项使用不同的时钟。第一项看最终命中，第二项只看第 $n$ 个奇步。以下证明不调用 #422 的倾斜正则性。

## 70.2 各个年龄的来源有多重

先记一条直接的短时计数。存在绝对 $c>0$，对 $V\ge2,\ k\ge0$，
$$
\#\{S^k x:x\in\mathcal O,\ x\le V\}
                \ll V\exp[-c\min(k,\ln V)] .                     \tag{70.4}
$$
同 (68.18) 第一式的证明，取 $t=\min(k,\lfloor\log_2 V\rfloor)$ 个快捷步，奇次数 $j>0.6t$ 的源数由奇偶柱至多 $O(V2^{-(1-H_2(.6))t})$。其余按 $j,T^t x$ 分组，终点 $\le 3^{.6t}(V/2^t+1)$，两者一起决定 $S^k x$。多项式因子吸收到指数内。此处只用短时估计，$c$ 无需接近最佳值。

对每个奇源 $u$，设 $\tau(u)=\min\{j:S^j u\in Y_j\}$。真轨一旦入表就不再出表，且 $\tau(u)<\infty$，因为 $S^j u+1\le (3/2)^j(u+1)$。记 $L_{n,j}(y)$ 为 (70.1) 限 $\tau(u)=j$ 的部分。对 $1\le j\le n$，
$$
\sum_{y\in Y_n} L_{n,j}(y)
      \le\sum_{v\notin Y_{j-1}} L_{j-1}(v)\ll_\sigma Q^{-j}.
$$
右边按 $v=b+2k3^{j-1}$，$b\in Y_{j-1}, k\ge1$ 展开，使用 (70.1)、$\sum_{b\in Y_{j-1}} f_{j-1}(b)=3^{j-1}$ 及 $\sum k^{-\sigma}<\infty$。$j=0$ 也有常数界。由 (70.4)，该组在第 $n$ 天至多 $O(3^j\exp[-c'\min(j,n-j)])$ 个终点。用凹性与 $3^{1-r}Q^{-r}=1$，得到
$$
\boxed{\quad
  \sum_y L_{n,j}(y)^r
       \ll_\sigma \exp[-c_\sigma \min(j,n-j)] .\quad}               \tag{70.5}
$$
这里和下文 $c_\sigma>0$ 可随行变小。去掉开头和末尾各 $K$ 个入表日，全部中间日的总费用至多 $O_\sigma(e^{-c_\sigma K})$，对终日一致。这允许端点两侧各自有常数量级的贡献。在 (70.5) 中把来源数当成终点数则丢掉这项指数。

**最早的一批。** $\tau(u)\le K$ 的全部源先在日 $K$ 合到有限个点；往后同日合并终于稳定，入圈后 $D_n^{-1}\to0$。固定 $K$，该批的幂和在任意 $|F|\le1$ 下趋近
$$
\sum_C a_{C,K} F(S^n u_C),\qquad
   a_{C,K}=\left(\sum_{u\in C:\tau(u)\le K}(uD_\infty(u))^{-\sigma}\right)^r.
$$
即使 $u_C$ 不在此批，有限个有权类各自也终于与所选代表同点。由 (70.5) 对固定 $K'>K$ 比较两批，先 $n\to\infty$ 再 $K'\to\infty$，得
$$
\sum_C a_C<\infty,\qquad
         \sum_C (a_C-a_{C,K})\ll_\sigma e^{-c_\sigma K}.             \tag{70.6}
$$
只需用 $F=1$ 做这次比较。特别 $\tau(u)>K$ 并非固定低种子，估计没有假定这些种子能在统一时间内合流。

## 70.3 高端普通整数与指定轨上的标记

更一般地，(70.3) 对如下类一致成立：给定 $K_0<\infty,\ 0<\theta<1$，$A\subset\mathbb N$ 满足 $T A\subset A$，所有 $V\ge1$ 有 $\#(A\cap[1,V])\le K_0 V^\theta$，并且 $F=F\circ T$ 于 $A$ 外。固定条数真轨的并由 (69.2) 满足此条件。

**普通源。** 任何固定 $0<c<d<\infty$，固定 $l\ge0$ 和 $b\bmod3^l$，在 $[cX,dX]$ 中的奇整数且 $y\equiv b\bmod3^l$ 上，
$$
\frac{1}{X}\sum F(y)
       =\frac{d-c}{2\cdot3^l}d(F)+o(1).                            \tag{70.7}
$$
先固定 $H$，取 $F_H(y)$ 为从 $y$ 首次到 $\le H$ 时的函数值，不到者记零。若二者不同，则要么不入界，要么首落点在 $A\cap(H/2,H]$（取 $cX>H$）。这里用正向封闭。按 [R55 (55.2)](R55_boundary_mass.md) 加有限个三角权窗覆盖，整段代价 $O_{c,d,\theta,K_0}(H^{-\eta})$，某个 $\eta>0$，限剩余类也不增。累积区间 $[1,X]$ 可按二分层求和，再计 $O(H/X)$ 的低端。$F_H$ 是有限个固定首落点指标的有界线性组合，各有自然均值，由 L159。故 $d(F)$ 也存在，且与 $d(F_H)$ 相差 $O(H^{-\eta})$。

固定落点指标的模 $3^l$ 等分由 (55.12) 逐位或 [R56 §56.9](R56_marked_sources.md) 的定模特例，在整段走 $\lfloor(\log_2 X)/3\rfloor$ 步仍未触界，故可施在真终点测试。去偶数部分时将区间和剩余类都除以 2，并用 $F_H(2u)=F_H(u)$ 对大 $u$ 成立。固定 $H$ 仅需这有限个测试，极限一致于它们的系数。最后令 $H\to\infty$，得 (70.7)。在面积公式中 $d-c$ 用的是区间两端点，$d(F)$ 为均值。

**固定相对高度。** 对固定 $0<\delta<2$，
$$
\sum_{y\in Y_n:\,y\ge\delta3^n} F(y)L_n(y)^r
   =\frac{d(F)}2\int_\delta^2 t^{-\lambda}\,dt
                   \lim_l\int f_l^r\,dm + o(1).                   \tag{70.8}
$$
非负鞅 $f_n$ 的积分为 1，几乎处处有有限极限。$f_n^r$ 在 $L^{1/r}$ 有界，故在 $L^1$ 收敛，无需 $f_n$ 本身一致可积。在 (70.1) 尺度上把 $f_n^r$ 换成 $f_l^r$，误差至多 $\delta^{-\lambda}\|f_n^r-f_l^r\|_1$，因为 $Y_n$ 正好每柱一次。固定 $l$ 后逐剩余类用 (70.7) 和分部求和，先放 $n$ 再放 $l$。这里没有假设所有三进柱上的真实标签已经独立。

**小代表。** 固定 $K$ 时，所有日 $K$ 在表内的来源在 $n$ 日均低于 $\delta3^n$（对足够大 $n$），因为后程至多每步放大 $3/2$ 倍再加 $1/2$。中间组费用见 (70.5)。最后 $K$ 日才入表的来源总一次权至多 $C_\sigma Q^{K-n}$，故在 $y<\delta3^n$ 的幂和至多
$$
C_\sigma(\delta3^n+1)^{1-r}Q^{r(K-n)}
       \ll_\sigma (\delta+3^{-n})^{1-r} Q^{rK}.
$$
用 $0\le(a+b)^r-a^r\le b^r$ 即可在同一个小代表上扣除后两项。先 $n\to\infty$，再令 $\delta\downarrow0$，最后 $K\to\infty$。结合 (70.6)、(70.8) 得 (70.3)，且
$$
\lim_{\delta\downarrow0}\limsup_{n\to\infty}
 \sup_{|F|\le1}\left|
 \sum_{y<\delta3^n,\ y\in Y_n}F(y)L_n(y)^r
       -\sum_C a_C F(S^n u_C)\right|=0 .                           \tag{70.9}
$$
小代表式对任意有界测试成立。证明也给显式的两步误差 $O_\sigma(e^{-c_\sigma K}+\delta^{1-r}Q^{rK})$ 加固定早期系统的收敛误差。**不能**用这个式子在任意高的起点数量上预定统一合并日。

### 补查二，终点权重的对数和临界窗口

查 tilted reciprocal moments、Rényi variation、critical scale labels、harmonic occupation。再读 [#176](https://rstation.ai/problems/collatz/papers/176/v1) 的 $1+\xi/n$ 变换，保留其按起点取幂的口径。此处固定 $\sigma$，移动的是同终点合并后的幂。要问两个成分能否直接由单张表的每项大小分开，无需知道高端的密度常数，也无需预先选实高度。准备就绪。

## 70.4 一致于深度的两段集中

(70.5) 还能分辨每个终点权重的大小。零权点均跳过。写 $\ell_n(y)=-\ln L_n(y)$，$b=\ln B$，$m_n(y)=\min\{|\ell_n(y)|,|\ell_n(y)-nb|\}$。则一致于 $n\ge1,\ u\ge0$，
$$
\boxed{\displaystyle
       \sum_{y\in Y_n:\,m_n(y)>u} L_n(y)^r\ll_\sigma e^{-c_\sigma u}.
       }                                                          \tag{70.10}
$$
即便不知有无逃逸，这个分离也已成立。

**证。** $\sum_y L_n(y)\le C_\sigma$（按原来源求和）。故可设 $u>\ln(1+C_\sigma)$。$L_n<B^{-n}e^{-u}$ 的全部点至多付 $3^n B^{-nr} e^{-ru}=e^{-ru}$。其余只需看
$$
B^{-n}e^u<L_n(y)<e^{-u},
$$
该区间非空须 $2u<nb$。取 $K=\lfloor\varepsilon u\rfloor$，固定 $\varepsilon>0$ 使 $\varepsilon b<1/2,\ \varepsilon\ln3<r/2,\ \varepsilon\ln Q<(1-r)/2$。

- 日 $K$ 已入表的部分，此后至多 $3^K$ 点。每点整个 $r$ 次幂不超过 $e^{-ru}$，总计 $\le e^{-ru/2}$。
- 最后 $K$ 日进入的部分，总一次权至多 $C_\sigma Q^{K-n}$。若这批在某点所占权 $v$ 至少为该点总权的一半，则 $L_n(y)^r\le 2v(B^{-n}e^u)^{r-1}$。合计 $\ll_\sigma Q^K e^{-(1-r)u}$，这里 $B^{1-r}=Q$。
- 剩下的点若无日 $K$ 以前含当日的贡献，则中间批占该点一半以上。由 (70.5) 总计 $\ll_\sigma e^{-c_\sigma K}$。证毕。

记
$$
\mathcal A_n=\{y\in Y_n:L_n(y)\ge B^{-n/2}\},\qquad
 \mathcal D_n=Y_n\setminus\mathcal A_n .
$$
对小端 $\ell_n$ 和大端 $\ell_n-nb$ 分别有一致的加权指数矩，特别有界一阶矩。由 (70.5) 也直接得
$$
\begin{split}
 \sum_{\mathcal A_n} F(y)L_n(y)^r
    &=\sum_C a_C F(S^n u_C)+o(1),\\
 \sum_{\mathcal D_n} F(y)L_n(y)^r
    &=b_\sigma d(F)+o(1).                                         \tag{70.11}
 \end{split}
$$
第一行对任意 $|F|\le1$，第二行要求 (70.7) 中的标记。事实上固定 $K$ 后，早批落在 $\mathcal D_n$ 至多付 $3^K B^{-nr/2}$，晚批在 $\mathcal A_n$ 的单独幂和也趋零。后者可用 $\#\mathcal A_n\le B^{nr/2}\sum L_n^r=O_\sigma(B^{nr/2})$ 及总一次权 $O_\sigma(Q^{K-n})$ 取凹性，得 $O_{\sigma,K}(Q^{-nr/2})$。再放 $K$ 即证。第二行由 (70.3) 相减。

对任一固定 $T_0>0$ 及 $|t|\le T_0$ 有
$$
\boxed{\quad
 \sum_{y\in Y_n} F(y)L_n(y)^{r+t/n}
  =\sum_C a_C F(S^n u_C)+B^{-t} b_\sigma d(F)+o(1).
 \quad}                                                           \tag{70.12}
$$
对充分大 $n$，式中指数为正。由 (70.10)，将 $e^{-t\ell_n/n}$ 按最近中心换成 $1,B^{-t}$ 两个值的**总绝对误差**为 $O_{\sigma,T_0}(1/n)$，因为每点相对误差至多 $C_{T_0,\sigma} m_n e^{T_0 m_n/n}/n$。这个速度只适用于换中心，不包含 (70.11) 本身的极限误差。

还有一张单表上的非负读数。约定 $[x]_0^1=\min(1,\max(0,x))$，置
$$
J_n=\sum_{y\in Y_n} L_n(y)^r[1-\ell_n(y)/(nb)]_0^1 .
$$
由同一估计，
$$
\left|J_n-\sum_{\mathcal A_n}L_n(y)^r\right|\ll_\sigma1/n,
 \qquad \lim J_n=\sum_C a_C .                                    \tag{70.13}
$$
$J_n\to0$ 等价无逃逸。分界点可用任意固定的内部比例，不能直接把两个中心当成两份都为正的质量。

### 补查三，取消折减与额外圈

再问若不给起点作轨道折减，同终点的两种权之差能否在 $p=19/40,\sigma=2$ 时直接对**全部**真实正奇终点求和，且对任意日期一致截去大起点。查 Syracuse reciprocal product distortion, inverse branch moments、deterministic pushforward killing concave power sum、site:rstation.ai 祖先标记。[#102](https://rstation.ai/problems/collatz/papers/102) 给首落点和标签矩的比较背景，[#176](https://rstation.ai/problems/collatz/papers/176/v1) 的倒数幂为线性权，[同步会合稿](https://hexagonmath.org/pdf/2612.03291v1#page=2) 关注有界同步日。对照 [R48](R48_long_connections.md)、[R49](R49_signed_depth.md)、[R67 右窗](R67_diagonal.md) 区分额外圈与逃逸。此处不预设同步时限，试先对同终点作线性相减，再对差取小于一的幂。若可行，检验去掉 R69 中间日的代价，同时追查 (69.11) 中的真实入支日期。准备就绪。

## 70.5 同终点先相减，所有正奇终点都可保留

此节独立于 (70.2)–(70.13)。现在允许任意 $\sigma>1$，仍用 (70.1) 定义 $L_n$。多记一份同样的起点权，走同样的步数，但沿途什么也不扣。置
$$
V_n(y)=\sum_{S^nu=y}u^{-\sigma},\qquad
 R_n(y)=V_n(y)-L_n(y)=
 \sum_{S^nu=y}u^{-\sigma}(1-D_n(u)^{-\sigma}).
 \tag{70.14}
$$
在同一个奇终点先把扣掉的量相加，最后才取幂。记 $R_{n,>M}$ 为只用 $u>M$ 的版本，$h=H_2(\log_3 2)=0.9499555\ldots$。有如下**日期一致的大起点估计**。若
$$
0<p<1,\qquad \sigma p>h,\qquad (\sigma+1)p>1,\qquad
 0<\alpha<\min\{\sigma p-h,(\sigma+1)p-1,(\sigma-1)p\},
$$
则
$$
\boxed{\displaystyle
   \sup_{n\ge0}\ \sum_{y\in\mathcal O} R_{n,>M}(y)^p
        \ll_{\sigma,p,\alpha} M^{-\alpha}\quad(M\ge1).
       }                                                          \tag{70.15}
$$
例如 $\sigma=2,\ p=19/40,\ \alpha=1/25000$。这个指数很小，不作数值速度承诺。

**证明。** 将起点限制在二幂壳 $X\le u<2X$ 的任意子集，右端对应的和记 $R_{n,X}$。取 $h<\theta<\min(1,\sigma p-\alpha)$。

1. $n\ge C_\theta\log_2(2X)$ 时，直接去掉 $1-D_n^{-\sigma}\le1$ 这一因子。按 [R69 (69.23)](R69_competition.md)，
$$
\sum_y R_{n,X}(y)^p
   \ll (1+\log X)^5 X^{(1-\sigma)p+\max(0,\theta-p)} .
$$
这里要用带质量的像估计，单看不同终点数会损失指数。
2. $n<C_\theta\log_2(2X)$ 时按 $H\le\min_{0\le i\le n}S^iu<2H$ 再分二幂层，$1\le H\le X$。该层每个源扣掉的比例至多 $\sigma n/(3H)$，由 $1-e^{-t}\le t$ 得出。终点由最小值和取得最小值的日期确定，故至多 $2(n+1)H$ 个。一次权至多 $C_\sigma(n+1)X^{1-\sigma}/H$。用凹性及次可加性得
$$
\sum_y R_{n,X}(y)^p
     \ll_\sigma (n+1)X^{(1-\sigma)p}\sum_{H\le X}^{\rm dyadic} H^{1-2p}
     \ll_\theta (1+\log X)^2 X^{(1-\sigma)p+\max(0,1-2p)} .
$$
两个幂指数都严格小于 $-\alpha$。跨壳用次可加性，从含 $M$ 的壳开始求和，证毕。这里使用的最小值只属已经走过的有限轨段。

**确有抵消。** 对 $n=1,\ u\equiv3\bmod4$，$S u=(3u+1)/2$ 互异且 $R_1(Su)\gg_\sigma u^{-\sigma-1}$，所以 $(\sigma+1)p>1$ 是必要条件。没有声称 $\sigma p>h$ 也必要。取 $\sigma=2,p=19/40$ 时，任何固定 $n$，$\sum_y L_n(y)^p=\sum_y V_n(y)^p=\infty$（分别理解为两和发散）。沿一个 $f_n(b)>0$ 的剩余类提升，比较 $\sum k^{-2p}$ 即证。即使只留首代表，未相减的 $L_n$ 也有 [R69 (69.16)](R69_competition.md) 的指数增长。不能将本节解释为两个发散总和相减。

## 70.6 一张表同时读出两类反例

令 $\mathscr C$ 为**所有**正奇整数的同日合并类，$G=\{u:T^j u=1\text{ 对某 }j\}$。因 $S1=1$，$G\cap\mathcal O$ 恰是其中一类。约定 $D_\infty^{-\sigma}=0$ 于任何终入圈的起点。写
$$
v_C=\sum_{u\in C}u^{-\sigma},\qquad
  l_C=\sum_{u\in C}(uD_\infty(u))^{-\sigma},\qquad
  \rho_C=v_C-l_C .
$$
则 (70.15) 范围内 $\sum_C\rho_C^p<\infty$，并且对所有 $|F|\le1$ 一致有
$$
\sum_{y\in\mathcal O} F(y)R_n(y)^p
       =\sum_{C\in\mathscr C}\rho_C^p F(S^n u_C)+o(1).              \tag{70.16}
$$
代表 $u_C$ 预先任取。固定 $M$ 只看 $u\le M$，各有限类终于和代表合并，权逐点收敛。任意有限尾段同理，故对它用 (70.15) 取极限再单调扩张，得到类端同一尾界。由 $|s^p-t^p|\le|s-t|^p$，源端和类端均可放开截断。证明没有把同日类错算成连通分量。圈长若为 $k$，其中有 $k$ 个不同相位类。

取 $F(y)=1_{y>1}$，即得
$$
\boxed{\displaystyle
  \lim_n\ \sum_{y>1,\ y\in\mathcal O} R_n(y)^p
     =\sum_{C\ne G\cap\mathcal O}\rho_C^p,\qquad
  \text{该极限为零}\ \Longleftrightarrow\ {\rm G001}.}
 \tag{70.17}
$$
对逃逸源，简单轨的倒数和有限，且第一步已使 $D_\infty>1$；对额外圈，$\rho_C=v_C>0$。任一反例都有奇部，故必要性也成立。不需要 V005。用 $\sigma=2,p=19/40$ 时，可把左边换成只含 $1<y<2\cdot3^n$ 的和。更直接地**只正推所有 $u\le2^n$**，其余一律删去，(70.15) 给 $O(2^{-\alpha n})$ 的绝对误差。这个速度只控制删尾，不控制向极限的收敛。

**表外也可另算。** 若 $y\ge2\cdot3^n$，沿所有真实来源 $S^iu+1\ge(2/3)^{n-i}(y+1)$，故 $\ln D_n\ll (3/2)^n/y$。从 (70.1) 按 $y=b+2k3^n$ 求和，利用 $\sum_{b\in Y_n}f_n(b)^p\le3^n$，
$$
\sum_{y\notin Y_n} R_n(y)^p
   \ll_{\sigma,p} \left(\frac{3}{(2B)^p}\right)^n
      \sum_{k\ge1} k^{-(\sigma+1)p}.                               \tag{70.18}
$$
这里 $y$ 只取正奇数。例中 $3^{40}<18^{19}$。若一般参数下右边不给衰减，仍可用 $u\le2^n$ 必已入表和 (70.15)。

**这个等价式的限度。** 一开始就用 $p=1$ 或只跟踪有限起点，也能写出等价于猜想的极限。新增的是把 $p$ 降到 $0.475$ 后任意日算全表并在起点上统一截尾，还能保留额外圈。它没有说明有限起点一定入 1。若用“先取有限集，等全部进 1，再放大有限集”证明零极限，第一步已经用了 G001。

### 补查四，改在取幂后相减能否按日追踪

在 (70.15) 的截尾之外，试为所有日期给出可相加的收入与损耗，要求两项单独在全奇轴上也绝对可和。查 Collatz transfer operator inverse mass merging loss conservation、site:rstation.ai competing paths、deterministic pushforward entropy dissipation。对照 [#385](https://rstation.ai/problems/collatz/papers/385) 的 competing paths 背景、[R68 (68.24)](R68_sparse_growth.md) 的相对损耗和 [R69 (69.23)](R69_competition.md) 的像权。这里对同一终点的两个**幂**作差，不把任一无穷总和单独搬到另一侧。准备就绪。

## 70.7 取幂后相减，按日的总收支也有限

从此只需 $\sigma>1,\ 0<p<1,\ \sigma p>h$。令 $w(z)=3z/(3z+1)$，
$$
\begin{split}
 A_n(z)&=V_n(z)^p-L_n(z)^p,\qquad
 i_n(z)=(1-w(z)^{\sigma p})L_n(z)^p,\\
 d_n(z)&=A_n(z)+i_n(z)=V_n(z)^p-(w(z)^\sigma L_n(z))^p .
 \end{split}
$$
$d_n$ 在本节是扣减后、本次合并前的差值，并非自然密度。不同于 (70.14)，这里先在**同一点**各取幂再作差。即使两张原表各自发散，仍有
$$
\boxed{\displaystyle
        \sum_{n\ge0}\sum_{z\in\mathcal O} i_n(z)<\infty .}          \tag{70.19}
$$
并且将 $L_n$ 限为 $u>M$ 时，该二重和为 $O(M^{-\alpha})$，可取任意 $0<\alpha<\min(\sigma p-h,(\sigma-1)p)$。

**证明。** 仍按起点壳分开，$L_{n,X}$ 记壳的贡献。取 $h<\theta<\min(1,\sigma p-\alpha)$，$b_X=\lceil C_\theta\log_2(2X)\rceil$。
- 对 $n<b_X$，按**当日** $H\le z<2H$ 分层，$1-w^{\sigma p}\ll 1/H$。该层至多 $2H$ 个点，一次权不超过 $C X^{1-\sigma}$。故按幂求和再乘 $1/H$，仅需 $O(H^{-p}X^{(1-\sigma)p})$。所有二幂 $H\ge1$ 可和。这一步去掉了 (70.15) 的条件 $(\sigma+1)p>1$。
- 从 $b_X$ 起，定义 $U_n=\sum_z L_{n,X}(z)^p$。每个点先折减，随后合并，凹幂的次可加性给
$$
U_n-U_{n+1}\ \ge\ \sum_z(1-w(z)^{\sigma p})L_{n,X}(z)^p .
$$
这里单壳只有有限点。望远镜后只需 $U_{b_X}$，由 (69.23) 至多 $O((1+\log X)^5X^{(1-\sigma)p+\max(0,\theta-p)})$。两部分都按壳可和，用次可加性得到 (70.19)。

**逐点合并损耗。** 定义 $(S_*D)(y)=\sum_{Sz=y}D(z)$，
$$
k_n(y)=(S_*d_n)(y)-A_{n+1}(y)\ge0 .
$$
非负性来自 $(x+t)^p-x^p$ 随 $x$ 减小而增大。逐份加上差值 $V_n(z)-w(z)^\sigma L_n(z)$，合在同一点后的总增长至多逐份单算的增长。无限组由单调逼近各原权及幂差总和得到。$A_0=0$，由 (70.19) 归纳 $\sum A_n<\infty$。求和可得
$$
\sum_{n,y} k_n(y)\le\sum_{n,z} i_n(z)<\infty,\qquad
  \sum_n\|A_{n+1}-S_*A_n\|_1<\infty .                              \tag{70.20}
$$
每一步均未分开两张发散的整表。

**所有标记下的极限。** 用 $u_C,v_C,l_C$ 同 §70.6，则
$$
\sup_{|F|\le1}
  \left|\sum_y F(y)A_n(y)-\sum_C (v_C^p-l_C^p)F(S^n u_C)\right|\to0.
 \tag{70.21}
$$
事实上在第 $m$ 日保留一个有限终点集合 $B_m$，入选各点挑一个当日到达它的奇源。往后 $A_n$ 落在 $S^{n-m}B_m$ 外的质量至多 $\sum_{z\notin B_m}A_m(z)+\sum_{j\ge m,z}i_j(z)$，因 $A_{j+1}\le S_* (A_j+i_j)$。先取大 $m$ 再取有限集可使其任意小。有限代表上的位置终于由固定同日类决定。在任一固定类的代表终点，参与的源集合随 $n$ 增至整个类，原权被 $u^{-\sigma}$ 支配，故差趋于 $v_C^p-l_C^p$。对遗漏的任意有限类也应用此极限，便得遗漏类总权同一小量，证毕。

这一证明同时给出另一条路。对 $1<\sigma<2$ 和 §70.1 的 $r$，(70.3) 把 $L_n$ 换成 $V_n$ 后，普通项**完全不变**，原子项改成所有同日类的 $v_C^r$，包括经典圈。因固定代表终会上表，(70.21) 可限到 $Y_n$。这里 $\sigma r>h$。确实，$\ln B$ 对 $\sigma$ 凹，在 $\sigma_0=\log_2(8/3)$ 用切线，得到
$$
\frac{\ln B}{\sigma}
 \le \frac85\ln2+\frac{\ln5-\tfrac85\ln(8/3)}{\sigma}
 \le \frac85\ln2+\ln5-\tfrac85\ln(8/3)<\frac{20}{19}\ln3 .
$$
第二步用 $5^5>(8/3)^8$，末步等价于 $(5^5(3/4)^8)^{19}<3^{100}$。

## 70.8 不用判别圈的相对损耗式

把 1 当作出口。设
$$
\begin{split}
 M_n&=\sum_{z>1} A_n(z),\quad I_n=\sum_{z>1} i_n(z),\quad
 D_n^*=M_n+I_n,\\
 K_n&=\sum_{z>1:Sz=1} d_n(z)+\sum_{y>1} k_n(y),\quad
 \epsilon_n=K_n/D_n^* .
 \end{split}
$$
各和只取正奇点。1 不会回流，故 $M_{n+1}=D_n^*-K_n$。每一日均存在未到 1 的源，例如足够大的 $2^a-1$ 在前 $n+1$ 步间距全为 1。因此 $0\le\epsilon_n<1,\ D_n^*>0$，并由 (70.19) 知 $\sum K_n<\infty$。这里是**绝对**损耗有限。相对量满足
$$
\boxed{\quad
 {\rm G001}\quad\Longleftrightarrow\quad\sum_{n\ge0}\epsilon_n=\infty .
 \quad}                                                           \tag{70.22}
$$
由 (70.21)，$M_\infty=\sum_{C\ne G\cap\mathcal O}(v_C^p-l_C^p)$，为零当且仅当 G001。若 $\sum\epsilon_n<\infty$，恒等式 $M_{n+1}=(1-\epsilon_n)(M_n+I_n)$ 给 $M_\infty\ge M_1\prod_{n\ge1}(1-\epsilon_n)>0$。反之当 $M_\infty>0$，用 $\sum K_n<\infty$ 除以最终的正常数下界即可。也可逐日迭代，得到
$$
M_\infty=\sum_{j\ge0} I_j\prod_{n\ge j}(1-\epsilon_n).
$$
绝对收支有限与相对收支发散相容，不能混用。

**每组合并的精确比较。** 固定 $y>1$，取组 $S z=y$，记 $v_z=V_n(z),\ t_z=w(z)^\sigma L_n(z)$。若 $v_z$ 全零则费用为零，否则取 $v_z$ 最大者 $z_*$，简记其值 $v_*,t_*$，置 $b=\sum_{z\ne z_*}v_z$。定义
$$
N=\sum_{z\ne z_*}(v_z^p-t_z^p),\qquad
   P=(v_*^p-t_*^p)-[(v_*+b)^p-(t_*+b)^p].
$$
二者均非负，且
$$
\tfrac12(1-2^{p-1})(N+P)\ \le\ k_n(y)\ \le\ N+P .              \tag{70.23}
$$
从全组 $v$ 开始，逐点改成 $t$。总损耗等于各点单算的降幅减去合计后的降幅。先改最大点，该项损耗恰为 $P$，其余介于 0 和 $N$ 之间。最后改最大点，则改任何其他点时，总和始终至少为该点当前值的两倍。由 $p x^{p-1}$ 积分，合计降幅至多为单点降幅的 $2^{p-1}$ 倍，故总损耗至少为 $(1-2^{p-1})N$。两个次序合并即得。无限组先保留最大点及有限多项再放大。

因而 (70.22) 的分子可换成「直接流入 1 加每组 $N+P$」。只保留直接流入和 $N$ 仍是充分条件。比较 [R68 (68.24)](R68_sparse_growth.md)，这里也能在 $\sigma=2,p=19/40$ 工作，且额外圈不会因长时间反复折减而消失。没有证明这些量相对于每日的 $D_n^*$ 足够大。尤其不能把表内普通新权的指数增长解释成 (70.23) 的损耗。

## 70.9 回到真实旁支，先去掉已经在主轨上的那个点

固定一条假想逃逸奇轨 $R=\{x_j=S^j a:j\ge0\}$，沿用 §70.1 的 $1<\sigma<2,r$。令
$$
\mathcal Z=\{z\in\mathcal O\setminus R:S z\in R\},\qquad
 E_j=P(x_{j+1})\setminus P(x_j),\quad\Delta_j=d(E_j).
$$
$H_n(B)$ 表示 $H_n(1_B)$。则
$$
\begin{split}
 &\sum_{z\in\mathcal Z}|H_n(P(z))-b_\sigma d(z)|\longrightarrow0,\\
 &\boxed{\displaystyle
 \sum_{j\ge0}\left|
 H_n(E_j)-1_{x_{j+1}\in Y_n}L_n(x_{j+1})^r-b_\sigma\Delta_j
 \right|\longrightarrow0 .}                                     \tag{70.24}
 \end{split}
$$
第二式中删掉的是某个终点收到的**全部**来源，可能远大于指示函数所指单点本身的起点权。

**证明。** 对第一式，取任意有限个 $P(z)$ 给任意符号，它们互不相交。测试只在这些 $z$ 处可能违反不变性，它们的正向闭包包含在
$$
\mathcal Z\ \cup\ \{2^b x_j:b,j\ge0\}.
$$
后者由 (69.2) 的几何和幂稀疏。前者在 $z\le X$ 时 $S z\le2X$，按 $S z$ 和 $e(z)=O(\log(2X))$ 计数，换大一点的 $\theta<1$ 仍幂稀疏。因此可统一用 (70.3)。每个固定代表若会进入任一 $P(z)$，则终于并入 $R$，以后不再属于任何 $P(z)$。若从未进入，则贡献一直为零。用 $\sum_C a_C<\infty$ 得原子项整体消失，再对有限集和符号取上确界。第二式可直接对有限个
$E_j\setminus\{2^b x_{j+1}:b\ge0\}$ 的带符号和重复本证，它们恰是相应旁支的并。删去的集合自然密度为零，奇点只有一个。无需假设自然密度可数可加。

**不能删掉此修正。** 若有该逃逸轨，则 $x_n\in Y_n$ 对大 $n$ 成立，且
$$
H_n(E_{n-1})\ \ge\ L_n(x_n)^r
            \ \ge\ (aD_\infty(a))^{-\sigma r}>0 ,
      \qquad \Delta_{n-1}\to0 .                                   \tag{70.25}
$$
故未修正的读数即使在零增量极限下也能报出常数量级。这个条件反例只需一条待排除的真轨，**不主张它存在**。若每次换一条轨，(70.24) 也没有给出任意轨一致的进入日期。

还有更直接的检查。由 (69.5) 的标签 $(S z,z,n+1)$，
$$
\sum_{n\ge0,z\in\mathcal Z} V_n(z)^p\ll_{\sigma,p}1
                    \qquad(\sigma>1,\ \sigma p>h,\ 0<p<1).
 \tag{70.26}
$$
所以 $A_n(z)$ 和 $R_n(z)^p$ 在**最后一个旁支点**的全日期和也有限。若计整片尚未并入的盆地，(70.16)、(70.21) 只给相应总和随日趋零，不能由此推出跨日可和。固定代表并入以前可能在同一盆地停留很多日。这也是拿 (70.22) 接 (69.11) 的第一个未证处。

### 补查五，完全有限的相对量

查 finite trajectory cutoff collision power sum、first hitting loss competing Collatz paths。[#37](https://rstation.ai/problems/collatz/papers/37/v1) 讨论逆树赋值截断，[#102](https://rstation.ai/problems/collatz/papers/102) 看首落点。下节只截正向**源**，回到 (70.14) 的差再取幂。这样可以在每个奇步日用一张有限表，避免把趋零的绝对误差直接除以可能更小的分母。准备就绪。

## 70.10 有限源版本，只比较到 1 与次大以下各支

取 (70.15) 的参数，尤其 $\sigma=2,p=19/40$。第 $n\ge1$ 天只用起点 $u<2^{n+1}$，写 $\widehat R_n$ 为按 (70.14) 算得的非负数。设
$$
W_n=\sum_{z>1}\widehat R_n(z)^p.
$$
对每个 $y>1$ 的正权父点组 $S z=y$，任挑一个权最大的父点保留。令 $Q_n$ 是这些被保留者的集合。置
$$
B_n'=\sum_{z>1:\ z\notin Q_n}\widehat R_n(z)^p .
$$
故凡 $S z=1,\ z>1$ 均计入，其他组若只有一支则不计。得到
$$
\boxed{\qquad
    \sum_{n\ge1} B_n'<\infty,\qquad
    {\rm G001}\ \Longleftrightarrow\
      \sum_{n\ge1} \frac{B_n'}{W_n}=\infty .
       \qquad}                                                     \tag{70.27}
$$
每项是真正的有限和。不必识别任何周期或等到所有起点命中 1，亦不对未来折减定下界。$u=2^{n+1}-1$ 在第 $n$ 日到 $2\cdot3^n-1$，所以 $W_n>0$。

**第一步，合流。** 若把今日的 $\widehat R_n$ 仅向前搬一步，在 1 处删去，其幂和的净降幅
$$
L_n'=W_n-\sum_{y>1}(S_*\widehat R_n)(y)^p
       \quad\text{满足}\quad (1-p)B_n'\le L_n'\le B_n'.
$$
对同组权最大值 $a>0$ 和其余 $b_i\le a$，由切线不等式
$(a+\sum b_i)^p-a^p\le p a^{p-1}\sum b_i\le p\sum b_i^p$。流向 1 的父点付全额。这证明比较。

**第二步，所有新增长之和有限。** 令 $J_n'=W_{n+1}-(W_n-L_n')\ge0$。其来源一是 $2^{n+1}\le u<2^{n+2}$ 的新壳，按 (70.15) 及次可加性，其费用总和有限。其二是老来源的扣减比例逐步升高。对这部分，不能直接把 $i_n$ 当成 (70.14) 的增长。改用
$$
(\textstyle\sum_j(a_j+b_j))^p-(\sum_j a_j)^p
    \le\sum_j ((a_j+b_j)^p-a_j^p),\qquad a_j,b_j\ge0 .
$$
这是 (70.20) 的同一凹性，故可分壳计费，壳内也可分组计费。

在每壳 $X$ 取 §70.7 的 $b_X$。前 $b_X$ 日逐日用 (70.15) 对该壳的界 $O(X^{-\alpha})$ 控制次日增长，合计仍按壳可和。此后按 $S^{b_X}u$ 分组。每组所有点再也不会分离，它们扣掉的总权单调上升，上界为该组的原权 $\sum u^{-\sigma}$。因此即使忽略组间后来发生的合并，各组今后所有增长按各自的幂差望远镜求和，也只需
$$
\sum_y\left(\sum_{X\le u<2X:\,S^{b_X}u=y}u^{-\sigma}\right)^p .
$$
由 (69.23) 此界按壳可和，遂有 $\sum J_n'<\infty$。这里每个壳是一次性整壳进入，若中途才启用，就只需望远镜和的一段。

**第三步，判据。** $W_{n+1}=W_n-L_n'+J_n'$ 给 $\sum L_n'<\infty$。由 (70.15)–(70.17)，$W_n$ 的极限为零当且仅当 G001。若极限正，相对损耗可和。若相对损耗可和，则从充分晚的某日起 $L_n'/W_n<1/2$，且 $W_{n+1}\ge W_n(1-L_n'/W_n)$ 给正下界。与第一步合并即得 (70.27)。

**特别留给下轮的量。** 任取 $0<\eta<\alpha$，当天所有 $u>2^{\eta n/\alpha}$ 在幂和中的费用总计 $O(2^{-\eta n})$。若想靠这批源迫使相对量发散，必须同时给分母上界。若存在反例，分母终于有正下界，单靠这批源的绝对费用即使全部被合并也只给可和数。下轮可改试在 $W_n$ 不小且不是主要流入 1 时，早期来源在多日块内的首次合并。必须保留它们来自同一批真实整数，(69.C2) 的逐窗模型不能替代。

### 补查六，是否能保留两种余数

查 first visit conditional joint residue arithmetic progression、[Rees 两猜想联合法则稿](https://hexagonmath.org/pdf/2612.07147v1#page=4)、[#178](https://rstation.ai/problems/collatz/papers/178)。本文的标签是指定轨上两个移动前驱集的差，保留最后实命中事件。复查 [#422 定理 5](https://rstation.ai/problems/collatz/papers/422) 对应几何参数 $\theta=1-2^{-\sigma}$。该稿所述绝对连续范围 $1/2<\theta\le0.552695$ 若作为条件，可使 (70.2) 的常数严格正，例如 $\sigma=11/10$。$\sigma=6/5$ 超出这段。以下改用实际整数源、平滑壳权及 [R55 (55.12)](R55_boundary_mass.md)，不要求 (70.2) 非零。准备就绪。

## 70.11 实际来源可以同时限定两种低位

沿用 [附录 B.1、B.5](R70_pairs.md)，取真逃逸轨上任意切段 $E=P(b)\setminus P(a)$，$\Delta=d(E)$，其中 $a,b$ 是按时间由前至后的两个奇点。令 $X\ge4,\ k=\lfloor\log_2 X\rfloor,\ t,\ell\ge0$ 均为整数（$X$ 也可取实数），$t+\ell\le k/8000,\ m=2^t3^\ell$。对任何一个 $c\bmod m$，
$$
\boxed{\quad
 m\kappa^{-1}\sum_{y\equiv c\bmod m} W_X(y)1_E(y)
           =\Delta+O(k^{-6/5}),\qquad
 W_X(y)=\frac{(X-2|y-X|)_+}{4y^2},\quad\kappa=\tfrac12\ln(4/3).
 \quad}                                                           \tag{70.28}
$$
误差一致于上述全部选择。对不空的任意多类并取条件也成立，因分母对 $F=1$ 的相应归一值为 $1+O(m/X)$。

**证明。** 读前 $t$ 个快捷步，给定二进类已有 $v=T^t y=M y+B_0,\ M=3^q/2^t,\ 0\le q\le t$。进一步规定三进类后，$v$ 恰走遍模 $3^{q+\ell}$ 的一个类，因 $mM=3^{q+\ell}$。与 B.1 同样放 $V=MX$，平移费用 $O(B_0/V)$。取 $s=\lfloor0.9k\rfloor$。原源在 $t+s$ 日前过两个例外点的条件费用至多 $O(3^\ell2^{2t+s}/X)$，无模反换为 $O(2^s/V)$。区间端点费用 $O(3^{q+\ell}2^s/V)=O(3^\ell2^{t+s}/X)$，均指数小。因 $q+\ell\le k/8000$，B.5 五段一致估计原样适用，再用 B.1 无模式即得。

取互不相交的时间段，令 $k_i\ge i$，各段任取一类，$N_i$ 数壳 $[X_i,2X_i)$ 中该类已由真路径认证的新源。由 $W_{3X_i/2}\gg1/X_i$ 及 (69.10)，
$$
\boxed{\qquad \sum_i(m_i N_i/X_i)^{19/20}<\infty .\qquad}       \tag{70.29}
$$
取 $\ell=\lfloor k/8000\rfloor,t=0$ 也可。若能在各段的一类中得到 $\gg X_i i^{-20/19}/m_i$ 个实源，就有矛盾。选择哪一类可以事后决定，**同一段的 $N_i$ 不可按源分别选类**。

**反向检验。** 设仅凭这些位就圈出一批非空候选，甚至允许任意复杂的位函数。由 (70.28)，在平滑源下其成功率和全壳的成功率只差 $O(k^{-6/5})$。若宣称所有候选都绕过旧点，则迫使 $\Delta\ge 1-O(k^{-6/5})$，不可能在不交切段上反复发生。若只对中间的 $[X,2X)$ 声称整类成功，用 $W_{3X/2}$ 也会得到绝对正常数下界。这给低位选源策略的限制。另一方面，若只需认证一类中的一个很小比例，限制未排除目标，仍需用给定前缀以后的真实路径来区分。

[附录 C](R70_angle.md) 提供与选源独立的试验。这里只用 (70.C3) 的有限格能量，注意该文 $J_d$ 是 R68 的相位读数，与 (70.13) 的对数截断读数不同。令 $q$ 取到 $\delta=\{q\log_2 3\}\to0$，在 $a+iq$ 的单个日期格上，证明二阶差的**平方和**沿一列趋零即足以排逃逸。平方和除以项数则无条件趋零，不能代替它。

### 补查七，回推到首次到达 1 的日期

查 Collatz first hitting 1 reciprocal distribution、discrete hazard rate survival infinite product。普通生存函数与风险率的关系可对照[生存分析讲义](https://www.karlin.mff.cuni.cz/~pesta/vse-mff.pdf#page=129)。现问上轮 (69.5) 只取 $R=\{1\}$ 能否直接给出每日不同源截止、风险率的**低于一次幂**版本。若成立，要明确它和 (70.27) 的逻辑依赖。准备就绪。

## 70.12 更短的一条路，只记录真正入 1 的起点

**这一步直接用 L295 就够了。** 回看 (70.27)，若只为得到排除两类反例的充分条件，改回未折减的一次权，便能去掉所有普通合并，只数进入 1。低幂可以移到比值的最外层。

取任意整数日期 $0\le n_1<n_2<\cdots$，任意不降且趋于无穷的源截止 $X_i$。记 $\tau_1(u)=\inf\{j\ge0:S^j u=1\}$，永不到者为 $+\infty$。固定 $\sigma>1,\ h/\sigma<p\le1$。只数正奇源，定义
$$
T_i=\sum_{u\le X_i:\,\tau_1(u)>n_i} u^{-\sigma},\qquad
 H_i=\sum_{u\le X_i:\,n_i<\tau_1(u)\le n_{i+1}} u^{-\sigma},\qquad
 r_i=\begin{cases}H_i/T_i&T_i>0,\\1&T_i=0.\end{cases}
$$
此处 $T_i,H_i$ 是两个数，与快捷映射及 (70.1) 的测试分开。则
$$
\boxed{\quad
 \sum_i H_i^p\ll_{\sigma,p}1,\qquad
 {\rm G001}\ \Longleftrightarrow\ \sum_i r_i^p=\infty .
 \quad}                                                           \tag{70.30}
$$
第一式甚至允许取任意两两不交的日期集合和各自任意的截止，第二式用上述相接的区间。可固定 $n_i=i,\ X_i=i^2,\ \sigma=2,\ p=19/40$。无需边算边找合适的窗。更一般可把每个区间结束日和下个截止按已见的资料选择，只要最终满足这些量词。

**证。** 对 [R69 (69.5)](R69_competition.md) 取 $R=\{1\}$。忘掉最后父点，只按首次进入的奇步日分组，用 $(\sum a_j)^p\le\sum a_j^p$ 得
$$
\sum_{m\ge1}\left(\sum_{\tau_1(u)=m}u^{-\sigma}\right)^p<\infty .
$$
再合并互不交叠的日期和删减源即得第一式。若有一个未入 1 的奇源 $u_0$，则 $T_i\ge u_0^{-\sigma}$ 最终成立，故 $\sum r_i^p<\infty$。反过来若此和有限，则最终 $T_i>0,\ r_i<1/2$，且 $\sum r_i<\infty$。截止不降给
$$
T_{i+1}\ge T_i-H_i=T_i(1-r_i).
$$
故 $T_i$ 有正下界。但 $T_i\to\sum_{\tau_1(u)=\infty}u^{-\sigma}$ 由支配收敛，必有反例。约定空表取 1 是为了让无限次清空被记为成功，并无一次有限清空即足够的意思。

**对照。** 若用 $p=1$，连 (69.5) 都不需要。这里允许的是低幂发散。例如只需在正上密度的一批区间有 $r_i\gg i^{-40/19}$，或更弱地使这些下界的 $19/40$ 次幂和发散。该尺度的一次幂本身可和。这个放宽来自首次到达 1 的分布所受的限制。任意离散生存序列没有此性质。比如风险率 $r_i=(i+1)^{-2}$ 留下正生存概率，而 $\sum r_i^{19/40}=\infty$。**没有证明真实首次命中会给出所需下界。**

**选用哪条。** 只打 1 的时钟，(70.30) 最短，也能同时覆盖额外圈。若企图以大量非 1 合并替代直接吸收，则要用 (70.27) 或 (70.22)。若只打逃逸，可试 (70.29) 的指定低位类或 (70.C3) 的单格二阶差。三者的输入没有相互代换。尤其 $T_i$ 指尚未到达的实际质量，不能用同壳无条件首落点概率作分母。

### 补查八，能否连非 1 合并也去掉折减

从 (70.30) 反推 (70.27)。问对原始 $u^{-\sigma}$，能否在任意相接日期区间上，先把各终点非最大前支的**一次权**按少量类别求和，再取 $p$ 次幂。查 first merger second largest mass、conditional min entropy Bayesian error、deterministic aggregation，对照 [Sason–Verdú](https://www.ee.technion.ac.il/people/sason/ISIT17-ISSV-paper.pdf#page=3) 的单次最佳猜测误差、[R68](R68_sparse_growth.md) 的单步分组和 [R69](R69_competition.md) 的源壳。这里要对无界日期序列总计，并允许源截止在各窗独立选取。准备就绪。

## 70.13 任意时间块内的真实合并，回到原始倒平方权

这是复盘后选出的主入口。它用 L297 的 (69.23)，不需要临界表常数、L159、V005 或 (70.15)。仍用 $\sigma>1,\ h/\sigma<p<1$。任取互不交叠的奇步时间段 $[a_i,b_i)$，$0\le a_i<b_i$ 为整数。每段可**独立**取 $1\le X_i\le\infty$。在段首按实际位置收集尚未到 1 的原权
$$
v_i(z)=\sum_{u\le X_i:S^{a_i}u=z}u^{-\sigma}\quad(z>1),\qquad
  Y_i(z)=S^{b_i-a_i}z,\qquad T_i=\sum_{z>1}v_i(z).
$$
只计正奇数。对每一段末位置 $y$，定义
$$
c_i(y)=\sum_{z>1:Y_i(z)=y}v_i(z)
         -1_{y>1}\max_{z>1:Y_i(z)=y}v_i(z),\qquad
  B_i=\sum_y c_i(y).
$$
空组最大值取零。有正权时最大值存在。到 1 的全部计入，到其余各点的都扣去最重的一个**段首位置**。若两条路在段首已经合并，它们这一次只能属于同一支。对任意固定 $A\ge0$，将每一日块的末位置任意分成至多 $(2+a_i)^A$ 类，记分割为 $\mathcal P_i$，则
$$
\boxed{\displaystyle
   \sum_i\sum_{D\in\mathcal P_i}
           \left(\sum_{y\in D} c_i(y)\right)^p
                    \ll_{\sigma,p,A}1 .}
 \tag{70.31}
$$
特别 $\sum_i B_i^p\ll_{\sigma,p}1$。分割可以在看完整段后选择。没有取无限多个单点类别。

**第一步，延后整壳加入。** 取 $h<\theta<\min(1,\sigma p)$，$C=C_\theta$ 同 (69.23)，可增大到至少 1。对二幂壳 $X\le u<2X$，令 $s_X=\lceil C\log_2(2X)\rceil$。只在 $s_X$ 那一天，把这一壳的源按当天的真实终点加入一个辅助系统。已入 1 的删掉，此后到 1 也删掉。当天新壳的原权按终点合计再取幂，费用至多
$$
e_X\ll_{\theta,p,\sigma}(1+\log X)^5
           X^{(1-\sigma)p+\max(0,\theta-p)} .
$$
这正是 (69.23)，$X=1$ 可单计。严格负指数给 $\sum_X e_X<\infty$。

记辅助系统的当日原权为 $v^*_a$，当日已含新壳，$U_a=\sum_{z>1}v^*_a(z)^p$。在 $[a_i,b_i)$ 内先只走段首已有的来源，令 $c_i^*(y)$ 由它们计算。与 §70.10 第一步相同，组内最大值以外各支的 $p$ 次幂之和乘 $1-p$ 是合并时幂和下降的下界。该和至少为 $c_i^*(y)^p$。到 1 的组也成立。段内及段尾加入的新壳在段尾的费用至多其各自 $e_X$。故
$$
(1-p)\sum_y c_i^*(y)^p
    \le U_{a_i}-U_{b_i}+\sum_{a_i<s_X\le b_i}e_X .
$$
有空隙就补齐为相接区间后再丢掉空隙的非负损耗。求和至多花 $\sum_X e_X$。对辅助系统，所有单点的幂和均已控制。

**第二步，只在一次权下补回未加入的大源。** 对非负列 $v$，$\sum v-\max v$ 在各坐标单调不减，加一列非负权使该量增加至多新权的总和。先由辅助系统删掉超过 $X_i$ 的起点，再补足尚未到加入日且在截止内的起点。因此
$$
0\le c_i(y)\le c_i^*(y)+t_i(y),\qquad
   \sum_y t_i(y)\le\sum_{X:s_X>a_i}\ \sum_{X\le u<2X}u^{-\sigma}
                \ll_{\sigma,C}2^{-(\sigma-1)a_i/C}.
$$
前者是补入的一次权按终点分配。即使最大支换了也成立。合类后用凹性，新增预算每段至多
$$
(2+a_i)^{A(1-p)}\left(\sum_y t_i(y)\right)^p,
$$
对不同整数 $a_i$ 可和。辅助项合类只变小，证毕。证明实际上允许至多 $2^{c a_i}$ 类，其中任意固定 $0<c<(\sigma-1)p/(C(1-p))$ 均可，常数依赖该选择。

### 可以怎样用它

若 $a_i=n_i,\ b_i=n_{i+1}$，截止不降、趋于无穷，则
$$
\boxed{\displaystyle
 {\rm G001}
 \quad\Longleftrightarrow\quad
       \sum_i (B_i/T_i)^p=\infty
 \quad\Longleftrightarrow\quad
       \sum_i\sum_{D\in\mathcal P_i}
          \left(\frac{\sum_{y\in D}c_i(y)}{T_i}\right)^p=\infty .
       }                                                          \tag{70.32}
$$
空表整段记 1。若有反例，分母最终有正下界，(70.31) 给收敛。若全称成立，(70.30) 的 $H_i=c_i(1)\le B_i$，合成一类的幂又最小。若只求**充分条件**，时间段可以有空隙，截止可以上下波动但要趋于无穷。

这使瞄准非 1 合并的试验可以不计算折减积。取 $\sigma=2,p=19/40$。每个 $i$ 若能认证 $i$ 个不同段末位置，每个有两支**不同段首位置**分别携带至少 $c\,i^{-80/19}T_i$，则用 $i$ 个单独类别和一类其余位置，费用至少 $c^{19/40}/i$。在正上密度的 $i$ 上做到就足够。更直接的目标是随 $i$ 给出这些位置和任意两支中较轻一支的份额，使其 $19/40$ 次幂合计发散。不必找出组内最大者，也不必要求某支恰到 1。**尚未得到所需的真实双支下界。**

**为什么保留类别数。** 取首段 $[0,1)$ 与全部奇源，对每个奇三进单位 $y>1$，有两个前驱 $(2^s y-1)/3$，分别取 $s=1,3$ 或 $2,4$，均为正奇数且小于 $6y$。所以 $c_1(y)\gg_\sigma y^{-\sigma}$。若 $\sigma p\le1$，把整个奇轴逐点取幂，一天就发散。对任意有限截止也无统一上界。反例恰在“先分成无限多组再加回大源”处，不能按单点把早期费用送过 (70.31)。

**不同观察位置。** (70.27) 在每个奇终点的父支上逐项取幂，允许保留所有细节，权包含真实扣减。(70.31) 用原权、任意时间段且不必分辨首次到 1 的路径，代价是分类数受限。与 (70.29) 相比，此处真合流只需同日到同点，终点可自由选择，分母却必须用段首真正尚存的权。不能把已经进 1 的两支再当作两个段首位置来计数。
