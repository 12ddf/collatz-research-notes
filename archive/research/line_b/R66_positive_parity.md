# R66 正整数的末位和两日差

## 接续卡

2026-12-24 上海。[全图](../ROUTE_REVIEW_R66.md) · [频率](R66_freq.md) · [偏置](R66_tail.md) · [整数检查](../../runs/R66_positive_parity.md) · [F-53](../FAILURE_ARCHIVE.md)。

先读 §66.1 及 §66.6 的 (66.17)–(66.22)。本轮接通了 R58 的双点合流和根 4 的逆层形状。只需一部分相位格的下界就能推出 G001，§66.8 说明为什么把每格的实际供给统一少计一个比例会失败。证明关键在 §66.3 的条件格比较和 §66.4 的极端两点。Plasma AI 已有逆路径恢复声明，见补查二。

另有两条独立途径，§66.7 概述附录 F 和 B。原任务 (65.A2) 未闭合。全篇为未独立复核的工作证明。

## 文献开工检查

2026-12-24 上海。[状态](../../../open/README.md) · [命题](../../03_CLAIMS.md) · [F-51、52](../FAILURE_ARCHIVE.md) · [上一轮](R65_critical_sign.md) · [T005](../../tasks/T005_effective_mass.md)。沿 (65.A2)，快捷映射 $T(2x)=x,\ T(2x+1)=3x+2$，不在 1 停止。令 $n=2m,\ X_m=\lfloor(4/3)^m\rfloor$。首选证明存在 $m\to\infty$ 的子列
$$
\sum_{1\le x\le X_m} (2\,1_{T^n x\ {\rm odd}}-1)\le o(X_m).
$$
须用真实正整数及具体前缀。备选 (65.25) 的一个单侧核满足 $\liminf_m J_{2m}\ge0$，及 (65.B8) 真实下尾在 $u=\sqrt{\ln n}$ 为公平下尾的至少 $1-o(1)$ 倍。先查临界奇偶、有向和及选频、下尾的量词。

**直接和等价命名。** 查 critical time parity profile positive integers log 4/3、terminal odd count、one-sided inversion、minimum law。[Inselmann v3](https://arxiv.org/abs/2402.03276) 的迭代逼近及停时下界不给临界单日位。[Weaver #211 v1](https://rstation.ai/problems/collatz/papers/211) 控制首次到 1 之前各日的累计差，[#124](https://rstation.ai/problems/collatz/papers/124) 从二进 Haar 的相邻块出发。核对 [#95 v2 定理 1.1](https://rstation.ai/problems/collatz/papers/95) 仍为固定 $c$，[#353 v1](https://rstation.ai/problems/collatz/papers/353) 的单侧反演仍须估计有向和。沿用 [R65 的直接先例](R65_critical_sign.md)。

**邻域。** 查 one-sided Fourier inversion dyadic dilation Tauberian sign cancellation、renewal affine recursions moderate deviations first passage lattice local limit。[Caravenna–Doney](https://arxiv.org/abs/1612.07635) 的局部大偏差与强更新定理涉及独立随机游走的吸引域条件，[树仿射群上的更新理论](https://sbroffer.perso.math.cnrs.fr/articoli/ren-tree.pdf) 涉及随机仿射乘积，均未给出降至低处后的真实整数奇偶。留意高度旋转对平滑核和硬截断的差别。

**AI、Lean 和修订。** 查 2026 December Lean Collatz minimum distribution 与近期稿，复看 [Valbuena 的定理对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 的固定盆地和 [Hughes 2612.02698v1](https://hexagonmath.org/pdf/2612.02698v1) 的几乎有界声明。后者门槛趋于无穷，命中日不固定。未自行构建。#434、435 仍无可读正文。现用 V005 和 L159、R64–65 工作输入，未查到上述临界前缀上界，不判断首创。准备就绪。

### 补查一，临界末位与真实最低点的相位

查 Collatz terminal corrections、clock phase、real fibres、sharp logarithmic singularity、counted coalescence、measure differentiation。直接先例 [Lyapunov Weaver #175 v1 定理 1、3](https://rstation.ai/problems/collatz/papers/175) 使用 Leen 的相位、终末律及同步等输入，已有每个正质量最低点的相位和整体相位奇异连续、满维，且有 $t(\log(1/t))^s,\ s<1/2$ 的共同零载体。相位独立于最低点与 $d_1=1$ 的等价也见该稿。对照 [#19 v2](https://rstation.ai/problems/collatz/papers/19) 的实三联合律、[#131](https://rstation.ai/problems/collatz/papers/131) 的截顶模型及 [Petojević–Tamura](https://arxiv.org/abs/2611.39424) 的平衡合流。一般[微分定理](https://math.mcgill.ca/atserunyan/Teaching_notes/Lebesgue_diff.pdf) 不给具体对数阶。

目标改紧为对**全部普通正整数**在每个尺度上的相位分布定量集中和反集中，确定信息损失中的半对数及余项，找出能回接末位的有向限制。使用 R58 (58.1)、R55 换源与逆日历，比较普通大源在 $x\mapsto2x\bmod 3^{\mathbb Z}$ 下的相邻真实日期。此前同题的奇异性本身不再申领。准备就绪。

### 补查二，相位能恢复多少，怎样与两起点相接

查 terminal law phase injectivity、mutually singular translates、two clocks、permanent affine disagreements。直接先例 [Plasma AI 项目原稿入口](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/main.tex) 第 31–32 行已声明对数修正模任何固定周期在极限中几乎必然决定逆路径。其[目录](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/contents.tex) 指向 decoding_first_visits.tex，本次未能打开分章及 LFS 正文，未能核对其目标是固定根还是不同最低点以及精度范围。该定性想法有直接先例，不作为依赖。另查 [#355 C1357](https://rstation.ai/problems/collatz/papers/355)、[个别首落点和联合日期](https://hexagonmath.org/pdf/2612.01860v1)、[R58 §58.4–7](R58_interval_energy.md)。本轮用 R58 条件比较，扩展到可依赖共同日期的整对标记。检验一对来自同一真实高度相位的小区间，给定未来日期对齐时仍不合流的概率。目标为相位 $H$ 比特下恢复增长的 $o(H)$ 步终末段、整批有界时间平移的区分、局部质量的精确常数。准备就绪。

### 补查三，按相位本身抽样的质量

查 Collatz terminal correction local mass Maxwell、Arratia flow cluster length、size biased Rayleigh。对照 [Arratia 流团簇的迭代对数律](https://arxiv.org/abs/1310.6692)、[#355](https://rstation.ai/problems/collatz/papers/355) 与 #175。布朗团簇是比较模型。这里要用整数的双点估计证明相位质量的分布极限，不假定存在全体标签的连续流极限。准备就绪。

## 66.1 在什么尺度上看最低点

记 $\gamma=\log_2 3,\ d=2-\gamma,\ \theta=d/2$。用 $b(x)=\min_{t\ge0}T^tx$，$\sigma(x)=\min\{t:T^tx=b(x)\}$。最低点存在，即使有逃逸也一样。沿 [#175](https://rstation.ai/problems/collatz/papers/175) 的快捷相位，在长度 $\gamma$ 的圆上取
$$
\psi(x)=[\sigma(x)-\log_2 x]_\gamma
    =\left[\sum_{\substack{i<\sigma(x)\\ T^ix\ {\rm odd}}}
       \log_2(1+1/(3T^ix))-\log_2 b(x)\right]_\gamma .                 \tag{66.1}
$$
记 $L_r(x)=(T^{\sigma-r}x,\ldots,T^\sigma x)$ 为最低点及此前 $r$ 步，若长度不足记缺项。普通起点极限的相位分布记 $\eta$，路径标记仍记 $L_r$，$L_0=b$。极限的存在和使用精度见下节。全文自然对数计熵。

**L267–270 的结论。** 令 $H\to\infty$ 取整数，圆分成 $2^H$ 个等长半开格，格长 $\Delta=\gamma2^{-H}$，原点可任取且可变。写 $I_H(u)$ 为含 $u$ 的格。按 $\psi\sim\eta$ 抽样，有
$$
\boxed{\quad\frac{\eta(I_H(\psi))}{\Delta\sqrt H}
              \ \Rightarrow\ \frac{2}{d^{3/2}}\chi_3.\quad}           \tag{66.2}
$$
$\chi_3$ 是三个独立标准正态变量的欧氏长度。这里用质量抽格。格子等概率抽样给不同结论。且
$$
\mathcal H(I_H(\psi))
 =H\ln2-\tfrac12\ln H-\ln(2\gamma/d^{3/2})
                   -\mathbb E\ln\chi_3+o(1).                         \tag{66.3}
$$
对任意 $r_H=o(H)$，有仅由格号决定的预测使
$$
\Pr\{\widehat L_H(I_H(\psi))\ne L_{r_H}\}=o(1).         \tag{66.4}
$$
预测指概率意义下存在，不声称有效判定所有轨道。特别是不同正质量最低点的条件相位律彼此互相奇异。对任意固定非零整数 $k$，$\eta$ 与平移 $k$ 后的自身也互相奇异。实际上对任何非零整数列 $|k_H|=O(\sqrt H)$，两者在这些格上的公共质量趋零。详见 §66.5。

这些结论使用 [R58 §58.4–7](R58_interval_energy.md) 的工作证明，尤其 (58.14) 和 (58.21)。不凭 #355 的最终异色概率把整对日期当成独立。上述逆路径恢复和前人的定性结果可能部分重合，见补查二。

## 66.2 极限律与有限源的可用误差

**L267。** 设 $Z=2^z$。从更高的整层 $I_i=(2^{i-1},2^i]$ 开始，首次进入 $\le Z$ 前所有奇步的对数修正和，除去 $O_A(z^{-A})$ 的概率，至多 $Cz/Z$，并且确已进入。事实上用 [R55 (55.16)](R55_boundary_mass.md) 在每个下降段首入 $I_j,\ j>z$ 后，若走 $\lfloor j/2\rfloor$ 步仍不出段，则普通源的二项代价指数小，传回后仍为 $O(2^{-cj})$。其余每段至多付 $Cj2^{-j}$。整层结果也适用于密度由常数倍整层均匀分布支配的抽样。到 $Z$ 至少还须再下降到 $2^{\lfloor z/2\rfloor}$，除去同阶例外，故 $r=o(z)$ 时末段标记完全来自 $E_Z$ 的后程。

固定 $Z$ 时，$E_Z$ 连同未入符号在普通前缀有极限，见 [R55 §55.6](R55_boundary_mass.md) 的低界测试。其律与 (55.1) 的极限相同。对普通前缀丢去 $x\le Z$ 的渐近零质量，其余按整层加权即可。由 (66.1) 若在 $E_Z$ 之前略去修正，剩下的相位恰为 $\psi(E_Z)$。所以相位和固定长度末段联合律存在。严谨地，先固定 $z$，用有限个落点夹逼任意有界 Lipschitz 测试，再放开 $z$，标记由这些有限集给紧性。逆向各段相容。由此还可将极限的相位和 $L_r$ 与 $E_Z$ 的极限律耦合，误差如上，先对固定 $z,r$ 取联合子列即可。

**用于分格的近似。** 选
$$
v=H+\lceil H^{1/3}\rceil,\quad Y=2^v,\qquad
 z=H+\lfloor H^{1/3}/2\rfloor .
$$
在 $[Y/2,3Y/2)$ 抽实数 $x$，密度为 $W_Y(x)/\kappa$，其中
$$
W_Y(x)=\begin{cases}(2x-Y)/(4x^2),&Y/2\le x\le Y,\\
               (3Y-2x)/(4x^2),&Y<x<3Y/2,\end{cases}
 \qquad \kappa=\tfrac12\ln(4/3).
$$
写 $u=\log_2(x/(Y/2))\in[0,\gamma)$，在圆上密度 $w(u)=x\ln2\,W_Y(x)/\kappa$ 固定、有界、Lipschitz，积分 1。置
$$
s(u)=\sigma(\lfloor x\rfloor),\qquad
  F(u)=[s(u)-(v-1)-u]_\gamma,\quad B_r(u)=L_r(\lfloor x\rfloor).
$$
取整对权的总变差损失 $O(1/Y)$，对相位损失 $O(1/Y)$。由 (55.1)，有限源与极限的首入点可相等，例外概率 $O_A(H^{-A})$。故 $F,\psi$ 可耦合在 $Cz/Z$ 内，且 $B_r=L_r$，例外仍 $O_A(H^{-A})$。

还要排除格边。以下估计对 $u$ 的均匀分布也成立。对整数 $1\le h\le H^{1/4}$，由 (55.21) 除去 $O(e^{-ch})$ 的概率，先到 $\le2^h$ 的日期与 $(v-h)/\theta$ 之差至多 $C h\sqrt H$。就近两整层的中心差为常数。随后到全程最低点的日期只依赖该落点，哪怕它很大。因此 $s(u)$ 在例外外只可能取
$$
O(2^h h\sqrt H)                              \tag{66.5}
$$
个值。固定每个整日期，$F$ 在这部分是反向等距映射。取 $h=\lfloor H^{1/4}\rfloor$，距任何格边不超过 $Cz/Z$ 的总概率为 $O_A(H^{-A})$。特别对任意平移后的格和任意 $r=o(H)$，
$$
\|\mathcal L(I_H(\psi),L_r)-
               \mathcal L(I_H(F(u)),B_r(u))\|_1\ll_A H^{-A}.         \tag{66.6}
$$
这一步使用正权源。若直接在高度约 $H$ 的普通前缀调用无速度的弱收敛，得不到 (66.6)。

## 66.3 两条起点的日期相差很小时，何时可以断言已合流

**L268。** 令 $u$ 在圆上均匀。也允许任意固定区间上均匀。以下写 $u+l$ 时先在圆上取模。固定一列 $r=o(H)$。令
$$
D_l(u)=s(u)-s(u+l)+l,\qquad
   C_l(u)=\{D_l(u)=0,\ B_r(u)=B_r(u+l)\},\qquad
   \beta=\frac{d^{3/2}}{2\gamma}.
$$
若 $0\le l=O(\sqrt H)$ 为整数，$l/\sqrt H\to v_0$，则
$$
\begin{split}
   \Pr(C_l)&\longrightarrow S(v_0):=2\Phi(-\beta v_0),\\
   \Pr(D_l<0)&\longrightarrow0,\qquad
   \sup_{a\in\mathbb Z}\Pr(D_l=a,\ C_l^c)\longrightarrow0.             \tag{66.7}
 \end{split}
$$
更完整地，$\beta D_l/\sqrt H$ 在 $C_l^c$ 上的次概率律趋于
$$
1_{y>0}\,[\varphi(y-\beta v_0)-\varphi(y+\beta v_0)]\,dy .   \tag{66.8}
$$
其中 $\Phi,\varphi$ 为标准正态分布函数和密度。沿负 $l$ 交换角色。结论对分段一致连续且一致有界、段数和各段连续模一致的密度加权仍适用，右端乘其积分。这一说法指两端之差趋于零，用常数网格逼近，短于网格的片段按长度支付。允许所有参数取列，因而在有界缩放范围内误差一致。

### 共同日期与可搬运的标记

按 [R58 §58.3–6](R58_interval_energy.md)，令
$$
a_j=\lfloor\gamma j/d\rfloor,\quad
   X_m(j)=\lfloor 2^{dm}U\,3^j(4/3)^{-a_j}\rfloor,\qquad
   D_m(j)=2(m-a_j).
$$
$U$ 均匀于正实紧区间，区间长度有固定正下界。记
$$
M_m(j)=(\sigma(X_m(j))-D_m(j),L_r(X_m(j))).
$$
若两条路在共同日期融合，且此前未遇自身最低点及其前 $r$ 日，则两个 $M$ 完全相同。这是从 (58.20) 推广所需的性质。对层 $m\asymp H$，有 $r=o(m)$。R58 的局部融合都在比特高度仍至少 $c m$ 时发生，包括移入下一层后的额外 $m/8$ 日，因为 $d>0.4$，层差至多 $m/40+O(1)$。从各指定源最终访问 $\le2^{c m/2}$ 的例外指数小，用 (55.21) 及有限整层支配。于是上述日期条件在局部比较中只损失可忽略概率。全程标记不必可计算，只依赖已确定的格中整数起点。

下面写出从 R58 到本轮实际需要的递推。令 $P_m(i,j)$ 为这两个 $M$ 的联合概率律，$n=m+q$，固定 $c_*>0,\ c_*m\le q\le m/40$。对充分大固定 $K$，$K\sqrt q\le |i-j|\le m^{2/3}$，有
$$
\left\|P_n(i,j)-
    \mathbb E\,P_m(i+\lfloor G_1\rfloor,j+\lfloor G_2\rfloor)\right\|_1
       \le C K^{-6}+o_{K,c_*}(1),\qquad
     G_1,G_2\ \text{独立且服从}\ N(0,q/2).                            \tag{66.9}
$$
常数 $C$ 不依赖 $c_*$。这里 $P_m$ 仍使用同一个 $U$ 驱动两路，正态增量独立于它。

确切理由如下。用 (58.21) 的网格，$R=\lceil K^6\rceil$，两坐标各 $O(R^2)$ 格。在同一格的两端成功夹合时，上层来的真实轨道与格端在共同日期相遇，故原标记对可改成两个低层格端的标记对。这对**整体**不相等的概率为 $O(1/R)+o_K(1)$，用 (58.21) 的事件证明和上述最低点检查。同层贴近的格端也有
$$
\Pr(M_m(i)\ne M_m(j))\le C(1+|i-j|)/\sqrt m+o(1)                    \tag{66.10}
$$
由 (58.13) 的实际合流版。低层的所有格端标记在 $\mathcal D_m$ 可测，取整越界除外。故给定 $\mathcal D_m$ 后，可用 (58.14) 把落入各格对的概率改成独立高斯格概率，总费用 $O(R^4K^{-60})$。这是在格对上付一次，随后推到任意标记对，不按标记的基数收费。用 (66.10) 从格端回到真实正态移位，误差 $O(1/R)+o_K(1)$，得到 (66.9)。不能仅凭 (58.11) 的无条件二色式作此推论。

### 吸收边界与真实剩余时间

从层 $n$ 以 $i\ge j,\ (i-j)/\sqrt n\to x_0\ge0$ 开始。考虑两标记不等时的第一坐标之差，除以 $(2\gamma/d)\sqrt n$。若 $x_0=0$，用 (66.10)。否则按 R58 §58.7 分 $M$ 个近等长步到 $m'=\lfloor\epsilon n\rfloor$，$\epsilon>0$ 固定。每步两指标各加 (66.9) 的独立增量。在有向间距第一次 $\le\xi\sqrt n$ 时停下，$0<\xi<x_0/2$。未停用 $K=\lfloor\xi\sqrt M/2\rfloor$，固定 $M$ 后令 $n\to\infty$，总误差上极限 $O(MK^{-6})$。跳过界至小于 $-2\xi\sqrt n$ 的费用 $O(Me^{-c\xi^2M})$。其余停下的路径用 (66.10) 直接删去，损失 $O(\xi/\sqrt\epsilon)$，只付一次。固定步数中越出允许上限 $m^{2/3}$ 的概率趋零。

未停时，低层指标 $i',j'$ 已独立于低层 $U$。由 (64.C1)，各自的 $\sigma$ 为 $2m'+O_{\mathbb P}(\sqrt{m'})$，对比特高度有界偏差的区间一致，可按整层支配。因 $2a_j=(2\gamma/d)j+O(1)$，所求第一坐标归一差为
$$
(i'-j')/\sqrt n+O_{\mathbb P}(\sqrt\epsilon)+o(1).
$$
这里先只估两坐标之差，未判定标记是否相等。高斯自由终点落在零附近宽 $\epsilon^{1/4}$ 带的概率 $O(\epsilon^{1/4})$，未停且落在此处的概率不更大。因此让 $\epsilon\downarrow0$ 时，未停者中两个标记恰相等的概率可忽略，且对任何有界 Lipschitz 测试可改用归一间距。先 $n\to\infty$，再 $M\to\infty$，再 $\xi\downarrow0$，最后 $\epsilon\downarrow0$。间距增量方差恰为 $q$，固定步数的取整误差消失。由布朗路径连续性及反射原理，未停次概率律为从 $x_0$ 出发、方差时间 1、遇零吸收后余下的正半轴密度 $\varphi(y-x_0)-\varphi(y+x_0)$。弱收敛到无原子有限律还给任意移位、宽 $o(1)$ 的区间质量一致趋零，先截紧区间再用有限网格即可。

### 把指标改回真实起点比例

取 $n=\lfloor(v-1)/d\rfloor$，令 $2^{dn}U=2^{v-1+u}$。固定圆上绕行次数的子区间内，第二个未取整实数为 $2^l3^p$ 乘第一个，$p=-l/\gamma+O(1)$。只需至多两个子区间。若 $l=2a$，取 $j=p+a$，则
$$
2^{2a}3^p=3^j(4/3)^{-a_j}(4/3)^{a+a_j},
       \qquad a+a_j=O(1),\qquad j=-dl/(2\gamma)+O(1).
$$
乘 $4/3$ 对应日期加 2，乘 2 对应日期加 1，除 $O(H^{-1/2})$ 的比例外标记 $B_r$ 不变。为核对前者，先乘 2 再乘 $2/3$；乘 2 后可取确切偶前驱，乘 $2/3$ 时可把原数改成相距有界的模 3 余 2 数再取奇前驱。取整的有界差都由 (58.1) 在高度仍线性大时同步，随后用 (55.21) 同上。负次幂反向比较即可。若 $l$ 奇，先把第二实数翻倍再套偶数式，并减回一天。于是 $D_l$ 正对应指标 0 减 $j$ 的标记第一坐标差。若 $j$ 正且有界，直接用 (66.10)。此外 $n/H\to1/d$，故 $x_0=\beta v_0$。实数 $U$ 的有界分段密度用区间逼近。由此得 (66.7)–(66.8)。

## 66.4 格子的质量

**L269。** 证明 (66.2)–(66.3)。先对 $w(u)\,du$ 下的 $F$ 作证，记其分格质量为 $p_I$。写 $u_l=[u+l]_\gamma$，$E_l(u)=\{s(u_l)=s(u)+l\}$。

**微小扰动。** 在 $u$ 均匀、$t$ 在 $[-\Delta,\Delta]$ 独立均匀时，除 $O(H^{-1/3})$ 的概率，
$$
(s,B_r)(u+t)=(s,B_r)(u).                               \tag{66.11}
$$
忽略圆端点 $O(\Delta)$。两个整数差不超过 $C Y\Delta$，每一对可能整数的联合概率至多 $C/(Y^2\Delta)$，由二重积分变元直接得出。对每个差在全层用 (58.1)，取 $\lfloor H/4\rfloor$ 日，非完整二进周期的误差指数小，再对差加总。代价 $O(\sqrt{\ln(2+Y\Delta)/H})$。此时尚未到最低点的最后 $r$ 日，仍由 (55.21)。证明包含对 $u_l$ 作相同扰动，且任何随 $u$ 选的长 $\Delta$ 子区间的平均代价至多翻倍。

**倒数格长归一。** 将 $p_{I_H(F(u))}$ 的积分按候选日期差 $l=s(v')-s(u)$ 分开。固定 $l$，格条件要求 $v'=u_l+t$ 在某个长 $\Delta$ 的小弧内，并且 $s(v')=s(u)+l$。该弧可取 $|t|\le\Delta$，端点由格内位置决定。用 (66.11) 和 $w$ 的连续模得，对固定 $A$，保留 $|l|\le A\sqrt H$ 时，该质量除以 $\Delta\sqrt H$ 后为
$$
Z_{H,A}(u)=\frac1{\sqrt H}\sum_{|l|\le A\sqrt H}
                       w(u_l)1_{E_l(u)} +o_{L^1}(1).                 \tag{66.12}
$$
不同候选的真实日期条件互斥。未使用有理逼近的速度。

**远日期尾。** 由 (64.C1) 或 (66.5) 加固定有限个后程，$(s(u)-v/\theta)/\sqrt H$ 紧。令 $e_A$ 为日期离中心超过 $A\sqrt H/2$ 的源质量，则 $\lim_{A\to\infty}\limsup_H e_A=0$。记其在格 $I$ 内的质量为 $b_I$，有
$\mathbb E_{w} b_{I_H(F)}/p_{I_H(F)}=e_A$。
故以概率趋一（先 $H$ 后 $A$），略掉的相对质量任意小。全质量除以 $\Delta\sqrt H$ 也紧，因为只看中心 $B\sqrt H$ 个日期，每格至多 $C(B+1)\Delta\sqrt H$，而 $B$ 可先固定充分大，例外同上。这允许在概率意义下先用 (66.12) 再放大 $A$。没有在此断言未截二阶矩有同样的尾界。

**有限个候选只看最左和最右。** 把 $l_1,\ldots,l_k,0$ 排序，最小最大记 $a,b$。由 (66.7)，任意有序两点的调整日期 $s(u_l)-l$ 颠倒次序的概率为 $o(1)$，一致于这个固定窗。于是全部候选成功当且仅当极端两点调整日期相同，差一个 $o(1)$ 的例外。应用 (66.7) 于 $u_a$，用分段连续权
$w(u)\prod_i w(u_{l_i})$，该交集的加权积分为
$$
S((b-a)/\sqrt H)\int_0^\gamma w(u)\prod_i w(u_{l_i})\,du
                    +o_{A,k}(1).                                     \tag{66.13}
$$
不需假设三条以上路径的联合布朗极限。

把 (66.13) 加过所有 $k$ 元组，再除 $H^{k/2}$，即得 (66.12) 主和的第 $k$ 矩。因 $1/\gamma$ 无理，在任意固定正长的缩放子区间内，$w(u_l)$ 的平均对 $u$ 一致趋于 $1/\gamma$。先用矩形阶梯函数逼近极差的连续函数 $S$，每个矩形上的和可逐坐标分解。极限为
$$
\gamma^{-k}\int_{[-A,A]^k}
       S(\max(0,t_1,\ldots,t_k)-\min(0,t_1,\ldots,t_k))\,d\mathbf t .
$$
这正是 $(\min(A,L)+\min(A,R))/\gamma$ 的第 $k$ 矩，其中 $L,R$ 非负且
$$
\Pr(L>a,R>b)=S(a+b),\qquad a,b\ge0 .
$$
确有此律，联合密度 $S''(a+b)\ge0$，积分为 $S(0)=1$。固定 $A$ 下变量有界，故矩决定分布。放开 $A$，$L+R$ 的密度为
$sS''(s)=2\beta^3 s^2\varphi(\beta s)$，即 $\chi_3/\beta$。由 $\gamma\beta=d^{3/2}/2$ 得到所需常数。

**对数尾与熵。** 写 $Z=p_{I_H(F)}/(\Delta\sqrt H)$。由 (66.5) 对任意 $1\le h\le H^{1/4}$ 有
$$
\Pr(Z>K)\ll e^{-ch}+h2^h/K .                        \tag{66.14}
$$
因为好点对每格质量的贡献至多 $C h2^h\Delta\sqrt H$，高质量格至多 $1/(K\Delta\sqrt H)$ 个。取 $h=\lfloor\min(H^{1/4},\tfrac12\log_2 K)\rfloor$，小 $K$ 用 1，可得 $\ln^+ Z$ 一致可积，注意 $\ln^+ Z\ll H$。

对小质量端，取 $1\le N\le\sqrt H$。由 §66.3 最后的单次伸缩证明，除去概率 $O(N/\sqrt H)$，$1\le l\le N$ 全有 $E_l$。这里沿 $u,u+1,\ldots$ 对单次失败取并，每次都只需乘 2 或 $2/3$。等分布给 $\sum_{l=1}^N w(u_l)\ge N/(2\gamma)$ 对充分大 $N$ 一致成立。由 (66.11)，这批格内积分的总误差期望为 $O(N\Delta H^{-1/3})$。因此某 $c_1>0$ 满足
$$
\Pr(Z<c_1 N/\sqrt H)\ll N/\sqrt H+H^{-1/3} .                 \tag{66.15}
$$
取 $N$ 约为 $t\sqrt H/c_1$ 向上取整，过小则取固定大数。结合按格数计的平凡界 $\Pr(Z<t)\le\gamma t\sqrt H$，得到 $\ln^-Z$ 一致可积。具体在 $t=e^{-v}$ 下积分至 $\ln H$ 用 (66.15)，余下积分 $O(H^{-1/2})$。故对数均值收敛，得到 (66.3)。

最后由 (66.6) 可令抽到的格相同，且两套格质量之比在自身抽样下趋于 1，按相对差的期望至多为总变差质量。熵的差至多为耦合错误率乘 $H\ln2$ 加二元误差熵，趋于零。因此 (66.2) 与 (66.3) 都传给极限律。

## 66.5 从分格读出终末轨道与日期平移

**L270。** 仍先用有限源。对 $u$ 给定，把同格内但 $B_r$ 不同的质量记 $b(u)$。如 (66.12) 先留 $|l|\le A\sqrt H$，以 (66.11) 换回格中心。每个候选的期望费用至多
$$
C\Delta\{\Pr_{\rm unif}(D_l=0,\ B_r(u_l)\ne B_r(u))+O(H^{-1/3})\}
       =o_A(\Delta)
$$
由 (66.7)。总量除以 $\Delta\sqrt H$ 趋于零。因 (66.2) 的右端无零原子，除以本格质量后也依概率趋零。远日期的相对尾如前，故
$$
\mathbb E_{w}\,[b(u)/p_{I_H(F)}]\to0 .
$$
该量为抽格后在格内独立抽取两次的失配率。每格取最常见的一个标记，错误率至多为此值，因 $\sum_j p_j^2\le\max_j p_j$ 对条件概率成立。由 (66.6) 得 (66.4)。对每个固定长度取错误率可和子列，几乎处处最终正确，再对长度取可数交，故整条极限逆路径是相位的可测函数。

比较 $F(u)$ 与 $F(v')-k_H$ 落入同格时，候选改为 $l=s(v')-s(u)-k_H$，仍有 $v'=u_l+t,\ |t|\le\Delta$。中心测试变为 $D_l=-k_H\ne0$，由 (66.7) 的最大原子界仍为 $o_A(1)$。截去两边离其日期中心过远的源合计只损失 $2e_A$ 的公共质量，余下 $|l|\le A\sqrt H+|k_H|$。若另一表的保留质量为 $q_I$，则公共质量按第一表抽样时可用 $\min(1,q_I/p_I)$ 估计，对第一表仅在保留的起点上积分。上面的估计及 (66.2) 使该积分趋零。放开截断，用 (66.6) 得
$$
\sum_{I}\min\{\eta(I),\eta(I+k_H)\}\longrightarrow0.          \tag{66.16}
$$
固定平移的互相奇异性立即成立。此结论没有对指数多个平移同时求和，亦未说相位律与任意实平移都奇异。

### 补查四，根 4 单层的实际分辨率

查 Collatz reciprocal weights、fixed depth, first visits, phase entropy、inverse law histogram。对照 [Plasma AI 的倒数权和偏移熵声明](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/README.md)、[Weaver #127](https://rstation.ai/problems/collatz/papers/127) 的截顶与最优窗口，以及 [R60 (60.16)–(60.21)](R60_empty_blocks.md) 和 [R61 (61.4)](R61_prefix_cutoff.md)。目标是不用未知密度加权，求根 4 第 $N$ 层在 $H=\theta N+O(\sqrt N)$ 的分格总变差转折，并辨识可分辨区域内的典型格质量常数。准备就绪。

## 66.6 根 4 的一个有限逆层

**L271。** 设 $G$ 为到达 1 的集合，$d_1=d(G)>0$。在极限律下记 $\eta_1=\mathcal L(\psi\mid b=1)$。取
$$
R_N=\{x:T^Nx=4\},\quad A_N=\sum_{R_N}1/x,\quad
 U_I=\sum_{\substack{x\in R_N\\ {[N+2-\log_2 x]}_\gamma\in I}}1/x,
 \qquad P_I=U_I/A_N .
$$
$N+2$ 是这些源首次到 1 的日期，因为 4 无返回。取 $H,N\to\infty$，若
$$
\frac{H-\theta N}{(\gamma/2)\sqrt N}\longrightarrow z
                    \in[-\infty,\infty],
$$
则以概率总变差距离（这里含因子一半）计，
$$
\boxed{\quad \tfrac12\sum_I|P_I-\eta_1(I)|\to\Phi(z).\quad}     \tag{66.17}
$$
若 $z=-\infty$，按 $P_I$ 抽格时另有
$$
\boxed{\quad\frac{P_I}{\Delta\sqrt H}
   \Rightarrow\frac{2}{d_1 d^{3/2}}\chi_3,\qquad
      \frac{U_I}{\Delta\sqrt H}
   \Rightarrow\frac{2\kappa}{d^{3/2}}\chi_3.\quad}                     \tag{66.18}
$$
前式允许只从归一概率的相对分布读出 $d_1$。后式用未归一的质量时，典型格的极限尺度完全消去了 $d_1$。两式均不要求高阶矩收敛。

### 极限相位在经典分量上的局部律

先在 (66.7) 第一行联合限制 $b(\lfloor x\rfloor)=1$。其极限恰乘 $d_1$。理由是 (66.9) 保留了此标记。在小间距停止时，低层任一边命中经典圈的概率为 $d_1+o(1)$，对所有确定指标和不低于 $\epsilon n$ 的层一致，由 L159 和区间逼近，取整的连续系数在紧区间。当初始点不再是代表端点而在两个端点之间时，(66.7) 的顺序和最大原子界说明：一旦端点调整日期相同，除 $o(1)$ 外原点也有同一个调整日期及相同标记。因而在 (66.13) 的各个矩里附加 $b=1$ 后，极限都乘 $d_1$。这里低层的指标先由独立正态步选取，不能把真实源在已知合流条件下直接当成均匀。

故 (66.2) 的**全部质量**在条件 $b=1$ 下仍是同一极限律。再由 (66.4) 在这样的样本中有 $d_1\eta_1(I)/\eta(I)\to1$ 依概率成立，因同格异标记的条件失配率趋零，$d_1$ 固定为正。由此 $\eta_1$ 自身的质量律为 (66.18) 前式右边。对数一致可积的全体结论亦给
$$
\mathcal H_{\eta_1}(I_H)=
       H\ln2-\tfrac12\ln H-\ln(2\gamma/d^{3/2})
                   -\mathbb E\ln\chi_3+\ln d_1+o(1).                \tag{66.19}
$$
最后一步里 $-\ln(d_1\eta_1(I)/\eta(I))$ 对条件样本的期望至多为二元标记 $1_{b=1}$ 给定格的熵除以 $d_1$，趋于零。此为极限树的熵，不将 $o(1)$ 总变差直接乘指数增长的表来宣称有限层熵误差有界。

### 真路径与有限逆层的接合

在经典分量的极限逆路径中，向前数 $N+2$ 日的祖先 $X_N$ 的分布恰为 $p(x)/d_1$ 于 $R_N$，其中 $p(x)$ 是曾到达 $x$ 的自然密度。有限源中路径过短者在每个固定 $N$ 下仅有限个；任一足够长的首次入 1 路径必经 4。由 [R60 (60.30)](R60_empty_blocks.md) 和倒数权版本，$\log_2 X_N$ 在此权和 $1/(xA_N)$ 权下均以 $\theta N$ 为中心、$(\gamma/2)\sqrt N$ 为标准差渐近正态。

对有限 $z$ 以及 $z=-\infty$，取 $w_N=\lfloor N^{1/4}\rfloor$。只保留
$$
\log_2 X_N>H+w_N .
$$
在这部分，$X_N$ 的分格与极限相位的分格除 $o(1)$ 外相同。先说明这一点。令 $Z=2^{H+\lfloor w_N/2\rfloor}$。普通大源的首次入 $Z$ 后至全程最低点，重新升到 $2^{H+w_N}$ 的概率趋零。事实上在每个首入 $I_j$ 的下降段，超过 $j/2$ 日的例外按 (55.16) 付 $O(2^{-cj})$。前 $\lfloor j/2\rfloor$ 日升高 $k$ 个比特，整层均匀样本上代价 $O(2^{-k})$，因为真实仿射加项相对源值指数小，乘数 $3^{q_t}2^{-t}$ 为均值 1 的非负鞅，适用最大不等式。按 (55.16) 传回为 $O(2^{-c k}+2^{-cj})$。从 $j=\log_2 Z$ 下降至固定大 $j_0$，取 $k=H+w_N-j$ 作几何和。低于 $j_0$ 后至最低点只有固定有限组路径。先令 $N\to\infty$ 再放开 $j_0$。限制 $b=1$ 至多将代价除以 $d_1$。于是保留的 $X_N$ 几乎都在首次入 $Z$ 之前。由 §66.2，之前修正 $O((\log Z)/Z)$，这远小于格长。格边概率可由 (66.6) 前的同一有限源逼近和 (66.5) 得出，因 $H=O(N)$ 且 $H^{1/5}=o(w_N)$，这里在 (66.5) 取 $h=\lfloor H^{1/5}\rfloor$。所有比较可先在固定 $N$ 下令普通源上限趋于无穷，然后取 $N\to\infty$。

对保留部分的整张格表，可将 $p(x)/d_1$ 改成 $1/(xA_N)$，总变差质量损失 $o(1)$。先用 [R60 (60.18)](R60_empty_blocks.md) 换成 $H_j(x)/(\kappa d_1 x)$，$j$ 固定，误差上极限 $\|H_\infty-H_j\|_1$。对每个二进壳，分格只切出 $O(2^H)$ 个区间。在长度为 $L$ 的任一截段上，用 (55.12) 的证明，前 $s=\lfloor w_N/3\rfloor$ 日后只测余程到 4。去模 $3^j$ 代价 $O_{j,A}(Ls^{-A}+2^s)$，倒数用分部求和。对所有区间和至多 $O(N)$ 个壳相加，费用
$O_{j,A}(Ns^{-A}+N2^{H+s-H-w_N})=o(1)$
取 $A>5$。放开 $j$，用 (60.16) 即得。故保留部分与 $\eta_1$ 共有质量至少 $1-\Phi(z)-o(1)$。

反向，$\log_2 x<H-w_N$ 的点占倒数权 $\Phi(z)+o(1)$，只占 $2^{H-w_N}$ 个或更少的格。这些格的 $\eta_1$ 总质量趋零，由 $\eta_1(I)/(\Delta\sqrt H)$ 在自身抽样下紧且 $2^{-w_N}\sqrt H\to0$。当 $z=+\infty$ 而 $H$ 可远大于 $N$，这一行可改用 $w_N=\lfloor H^{1/4}\rfloor$，低处质量仍趋一。两侧合并得 (66.17)。在 $z=-\infty$ 时由总变差零极限传递自身抽样质量比，再用 $A_N\to\kappa d_1$ 得到 (66.18)。

### 一个不读总质量的检验

举例固定 $H=\lfloor N/8\rfloor$，记 $m_3$ 为 $\chi_3$ 的中位数。取随机变量 $P_I/(\Delta\sqrt H)$ 在按 $P_I$ 抽格下的下中位数 $m_N$。由连续严格递增的分布函数，
$$
\lim_N m_N=\frac{2m_3}{d_1d^{3/2}},
 \qquad {\rm G001}\ \Longleftrightarrow\
              \liminf_N m_N\le \frac{2m_3}{d^{3/2}} .                \tag{66.20}
$$
末步用 V005。这里检验概率表的形状，所有权同乘常数不影响结果。仍须对实际逆层证明上界。把 (66.18) 中的 $U_I$ 直接当作 $P_I$ 会丢掉恰好要证明的因子。

### 直接计数大格子，只做下界

其实不必找中位数，或先计算整层倒数和。写 $C=2/d^{3/2}$，$s_H=\Delta\sqrt H$。固定任意 $a>0$，记
$$
\mathcal B_{N,H}(a)=\{I: U_I\ge a\kappa C s_H\}.
$$
在 (66.18) 的分辨率范围内有
$$
\boxed{\qquad
       s_H\#\mathcal B_{N,H}(a)\longrightarrow
            \frac{d_1}{C}\sqrt{\frac2\pi}e^{-a^2/2},\qquad
       \sum_{I\in\mathcal B_{N,H}(a)}P_I\longrightarrow
                          \Pr(\chi_3\ge a).\qquad}                    \tag{66.21}
$$
事实上左式等于按 $P_I$ 抽格后 $A_N s_H/U_I$ 乘相应指示的期望。截在正阈值后函数有界，极限在断点无原子，用
$\mathbb E[1_{\chi_3\ge a}/\chi_3]=\sqrt{2/\pi}\exp(-a^2/2)$ 即可。右式直接用 (66.18)。

这给出了一个具体的正向检验。取 $a=1,\ H=\lfloor N/8\rfloor$，只要沿某无界子列找出
$$
\ge\left(\frac1C\sqrt{2/(\pi e)}-o(1)\right)s_H^{-1}     \tag{66.22}
$$
个**不同**的格，每格找到若干真实 $N$ 步前驱，其倒数和至少为 $\kappa C s_H$，即得 G001。其他全部格和这些格内尚未找到的来源均可不计。刚好满足这些门槛的证据所列总倒数仅为 $\kappa\sqrt{2/(\pi e)}+o(1)$，约为 (52.11) 所需的 $48.4\%$。额外条件是分布在足够多的指定大小格中。若只求下界总量，不能反推出这样的分布。若 $a$ 随 $H$ 趋零，也不能从 (66.21) 直接断言全部非空格的数目。

**尚缺。** 此处既未证明 (66.22)，也未证明 (65.A2) 的单侧界。L250 对固定目标给足够多中央来源，但它的位置宽度固定，无法直接放进这里指数窄的格。格数的首项还含 $d_1$，仅知按质量抽到的格典型大小不能消掉这个未知数。下一步可先令 $H$ 增长极慢，试以可区分的逆枝族分别填充多个格，允许先固定阈值 $a$ 和误差再提高层数。

## 66.7 两条独立尝试

- [附录 F](R66_freq.md) L272–273。实边际给出下半连续版本，在正紧区间有本性正下界。由此 R65 的三幂网格入口概率有全支撑。保留 $1\le d'\le D,\ D\le(1/2-\epsilon)n$ 的深度，正负整数在 (66.F7) 的非负层都被排除。于是可以仅用对称核和实部观察正侧。若有反例则正比例的深度读数严格为负，仍缺 (66.F9) 的非负上极限。先合并所有深度再套用这个结论不合法。
- [附录 B](R66_tail.md) L274–275。给提前首入非三倍小正整数的逐日高斯代价，并在 (66.B11) 指定的范围去掉末段权截断。取 $L=\lfloor n/3\rfloor,\delta=\sqrt{\ln n/n}$，所有普通起点上的末段权均值趋于 $d_1$。若能证明它在一条无界子列上至少 $1-o(1)$，也可推出 G001。对更强偏置，提前到小处后的一段真实快速上升仍是独立障碍。

## 66.8 把 (66.22) 退回可逐批验证的逆枝

对任意固定 $a>0$，(66.22) 的格数常数可改为 $C^{-1}\sqrt{2/\pi}e^{-a^2/2}$，对应的总量门槛占比为 $a\sqrt{2/\pi}e^{-a^2/2}$。可以选较大的固定 $a$ 使此值很小，同时每个格的要求更高，相对格数误差也须更小。这个取舍本身不保证更容易证明。

下面把 L250 确切能接上的部分写出。固定 (64.B1) 的中央常数为 1，$\varepsilon=1/8$。对 $y\in R_t,\ 3\nmid y$，每个足够大的 $s=N-t$ 取全部 $|k-s/2|\le\sqrt s$，沿每个格的真实来源权至少为 $c/(y\sqrt s)$，这里的格暂指奇次。所得来源均在 $R_N$，其圆上相位为
$$
[\,t+2-\log_2 y+\xi\,]_\gamma,\qquad
             0\le\xi\le-\log_2(1-\varepsilon/y).
$$
因此若这个闭弧位于指定相位格 $I$ 内，该 $y$ 在 $I$ 至少提供 $c'/y$。同一层的不同 $y$ 完全无重。不同层也可混合，只须它们在 4 的逆树上互不为祖先，因每个最终来源到 4 有唯一有限路径。这样若每格有一族满足上述弧条件且 $\sum 1/y\ge a\kappa C s_H/c'$，即可逐格验证。这里允许先固定 $H$，选一批有限逆枝，然后令 $N$ 充分大，再令 $H\to\infty$。

**这一个直接拼接法的常数障碍。** 若取可用的小常数 $c'$，对 $a=1$ 这样做要求整批逆枝的倒数和至少约为 $0.484\,\kappa/c'$。在同一高层有 (52.11) 的上限 $\kappa+o(1)$。因此只用下调过的统一小常数（例如 $c'<0.4$）和单层是不可能凑齐这个证书的。该结论仅针对用小常数计入的保证量，真实后继可以多得多。重开须保留真实分枝的平均供给，或考察大的固定门槛下罕见的高质量格。

还可直接排除**任意单层、任意固定 $a>0$ 与任意固定 $0<c'<1$** 的上述充分条件。弧条件迫使 $\log_2 y\ge H-O(1)$。若 $t\to\infty$，由 (60.30) 的倒数权版本，落在 $H-O(1)$ 到 $H+t^{1/4}$ 的质量趋零，一致于区间中心；有界 $t$ 根本不够高。对更高部分，(66.17) 的证明给出按格的倒数和由 $\kappa d_1\eta_1(I)$ 支配，正部误差总和 $o(1)$。如果 $H/t$ 越过典型上限，按中心高度比抽子列，高处质量趋零即可。任意固定 $\epsilon'>0$，除 $o(1/s_H)$ 个格，误差至多 $\epsilon's_H$。将 (66.21) 的有界倒数测试应用于 $\eta_1$，再令 $\epsilon'\downarrow0$，合格的格数乘 $s_H$ 的上极限至多
$$
\frac{d_1}{C}\sqrt{2/\pi}\exp[-a^2/(2c'^2)] ,
$$
严格小于 (66.22) 的相应门槛。因而调高固定 $a$ 也不能挽救**在单层统一打折**的做法。要试高质量格，需有额外的实际供给估计，或真正不同的切分。

更一般地，不限切分层数。若同一格实际可得的总质量总比计入的保证量至少多固定比例 $\lambda-1>0$，则每个达标格都属于 $\mathcal B_{N,H}(\lambda a)$。直接由 (66.21) 把格数上限乘上严格小于 1 的因子 $\exp(-(\lambda^2-1)a^2/2)$。例如将 L250 可用的下界常数减半再计入这一批，任意无重混层都不行。因此 (66.22) 节省的是**可以不看的格**。在临界达标的一带，证明若统一留下固定比例的富余，便无法取到所需的格数首项。下一轮应优先试避免这个固定比例损失的平均式或直接攻 (66.F9)。
