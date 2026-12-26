# R66　按最低点相位抽样，落入的格子通常有多重？

**A local mass law and an entropy correction for the Collatz minimum phase**

**Abstract.** Partition the circle of minimum phases into $2^H$ equal arcs. Sample a phase from its limiting law and observe the mass of its own arc. The draft obtains a scaled chi distribution with three degrees of freedom and the constant term in the entropy expansion. A further argument relates these quantities to finite inverse layers rooted at 4. Its application to the Collatz conjecture still needs a sharp lower bound on the number of heavy arcs.

**Keywords**　Collatz map, minimum phase, local mass, entropy, coalescence, inverse trees

[成果目录](README.md) · [仓库首页](../README.md) · [完整原稿 §§66.1–6、§66.8，L267–271，2026-12-24](../archive/research/line_b/R66_positive_parity.md)

**工作证明，待独立复核。** 核心是一个具体的概率分布。证明最需要检查的地方，是如何从两条真实整数路径的联合估计得到多个候选日期同时成立的概率。下文给出这条推理的主干，并区分极限分布、有限逆层与经典猜想三个问题。

## 1　怎样抽一个格子

对正整数，$T(x)$ 在偶数时取 $x/2$，在奇数时取 $(3x+1)/2$。设

$$
b(x)=\min_{t\ge0}T^tx,\qquad
\sigma(x)=\min\{t\ge0:T^tx=b(x)\},\qquad
\gamma=\log_2 3,\qquad d=2-\gamma,\qquad\theta=d/2.
$$

即使一条轨道趋向无穷，它仍有首次取得的全程最低值。在周长 $\gamma$ 的圆上，定义相位

$$
\psi(x)=[\sigma(x)-\log_2 x]_\gamma .
$$

方括号表示取模到 $[0,\gamma)$。例如 7 首次在第 11 步到 1，14 在第 12 步到 1，二者相位相同。把轨道中各步的倍率相乘，可得原式 (66.1)

$$
\psi(x)=\left[\sum_{\substack{0\le i<\sigma(x)\\ T^ix\ {\rm odd}}}
\log_2\left(1+\frac1{3T^ix}\right)-\log_2 b(x)\right]_\gamma .
$$

从 $1,\ldots,M$ 等概率选取 $x$，先让 $M\to\infty$，由原稿 §66.2 得相位极限概率律 $\eta$。随后才让分辨率 $H\to\infty$。对整数 $H\ge1$，把圆分成 $2^H$ 个左闭右开等长格，格长 $\Delta=\gamma2^{-H}$，原点可随 $H$ 改变。记 $I_H(u)$ 为包含 $u$ 的格。

抽样时先取 $\psi\sim\eta$，再读出 $I_H(\psi)$。任一格被抽到的概率正是它自己的质量。若两个格分别占 90% 和 10%，观察到前一格的概率就是 90%。等概率抽格问的是另一个问题。

## 2　局部质量律和熵

令 $\chi_3=(Z_1^2+Z_2^2+Z_3^2)^{1/2}$，其中 $Z_i$ 独立且服从标准正态分布。用自然对数记离散熵 $\mathcal H$。

**L269，原式 (66.2)–(66.3)。** 在上述抽样下，

$$
\frac{\eta(I_H(\psi))}{\Delta\sqrt H}
\ \Longrightarrow\ \frac{2}{d^{3/2}}\chi_3 ,
$$

$$
\mathcal H(I_H(\psi))
=H\ln2-\tfrac12\ln H-\ln(2\gamma/d^{3/2})
-\mathbb E\ln\chi_3+o(1).
$$

第一个式子是依分布收敛。第二个式子还要额外控制对数尾部，不能只对前式直接取期望。

**L270，原式 (66.4)。** 设 $L_r(x)$ 为首次抵达全程最低值的那一步及其前 $r$ 步的状态列表，不足处标为缺项。在相位与这些标记的联合极限律下，对每个非负整数列 $r_H=o(H)$，存在仅依赖格号的预测 $\widehat L_H$，使

$$
\Pr\{\widehat L_H(I_H(\psi))\ne L_{r_H}\}=o(1).
$$

这是对所抽样本的错误概率陈述。它没有给出任意指定整数轨道的有效判定程序。

## 3　如何把极限概率换成可比较的真实起点

**第一步，控制相位误差。** 在首次进入 $\le 2^z$ 前，(66.1) 中的修正和除去 $O_A(z^{-A})$ 的例外后至多 $Cz2^{-z}$。原稿用 [R55 (55.16)、(55.21)](../archive/research/line_b/R55_boundary_mass.md) 将各二进高度层的下降估计传回起点，再把 $O(j2^{-j})$ 对 $j>z$ 求和。首次落点在固定 $z$ 下有极限律，后程由落点决定。先固定 $z$ 再放大它，得到 $\eta$ 及各固定长度末段的联合极限。

**第二步，得到比格长更精细的近似。** 取

$$
v=H+\lceil H^{1/3}\rceil,\quad Y=2^v,\quad
z=H+\lfloor H^{1/3}/2\rfloor,\quad \kappa=\tfrac12\ln(4/3).
$$

在 $[Y/2,3Y/2)$ 抽实数 $x$，密度为 $W_Y(x)/\kappa$，其中

$$
W_Y(x)=
\begin{cases}
(2x-Y)/(4x^2),&Y/2\le x\le Y,\\
(3Y-2x)/(4x^2),&Y<x<3Y/2.
\end{cases}
$$

写 $u=\log_2(x/(Y/2))$，它在圆上的密度为 $w(u)=x\ln2\,W_Y(x)/\kappa$。令

$$
s(u)=\sigma(\lfloor x\rfloor),\quad
F(u)=[s(u)-(v-1)-u]_\gamma,\quad B_r(u)=L_r(\lfloor x\rfloor).
$$

[R55 (55.1)](../archive/research/line_b/R55_boundary_mass.md) 使有限源与极限源可以共用首次落点，除去小概率例外后相位误差仅 $O(z2^{-z})$。要传到格号，还得排除格边。由原式 (66.5)，对 $1\le h\le H^{1/4}$，除概率 $O(e^{-ch})$ 外，$s(u)$ 只有 $O(2^hh\sqrt H)$ 个可能值。固定日期时 $F$ 是反向等距映射。取 $h=\lfloor H^{1/4}\rfloor$，把格边小邻域的长度乘格数及日期数，仍比 $H$ 的任意负幂小。于是得到 (66.6)，对 $r=o(H)$ 有

$$
\|\mathcal L(I_H(\psi),L_r)-\mathcal L(I_H(F(u)),B_r(u))\|_1
\ll_A H^{-A}.
$$

这一速度允许在 $2^H$ 个格上同时比较，并在最后传递熵。

## 4　最关键的输入是两条路径的联合日期

记 $u_l=[u+l]_\gamma$，对整数 $l$ 定义

$$
D_l=s(u)-s(u_l)+l,\qquad
C_l=\{D_l=0,\ B_r(u)=B_r(u_l)\},\qquad
\beta=\frac{d^{3/2}}{2\gamma}.
$$

先令 $u$ 在圆上均匀。对 $0\le l=O(\sqrt H)$ 且 $l/\sqrt H\to t$，原稿 §66.3 的 (66.7)–(66.8) 给出

$$
\Pr(C_l)\to S(t)=2\Phi(-\beta t),\qquad
\Pr(D_l<0)\to0,\qquad
\sup_{a\in\mathbb Z}\Pr(D_l=a,\ C_l^c)\to0.
$$

$\Phi$ 和 $\varphi$ 分别表示标准正态分布函数和密度。未合流部分的 $\beta D_l/\sqrt H$ 收敛到正半轴上的次概率密度 $\varphi(y-\beta t)-\varphi(y+\beta t)$。该估计还适用于分段数受限、有统一连续模的有界分段连续权，极限乘以权的积分。

**从哪里得到这个输入？** [R58 §§58.4–7](../archive/research/line_b/R58_interval_energy.md) 是最长的依赖。核读时应特别区分以下三步。

1. **携带日期和整段标记。** 把两起点放到相邻高度层的共同日期上，在高处已合流且还没进入最低点前 $r$ 步时，两路调整后的日期与标记完全相同。用 (58.21) 的格端替代事件控制整对标记的错误概率。这里利用的是实际合流，单独知道某个二值标签失配率不足以推得这个结果。
2. **先条件化，再比较两路。** 对层差 $q$ 与下层高度参数 $m$，固定 $c_*>0$ 且 $c_*m\le q\le m/40$。若两指标相距介于 $K\sqrt q$ 与 $m^{2/3}$ 之间，(66.9) 将两指标的变化替换为两个独立 $N(0,q/2)$ 的整数部分，整对标记的分布误差至多 $CK^{-6}+o_{K,c_*}(1)$。下层仍由同一个起点参数驱动。为此取网格参数 $R=\lceil K^6\rceil$，(58.21) 的融合误差为 $O(1/R)+o_K(1)$，再用 (58.14) 对条件格对支付 $O(R^4K^{-60})$。费用按网格对计，不乘以标记的可能数。
3. **吸收边界。** 两个独立增量的差方差为 $q$。将层高分成许多段，间距首次接近零时用 (66.10) 的近点合流界停止。未停路径的最终日期误差用 [R64 (64.C1)](../archive/research/line_b/R64_clock.md) 控制。原稿按顺序让初始层高、分段数趋于无穷，再让停止间距和保留末层的比例趋零。布朗运动反射原理给出上面的密度差。把真实起点比 $2^l3^p$ 换回指标差时，$p=-l/\gamma+O(1)$，对应的指标间距为 $dl/(2\gamma)+O(1)$，初始层高约 $H/d$，所以标准化间距恰为 $\beta l/\sqrt H$。

## 5　为何会出现三个正态变量的长度

令 $p_I=\Pr_w(F(u)\in I)$，下标 $w$ 表示用第 3 节密度抽样。若另一相位与 $F(u)$ 同格，且日期差为 $l$，它的起点参数必须在 $u_l$ 附近一个长 $\Delta$ 的小弧内。小弧中取整后的起点差至多 $O(Y\Delta)$，按 [R58 (58.1)](../archive/research/line_b/R58_interval_energy.md) 的平移合流界平均后，替换为中心参数的错误概率为 $O(\sqrt{\ln(2+Y\Delta)/H})=O(H^{-1/3})$，即 (66.11)。

先只看 $|l|\le A\sqrt H$。这部分同格质量除以 $\Delta\sqrt H$ 后，由 (66.12) 等于

$$
Z_{H,A}(u)=\frac1{\sqrt H}\sum_{|l|\le A\sqrt H}
w(u_l)\,\mathbf1_{\{s(u_l)=s(u)+l\}}
$$

加一个趋零的 $L^1$ 误差。由 (64.C1) 的日期紧性，先令 $H\to\infty$ 再放大 $A$，远日期贡献占抽中格的相对质量依概率趋零。这里没有使用未截断高阶矩的尾界。

**只需最左和最右两个日期。** 展开上式的第 $k$ 矩，把 $l_1,\ldots,l_k,0$ 排序。第 4 节的 $\Pr(D_l<0)\to0$ 保证，固定个数的调整日期 $s(u_l)-l$ 以高概率按序排列。于是全部相等只需最左和最右相等。令其指标分别为 $a,b$，交集的加权积分由 (66.13) 给出

$$
S((b-a)/\sqrt H)\int_0^\gamma w(u)\prod_{j=1}^k w(u_{l_j})\,du+o_{A,k}(1).
$$

这一步避免假设多条真实轨道同时具有联合布朗极限。利用 $1/\gamma$ 无理，整数平移在圆上等分布，对矩形分块求和后，极限矩为

$$
\gamma^{-k}\int_{[-A,A]^k}
S\bigl(\max(0,t_1,\ldots,t_k)-\min(0,t_1,\ldots,t_k)\bigr)\,d\mathbf t .
$$

取非负随机变量 $L,R$，使 $\Pr(L>a,R>b)=S(a+b)$，$a,b\ge0$。其联合密度为 $S''(a+b)$。上式正是 $(\min(A,L)+\min(A,R))/\gamma$ 的第 $k$ 矩。固定 $A$ 时有界，矩决定分布。放开 $A$，$L+R$ 的密度为

$$
sS''(s)=2\beta^3s^2\varphi(\beta s),\qquad s>0 .
$$

这就是 $\chi_3/\beta$ 的密度。再除以 $\gamma$ 给出 $2\chi_3/d^{3/2}$。

**从质量到熵。** 令 $Z=p_{I_H(F)}/(\Delta\sqrt H)$。原式 (66.14) 用候选日期数控制大值，(66.15) 用连续 $N$ 个单步平移成功的概率控制小值，分别给出

$$
\Pr(Z>K)\ll e^{-ch}+h2^h/K,\qquad
\Pr(Z<c_1 N/\sqrt H)\ll N/\sqrt H+H^{-1/3}
$$

其中 $1\le h\le H^{1/4}$，$1\le N\le\sqrt H$，$c_1>0$ 固定。小值端再用按格数得到的 $\Pr(Z<t)\le\gamma t\sqrt H$。这些界使 $\ln Z$ 一致可积。将 $\mathcal H=-\mathbb E\ln p_{I_H(F)}$ 展开，再用 (66.6) 的耦合误差乘 $H\ln2$ 及相应二元误差熵，得到 (66.3)。

对同格却末段不同的概率，(66.7) 在 $D_l=0,\ C_l^c$ 上的界使截断窗内的异标记质量为 $o(\Delta\sqrt H)$ 的平均量。极限质量律在零点没有原子，故同格内再抽一次的失配率趋零。每格取最常见标记，错误率至多是该失配率，给出 (66.4)。

## 6　有限逆层怎样接到经典猜想

这一节使用 **L271 的附加论证**。记 $d_1$ 为最终到 1 的起点的自然密度，$\eta_1$ 为条件 $b=1$ 下的相位律。这里需要 $d_1>0$，原稿采用下文的外部输入 V005。取根 4 的第 $N$ 层

$$
R_N=\{x:T^Nx=4\},\qquad
A_N=\sum_{x\in R_N}\frac1x,\qquad
U_I=\sum_{\substack{x\in R_N\\ {[N+2-\log_2 x]_\gamma\in I}}}\frac1x,\qquad P_I=U_I/A_N.
$$

4 此后不再回到 4，故这些起点首次到 1 恰在 $N+2$ 日。若 $N,H\to\infty$ 且 $(H-\theta N)/((\gamma/2)\sqrt N)\to z$，原式 (66.17) 给 $\tfrac12\sum_I|P_I-\eta_1(I)|\to\Phi(z)$，允许 $z=\pm\infty$。

为得到这一式，原稿先在第 4 节保留 $b=1$ 的标记，再用 [R60 (60.18)、(60.30)](../archive/research/line_b/R60_empty_blocks.md) 比较真实祖先权与倒数权。$\log_2 x>H+N^{1/4}$ 的高处来源可精细分格，$\log_2 x<H-N^{1/4}$ 的低处来源只能占极少数格。两部分的权由对数高度的正态极限划分。详见 §66.6，尤其两种权的转换。

取 $H=\lfloor N/8\rfloor$ 即有 $z=-\infty$。置 $C=2/d^{3/2}$、$s_H=\Delta\sqrt H$，按 $P_I$ 抽格，原式 (66.18) 给

$$
P_I/s_H\Rightarrow C\chi_3/d_1,\qquad
U_I/s_H\Rightarrow \kappa C\chi_3.
$$

第二式消去了未知的 $d_1$，原因在于 [R52 (52.11)](../archive/research/line_b/R52_fork_survival.md) 给出 $A_N\to\kappa d_1$。但**达到固定门槛的格数**仍含有 $d_1$。对每个固定 $a>0$，将 $A_Ns_H/U_I$ 乘上门槛指示，再按 $P_I$ 取期望，原式 (66.21) 得

$$
s_H\#\{I:U_I\ge a\kappa C s_H\}
\longrightarrow \frac{d_1}{C}\sqrt{2/\pi}\,e^{-a^2/2}.
$$

这给出了具体的未证下界。取 $a=1$，若能沿一条无界子列在至少

$$
\left(\frac1C\sqrt{\frac{2}{\pi e}}-o(1)\right)s_H^{-1}
$$

个**不同格**内，各自找到真实 $N$ 步前驱，倒数和至少 $\kappa C s_H$，就有 $d_1=1$。再用外部输入 [V005 及项目核验范围](../archive/reports/T003_audit_v2.md)，每个与 3 互素的固定目标都有正下自然密度的前驱。任何反例的轨道上都能选取这样的目标，其前驱也都是反例，与 $d_1=1$ 矛盾。

**缺口在 (66.22) 的格数下界。** 只知总倒数和或典型格的重量都不能证明它。§66.8 还说明，若每格只计入真实供给的固定折扣 $1/\lambda<1$，达标格实际要满足更高门槛 $\lambda a$，可用格数的首项会被乘上 $e^{-(\lambda^2-1)a^2/2}<1$。因此统一少计一个固定比例会错过所需常数。

## 7　有限复算和已知先例

在仓库根目录运行

```text
python check.py r66
```

[脚本](../archive/code/exact/r66_positive_parity.py) 用前 900 个整数核对 157,237 对同格起点的相位关系，再从 4 逆推第 16、24、32、40、48 层，用整幂比较格界并控制倒数权的舍入误差。[原始记录](../archive/runs/R66_positive_parity.md) 中，第 48 层有 1,185,305 个点，64 格里只有 11 格有点。缩放中位数约为 2.99，最后一行约 11.51 是以 $d_1=1$ 为条件的渐近参照值。尚无足以用这些小层估计 $d_1$ 的收敛速度。

[Weaver #175](https://rstation.ai/problems/collatz/papers/175) 已研究相位的奇异连续性和维数。[Plasma AI 的逆路径恢复章节](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/p02_two_starts/decoding_first_visits.tex) 与通过相位恢复路径有关。这里优先核查的候选增量是按质量抽格的具体极限律、熵的半对数修正及常数。证明依赖较长，尤其应复查 (58.14)、(58.21) 到 (66.9) 的条件比较，以及 (66.13) 将多个日期化为极端两点的步骤。有限脚本没有核验这些极限论证。
