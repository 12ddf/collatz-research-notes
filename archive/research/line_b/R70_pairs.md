# R70 附录 B　从未同步的源中挑出真实新增旁支

## 文献开工检查

2026-12-25 上海。沿用 [本轮三路开工](R70_fresh.md)，已对照 AGENTS、[R43](R43_high_mass_branch_increment.md)、[R44](R44_ordered_first_meeting.md)、[R69](R69_competition.md)。对任一无重复真奇轨，设 $a_i,b_i$ 是第 $i$ 个有向切段的首末奇点，时间段两两不交，均为三进单位，$E_i=P(b_i)\setminus P(a_i)$。在同一有限源壳 $X\le y<2X$ 中考察 $y\in E_i$，是否能在给定近邻或仿射族中选一旧源进入 $P(a_i)$。实际会合时两钟可不同。每个新源只计一次，各段可独立选 $X$。

补查 exact synchronous coalescence correction product、Collatz affine pair permanent disagreements、moving labels growing blocks。对照 [#13](https://rstation.ai/problems/collatz/papers/13)、[#196](https://rstation.ai/problems/collatz/papers/196)、[#355 v1](https://rstation.ai/problems/collatz/papers/355)、[#374 v1](https://rstation.ai/problems/collatz/papers/374)、[#375 v1](https://rstation.ai/problems/collatz/papers/375)。#355 固定最终不变二色标记精确失配系数有先例，#374 的整块结论针对累计奇次相同的早期同步，#375 的非同类斜率不在下文同步比较内。此处要求标签随源高度移动，保留真正的选中来源及跨层次数。采用工作区 L152、L154、L168 证明中的三进模转移、L179、L189、L296，详细前件及优先权沿上列原文。不把永久失配的预印本渐近式作为输入。准备就绪。

## B.1 在低位已知时仍可读出移动的真实标签

取 $T(2x)=x,T(2x+1)=3x+2$，$R$ 为指定奇轨的整条快捷轨，含其上的偶点。$F$ 为任一 $|F|\le1$ 的有限颜色测试，要求在 $R$ 外满足 $F(x)=F(Tx)$，另要求自然均值 $d_F$ 存在。例子是 $F=1_{E_i}$ 和给任意有限组不同切段分配任意权 $|c_i|\le1$ 的 $F=\sum c_i1_{E_i}$，由 L159 有自然均值。用 [R55](R55_boundary_mass.md) 的
$$
W_X(u)=\frac{(X-2|u-X|)_+}{4u^2},\qquad \kappa=\tfrac12\ln(4/3).
$$
对每个固定 $A>0$ 有常数 $c_A>0$，令 $k=\lfloor\log_2 X\rfloor$。对所有 $0\le t\le c_A k$ 和所有 $b\bmod 2^t$，有
$$
\boxed{\quad
  2^t\kappa^{-1}\!\!\sum_{y\equiv b\ (2^t)} W_X(y)F(y)
       =d_F+O_A(k^{-A}).\quad}                                    \tag{70.B1}
$$
常数不依赖指定轨、切段、权和剩余类。$t$ 可以随 $A$ 缩短，未在同一比例给出任意精度。固定一个剩余类也有此精度，故可以在任意罕见的非空低位事件上取条件。这在选择未同步源时保留了旁支原有的密度因子。

**无剩余类。** 取整数 $H=\lfloor\sqrt X\rfloor$。将 $F(y)$ 换成在首次落到 $\le H$ 处的值，不入者赋零。若在到此之前经过 $R$，则首落点仍在 $R$，或永不降至 $H$。由 (69.2) 及 (55.2)，对任何 $Y\ge X$，换掉的总误差在 $W_Y/\kappa$ 下均为 $O(X^{-c})$（取 $\theta=0.96$ 即够）。此时 (55.1) 对整个落点函数同时比较 $W_X,W_Y$ 两个源，差 $O_A(k^{-A})$。固定本次选定的 $F$，令 $Y\to\infty$，由自然均值及分部求和即得结论。无需 $R$ 的点小于 $X$。

**有剩余类。** 固定 $y\bmod 2^t=b$ 时其前 $t$ 位奇偶已定，
$$
v=T^ty=M y+B,\qquad M=3^q/2^t,\quad 0\le B\le(3/2)^t,
       \quad 0\le q\le t.
$$
$v$ 遍历模 $3^q$ 一个类，单位实区间的尺度变成 $V=MX$。由 $W_X(y)=M W_V(v-B)$，权前因子 $2^t M=3^q$。将 $W_V(v-B)$ 换成 $W_V(v)$ 误差总计 $O(B/V)$，因支集长度 $O(V)$，Lipschitz 常数 $O(V^{-2})$，且 $3^q/V=2^t/X$。大 $X$ 时该类在支集内的每个 $v$ 均有唯一正原像。

令 $s=\lfloor k/200\rfloor$，先以 $t\le s$ 为限。把 $F(y)$ 换成 $F(T^{s+t}y)$，只有在前 $s+t$ 日遇 $R$ 才可能不同。每个点每一步至多两个前驱，所有可能遇到的点至多 $O((X(3/2)^{s+t})^{0.96})$ 个。取条件后的代价
$$
\ll 2^{2t+s}X^{-1}(X(3/2)^{s+t})^{0.96}\ll 2^{-c k}.
$$
同理在无剩余类的 $W_V$ 源下 $F(T^s v)$ 与 $F(v)$ 也只差指数小量。

现对任意有界末端测试 $F(T^s v)$ 去掉 $v$ 的模 $3^q$ 限制。使用 [R56 §56.9](R56_marked_sources.md) 末段的任意固定段数版本。具体取整数 $l>2A+6$，$r=\lfloor s/17^l\rfloor$，让 $c_A$ 足够小使 $q\le t\le r$。由 (55.6)、(55.11) 与该段的逐位均提，所有 $q$ 位的总比较费用至多
$$
2q\prod_{j=0}^{l-1}\beta(17^j r)
          \ll_l s(\log s/s)^{l/2}.
$$
这里 $\beta(\cdot)$ 为 R55 的单步收缩上界。照 (55.12) 的区间端点计费，以 $W_V$ 分部求和再加 $O(3^q2^s/V)$。这一步比较的是给**定长**真轨末端施加的测试，根的高度不进入误差。在去模后退回 $F(v)$，再用无剩余类的结论即得 (70.B1)。

## B.2 在稀少的一类源上取相对比例

记 $\Delta_i=d(b_i)-d(a_i)$，$k_i=\lfloor\log_2 X_i\rfloor$。令 $N_i$ 是 $X_i\le y<2X_i$ 中已经用真实轨迹认证 $y\in E_i$、且属于某一模 $2^{t_i}$ 剩余类的不同源数。实数 $X_i\ge4$、类和 $t_i\le c_A k_i$ 均可按段选，类也可以在看完整段后再选。用 $W_{3X_i/2}\gg1/X_i$ 在该壳成立的事实，(70.B1) 给
$$
\frac{2^{t_i}N_i}{X_i}\ll_A \Delta_i+k_i^{-A}.
$$
因此对每个固定 $h=H_2(\log_3 2)<p<1$，由 (69.10) 得
$$
\boxed{\qquad
 \sum_i k_i^{-Ap}<\infty\quad\Longrightarrow\quad
 \sum_i(2^{t_i}N_i/X_i)^p<\infty .
 \qquad}                                                         \tag{70.B2}
$$
特别可取 $p=19/20,\ k_i\ge i^\delta,\ A>20/(19\delta)$。若一条假想逃逸轨上能迫使右边的和发散，则矛盾。比如只需在每个充分晚的第 $i$ 段的一类内找到 $\gg X_i 2^{-t_i} i^{-20/19}$ 个真实新源，允许的绝对个数比 (69.11) 的同尺度逐段条件少 $2^{t_i}$ 倍。其代价是必须集中在一个可指明的剩余类中。若拿到的是整壳证书，可分入剩余类后选最密者，不会损失相对比例。可选的 $c_A$ 很小，但严格正。每个源独立选择一个类后混在一起计同一个 $N_i$，则无此乘数。

反过来，对 $\Delta_i\gg k_i^{-B}$ 且 $A>B$，(70.B1) 强迫每一类在较宽的 $[X_i/2,3X_i/2]$ 上至少有 $\gg \Delta_i X_i 2^{-t_i}$ 个真实新源。故这样的增量也可由找到一个指定低位类的反向稀疏上界来检验。这些检验未给出实际的新增下界。

## B.3 在邻居中寻找旧源仍须支付未同步率

给定 $X\ge4$，记 $k=\lfloor\log_2 X\rfloor$，$y$ 为新源候选，取 $X\le y<2X$。给定 $s$ 个整数 $c$ 组成的集合 $\mathcal D\subset[-2^m,2^m]$，$m\ge1$。固定 $q\ge0$，允许每个 $y$ 任意选一正的旧源
$x=3^q y+c,\ c\in\mathcal D$。若先乘一个非负整数次二幂也不影响命中奇目标。记
$$
z=1+q+\min(m,\sqrt{m\ln(2s)}),\qquad
 B_i=X^{-1}\#\{y\in E_i\cap[X,2X):\ \exists c\in\mathcal D,\ 
                         3^q y+c\in P(a_i)\}.
$$
同一新源无论与多少旧源符合均只计一次。则
$$
\boxed{\quad B_i\ll_A
 \min\left\{\Delta_i,\ \frac{z}{\sqrt k}(\Delta_i+k^{-A})\right\} .
 \quad}                                                          \tag{70.B3}
$$

**证。** 第一界是 (38.1)。令 $t=\lfloor c_{A+2} k\rfloor$，比例按需缩小。若 $t<256(m+2)$，则 $z\gg_A\sqrt k$，无须第二论证。小 $k$ 也同样处理。其余时对 Haar 源，$y,3^q y$ 未在第 $t$ 日平衡合流的概率 $\ll(1+q)/\sqrt t$ 由 [L179 (58.1)](R58_interval_energy.md)。以 $3^q y$ 为参考，对 $\mathcal D\cup\{0\}$ 的全部平移用 [L189 (59.1)](R59_joint_misses.md)，因为乘以奇数保 Haar 律。两类失败的并集 $\mathcal H$ 只取决于 $y\bmod2^t$，Haar 概率 $\ll z/\sqrt t$。不失败时各臂在第 $t$ 个快捷步相等。

若 $y\in E_i$ 且某一 $x$ 真命中 $a_i$，早合流后才命中不可能，否则 $y$ 也会命中。若 $x$ 在第 $t$ 日以前命中过 $a_i$，合流值必在 $R$ 上，$y$ 已于第 $t$ 日到达 $R$。所以非失败部分的源比例 $\ll 2^t X^{-1}(X(3/2)^t)^{0.96}\ll 2^{-c k}$，其中只有新臂 $y$ 的大小参与估计。对失败部分在 $W_{3X/2}$ 下应用 (70.B1)，逐个属于 $\mathcal H$ 的低位类相加，费用为 $O_A((z/\sqrt k)(\Delta_i+k^{-A-2}))$。得证。

取 $0<\epsilon<1$。由 (70.B3)，令 $A\ge1/(2\epsilon)$，
$$
\sqrt k\,B_i/z\ll_\epsilon\Delta_i^{1-\epsilon}.
$$
确实 $k^{-A}\le\Delta_i$ 时直接用第二项，反之用 $\sqrt k\Delta_i\le\Delta_i^{1-1/(2A)}$。取 $\epsilon$ 使 $p(1-\epsilon)>h$，再用 (69.10)，得
$$
\boxed{\quad
 \sum_i\ \sup_{X,m,q,\mathcal D}
       (\sqrt k\,B_i/z)^p\ll_p 1
            \qquad(h<p<1).\quad}                                  \tag{70.B4}
$$
每段可独立选择近邻族，且各段的源高度可以任意慢增长。相邻两整数时 $z$ 是常数。作为 (69.11) 的另一种证书，若能迫使某一列相邻源的配对比例乘 $\sqrt k$ 后在 $p$ 次幂下发散，也足以排逃逸。未同步失败集合本身由低位决定，(70.B1) 中仍要乘 $\Delta_i$，不能把它的全部概率当作合格新源。

## B.4 即使迟至任意时刻，近邻也不能平衡会合

再固定在所有 $a_i$ 以前出现的奇点 $b$，要求旧源 $x\in P(b)$。对逃逸起点 $u$ 记 $D_\infty(u)=\prod_{j\ge0,\ T^ju\text{ 奇}}(1+1/(3T^j u))$。旧源必有 $D_\infty(x)\ge1+1/(3b)$。对新源却有
$$
\sup_{y\in E_i} D_\infty(y)\to 1\quad (i\to\infty)
$$
（依时间先后排列切段）。事实上在首次命中 $b_i$ 以前，$y$ 的所有实际捷径点均在 $E_i$ 内，故至少为 $\min E_i$，这些最小值因各段不交而趋于无穷。此后的主轨尾也一致趋于无穷。[R39.1](R39_R40_signed_short_preimages.md) 的简单段一致倒数尾给此结论。

设 $x,y$ 各自用 $n_x,n_y$ 个捷径步，用 $p_x,p_y$ 次奇出发到任一实际公共状态。正向仿射乘积并取消同一尾得
$$
\boxed{\qquad
   \frac{y}{x}\,2^{n_x-n_y}3^{p_y-p_x}
      =\frac{D_\infty(x)}{D_\infty(y)}
      \ \ge\ 1+\frac1{6b}\quad (i\text{ 足够晚}).\qquad}           \tag{70.B5}
$$
尤其两钟都相同的配对必有 $y\ge(1+1/(6b))x$。若 $x=3^qy+c$，且 $|c|=o(3^qy)$，则 $n_x=n_y,\ p_x+q=p_y$ 不可能，无论等到哪一天。此处约束的是**所有日期**的平衡会合，(70.B3) 仍允许时差或奇数差存在的真相遇。[R44.2](R44_ordered_first_meeting.md) 的两钟相同配对允许在同壳内重新排配并补二幂，故与此处的必要尺度差相容。

## 接续卡

优先 (70.B1)–(70.B2) 与 (70.B6) 的显式比例。选定一个二进低位类来寻找真实新增源，可以按类内比例计，仍要亲自认证绕过旧点。其次 (70.B3)–(70.B4) 关心不同日期的近邻供给，容许同一新源周围旧源很多但新源只计一次。对固定旧锚，刻意要求近邻同时同奇次会合，遭到 (70.B5) 的严格排除。尚无足额供给或逃逸矛盾。工作证明，未经独立审查。

### 补查，给出可直接代入的低位比例

查 C1332、C1333 deep ternary residual、linear fraction transfer。对照 [#355 补充](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement)、[#427 补充](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement) 与 R55–56 的已有覆盖说明。这里要的是某个明确二进低位比例与足以跨段求和的误差，直接用 (55.8) 和工作区 56.9 的输入，不引入平台稿依赖。准备就绪。

## B.5 一个具体比例

对单个 $F=1_{E_i}$，(70.B1)–(70.B2) 可同时用
$$
A=6/5,\qquad c_A=1/8000.                        \tag{70.B6}
$$
因此 $k_i\ge i$ 时，可取 $p=19/20,\ t_i=\lfloor k_i/8000\rfloor$，因为 $Ap=1.14>1$。该比例不取最佳。

**证明。** 这次只有 $a_i,b_i$ 两个可能破坏 $F(Tx)=F(x)$ 的点。在 B.1 取 $s=\lfloor0.9k\rfloor$，从低位类换成 $F(T^{t+s}y)$ 的损失至多 $O(2^{s+2t}/X)$，因上述两点的 $j$ 代捷径原像合计至多 $2^{j+1}$。无模时反换也只花 $O(2^s/V)$。转移的端点误差 $3^q2^s/V=2^{t+s}/X$ 仍指数小。

对 $P$ 大及 $p'\le P$，以长度 $8P$、$r=\lfloor P/100\rfloor,\ K=\lfloor P/1000\rfloor$ 用 (55.8)，得 $\eta_{p',8P}\ll\sqrt{\log P/P}$。两个二项尾均指数小，后一个因 $(8-0.01)(1/\log_2 3-1/2)>1.001$。在 (55.6) 的匹配时保留前段奇次数 $j$，分开 $j\le 4.1P$ 和其余。每个 $j$ 条件费用 $a_{j,p'}\le1$，其余的二项尾可独立支付。故
$$
\eta_{p',8P+u}\le \eta_{p',8P}
       \max_{0\le j\le4.1P}\eta_{p'+j,u}+O(e^{-cP}).
$$
取 $P_0=\lceil k/8000\rceil,\ P_{j+1}=\lceil5.1P_j\rceil$。五段长度和 $8\sum_{j=0}^4 P_j=(8\sum_{j=0}^4 5.1^j)k/8000+O(1)<0.89k$ 对充分大 $k$ 成立。用余下步数的单调性，对 $p'\le P_0$ 得 $\eta_{p',s}\ll(\log k/k)^{5/2}$。均提至多 $t$ 位的总费用 $O(k^{-3/2}(\log k)^{5/2})=O(k^{-6/5})$，如所需。没有把这个较长的转移时限用于 B.3 的邻居同步论证。
