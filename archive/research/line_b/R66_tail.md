# R66 附录 B　低奇次短段与未截断的偏置

## 文献开工检查

2026-12-24 上海。沿 [R66 三路开工](R66_positive_parity.md) 和 [R65 附录 B](R65_tilt.md) 的偏置与相对下尾。目标为在 $h=\theta n$ 上加大末段权并去掉 (65.B2) 的多项式截断，区分真实短段的低奇次与独立字贡献。先查 tilted entropy odd count、first landing moments、record excursion、uniform joint atoms moderate deviations、Laplace principle rare trajectories。对照 [#135](https://rstation.ai/problems/collatz/papers/135/v1) 的倾斜三进律、[#102](https://rstation.ai/problems/collatz/papers/102) 首入原子上界、[#427](https://rstation.ai/problems/collatz/papers/427) 首过及祖先、[#10](https://rstation.ai/problems/collatz/papers/10/v3) 逐单位中心原子及 [#424](https://rstation.ai/problems/collatz/papers/424) 平移区间内持续高位的中偏差。后者问高位路径数，本附录保留提前到给定低点的准确日期和此后任意段。跨域及 Lean 范围见主文。使用 [R64 附录 B (64.B1)](R64_uniform_layers.md) 工作证明与 R65 (65.B8) 前的带标记展开，不引用平台稿的未核实加强版。准备就绪。

## B.1 删去权重截断后，可能新增多少

快捷 $T(2x)=x,\ T(2x+1)=3x+2$，遇到 1 也继续。$q_t(x)$ 计第 $0,\ldots,t-1$ 日奇输入总数。记 $\gamma=\log_2 3,\ \theta=1-\gamma/2,\ h=\theta n$。在 $1\le x\le 2^h$ 取普通概率 $\Pr_h$ 及期望 $\mathbb E_h$。令
$$
\ln n=o(\ell),\quad \ell=o(\ln^2 n),\qquad
 L=\lfloor\sqrt{n\ell}\rfloor,\quad r=n-L,\quad
 \delta=A\sqrt{\ell/n}\quad(A>0\text{ 固定}).
$$
例如 $\ell=(\ln n)^{4/3}$。沿用 (65.B2) 只在最后 $L$ 日改变权重，
$$
W_L(y)=(1-2\delta)^{q_L(y)}(1+2\delta)^{L-q_L(y)},\qquad
 M_n(A)=\mathbb E_h W_L(T^r x).
$$
记 $d_1$ 为最终到 1 者的自然密度。以下将截断换成对轨道的筛选，随后对**完全不筛选**的 $M_n(A)$ 给出判别。所有随 $n$ 变动的日期取整数。

令 $u(x)=\min_{0\le i\le r}T^i x$。对给定 $A$，取足够大的固定 $D,K>0$。有
$$
\mathbb E_h[W_L(T^r x)1_{u(x)>e^{D\ell}}]\longrightarrow (1+d_1)/2.
                                                                    \tag{66.B1}
$$
在余下的部分记
$$
\begin{split}
 c_*&=2\theta^2/\gamma^2,\qquad
 \Delta_{b,j}=\tfrac12-q_L(T^j b)/L,\\
 Z_n(A;D,K)&=
 \sum_{\substack{1\le b\le e^{D\ell}\\ 3\nmid b}}
   \frac1b\sum_{0\le j\le KL}
       \exp\!\left[4A\ell\Delta_{b,j}
                         -c_*\frac{(j+L)^2}{n}\right].
 \end{split}
$$
则存在常数 $C=C(A,D,K)$，使
$$
\begin{split}
 n^{-C}Z_n&\le M_n(A)
         \le (1+d_1)/2+o(1)+n^C Z_n,\\
 \ln M_n(A)&=\ln(1+Z_n)+O_{A,D,K}(\ln n).
 \end{split}                                                       \tag{66.B2}
$$
下界部分对任意固定 $D,K>0$ 成立。误差足够判别 $\ell$ 量级的对数增长，也足以在 $Z_n$ 指数小时给出未截断极限，不能区分 $Z_n$ 在多项式范围内的细部。

**推论。** 固定同一 $\ell$ 日历，以下三条等价。

1. 对每个固定 $A>0$，有 $\limsup_n(\ln M_n(A))/\ell\le0$。
2. 对每个固定 $D,K>0$，有
$$
\inf_{\substack{1\le b\le e^{D\ell}\\0\le j\le KL}}
                 q_L(T^j b)/L \ge 1/2-o(1).                        \tag{66.B3}
$$
3. 对每个固定 $A>0$，有 $M_n(A)\to(1+d_1)/2$。

确实，若第二条成立，每个给定 $A$ 选好 $D,K$，则 $Z_n\le (1+D\ell)(1+KL)e^{-c_*\ell+o(\ell)}$。结合 (66.B1)–(66.B2) 得第三条，第三条显然推出第一条。若第二条失效，某固定 $D,K,\varepsilon>0$ 及子列上有 $\Delta_{b,j}\ge\varepsilon$。可以取 $3\nmid b$，因为从任意 $b$ 走到第一个奇步刚执行完至多 $\log_2 b+1$ 日，落点不超过 $2b$ 且非三倍，原窗若被截去 $O_D(\ell)$ 日，把窗后移同样多日至多改变这么多奇次。略增 $D$ 并将 $\varepsilon$ 减半即可。取 $4A(\varepsilon/2)>D+c_*(1+K)^2+1$，下界给 $\limsup_n\ln M_n(A)/\ell>0$。这同时指出在这里完全去掉截断会遇到哪类整数障碍。

## B.2 提早到小点的逐日估计

对 $b\ge1$，记 $\zeta_b=\min\{i\ge0:T^i x\le b\}$，未命中记无穷。任意固定 $D,K>0$，一致于 $1\le b\le e^{D\ell},\ 3\nmid b,\ 0\le j\le KL,\ s=r-j$，有
$$
\Pr_h(\zeta_b=s,\ T^s x=b)
    = b^{-1}\exp\!\left[-c_*(L+j)^2/n+O_{D,K}(\ln n)\right].          \tag{66.B4}
$$
上界也用于三倍数。另有
$$
\Pr_h(\zeta_{\lfloor e^{D\ell}\rfloor}\le r-\lfloor KL\rfloor)
     \le \exp[-c_*(1+K)^2\ell+O_{D,K}(\ln n)].                      \tag{66.B5}
$$

**带标记展开。** 置 $H=\lfloor n^{1/6}\rfloor$。在高度 $v>H/2$、剩余 $t\ge1$ 日的普通前缀上，对「首次入 $\le b$ 的日期恰为 $t$，落点恰为 $b$」或「截至 $t$ 已入 $\le b$」的概率，采用 [R65 的 (65.B8) 前一步展开](R65_tilt.md)。只要核对新增标记即可。一天后偶支、奇支的普通高度分别是 $v-1,v-1+\gamma$，两份系数各 $1/2$。删去起点已经 $\le b$ 者付 $O(b2^{-v})$。为把奇支的模 3 限制去掉，令 $a=\lfloor v/8\rfloor$。在后续前缀上若头 $a$ 日内可入 $\le b$，起点至多 $b2^a$，整体费用 $O(b2^{a-v})$，包括指定模 3。若余日更短，到此即可。否则用 $T^a$ 终点决定所余的完整标记，误差由 (54.12)、(55.11) 给出。故每步误差 $\ll e^{-c\ln^2 n}$，因 $H\gg\ell$。这并未把真实起点在已知提前命中条件下当成独立字。

展开路径用 $V_i=h-i+\gamma Q_i$，$Q_i$ 是公平二项游走，首次 $V_i\le H/2$ 时停，或达预留日期时停。总误差 $\ll e^{-c'\ln^2 n}$，比 (66.B4) 下界还小。由 Stirling，若 $m=s-O(H)$ 且 $v_0=O(H)$，任何 $V_m=v_0$ 的合法格点概率为
$$
n^{-1/2}\exp[-c_*(L+j)^2/n+O_{K}(1)].                              \tag{66.B6}
$$
确实，所需 $Q_m-m/2= -\theta(L+j)/\gamma+O(H)$，且 $LH/n+L^3/n^2=o(1)$。同一指数给 $\Pr(V_s\le H)$ 的上界，去掉 $n^{-1/2}$ 即可，用 Hoeffding。若曾停于 $H/2$ 而延长到 $s$ 又回到 $>H$，概率 $\ll e^{-cH}$，因为存在固定 $z>0$ 使 $\mathbb E e^{z(V_1-V_0)}<1$。因此早停总概率不超过 $\exp[-c_*(L+j)^2/n+O_K(1)]$。未停而日期用完则命中仅花 $O(b2^{-H/2})$，得 (66.B5)。

**首入上界。** 对 (66.B4) 在 $H/2$ 停时，还须从 $v\in(H/2-1,H/2]$ 的普通前缀完成指定首入。若 $b\le n^2$，此概率直接用 $1\le n^2/b$。否则给定余日 $d\le n$ 和奇次 $q$，从低端普通源 $z$ 出发至首次到达 $b$，有
$$
b=z3^q2^{-d}P,\qquad 1\le P\le e^{n/(3b)}.
$$
故 $z\le2^v$ 的候选数至多 $1+O(n2^v/b)$。对 $q$ 求和后得到 $O(n^2/b)$ 的概率上界，因 $b\ll 2^v$。乘回早停概率得 (66.B4) 上界。

**首入下界。** 预留 $d=\lfloor H/\theta\rfloor$ 日，先展开到 $m=s-d$。取未曾停在 $H/2$ 且 $V_m=v\in[H,H+\sqrt H]$ 者。该区间有 $\gg\sqrt H$ 个合法格点，早停再回到这里花费 $O(e^{-cH})$。对每个 $v$ 取
$$
k=\left\lceil(d+\log_2 b-v)/\gamma\right\rceil.
$$
有 $|k-d/2|\ll \sqrt H$，因 $\ln b=O_D(\ell)=o(\sqrt H)$，且 $b2^{d-\gamma k}\in(2^v/3,2^v]$。按 [L250](R64_uniform_layers.md) 在普通前缀中读 $d$ 日、$k$ 个奇次、目标 $b$，要求此前值均 $\ge2b$。每个格点上至少得到 $c/(b\sqrt H)$ 的首入概率，常数一致。乘 (66.B6) 并对所有格点相加，得比 (66.B4) 更精确的下界
$$
\Pr_h(\zeta_b=s,\ T^s x=b)\gg_{D,K}
               \frac{1}{b\sqrt n}\exp[-c_*(L+j)^2/n].               \tag{66.B7}
$$
不能将 $3\nmid b$ 删去，三倍数 $b$ 只能有纯偶前驱。

## B.3 高处不会给出额外的权

先证对任意充分大的固定 $P>0$，
$$
\mathbb E_h\min(n^P,W_L(T^r x))\longrightarrow (1+d_1)/2 .          \tag{66.B8}
$$
这沿用 [R65 §B.4–5](R65_tilt.md)，列出全部尺度改动。前 $n-2L$ 日用普通展开，当前高度偏离均值超过 $\theta L/4$ 即截断，概率 $O(ne^{-c L^2/n})=o(n^{-P})$。界内的高度至少是 $L$ 的常数倍，逐步误差 $O_D(L^{-D})$ 可乘 $n^P$ 求和。到第 $n-2L$ 日，高度为 $2\theta L+O(\theta L/4)$ 且大于 $\theta L$。用 (65.B4) 跳过 $L$ 日后取权的二阶矩 $O(e^{C\delta^2 L})=O(1)$，普通前缀上去截断付 $O(n^{-P})$。再用 (65.B6) 展开 $L$ 日，偏离超过 $\theta L/4$ 付 $e^{-cL+O(\delta L)}$，余下部分的一步误差由 $\delta^2L=o(1)$ 可加。最后 $L$ 日按 (65.B5) 用带偏置二项展开，至高度 $n^{1/6}$ 停止，其漂移修正 $O(\delta L)=o(\sqrt n)$，中心涨落 $O_{\mathbb P}(\sqrt L)=o_{\mathbb P}(\sqrt n)$。因为 $\delta\sqrt n\to\infty,\ \delta^2\sqrt n\to0,\ \delta n^{1/6}\to0$，(65.B7) 在剩余日数为正的平方根尺度上给出 $d_1$。未到停止高度的概率趋一半，停在该高度且有余日的概率也趋一半，故得 (66.B8)。

由 (66.B5) 的证明取 $j=0$，$\Pr_h(u\le e^{D\ell})\le e^{-c_*\ell+O_D(\ln n)}$，故在 (66.B8) 中可加上 $u>e^{D\ell}$。记 $y=T^r x$。下证加上此限制后极大权可略。注意
$$
\sup_z W_L(z)\le e^{2A\ell+o(1)},\qquad
 \ln W_L(z)=4A\ell(1/2-q_L(z)/L)+o(1)                               \tag{66.B9}
$$
一致成立，因 $\delta^2 L=o(1)$。

**从大记录点出发的上冲。** 若 $u>e^{D\ell}$，给定记录值 $u$ 和首次日期 $i$，从 $x$ 到 $u$ 可沿 (66.B4) 上界的乘积估计。因 $u\le x\le2^h$，将日期和奇次一同加总，得到每个 $u$ 的概率 $\ll n^3/u$。若 $y>u e^{D\ell}$，记 $j=r-i,\ k=\lfloor\log_2u\rfloor,\ t=\min(j,k)$。每步至多翻倍，故 $t\ge D\ell/\ln2-1$。从 $u$ 起前 $t$ 日都不低于 $u$，同一个乘积估计给出 $q_t(u)\ge t/\gamma-O(1)$。在整个壳 $[2^k,2^{k+1})$ 分布上，$t\le k$ 使奇偶字恰为公平字，满足该偏差的比例 $\ll e^{-ct}$。按 $k,t$ 并合可知
$$
\Pr_h(u>e^{D\ell},\ y>ue^{D\ell})\ll n^5 e^{-c'D\ell}.
$$
取 $D$ 充分大，乘上 (66.B9) 的点态界仍为 $o(1)$。

**其余大记录点。** 给定 $y\le ue^{D\ell}$，源至 $y$ 的累积修正乘积在 $[1,\exp(n e^{D\ell}/(3y))]$。又 $y\le2^h e^{D\ell}$，所以按全程 $r$ 日奇次求和，上界为
$$
\Pr_h(T^r x=y,\ u>e^{D\ell},\ y\le ue^{D\ell})
                    \ll n^2 e^{D\ell}/y .
$$
对一个普通二进壳的均匀 $y$，若 $k=\lfloor\log_2 y\rfloor\ge L$，$q_L(y)$ 为公平二项。若 $k<L$，用 (65.B3) 的第一项，将该壳放大到普通前缀，付常数倍。两种情况都给出
$$
\Pr(q_L(y)<L/2-C_0\sqrt{L\ell})\ll e^{-c C_0^2\ell}.
$$
取 $C_0$ 足以压过 $D+2A$，按至多 $O(n)$ 个壳加总，上述极端事件的总期望贡献为 $o(1)$。其余点上 $W_L(y)\le \exp(O_A(\delta\sqrt{L\ell}))=1+o(1)$。这就从 (66.B8) 得到 (66.B1)。论证没有要求普通源在给定终点后仍保持公平。

## B.4 低处收尾

若 $u\le e^{D\ell}$，令第 $i$ 日首次到 $u$，写 $j=r-i$。若 $j>KL$，由 (66.B5)、(66.B9) 选 $c_*(1+K)^2>2A$，可删去该部分。其他点上，$T^r x=T^j u$。其中 $3\mid u$ 者需 $x=2^i u$，因 $i=n-O_K(L)>h$ 而不存在。故据 (66.B4) 按 $u,j$ 求和，得到 (66.B2) 的上界。下界固定任一 $j$，把所有 $b$ 的 (66.B7) 加总。不同 $b$ 由同日终点区分，允许随后继续下降。取这些下界的最大值，至少为总和除以 $1+\lfloor KL\rfloor$。用 (66.B9) 得第一行下界，再用 (66.B1) 的正极限得第二行。证毕。

**与目标的关系。** 如果实际出现某个固定 $A>0$ 下的指数增量，(66.B2) 迫使至少出现一串真实正整数轨道，在从 $b\le e^{D\ell}$ 出发 $O(L)$ 日内，有长 $L$ 且奇次比例低于一半固定量的窗口。因 $T^L z\le z4^{q_L(z)}2^{-L}$，这些窗的左端 $z$ 至少为 $2^{cL}$。因此短日历内先有从 $2^{o(L)}$ 到 $2^{cL}$ 的真实增长。这里起点允许变化，不能据此认定存在一条无限逃逸轨道。即使排除这种现象，(66.B1) 的 $d_1$ 仍然待定。尚无 (65.B8) 所需的公平下尾下界。

### 补查，放大到幂次长度并且完全去掉权重截断

查 Collatz early descent、subgaussian first passage、moderate deviation tilted suffix、power bound height exceptions。对照 [自然密度下的多对数下降稿](https://shaikidris.github.io/polylog/paper/) 的首次落点尺度、[#424](https://rstation.ai/problems/collatz/papers/424) 的持续高位条件和 [R65 (65.B3)](R65_tilt.md) 的一致短源矩界。这里先以早到概率支付整段最大权，再按记录点到切点的上冲幅度分层，避免对全体连续权作同一个多项式截断。准备就绪。

## B.5 无条件去截断的一个显式范围

在 B.1 的设定下，若
$$
0<A<\frac{2c_*}{\gamma-1}
                        =\frac{4\theta^2}{\gamma^2(\gamma-1)},        \tag{66.B10}
$$
则 $M_n(A)\to(1+d_1)/2$，无须 (66.B3)。

事实上 $T^j b+1\le (3/2)^j(b+1)$。由 $1\le T^L z\le z4^{q_L(z)}2^{-L}$ 得
$$
2L\Delta_{b,j}\le \log_2(T^j b)\le (\gamma-1)j+\log_2(b+1).
$$
故取 $v=j/L\in[0,K]$，(66.B2) 的指数除以 $\ell$ 后至多为
$2A(\gamma-1)v-c_*(1+v)^2+o(1)$。因 $(1+v)^2\ge4v$，(66.B10) 使其一致严格小于零。调和权的总和与日期个数相乘为 $e^{o(\ell)}$，故 $Z_n$ 指数小，结论由 (66.B1)–(66.B2) 得出。未证明该常数最优。

## B.6 幂次长度的偏置，仍用全部真实起点

继续用 $h=\theta n,\ r=n-L$，改取整数 $L$ 和正数 $\delta$ 满足
$$
\frac{L}{\sqrt{n\ln n}}\to\infty,\qquad L\le n/3,\qquad
 \delta\sqrt n\to\infty,\qquad \delta^2L=O(\ln n),\qquad
 \delta L\le c_0 L^2/n,
 \quad \delta L/\sqrt n\to B\in[0,\infty]
$$
其中 $c_0>0$ 为充分小的绝对常数。则以 $\Phi$ 记标准正态分布函数，有
$$
\boxed{\displaystyle
     \mathbb E_h W_L(T^{n-L}x)\longrightarrow
                   \Phi(-2B)+d_1\Phi(2B).}                         \tag{66.B11}
$$
例如 $L=\lfloor n^{2/3}\rfloor,\ \delta=c n^{-1/3}$ 且 $0<c<c_0$，极限为 $(1+d_1)/2$，逐点权的粗上界是 $e^{2c n^{1/3}+O(1)}$。又如 $L=\lfloor n/3\rfloor,\ \delta=\sqrt{\ln n/n}$，极限为 $d_1$。每个例子中均值都含所有正整数起点，不剔除早到或迟到。

**先计算多项式截断。** 用 (66.B8) 的同一展开，到剩下 $L$ 个带偏置日期为止。对第一段未经偏置的日期，截断高于 $n^P$ 的权，$P$ 足够大。在第 $n-2L$ 日上去掉普通前缀内的截断，费用 $O(n^{-P}\exp(C\delta^2L))=o(1)$。所有其余步骤与 (66.B8) 相同。特别 $L/\sqrt{n\ln n}\to\infty$ 使提前越界概率能乘任意固定幂。带偏置阶段的逐步展开中，高度从 $O(L)$ 至 $n^{1/6}$，$\delta^2 L=O(\ln n)$，(65.B5) 的总误差仍为 $o(1)$。

为核对最后的停止分布，在前 $n-L$ 日用公平增量、后 $L$ 日用奇支概率 $1/2-\delta$ 继续形式高度游走。延续至末日的高度为
$$
-\gamma\delta L+(\gamma/2)\sqrt n\, G_n,\qquad
                                G_n\Rightarrow N(0,1).
$$
因增量有界且方差和 $\sim\gamma^2 n/4$，中心极限定理适用。若 $B<\infty$，早于末日 $C\sqrt n$ 以上停止的概率随 $C\to\infty$ 一致趋零，由中心化最大偏差界与线性漂移即得。末 $C\sqrt n$ 日均带偏置且涨落为 $o_{\mathbb P}(\sqrt n)$。故未停止概率趋 $\Phi(-2B)$，停下时余日 $d$ 的正半轴极限按 $\sqrt n$ 归一为 $\gamma(B-G/2)/\theta$ 的正半轴限制。若 $B=\infty$，全程的最大中心化涨落 $O_{\mathbb P}(\sqrt n)=o_{\mathbb P}(\delta L)$，故停下概率趋 1 且 $d/(\delta L)\to\gamma/\theta$ 依概率成立，因 $\delta\to0$。

在两种情形的正余日内部，有 $\delta d\to\infty,\ \delta^2 d\to0$。前者分别用 $\delta\sqrt n\to\infty$ 和 $(\delta\sqrt n)(\delta L/\sqrt n)\to\infty$，后者在 $L\le n^{2/3}$ 时用 $\delta\le c_0L/n$，在 $L>n^{2/3}$ 时用 $\delta^2 L=O(\ln n)$，均有 $\delta^2\sqrt n=o(1)$，且 $\delta^3L=O(\delta\ln n)=o(1)$。同样有 $\delta n^{1/6}=o(1)$。所以 (65.B7) 的低端证明适用，停止部分权趋于 $d_1$，得到带截断版本的 (66.B11)。

**早到损失。** 取 $u=\min_{0\le i\le r}T^i x,\ y=T^r x$。若 $u\le2^{\theta L/2}$，除 $x\le2^{h-\theta L/4}$ 外，在某日 $i\le r$ 必有 $\gamma(q_i-i/2)\le-\theta L/4$，因为 $T^i x\ge x3^{q_i}2^{-i}$。由 (65.B3) 下尾并合所有日期，概率至多 $C n e^{-c L^2/n}$。逐点 $W_L\le e^{2\delta L}$，取 $2c_0<c$ 即有 $o(1)$ 的期望损失。

**按上冲比例分组。** 在 $u>2^{\theta L/2}$ 上记 $a=\lfloor\log_2(y/u)\rfloor\ge0$。设 $a_*=\lfloor\theta L/4\rfloor$。按 B.3 的大记录点论证，若 $1\le k\le a_*$，则 $a\ge k$ 迫使从记录点起一段长度至少 $k$、至多 $\lfloor\log_2 u\rfloor$ 的真实字有奇次率至少 $1/\gamma-O(1/k)$。因此
$$
\Pr_h(u>2^{\theta L/2},\ a\ge k)
                            \ll n^5 e^{-c'k}.
$$
对 $a\ge a_*$ 直接乘 $e^{2\delta L}=e^{o(L)}$ 即可。对 $0\le a=k<a_*$，令相应事件为 $E_k$。同 B.3 的源至 $y$ 修正上界，
$$
\Pr_h(E_k,\ T^r x=y)\ll n^2 2^{k}/y .
$$
固定 $p>1$，在任一普通整数二进壳上，$W_L(y)^p$ 均值 $\ll_p e^{C_p\delta^2 L}$。高度足够时用完整的 $L$ 位字直接求积，较小时用 (65.B4)。按壳加总得到 $\mathbb E_h[1_{E_k}W_L^p]\ll 2^k n^{C'_p}$，这里 $W_L$ 在 $y$ 上求值。由 Hölder，
$$
\mathbb E_h[1_{E_k}W_L]
   \ll n^{C''_p}\exp\{k[(\ln2)/p-c'(1-1/p)]\}.
$$
先选 $p$ 足够大使方括号严格为负，再取固定 $C_1$ 足够大，所有 $k>C_1\ln n$ 的贡献为 $o(1)$。保留的各组用 $p=2$ 的矩界求和仅为多项式，故取更大的固定 $P$ 后，$W_L>n^P$ 的贡献也为 $o(1)$。带截断结论允许任意充分大的固定 $P$，得 (66.B11)。证毕。

这个结论去掉的是指定范围内的截断。若 $L=\sqrt n\ln n,\ \delta\asymp n^{-1/4}$，则 $\delta L$ 远大于 $L^2/n$。该情形只有 (65.B2) 的截断结论，本节未证明可以直接移除。
