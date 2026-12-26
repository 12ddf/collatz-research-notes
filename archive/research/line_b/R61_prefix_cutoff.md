# R61 真逆层的头段和起点长度

## 接续卡

2026-12-24 上海。[全图与反向检验](../ROUTE_REVIEW_R61.md) · [失败档 F-48](../FAILURE_ARCHIVE.md) · [整数检查](../../runs/R61_prefix.md) · [T005](../../tasks/T005_effective_mass.md) · [T006](../../tasks/T006_predecessor_decay.md)。

- **先看 61.2–3。** (61.4) 是任意固定段数的整张奇次表。在根 4 的逆层按真实前驱密度抽样，临界窗里仅保留大起点会改变头字分布，(61.7) 否定了上轮的高处均匀建议。改问 (61.9) 的单侧超额。原 (60.31) 只在 61.11 的短线性范围内无附件地证明，更长的范围仍待研究。
- **移动目标。** (61.18) 给反链上保留全部晚像的反向公式，(61.20)–(61.22) 列出假想逃逸时的连续窗和精确整数日差。这里的逃逸是条件情形，未找到反例。
- **下轮入口。** (61.27)–(61.29) 比较同一日两条真实前驱边的异号抵消和进入 4 的损失。(61.31) 能在有限表上分开最大非经典分量与最大逃逸分量。R49 已有奇数加速版的相邻差判据。只改时钟没有消去未知质量。G001 仍开放，以下均为项目工作证明。

## 文献开工检查

2026-12-24 上海。[R60 60.5–9](R60_empty_blocks.md) · [上次深审](../ROUTE_REVIEW_R60.md) · [F-47](../FAILURE_ARCHIVE.md) · [T005](../../tasks/T005_effective_mass.md)。

**开工目标。** $T(2n)=n,\ T(2n+1)=3n+2,\ R_N=\{x:T^N x=4\}$，$p(x)$ 为全体前驱的自然密度，$d_1=d(G)$，$\gamma=\log_2 3,\theta=1-\gamma/2$。试证 (60.31)，即每个固定 $0<\epsilon<\theta$，$t=\lfloor(\theta-\epsilon)N\rfloor$，以 $p(x)$ 加权的头 $t$ 日真字在所有 $2^t$ 个低位类上距 $d_1$ 倍均匀律的总绝对误差趋零。另试 $t=\theta N+O(\sqrt N)$ 时保留 $x>2^{t+h}$，$h\to\infty,\ h=o(\sqrt N)$，与正态尾乘 $d_1$ 的均匀律比较。必须保留精确 $N$ 日、到 4 的整数条件、未经归一的总质量。问能否从具体末段获得不含 $d_1$ 的下界。备选 [T006](../../tasks/T006_predecessor_decay.md)，检查 (60.19) 逆向上界能否支付小前驱的新增权。

**三路检索。** 已查 Collatz parity prefix random bits total variation、residue classes conditional inverse fixed target、individual estimates incoming mass 及首次下降、奇步时钟两种名称。直接前件 [Tao](https://arxiv.org/abs/1909.03562) 和 [2020 逆像问题](https://terrytao.wordpress.com/2020/01/25/equidistribution-of-syracuse-random-variables-and-density-of-collatz-preimages/) 处理三进偏移与目标。对照 [#5 v1](https://rstation.ai/problems/collatz/papers/5/v1) 保留除二总数的细位混合，[#324 v1](https://rstation.ai/problems/collatz/papers/324/v1) 中央和与稀有越界和的差别。它们的字条件与恰在第 $N$ 日到 4 有别。另看 [#195 v1](https://rstation.ai/problems/collatz/papers/195/v1) 的小割和 [#429 (2)](https://rstation.ai/problems/collatz/papers/429) 普通目标删晚像后的估计，不能丢掉未计质量。

去掉题名查 affine random walk total variation cutoff entropy time、normal profile、projections and smoothing。[Eberhard–Varjú](https://arxiv.org/abs/2003.08117) 的随机仿射游走有模数抽样和独立加数条件，此处只用来比较信息量与低位类数。须处理指定二幂及真实后程。

近期稿件与形式化核对用 conditioned source、predecessor Lean、parity word individual modulus。读 [#90](https://rstation.ai/problems/collatz/papers/90) 生存条件下的傅里叶系数和 [#263 v1](https://rstation.ai/problems/collatz/papers/263/v1) 的字分子估计。两者都没有直接给真逆层上所有二进类的绝对值和。核对 [V005](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 的 Lean 声明，只调用固定正非三倍数的正下密度。#434 直接入口本次仍未读到可核实正文，另用索引和最近相关原页，检索有盲区，未作原创判断。

**决定。** 用项目 L206–210、(55.5)–(55.12)、(52.15) 为工作前件。要同时应付读过的二进位消耗可用长度、后段受迫落在一个三进类和精确日期条件。处理绝对质量时不得把 $d_1$ 当 1。准备就绪。

### 定向补查一，截断是否改变前段奇次

查 fixed endpoint parity prefixes conditional central limit、inverse tree Brownian clock、终点总和条件下的随机游走。对照 [#13](https://rstation.ai/problems/collatz/papers/13)、[#355](https://rstation.ai/problems/collatz/papers/355)、[#211](https://rstation.ai/problems/collatz/papers/211/v1)、[#191 v2](https://rstation.ai/problems/collatz/papers/191/v2)，以及 [Pitman 讲义](https://www.stat.berkeley.edu/~aldous/206-Exch/Papers/pitman_CSP.pdf) 的条件化过程。先检验上轮提出的临界窗截断究竟是否保留了公平字的奇次分布。真层抽样、固定终点和精确日期沿用上文，前段与全程共享同一批奇步。准备就绪。

## 61.1 保留日历分段的去模

写 $Q_{[i,j)}(x)=\#\{i\le a<j:T^a x\text{ 奇}\}$，$q_j=Q_{[0,j)}$。字 $W_t$ 也是按这个半开约定。以 $b_n$ 记 ${\rm Bin}(n,1/2)$ 的质量函数。下文用概率总变差等于半绝对值和的约定。以 $\kappa=\tfrac12\ln(4/3)$ 记倒数与前驱密度之间的比例。

**L211。** [R60 (60.20)](R60_empty_blocks.md) 可同时保留一个固定段数的分割上**每段的准确奇次**，误差在所有奇次向量上取绝对值再加。具体设 $\mathbf Q$ 来自 $[0,s)$ 的任意 $b$ 段，$b$ 固定，日期断点可随 $s$ 变。令 $\delta=1/50,\ u\le 10^{-20}s$，则
$$
\sup_{a\bmod3^u}\sum_{\mathbf j}
 \left|\sum_{\substack{y\in R_s,\ y\ge 2^{\delta s}\\
                       \mathbf Q(y)=\mathbf j}}
    \frac{3^u1_{y\equiv a(3^u)}-1}{y}\right|=o_b(1).                \tag{61.1}
$$
关键是每个分段的第一个奇步不必相隔线性长度。不能在新增奇次数以后直接套用未保留它们的收缩系数。

### 61.1.1 有分段时的单个三进位

沿用 [R55 (55.5)–(55.8)](R55_boundary_mass.md)。在 $h$ 个公平位上记录各段奇次向量 $\mathbf J$，总数 $Q$，仿射分子 $B_w$。把 (55.5) 的条件改为给定 $\mathbf J$，并对其分布平均，称为 $\eta^{\cal P}_{p,h}$。即比较 $B_w,B_w+3^{Q+p}$ 模 $3^{Q+p+1}$，两个表的 $\mathbf J$ 坐标也须相等。给定 $\mathbf J$ 时 $B_w$ 仍能恢复字，故熵预算中只需把 $\log_2(h+1)$ 换为 $b\log_2(h+1)$。记
$$
c_{p,h}=\mathbb E\left[1_{\{Q+p<\lfloor h/\gamma\rfloor\}}
       \operatorname{TV}\big(\mathcal L(B_w\mid\mathbf J),
                     \mathcal L(B_w+3^{Q+p}\mid\mathbf J)\big)\right]
$$
其中两律均投影到上述模。对每个向量逐位用熵链式法则和 Pinsker，再用 Jensen，完全照 (55.7) 有
$$
\sum_{p\ge0}c_{p,h}^2\ll (b+1)\log(2h).               \tag{61.2}
$$
具体地，低 $\lfloor h/\gamma\rfloor$ 位的商熵仍至多 $\log_2(e(1+3h/4))$，向量熵至多 $b\log_2(h+1)$，同一条件向量下第 $Q+p$ 位只收费一次。

现在设 $p\le U,\ h=16U$。在 $U$ 日处切开，把整个前字给出，保留后面的分割，至多多一段。设前字奇次为 $J$。比较最高位时除掉 $2^U$ 这个单位，后段须比较的深度为 $p+J$，方向正负无关。后 $15U$ 日的熵预算与 $J$ 独立。越出预算的事件至多
$$
\Pr\{Q_{16U}+p\ge\lfloor15U/\gamma\rfloor\}=O(e^{-cU}),
$$
因 $8U+U<15U/\gamma$。由 (61.2)
$$
\sum_{j=0}^{U} b_U(j)c_{p+j,15U}
   \le \left(\sum_j b_U(j)^2\right)^{1/2}
               O(\sqrt{(b+1)\ln(2U)})
   \ll U^{-1/4}\sqrt{(b+1)\ln(2U)} .                               \tag{61.3}
$$
故 $\eta^{\cal P}_{p,16U}$ 至多为这个量加指数尾。采用确定日期截断，避免不同停止日期引起后段各断点平移，保证平均的是同一列 $c$。

### 61.1.2 多段续接与真实整数

长 $a_0=\lfloor\delta s/3\rfloor$ 的开头取 $U_0=\lfloor a_0/17^{14}\rfloor$，依次用 $16\cdot17^i U_0,\ 0\le i<14$ 日。固定 $u\le10^{-20}s$ 则最终 $u\le U_0$。在切点细分分割，保留每一小段的奇次，最后可合并。每次在旧的低位纤维内比较相差最高位的两个质量，由 (55.6) 的配对证明，未消去部分在提升后的同一低位纤维内仍有零和。切点累计奇次最多等于已用长度，因此每段初始深度均不大于 $17^i U_0$。逐段乘 (61.3)，得单个三进位的误差
$$
O_b(s^{-7/2}\ln^7(2s)).
$$
在指定起始类和逐位均提之间至多付 $2u$ 次。按 (55.12) 在真壳上还原，测试可读 $(\mathbf J,T^{a_0}y)$，故能判定之后各段的奇次及恰于第 $s$ 日到 4。在每壳上分部求和，约 $O(s)$ 个壳的累计误差至多
$$
O_b\left(su\,s^{-7/2}\ln^7(2s)+s3^u2^{a_0-\delta s}\right)=o(1).
$$
测试取任一模至多 1 的向量函数，包括按每个向量误差取符号，得到 (61.1)。这里对指定三进类一致，未乘全部奇次向量的数目。

**允许带回后程。** (61.1) 中在 $\mathbf Q$ 后再并列 $T^{a_0}y$，对这两个坐标一起取绝对值和，证明不变。因而也可换成任何由它们决定的末端标签。注意此处的 $a_0=\lfloor\delta s/3\rfloor$ 是去模所用天数。

## 61.2 真逆层的分段奇次

**L212。** 以 $\mu_N(x)=p(x)/d_1$ 在 $R_N$ 抽取 $X$。对任何固定段数 $b$，任意由正整数长度 $l_i$ 构成且满足 $l_b\to\infty$ 的分割 $\sum_i l_i=N$，有
$$
\left\|\mathcal L_{\mu_N}(\mathbf Q)-
                   \bigotimes_{i=1}^b b_{l_i}\right\|_{\rm TV}=o_b(1).
                                                                    \tag{61.4}
$$
各 $l_i$ 可依赖 $N$。若取消末段限制，单独读最后一日即有反例，因为 4 的前一日必为 8。

### 61.2.1 一段完整的头字与任意后程分段

写 $N=a+s,\ 0\le a\le 10^{-21}s$。令 $Y=T^aX$，则 $Y$ 的边缘恰为 $\mu_s$。在 $Y$ 的 $s$ 日上任选固定段数分割，$D(Y)=(\mathbf Q(Y),T^{a_0}Y)$。有
$$
\left\|\mathcal L(W_a(X),D(Y))-
                {\rm Unif}_a\otimes\mathcal L_{\mu_s}(D)\right\|_{\rm TV}
                  =o_b(1).                                         \tag{61.5}
$$
右边 ${\rm Unif}_a$ 表示全部长 $a$ 二进字的均匀律。先删 $Y<2^{\delta s}$，由 (60.19) 后的低处结论，原质量损失 $o(1)$。在其余部分用 (60.18) 将 $p(X)$ 换成 $H_j(X)/(\kappa X)$，固定 $j$，归一后总误差上极限至多 $\|H_\infty-H_j\|_1$。对每个具体字 $w$，记 $q=q(w)$。再分 $X\equiv c\bmod3^j$，则
$$
2^a Y\equiv B_w+3^q c\pmod {3^{q+j}},\qquad
     X^{-1}=(1+O(e^{-c_0s}))3^q2^{-a}/Y .
$$
由 (61.1) 及其后程版，对每对 $w,c$ 的整个 $D$ 表，与共同高处倒数表的误差至多 $o_b(1)$ 乘 $2^{-a}3^{-j}H_j(c)/(\kappa d_1)$，求和仍小。共同表质量趋一。让 $s\to\infty$ 再让 $j\to\infty$，最后取 $D$ 边缘，可把共同表换回真边缘，得到 (61.5)。此处允许每个头字都用不同的后程事件，包括所有真实末段同时选择。

### 61.2.2 分割的最后一段

先设最后一段长度至少 $\epsilon N$，$\epsilon>0$ 固定。把此前各段细分为长度不超过 $10^{-22}\epsilon N$ 的段（向下取整），段数虽大但有与 $N$ 无关的上界。依次用 (61.5) 剥下一段，只留该段奇次，在余下真实逆层重新使用 (61.5)。总变差由三角不等式至多为有限个趋零量的和。最后单段奇次由 (52.15)、(60.30) 证明中的固定 $j$ 置换和 Stirling，在总变差下趋于同长度二项律。更明确地，在任一固定倍标准差内，(52.15) 的逐点误差 $o(N^{-1/2})$ 可加，再放开中心窗。把各段按原分割合并即得 (61.4) 的这个版本。

若最后一段趋于无穷但可能是 $o(N)$，对 $b$ 归纳。先取任意子列使 $l_1/N$ 有极限。若极限小于 1，按上一段方法只剥完第一段，同时保留所有后段奇次，再对长 $N-l_1$ 的真余层用归纳。若 $l_1/N\to1$，取固定 $0<e<1/4$，仅剥掉长 $L=l_1-\lfloor eN\rfloor$ 的头部。以 $o_e(1)$ 误差，第一段奇次和后段向量的律为
$$
(B+C,\ \mathbf J),\qquad B\sim b_L
$$
其中 $B$ 独立于 $(C,\mathbf J)$；后者在长 $N-L$ 的真逆层上抽取，$C$ 为其中头 $a=\lfloor eN\rfloor$ 日的奇次。$C-a/2$ 是该余层与再余下 $N-l_1$ 层的两个中心化总奇次之差。由 (60.30)，对给定 $\zeta>0$ 选 $K$ 与 $e$ 无关，则固定 $e$ 后
$\limsup_N\Pr(|C-a/2|>K\sqrt{eN})\le\zeta$。将 $C$ 换成独立 $C'\sim b_a$，由二项单峰性及最大原子，联合误差上极限至多 $2\zeta+O(K\sqrt e)$。这一步只平移独立的 $B$，不用 $C$ 和 $\mathbf J$ 独立。令 $e\downarrow0$ 再 $\zeta\downarrow0$。$\mathbf J$ 的边缘在长 $N-l_1$ 的真逆层上，归纳完成。因为每个子列可如此再取子列，原序列成立。

## 61.3 临界窗中不能把高处质量平均铺开

**L213。** 取 $\sigma=\gamma/2,\ t=\lfloor\theta N+z\sigma\sqrt N\rfloor$，$z$ 固定，$h\to\infty,\ h=o(\sqrt N)$。写 $E=\{X>2^{t+h}\}$，$\varphi,\Phi$ 是标准正态密度与分布函数。对头字中恰有 $j$ 个奇步，置
$$
F_N(j)=\Pr_{B\sim b_{N-t}}
            \left(j+B<\frac{N-t-h}{\gamma}\right),\qquad
  f_z(u)=\Phi\left(\frac{-z-\sqrt\theta\,u}{\sqrt{1-\theta}}\right).
$$
则
$$
\sum_j\left|\Pr_{\mu_N}(E,q_t=j)-b_t(j)F_N(j)\right|=o(1),\qquad
 \sum_j b_t(j)\left|F_N(j)-f_z\!\left(\frac{2j-t}{\sqrt t}\right)\right|=o(1).
                                                                    \tag{61.6}
$$
确实 $\log_2 X=2+N-\gamma q_N-O(\ln N)$，见 (60.17) 前后。判定 $E$ 只需把总奇次与显示阈值比较，例外在宽 $O(\ln N)$ 的带上，由 (61.4) 与二项最大原子知其概率趋零。对两段用 (61.4) 得第一式。第二式由二项分布函数的一致正态近似和头段紧性。故对所有头字求和的绝对误差满足
$$
\liminf_N\sum_{w\in\{0,1\}^t}
 \left|\sum_{\substack{x\in R_N,\ x>2^{t+h}\\W_t(x)=w}}p(x)
                 -d_1\Phi(-z)2^{-t}\right|
 \ \ge\ d_1\int_{\mathbb R}|f_z(u)-\Phi(-z)|\varphi(u)\,du>0 .        \tag{61.7}
$$
只须将同一 $j$ 的字先合并。严格正来自 $f_z$ 严格递减。**R60 (60.31) 之后建议的临界窗高处均匀版本被否定。** 这不反驳固定正余量的 (60.31)。

在正中心 $z=0$，右侧恰为
$$
\frac{d_1}{\pi}\arcsin\sqrt\theta.           \tag{61.8}
$$
例如用独立标准正态 $U,V$ 的平面均匀角度，$\Pr(U<0,\sqrt\theta U+\sqrt{1-\theta}V<0)=1/4+\arcsin(\sqrt\theta)/(2\pi)$。在 $U<0$ 和 $U>0$ 两半上分别对差取符号即可。特别在保留的大起点中，前段奇次低于一半的条件比例趋于 $1/2+\arcsin(\sqrt\theta)/\pi$，约 $65.1\%$。若单纯把大点质量均匀摊开，只会得到 $50\%$。

**修正后的目标。** 将 (61.7) 中的 $\Phi(-z)$ 换成 $F_N(q(w))$。若误差趋零，因 $0\le F_N\le1$，高处字表在总正部意义下不超过公平律，低处质量为 $\Phi(z)+o(1)$，即得 (60.29) 的匹配上界。事实上只求
$$
\sum_{w\in\{0,1\}^t}
       \big(\Pr_{\mu_N}(W_t=w,E)-2^{-t}\big)_+\longrightarrow0        \tag{61.9}
$$
就足够。实际有精确的剩余项。把低点 $X\le2^{t-h}$ 的字支集记作 $D$，公平质量至多 $2^{-h}$。中带质量由 (60.30) 为 $o(1)$。在 $D$ 内给高处分布加上低处质量后，总正部的增加在低处总质量减 $2^{-h}$ 与低处总质量之间，支集外完全不变。故
$$
\mathcal D_{N,t}=\Phi(z)+
      \sum_w\big(\Pr_{\mu_N}(W_t=w,E)-2^{-t}\big)_++o(1).           \tag{61.10}
$$
所以 (61.9) 与临界正态下界取到确切等价。虽有 (61.7) 的非零误差，在合并同一奇次的字后 (61.9) 的正部已经由 (61.6) 消失。若还有额外损失，只可能来自同奇次字之间的差别。

### 定向补查二，线性去模、端点保留与移动目标

查 adjacent induction C1333、linear ternary precision, high resolution conditional mixing、late images。读 [#427 正文](https://rstation.ai/problems/collatz/papers/427) 的 C1333 用法及 [#429 的「Cancellation at a fixed layer」和 (3)–(4)](https://rstation.ai/problems/collatz/papers/429)。C1333 在 $q=3^p$、宽 $W$、用时 $u$、$q2^u\le W$、$\log_2 q\le(\theta-\epsilon)u$ 时给全终点律比较，独立附件本次未能读取，以下区分条件使用及不需附件的推导。#429 的 (4) 用目标无返回和调和和先差后加，原应用排除晚像。另比 [#12](https://rstation.ai/problems/collatz/papers/12) 的首入与典范逆律。以下先查准确末点可恢复多少头字，再对保留晚像的反链推广该调和公式，加入 R60 截断的移动高斯项。准备就绪。

## 61.4 整字概率能确定到哪一阶

**L214。** 对 $X\sim\mu_N$，随机取出的字 $w=W_t(X)$，令 $D_t=-\log_2\Pr_{\mu_N}(W_t=w)$ 用比特计。则一致于任一预定 $0\le t\le N$，
$$
D_t=\min(t,\log_2 X)+O_{\mathbb P}(\ln(2+N)),\qquad
 H(W_t)=\min(t,\theta N)+o(N).                                      \tag{61.11}
$$
特别在 61.3 的窗上
$$
(D_t-\theta N)/(\sigma\sqrt N)
                        \ \Rightarrow\ \min(z,Z),\qquad
                           Z\sim{\cal N}(0,1).                      \tag{61.12}
$$
这给出整字对数概率在临界窗内的一阶涨落，仍不够控制常数因子的偏差。

**证明。** 先有 $\log_2(Xp(X))=O_{\mathbb P}(1)$。下端 $xp(x)\le a$ 的 $p$ 质量至多 $a\sum_{R_N}1/x$。上端用 (60.18) 固定 $j$，若 $xp(x)\ge2\|H_j\|_\infty/\kappa$，则绝对误差至少 $\kappa p(x)/2$，再放开 $j$。于是 $I=-\log_2\mu_N(X)=\log_2 X+O_{\mathbb P}(1)$。有 $D_t\le I$ 且 $\Pr(D_t>t+u)\le2^{-u}$。反向给定一个字后，将可能的整数按 $2^{l-1}<x\le2^l$ 分壳，含 1 单列。全体 $x\le2^{N+2}$，每壳这个低位类至多有 $1+2^{l-t}$ 个点。每壳条件原子小于 $2^{-u}/(1+2^{l-t})$ 的总条件概率至多 $2^{-u}$。取 $u=3\log_2(N+3)$ 再对壳求和，得
$$
I-D_t=-\log_2\Pr(X=x\mid W_t=w)
                  \le(\log_2 X-t)_++O_{\mathbb P}(\ln(2+N)).
$$
故第一式成立。尾 $\Pr(D_t>t+u)$ 给 $D_t/N$ 一致可积，用 (60.30) 得熵式及 (61.12)。未把概率误差擅自当成期望误差。

## 61.5 为什么直接用任意终点测试卡在更早的位置

**L215，普通源上的严格障碍。** 暂换测度，令 $X$ 在 $I_n=(2^{n-1},2^n]$ 的整数上均匀，$P=q_n(X),\ Z=T^nX,\ L=X\bmod2^t,\ 0\le t\le n-1$。仅给出真实整数 $Z$ 即可得到
$$
I(L;Z)=\mathbb E(t-n+\gamma P)_++O(\log(2+n))              \tag{61.13}
$$
比特的互信息。若 $t=\theta n+z\sigma\sqrt n+O(1)$，则
$$
\frac{I(L;Z)}{\sqrt n}\to\sigma[\varphi(z)+z\Phi(z)],\quad
 \liminf\|\mathcal L(L,Z)-\mathcal L(L)\otimes\mathcal L(Z)\|_{\rm TV}
                  \ge\Phi(z).                                      \tag{61.14}
$$
在 $t\ge(\theta+\epsilon)n$ 时最后的距离趋 1。临界窗内甚至存在只读 $Z$ 的布尔事件，普通概率 $\asymp_z n^{-1/2}$，在此条件下 $L$ 的律距均匀律趋 1。这个概率与指定层内常见的中央日期概率同阶。所造事件未被认定为到 4 的事件。

**证明。** 写 $Z=3^P2^{-n}X+R$，在所有恰有 $P$ 次奇输入的字中把奇步排在最后可令偏移最大，故
$$
1/2< Z/3^P\le 1+2^{-P}-3^{-P}\le7/6 .
$$
不同 $P$ 的区间不交。又 $\mathbb E\sqrt R=O(1)$，由普通全周期公平字的平方根矩界，限制半个周期只付因子 2。记 $D=n-\gamma P,\ U=2^n Z/3^P$，则 $U$ 从 $Z$ 可读，且 $U-X=2^D R$。

先有 $H(Z)\le H(P)+\gamma\mathbb EP+O(1)$，故 $H(X\mid Z)\ge n-\gamma\mathbb EP-O(\log n)$。给定 $Z,L$ 后取桶号 $\lfloor(U-X)/2^{\max(D,t)}\rfloor$，有界平方根矩给桶号熵 $O(1)$（与质量正比于 $(1+j)^{-2}$ 的分布作相对熵比较）。桶内同一 $L$ 的候选至多 $1+2^{(D-t)_+}$，故 $H(X\mid Z,L)\le\mathbb E(D-t)_++O(1)$。由 $H(L)=t$ 得所求上界。反向在 $D<t$ 时用宽 $2^{D_+}$ 的桶给出 $X$，在 $D\ge t$ 时直接用 $t$ 位，得 $H(L\mid Z)\le\mathbb E\min(t,D_+)+O(1)$。$P$ 是 $n-1$ 日二项加一个有界项，故 $\mathbb E(-D)_+$ 指数小，得 (61.13)。二项中心极限及二阶矩界给 (61.14) 第一式。

取 $h=\lceil n^{1/4}\rceil$。在 $D\le t-2h$ 上，$L$ 与 $\lfloor U\rfloor\bmod 2^t$ 的圆距离至多 $2^{t-h}$，例外概率 $O(2^{-h/2})$。独立律下此检验概率至多 $2^{1-h}+2^{-t}$，得变差下界。在临界窗中再要求预测余数落在长度 $\lfloor 2^t/\sqrt n\rfloor$ 的某段圆弧内。对弧的起点取平均，必有一弧使合取事件的概率至少 $(\Phi(z)+o(1))/\sqrt n$。由真 $L$ 的均匀性和加厚弧的长度，同一事件概率至多 $1/\sqrt n+o(1/\sqrt n)$。条件化后真 $L$ 几乎全落入加厚弧，得到最后断言。

### 61.5.1 与线性去模门槛的双向对照

回到 $R_N$。典型起点壳指数 $n=\theta N+o(N)$，故 (61.13) 的转折在 $t=\theta^2N+o(N)$，$\theta^2\simeq0.043064$，远早于 (60.29) 的 $\theta N$。因此若只利用前 $n$ 日后还能读取任意真实终点事件，超过这个门槛就有严格反例。要进一步推进，必须使用晚段恰到 4 的性质，或继续把不同的中间终点比较。

**条件推论。** 若采用 [#429 引述的 C1333](https://rstation.ai/problems/collatz/papers/429) 的线性去模上界，则固定 $0<\alpha<\theta^2,\ t=\lfloor\alpha N\rfloor$ 时 (60.31) 成立。给出换算。置 $s=N-t,\ Y=T^tX$。先取小的固定 $\epsilon>0$，只留 $\log_2Y\ge\theta s-\epsilon N,\ q_t\le t/2+\epsilon N$，真质量损失由 (60.30)、(61.4) 为 $o(1)$，公平头字的奇次删项也趋零。重复 61.2.1 的固定 $j$ 替换，模数为 $3^{p+j},\ p=q_t$。要在 $Y$ 上另用 $u$ 日消除这个模数，需要给两式各留正线性余量
$$
\gamma(p+j)<\theta u,\qquad
             u+\gamma(p+j)<\theta s-\epsilon N .
$$
对典型 $p$ 可取这样的 $u$，恰因 $\alpha<\theta^2$。此时同余反算的常数项也指数小，因 $B_w/2^t\le(3/2)^t\ll 2^{\theta s-\epsilon N}$。C1333 的任意负幂误差足以付全部 $O(N)$ 个壳。对每个字分别去模，测试只用 $T^{s-u}$ 是否到 4，再按 $2^{-t}3^{-j}H_j(c)$ 加总并令 $j\to\infty$。该条件推论不用于 (61.1)–(61.14) 或后文。

### 定向补查三，逃逸轨道的相对日期

查 Collatz synchronized lag harmonic inverse layer、fixed escaping anchor、Busemann horocycles and transfers。比对 [#265](https://rstation.ai/problems/collatz/papers/265)、[#178](https://rstation.ai/problems/collatz/papers/178)、[#374](https://rstation.ai/problems/collatz/papers/374)、[树上随机游走](https://www.numdam.org/article/AIF_1994__44_4_1243_0.pdf)，以及项目 [R52](R52_fork_survival.md) 和 [R38](../../tasks/T006_predecessor_decay.md) 中的相遇与旁支判据。此处固定假想逃逸分量的锚，按首次相遇的**日差**给所有普通整数分层，要求逐层倒数和及全部日差的总变差，另取增长目标自身在任意指定逆深的带截止倒数和。没有把树假定为齐次。准备就绪。

## 61.6 移动目标，保留所有晚像的有符号公式

写 $a(x)=1/x$，$\mathcal P$ 为整数上沿 $T$ 推前，$A_v(y)=(\mathcal P^va)(y)$，
$$
g(x)=(\mathcal Pa-a)(x)=\frac{3\,1_{x\equiv2\bmod3}}{2x-1}
                                       -\frac1{2x}.
$$
各无穷和按整数源 $x$ 从小到大求和。称 $y$ 暂态，若没有正数日返回自身。称 $E$ 为反链，若其中不同点互相均不可达。先取有限暂态反链，各 $y\in E$ 可分别选日期
$v_y\ge\lfloor(\log_2 y)/20\rfloor$。记 $\tau_y(x)$ 为首次命中日，未中为无穷。

**L216。** 对任意 $Z\ge2,\ D>0$，一致于所有这些选择，
$$
\sum_{y\in E}\left|\kappa p(y)-A_{v_y}(y)
           -\sum_{\substack{x\le Z\\v_y\le\tau_y(x)<\infty}} g(x)\right|
           \ll_D(1+\ln Z)^{-D}.                                    \tag{61.15}
$$
各目标可在不同大小壳内，$Z$ 可任意缓慢增大。不用排除从小处晚到的目标。与 [#429 (4)](https://rstation.ai/problems/collatz/papers/429) 的区别在于保留了低处命中项和任意横跨多壳的反链。

**证明。** 对单点 $F=\{x:v_y\le\tau_y(x)<\infty\}$，有 $T^{-1}F=F\setminus\{x:T^{v_y}x=y\}$。记 $H_F(s)=\sum_{x\le s,x\in F}1/x$。逐个反算偶奇支，令 $X=(3s+1)/2$，得
$$
2\sum_{x\le X,\ x\in F}g(x)
            =2H_{T^{-1}F}(s)-H_F(s/2)-H_F(X).
$$
$F$ 的自然密度为 $p(y)$，因为删去有限层。两个固定比值区间的调和差给 $\kappa p(y)$，有限层给 $-A_{v_y}$，即 (61.15) 的无穷版本。这一步沿用 #429 的调和消去。

对任一部分壳 $I\subset[2^k,2^{k+1})$，取 $j=\lfloor k/100\rfloor$。对一切 $|f|\le1$ 有
$$
\left|\sum_{x\in I}g(x)f(T^jx)\right|\ll_B(1+k)^{-B}
                         \qquad(\forall B>0).                       \tag{61.16}
$$
这是 (55.12) 保留真实终点的一位版，加 $O(x^{-2})$ 及分部求和。若 $v_y\ge j$，从 $T^jx$ 只看还须至少 $v_y-j$ 日才能命中 $y$，暂态性保证没有提前命中再重复的问题。若 $v_y<j$，则 $y<2^{20j}$，在 $j$ 日以前所有起点都太高，不会先命中。各 $y$ 的测试可任意带符号合并成同一个有界测试，因一条路至多经过一个反链点。先对每个壳按目标取绝对值再求和仍有 (61.16)，从 $Z$ 之后求和即证。小 $k$ 的壳可用常数覆盖。

**一个可用限制。** 单一大目标取 $v=\lfloor(\log_2 y)/20\rfloor,\ Z\le\sqrt y$。从 $x\le Z$ 到 $y$ 时必已过此期限，且 $A_v(y)=O(y^{-0.9})$，因每个前驱至少为 $(2/3)^v(y+1)-1$，总数至多 $2^v$。故
$$
\kappa p(y)=\sum_{\substack{x\le Z\\x\to y}}g(x)
                +O_D((1+\ln Z)^{-D}+y^{-0.9}).                      \tag{61.17}
$$
小源是否最终命中仍需真实的无限后程。用小源数目乘一个统一上界会破坏符号抵消。

## 61.7 加上 R60 截断后的反向误差

**L217。** 设 $\delta=1/50,\ \rho=1-\delta/\theta,\ \sigma=\gamma/2$，
$$
C'_v(y)=\sum_{T^v x=y}\frac{(1-\sqrt{2^{\delta v}/x})_+}{x},
\qquad
 W_v(t)=
 \begin{cases}
 1-\Phi\big(\theta(\rho v-t)/(\sigma\sqrt{v-t})\big),&0\le t<v,\\
 1,&v\le t<\infty,\\
 0,&t=\infty.
 \end{cases}
$$
在 (61.15) 的反链和日期条件下，再设所有 $v_y\ge V\ge1$。一致地有
$$
\boxed{\ \sum_{y\in E}\left|\kappa p(y)-C'_{v_y}(y)
                -\sum_{x\le Z}g(x)W_{v_y}(\tau_y(x))\right|
       \ll_D V^{-1/2}+(1+\ln Z)^{-D}.\ }                            \tag{61.18}
$$
前两项的差是 R60 (60.19) 需要反向控制的量。新增项不是可以直接忽略的误差，下面给出它在逃逸假设下的精确极限。

### 61.7.1 让截止权单独演化

令 $\psi_v(x)=\min(1,2^{\delta v/2}/\sqrt x)$，实数上令
$Qf(x)=(f(2x)+f(2x/3))/2$。整数上逐点有
$$
\mathcal P(af)(x)=a(x)Qf(x)+g(x)f(2x/3)+e_f(x),\quad
 e_f(x)=\frac{3\,1_{x\equiv2(3)}}{2x-1}
                 \left[f((2x-1)/3)-f(2x/3)\right].
$$
对 $\mathcal P^v(a\psi_v)(y)=A_v(y)-C'_v(y)$ 望远镜展开。每个 $x\to y$ 至多一次，记 $t=\tau_y(x)$。与 (61.15) 的无穷式相加，得到
$$
\kappa p(y)-C'_v(y)
   =a(y)Q^v\psi_v(y)+\sum_{x\to y}g(x)K_{v,t}(x)
         +\sum_{\substack{x\to y\\ t<v}}e_{Q^{v-t-1}\psi_v}(x),    \tag{61.19}
$$
其中 $K_{v,t}(x)=1$ 当 $t\ge v$，否则是 $Q^{v-t-1}\psi_v(2x/3)$。第一项不超过 $y^{-3/2}\lambda_0^v$，
$\lambda_0=2^{\delta/2}(1+\sqrt3)/(2\sqrt2)<1$，可在全体 $y$ 上相加。

对 $r=v-t-1\ge0$，$Q^r\psi_v(z)$ 是在
$\log_2 z+r-\gamma B,\ B\sim b_r$
上对 $u\mapsto\min(1,2^{(\delta v-u)/2})$ 取期望。其对 $\log_2 z$ 的 Lipschitz 常数为 $O((1+r)^{-1/2})$，因为非零导数在阈值一侧按等比衰减，再乘二项最大原子即可。若 $r\ge\delta v/2$，得 $|e|\ll x^{-2}/\sqrt v$。若 $r<\delta v/2$，则 $x\le2^{\delta v/2}$ 时两个函数值均为 1，其余用 $O(x^{-2})$。每个 $x$ 对整条反链只收费一次，故最后一项的绝对误差和为 $O(V^{-1/2})$。

### 61.7.2 高斯化前后都保留符号

在壳 $2^k\le x<2^{k+1}$ 上，给定 $t<v$ 时，$K_{v,t}(x)-W_v(t)$ 的上确界和对 $\log_2 x$ 的 Lipschitz 常数都为 $O((1+k)/\sqrt v)$。对 $r\ge\delta v/2$，用二项 Berry–Esseen、上一段等比尾及移动阈值 $O(1+k)$。从 $r$ 换为 $v-t=r+1$ 的正态尺度费用 $O(v^{-1/2})$。对 $r<\delta v/2$ 且 $k+1\le\delta v/4$，实际权为 1，正态误差指数小。其余 $k+1>\delta v/4$ 用粗界即可。$t\ge v$ 时差为零。

取 (61.16) 的 $j$。在 $t\ge j$ 的项中，$y,t$ 都由 $T^jx$ 确定。给各 $y$ 任意符号，对固定这个终点的差函数，在对数壳左端取值，再积分其对数导数，各部分壳上用 (61.16)。因而本壳差的总费用
$$
\ll_B(1+k)^{1-B}/\sqrt V.
$$
在 $t<j$ 的项中 $y\ge2^{k-j}$，从而 $v\ge(k-j)/20-1$，当 $k$ 充分大时 $t/v\le1/3$。这时 $W_v(t)\le e^{-cv}$，且
$$
K_{v,t}(x)\le C\lambda_0^{v-t-1}
                                2^{\delta(t+1)/2}x^{-1/2}
                    \ll e^{-c'(v+k)} .
$$
有界小壳用上段的差界。所有壳的误差和为 $O(V^{-1/2})$。把已替换的 $gW$ 在 $Z$ 后截断，$t\ge j$ 用 (61.16)，$t<j$ 用指数界，得 (61.18)。整个论证先让同一真实终点下的不同源相消，再对目标取绝对值。

### 定向补查四，有限日期的分量读数

拟由相距 $\lfloor L\sqrt v\rfloor$ 的两张逆表读出最大逃逸分量，保留有限日期内无法判断未来周期的目标。查 largest escaping component, exact time precursor peak, component populations, smoothed deadline tests。对照 [#265 v1](https://rstation.ai/problems/collatz/papers/265/v1) 指定锚的同步返回，[Open Collatz 的分量定义](https://opencollatz.com/component-populations.html)，以及项目 (52.4)–(52.5) 的出盖总密度和 (52.10) 周期碰撞和。这里要同时允许很多目标、全体晚像和随日期增长的目标，以两次逆层倒数读数在同一整数位置相减，不假设反例只属于一种分量。准备就绪。

### 补查四的原式对照

另回读 [R50 (50.6)](R50_true_absorption.md) 与 [R51 (51.23)](R51_cross_prefix.md)。后者已有最大逃逸分量的读数，先前使用普通起点壳、日期平均和乘 $\sqrt N$ 的峰值。以下取所有正整数出发的倒数权，在**单日差分**上先读同日等值的等价类，再用短三角窗同时处理额外圈和逃逸，检验能否省去对寿命和周期的先验判断。与 R51 不同的最小目标是无平均的有符号表在全体终点上的总绝对误差，须保留同日相位。

## 61.8 假想逃逸轨道上的移动目标

**L218。** 设 $a$ 逃逸，$y_j=T^j a$，$D$ 为与它共用未来的整数分量。$D=\bigcup_j P(y_j)$，用项目 L159 和 (38.3) 的 $p(y_j)\to d(D)$，下文也可由 (61.17) 直接得到。对每个 $x\in D$，记 $\ell(x)=\tau_{y_j}(x)-j$ 对充分大 $j$ 的固定值，可能为负。对任意固定实 $u$ 取
$v_j=\lfloor j/\rho+u\sqrt j\rfloor$。有
$$
C'_{v_j}(y_j)\longrightarrow
   \kappa d(D)\Phi\left(\frac{\theta\rho^{3/2}}{\sigma\sqrt{1-\rho}}u\right).
                                                                    \tag{61.20}
$$
**证明。** $y_j\le(3/2)^j(a+1)$，故 $v_j$ 满足 (61.18) 的日期条件。固定 $Z$ 时，有限个 $x\le Z$ 中落在 $D$ 的点到 $y_j$ 都用 $j+\ell(x)$ 日，其余不命中。代入 (61.18)，先 $j\to\infty$ 再 $Z\to\infty$。用
$$
\sum_{x\in D}g(x)=\kappa d(D)                    \tag{61.21}
$$
即可，因 $T^{-1}D=D$，(61.15) 的调和计算中无扣层。用 (61.17) 同样先固定 $Z$ 即得 $p(y_j)\to d(D)$。这说明要在所有暂态大目标上把 (60.19) 的误差反向做到一致趋零，已经必须排除逃逸。即使 $v_j>j$，仍有宽度为 $\sqrt j$ 量级的区间承担固定正量。

**去掉高度截止后还有精确的整数日差。** 对每个整数 $r$ 定义
$b_r=\sum_{x\in D,\ \ell(x)=r}g(x)$。则
$$
\sum_r|b_r|<\infty,\quad
 U_r:=\sum_{\substack{x\in D\\\ell(x)=r}}\frac1x
     =\lim_{j\to\infty}A_{j+r}(y_j)=\sum_{i<r}b_i,\quad
 U_{r+1}-U_r=b_r.                                                   \tag{61.22}
$$
先对 $b_r$ 的任意有界符号组合用 (61.16)，因为 $\ell(T^j x)=\ell(x)-j$，每壳总绝对差可求和。这里的绝对值在**按日差汇总后**才取。再将 (61.15) 用于 $v=j+r$，有限小源筛选变成 $\ell(x)\ge r$。由 (61.21) 得右端。左侧原像集合随 $j$ 递增，并集恰为 $\{\ell=r\}$。故每一层的倒数和都有限，且 $U_r$ 从负端极限 0 过渡到正端极限 $\kappa d(D)$。未断言单调。

## 61.9 一个只比较相邻两天的判据

**L219。** 这里改回不截断的 $A_v(y)$。令
$$
\Delta_v(y)=A_{v+1}(y)-A_v(y)=(\mathcal P^vg)(y),\quad
 S_v=\sum_{3\le y\le2^{2v}}|\Delta_v(y)|,\quad
 M_v=\max_{3\le y\le2^{2v}}|\Delta_v(y)|.
$$
固定同日关系
$$
x\sim x'\quad\Longleftrightarrow\quad
          T^i x=T^i x'\text{ 对某个同一 }i\ge0.
$$
不允许两条路各自选择不同的天数。对其等价类 $B$，写
$\beta_B=\sum_{x\in B}g(x)$，按源递增。每个 $B$ 属于唯一普通分量 $D$；逃逸时就是 (61.22) 的各日差类，入圈时还保留圈内相位。有
$$
\begin{gathered}
 \sum_B|\beta_B|<\infty,\qquad
            \sum_{B\subset D}\beta_B=\kappa d(D),\\
 S_v\longrightarrow\sum_{B\cap G=\varnothing}|\beta_B|,\qquad
 M_v\longrightarrow\sup_{B\cap G=\varnothing}|\beta_B|,\qquad
 \sum_{v\ge1}|S_{v+1}-S_v|<\infty .
                                                                    \tag{61.23}
 \end{gathered}
$$
空上确界取零。尤其
$$
\boxed{\quad G001\ \Longleftrightarrow\ \liminf_v M_v=0
                      \ \Longleftrightarrow\ \liminf_v S_v=0.\quad}   \tag{61.24}
$$
可把 $M_v$ 的绝对值换成正部。两个版本分开了同日相位。总绝对值和的极限只保证不小于 $\kappa(1-d_1)$，不擅自把每个相位的符号取正。

### 61.9.1 一致控制所有晚像

任意给各类赋 $[-1,1]$ 的符号。给定 $T^jx$，所有可能的源本来就在同一类，此符号由该真终点决定。对 (61.16) 的部分壳用这个测试可知类向量的级数在 $\ell^1$ 收敛，$x>Z$ 的尾范数为 $O_D((1+\ln Z)^{-D})$。普通分量上把同日类相加，再用 (61.21)，得到第一行。这里对周期分量也用不扣层的公式。

对整数终点 $1\le y\le2^{2v}$，日期 $v$ 的全部源不超过 $2^{3v}$。故当 $Z\ge2$ 时
$$
\sum_{y\le2^{2v}}\left|\Delta_v(y)-
          \sum_{\substack{x\le Z\\T^vx=y}}g(x)\right|
                  \ll_D(1+\ln Z)^{-D}.                              \tag{61.25}
$$
事实上每个参与的高壳 $k\le3v$ 用 $j=\lfloor k/100\rfloor\le v$，任意指定的终点符号都由 $T^j x$ 决定。再对壳求和。误差已包含全部目标，不需要除以小概率或限制目标数，也没有假设它们互不可达。

### 61.9.2 固定小源后才让时钟趋于无穷

固定 $Z$。对充分大 $v$，这些小源的终点都小于 $2^{2v}$，同类者均已同日合到一起，异类者永不同日相等。小源中所有属于 $G$ 的已进入 $\{1,2\}$，其余都在此二点外。由 (61.25)，先取 $v\to\infty$ 再 $Z\to\infty$，得两种范数的极限。有限同类合流的日期依赖 $Z$，没有交换这两个极限。若有一个反例，V005 作用在其某个固定非三倍后继，整个相应分量有正密度。于是至少一个非经典同日类有严格正的 $\beta_B$，证得 (61.24)。

另置
$$
E_v=\sum_{y\ge3}\left|\sum_{\substack{x\le2^v\\T^vx=y}}g(x)\right|.
$$
这些终点不超过 $(3/2)^v(2^v+1)\le2^{2v}$ 对充分大 $v$ 成立。故 $|E_v-S_v|\ll_D(1+v)^{-D}$。从 $v$ 到 $v+1$ 时，已有的表先按 $T$ 推前，总绝对值不增，1、2 内的表不会流出。新增壳用 (61.16)，故
$$
(E_{v+1}-E_v)_+\ll_D(1+v)^{-D}.                      \tag{61.26}
$$
非负性给下降总量也有限。这证明 (61.23) 的总变差。**这里上升可和不意味着极限为零**，下个缺口是原有符号质量在真实合流时还会抵消多少。

### 61.9.3 把下个缺口写成有限的损失

记 $m_v(y)=\sum_{x\le2^v,T^vx=y}g(x)$，只对 $y\ge3$ 使用。定义
$$
L_v=|m_v(4)|+
     2\sum_{\substack{z\ge3,\ z\equiv2\bmod3\\ (2z-1)/3\ge3}}
         \min\big(|m_v(2z)|,\ |m_v((2z-1)/3)|\big)
            1_{\{m_v(2z)m_v((2z-1)/3)<0\}} .                        \tag{61.27}
$$
第一项来自进入经典圈的唯一外来边 $4\to2$。对其余终点，单一前驱不损失绝对值，两个前驱异号时恰损失两倍较小者。由 (61.26) 前的壳界有
$$
E_{v+1}=E_v-L_v+O_D((1+v)^{-D}),\qquad
       E_\infty=E_n-\sum_{v\ge n} L_v+O_D((1+n)^{-D}).              \tag{61.28}
$$
等价式本身不算改善。一个**只需有限时段**的充分目标是找固定 $\epsilon>0$ 及无界的 $n$，各有某个有限 $m(n)>n$，使
$$
\sum_{v=n}^{m(n)-1}L_v\ge\epsilon E_n-o(1).        \tag{61.29}
$$
因为 $\sum_vL_v<\infty$，便有 $E_\infty=0$。不能只给每个日期有某条异号边、非定量的严格下降，或只让 $m_v(4)$ 的占比跟随原来已知道会到 4 的来源。这里保留异号项，允许两种普通来源在到达任何固定小数之前就抵消。

## 61.10 短窗内直接读出最大的非经典分量

**L220。** 在 $v\to\infty$ 时任选整数 $h=h(v)\to\infty,\ h\le v$。令
$$
\begin{split}
 w_i&=(1-|i-h|/h)_+,\quad 0\le i\le2h,\\
 B_{v,h}(y)&=\sum_{i=0}^{2h}w_i\Delta_{v+i}(y)\\
 &=\frac1h\left(\sum_{i=h+1}^{2h} A_{v+i}(y)-
                        \sum_{i=1}^{h} A_{v+i}(y)\right).            \tag{61.30}
 \end{split}
$$
也就是相邻两个等长逆层窗的平均倒数和之差。若 $y$ 在 $1,\ldots,2h$ 日内无正返回，置 $c_h(y)=1$。否则记最短正返回日为 $r$，置
$$
c_h(y)=\max_{a\bmod r}\sum_{0\le i\le2h,\ i\equiv a(r)}w_i .
$$
这仅需有限的返回测试。任何源对 $y$ 的总窗权都不超过 $c_h(y)$。令 $d_{\max}=\sup_{D\ne G}d(D)$，$d_{\rm esc}^*=\sup_{D\ \text{逃逸}}d(D)$，空族取 0。则
$$
\begin{split}
 \lim_v\max_{3\le y\le2^{2v}}
                \frac{|B_{v,h}(y)|}{c_h(y)} &=\kappa d_{\max},\\
 \lim_v\max_{\substack{3\le y\le2^{2v}\\ T^iy\ne y\ (1\le i\le2h)}}
                 |B_{v,h}(y)| &=\kappa d_{\rm esc}^*,\\
 \lim_v \frac1h\sum_{3\le y\le2^{2v}}|B_{v,h}(y)|
                         &=\kappa(1-d_1).                            \tag{61.31}
 \end{split}
$$
均可换成正部。若 $G001$ 成立则三者全为零，若只有额外圈则第二项仍为零。与 [R51 (51.23)](R51_cross_prefix.md) 相比，第一行同时容纳额外圈，且第三行测总量。与 [R49 (49.10)、(49.18)](R49_signed_depth.md) 相比，这里按普通快捷日处理，在任意慢增长的窗中直接读最大分量。

**证明。** 先把 (61.30) 展成
$$
\sum_x g(x)\sum_{i=0}^{2h} w_i1_{T^{v+i}x=y}.
$$
对给定的输出范围，$x\le 2^{5v}$。各壳仍可取 $j=\lfloor k/100\rfloor\le v$。除 $c_h(y)$ 后某个目标的整个内和是由 $T^jx$ 决定的 $[0,1]$ 测试。若对全部目标任取符号合并，则改除 $h=\sum_iw_i$ 后也是有界测试。由 (61.16)，三个量删掉 $x>Z$ 的变化均为 $O_D((1+\ln Z)^{-D})$，一致于 $v,h$。这里在求误差前先完成日期加权，故第一行的费用没有乘 $h$。

固定 $Z$，只剩有限多个普通分量。每条小源的未来至 $v+2h$ 都在所取上界内，因 $(3/2)^{3v}(Z+1)<2^{2v}$ 最终成立。分量间终点不交。经典小源都已进入 1、2。对一个逃逸分量，所有小源已走上同一条无重复尾，前后只差固定整数日。三角权列平移固定日数 $l$ 引起的最大差至多 $|l|/h$，总绝对差至多 $2|l|$。故对该分量合并后，峰值和除以 $h$ 的绝对和都趋于 $\left|\sum_{x\le Z,\ x\in D}g(x)\right|$，峰值可取共同尾上居中的那个点。对一个固定周期 $r$ 的分量，所有小源已在圈内。每个相位分得 $h/r+O_r(1)$，$c_h=h/r+O_r(1)$。第一、三行的贡献因此与逃逸分量同样计算，第二行该圈最终被过滤。最后由 (61.23) 前的全类总变差尾，按分量的有限小源和在 $\ell^1$ 中趋于 $(\kappa d(D))_D$，均非负。令 $Z\to\infty$ 得三式。

**一个反向检验。** 只在主峰附近改日期分布，若权非负、端点逐渐压低且固定平移的归一差趋零，某个逃逸分量里的有限小源仍在同一条尾上贡献它们的整个净和。不能把多日平均本身记作吸收。要解 (61.29)，需要在低源尚未分类时直接估计异号合流或进入 4 的下界。

## 61.11 直接给出一个无附件的线性范围

**L221。** 不使用 C1333，也不预设任何三进下尾速度。对每个固定 $0<\alpha<\theta^5$，$t=\lfloor\alpha N\rfloor$，(60.31) 成立。这里 $\theta^5\simeq0.000384846$。这个范围小于 61.5.1 的条件范围，但把 R60 (60.21) 里直接可用的比例增大了许多。

**证明。** 固定小 $\varepsilon>0$。令 $s=N-t$。在 (61.5) 的固定 $j$ 反算中仅留
$$
|\log_2Y-\theta s|\le N^{2/3},\qquad |q_t-t/2|\le N^{2/3}.
$$
由 (60.30)、(61.4) 及二项尾，无论真实分布还是所需的边缘分布损失都是 $o(1)$。现在只要求头字，不保留后段奇次。对指定模 $3^{p+j}$ 类，$p=q_t$，逐位比较。初始深度上界 $P_0=\lceil t/2+\varepsilon N\rceil$，依次取
$$
u_i=\left\lceil\frac{\gamma}{\theta}P_{i-1}+\varepsilon N\right\rceil,
 \qquad P_i=P_{i-1}+\left\lceil u_i/2+\varepsilon N\right\rceil,\quad
                 1\le i\le4 .                                     \tag{61.32}
$$
对任一深度 $p'\le P_{i-1}$，(55.8) 给
$\eta_{p',u_i}\ll_{\alpha,\varepsilon}\sqrt{\ln N/N}$。确实 $\theta u_i-\gamma p'\ge\theta\varepsilon N$，可先取足够小的正比例预读，再令其中所需奇次为预读长的三分之一，两端尾均指数小。

续接时不取 (55.6) 中最坏的全奇深度。配对后每个留下的纤维深度只增加该段实际奇次数。任一段超过 $u_i/2+\varepsilon N$ 的输出，其绝对质量至多原来两边未配对质量之和乘二项尾，故直接丢出只付 $O(e^{-cN})$。余下部分仍按同一奇次数在各纤维内零和，可继续应用下一段的最坏系数。四段给单个位误差 $O_{\alpha,\varepsilon}(N^{-2}\ln^2 N)$。逐位、逐壳相加总共只需 $O(N^{5/3})$ 次，故误差趋零。

最后核对真实整数端点。用 $1+\gamma/(2\theta)=1/\theta$，得
$$
u:=\sum_{i=1}^4u_i=t(\theta^{-4}-1)+O(\varepsilon N+1),\qquad
     \theta s-\gamma(p+j)-u
       =(\theta-\alpha\theta^{-4})N+O(\varepsilon N+N^{2/3}+j).
$$
固定 $j$，先选 $\varepsilon$ 足够小，右端留正线性余量，因而 $u<s$ 且全部壳的端点代价 $3^{p+j}2^u/Y$ 指数小。余下按 61.5.1 的权重加总即得。这个估计的代价来自四次分段续接，并无证据表明 $\theta^5$ 是真正分界。
