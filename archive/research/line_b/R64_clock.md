# R64 附录 C　临界日的奇次下尾

**L251。** 沿用 [R64 主文开工与补查三](R64_sparse_cuts.md)，特别是临界时钟与移动日期的文献核对。数学输入为 [R21 的 P2100、P2104](../../reports/MATH_R21_joint_entrance_clock_clt_v1.md)、[R39.1](R39_R40_signed_short_preimages.md) 和 [R63.6](R63_short_residues.md)。最后从密度一回到 G001 时用 V005。本文为工作区推导，未作独立审查。

取快捷映射 $T(2x)=x,\ T(2x+1)=3x+2$，$q_n(x)$ 数前 $n$ 日的奇输入，遇到 1 后仍继续。令
$$
\gamma=\log_2 3,\qquad \theta=1-\gamma/2,\qquad
 s=\frac{\gamma}{2\theta^{3/2}}.
$$
$\Phi$ 表示标准正态分布函数。记 $d_C$ 为最终进入圈 $C$ 的自然密度，经典圈记作 $C_1$，密度为 $d_1$。$d_{\rm esc}$ 为逃逸的自然密度。每个圈的奇步率记为 $\alpha_C$，置
$$
\delta_C=1-\gamma\alpha_C,\qquad
 \delta_{C_1}=\theta,\qquad
 0<\delta_C\le\delta_*:=1-\frac{\gamma}{\log_2(10/3)}<\theta
 \quad(C\ne C_1).
$$
一个周期内所有奇输入 $v$ 的 $\log_2(3+1/v)$ 之和等于圈长。额外圈上 $v\ge3$，得到上述界。对起点 $x$ 写 $\delta(x)=\delta_C$ 若入圈，逃逸时置零。

## C.1 整条轨道的正部近似

令 $H\to\infty$ 可为实数。普通均匀抽取 $1\le x\le 2^H$，或 $2^{H-1}<x\le 2^H$ 的整数。记
$$
b=\min_{j\ge0}T^jx,\qquad
 \sigma=\min\{j:T^jx=b\},\qquad Z_H=(\sigma-H/\theta)/\sqrt H .
$$
全程最低点首次到达正是 R21 中 $E=B_\infty$ 的首达。取该文普通计数版本，换成比特单位，得
$$
(Z_H,b)\ \Longrightarrow\ (Z,b_\infty),\qquad
  Z\sim N(0,s^2),\quad Z\ \text{与}\ b_\infty\ \text{独立}.          \tag{64.C1}
$$
确实，R21 的 $K_c\ln2=1/\theta,\ V\ln2=s^2$，两种抽样都满足 $H-\log_2x=O_{\mathbb P}(1)$。落点在离散正整数上紧，去向完全由 $b$ 决定，故可用任意固定去向筛选 (64.C1)。各圈和逃逸在极限中分别有上述密度，先截有限 $b$ 再放开即可，无需交换无穷多个圈的逐圈极限。

**逐路估计。** 设 $D_n=n-H-\gamma q_n(x)$。存在仅依赖于 $b$ 的有限常数 $K(b)$，使
$$
\sup_{n\ge0}\left|(D_n)_+-\delta(x)(n-\sigma)_+\right|
                 \le K(b)+H-\log_2x=O_{\mathbb P}(1).               \tag{64.C2}
$$
事实上，记 $R_n=\sum_{i<n,\ T^ix\ {\rm odd}}\log_2(1+1/(3T^ix))$，精确地有
$$
D_n=\log_2x-H+R_n-\log_2 T^nx .
$$
首达 $b$ 以前不可能有重复，逃逸全程也没有重复。由 R39.1，这两段都有 $R_n\le C_0$，故 $D_n\le C_0$。在入圈情形，固定 $b$ 后有 $q_j(b)=\alpha_C j+O_b(1)$，因为从 $b$ 起只剩一段有限前缀和一个周期。于是对所有 $n\ge\sigma$ 同时有
$$
D_n=\delta_C(n-\sigma)+O_b(1)+\log_2x-H .
$$
取正部证明 (64.C2)。常数可随 $b$ 增大，右边的概率有界性只用 (64.C1)。

## C.2 临界窗内各日期共用一个时钟

对 $B\in\mathbb R$ 取 $N_B=\lfloor H/\theta+B\sqrt H\rfloor$。由 (64.C2)，
$$
\sup_{B:\,N_B\ge0}
 \left|\frac{(D_{N_B})_+}{\sqrt H}
         -\delta(x)(B-Z_H)_+\right|=O_{\mathbb P}(H^{-1/2}).         \tag{64.C3}
$$
例如固定任意多个 $B$，联合极限共享同一个正态量 $Z$ 和同一个独立的 $\delta$，后者取 $\delta_C$ 和 0 的权分别来自各圈与逃逸。取固定 $B$ 和 $a\ge0$，有
$$
\boxed{\displaystyle
 \Pr\{N_B-H-\gamma q_{N_B}(x)>a\sqrt H\}
       \longrightarrow \sum_C d_C\,
          \Phi\!\left(\frac{B-a/\delta_C}{s}\right).}              \tag{64.C4}
$$
$a>0$ 时直接由 (64.C3) 得出。$a=0$ 时右边为 $(1-d_{\rm esc})\Phi(B/s)$，须另证，因正部极限在 0 有原子。

固定 $\epsilon>0$。在 $\sigma-N_B\ge\epsilon\sqrt H$ 上，$T^{N_B}x$ 一致趋于无穷。否则它在某个有限集合中，而该集合各点到各自全程最低点的首达日期有有限上界，与余时矛盾。因此在这部分 $D_{N_B}\to-\infty$。在 $N_B-\sigma\ge\epsilon\sqrt H$ 上，先截有限多个 $b$。若逃逸，$T^{N_B-\sigma}b\to\infty$，故同样 $D_{N_B}\to-\infty$。若入圈，C.1 的末式给 $D_{N_B}\to+\infty$（先把 $H-\log_2x$ 截在固定大常数内）。去掉截断，再由 (64.C1) 令 $\epsilon\downarrow0$，得到 (64.C4) 的零门槛式，并得任意固定 $A$ 有 $\Pr(|D_{N_B}|\le A)\to0$。日期加减有界整数时结论不变。

## C.3 三类去向所需的日期

令 $r_H/\sqrt H\to+\infty$，允许 $r_H=o(H)$。只查一天
$N=\lfloor H/\theta+r_H\rfloor$，取 $\lambda=1-0.55\gamma$，有 $\delta_*<\lambda<\theta$。按下表预测，总误判比例趋零。
$$
\begin{array}{c|c}
  \text{判据，}\ D_N=N-H-\gamma q_N(x)&\text{预测}\\ \hline
  D_N>\lambda r_H&\text{经典圈}\\
  0<D_N\le\lambda r_H&\text{额外圈}\\
  D_N\le0&\text{逃逸}
 \end{array}                                                       \tag{64.C5}
$$
由 (64.C1)，$(N-\sigma)/r_H\to1$ 依概率成立。因此 (64.C2) 给 $(D_N)_+/r_H-\delta(x)\to0$ 依概率成立。每个固定圈有 $\delta_C>0$，按有限 $b$ 截断后统一判别即可。逃逸时用 C.2 的同一有限落点论证得 $\Pr(x\text{ 逃逸},\ D_N\ge0)\to0$。

对单独使用 $D_N\le0$ 预测逃逸的规则，日期若取固定 $B$ 的 $N_B$，它会将比例趋于
$$
(1-d_{\rm esc})[1-\Phi(B/s)]\ \ge\
                       d_1[1-\Phi(B/s)]>0
$$
的普通起点误判为逃逸。由 C.2 的分支论证，过早的误判来自 $\sigma>N_B$ 的入圈者。故此规则在任意固定倍标准差后仍有损失。此下界未涉及其他读取轨道的规则。

## C.4 临界的整数字数与公平二项下尾

令 $m$ 为正整数，$X_m=\lfloor 4^m/3^m\rfloor$，对任意固定 $u\ge0$ 记
$$
F_m(u)=\frac{1}{X_m}\#\{1\le x\le X_m:
                      2q_{2m}(x)-2m<-u\sqrt{2m}\}.
$$
用 $H=2\theta m,\ B=0,\ a=u\gamma/(2\sqrt\theta)$ 代入 (64.C4)，得到
$$
F(u):=\lim_{m\to\infty}F_m(u)
         = d_1\Phi(-u)+\sum_{C\ne C_1}d_C\Phi(-u\theta/\delta_C).
                                                                    \tag{64.C6}
$$
同式对 $2^H/2<x\le2^H$ 按该壳大小归一化成立。由于 $F$ 连续，$F_m$ 单调且 $F(u)\to0$ 当 $u\to\infty$，在 $u\ge0$ 上收敛一致。证明可先取一条足够远的尾界，再在有界段按 $F$ 的振幅作有限分割。

**排逃逸。** $F(0)=(1-d_{\rm esc})/2$。由 C.2，平票 $q_{2m}=m$ 的比例趋零，故
$$
\lim_m\frac{1}{X_m}\sum_{x=1}^{X_m}
                  {\rm sgn}(q_{2m}(x)-m)=d_{\rm esc}.              \tag{64.C7}
$$
即奇次过半的比例减去奇次不足一半的比例，极限恰是逃逸密度。额外圈不产生这项净差。

**同时排除额外圈。** 对任意一个固定 $u>0$，有双向界
$$
\boxed{\quad
  [\Phi(-u)-\Phi(-u\theta/\delta_*)]\,(1-d_1)
       \ \le\ \Phi(-u)-F(u)\ \le\ \Phi(-u)(1-d_1).\quad}            \tag{64.C8}
$$
左端方括号严格为正。逐项将额外圈的 $\delta_C$ 换成上界 $\delta_*$ 即得左不等式，右不等式只保留经典圈。由 V005，$d_1=1$ 等价于 G001。因而只须在某个无界子列证明
$$
F_m(u)\ \ge\
  2^{-2m}\sum_{0\le j<m-u\sqrt{m/2}}\binom{2m}{j}-o(1)              \tag{64.C9}
$$
便可推出 G001，反过来 G001 也推出 (64.C9)。例如可固定 $u=1$。比较项为全部 $2m$ 位公平奇偶字的下尾，中心极限定理给出其极限 $\Phi(-u)$。

**剩余缺口。** (64.C8) 已给 (64.C9) 相反方向的渐近界。普通源上限 $X_m$ 只相当于完整周期 $2^{2m}$ 的约 $3^{-m}$，短源中的奇次下尾尚无所需下界。R21 的高斯律只给真实最低点的到达日期，不能直接用于声称固定日 $2m$ 的奇次在该短区间内服从公平二项律。

## C.5 最低点前最后一段和临界日的另一半分布

**L251 续。** 仍取 C.1 的普通抽样。对任意确定的整数 $L=L(H)\to\infty$，有
$$
\boxed{\quad
 \max_{(\sigma-L)_+\le n\le\sigma}
     \left|q_\sigma-q_n-(\sigma-n)/2\right|
                    =O_{\mathbb P}(\sqrt L).\quad}                 \tag{64.C10}
$$
特别 $L=\lceil A\sqrt H\rceil$ 时为 $O_{\mathbb P}(H^{1/4})$，这里 $A>0$ 固定。证明只用 [R55 的 (55.16) 和 (55.21) 之前的分段估计](R55_boundary_mass.md)。

先在整层 $I_r=(2^{r-1},2^r]$ 取普通整数，以下估计一致于原层 $r$。记 $\rho_i=\min\{t:T^tx\le 2^i\}$，未到为无穷。固定大整数 $h\ge100$，取 $j=\min(r,2L+2)$。若 $j\le h$ 且 $L\ge h$，起点本已在有限集内。否则从 $i_0=j$ 起，依次取
$$
i_{\ell+1}=i_\ell-\min(\lfloor i_\ell/40\rfloor,i_\ell-h)
$$
直至到 $h$。每个段首的 $i_\ell\le j\beta^\ell$，其中 $\beta=79/80$。到 $I_i$ 的首降点一定在该层，因为单步至少保留原值的一半。

在段首层 $I_i$ 暂按均匀整数 $y$ 估计，取 $t_i=\lfloor i/2\rfloor$。头 $t_i$ 位奇偶字严格公平。二项最大值界给出
$$
\Pr_{I_i}\!\left(\max_{0\le t\le t_i}|q_t(y)-t/2|>u\right)
       \ll e^{-cu^2/i}.
$$
若 $t_i$ 步内未降到下一指定层，则 $T^{t_i}y>2^{i-\lfloor i/40\rfloor}$。由 $T^a y\ge 2^{-a}y$，前 $t_i$ 步的修正 $R_{t_i}=O(i2^{-i/2})$，故
$\gamma(q_{t_i}-t_i/2)>\theta t_i-\lfloor i/40\rfloor-O(i2^{-i/2})$。
右边对大 $i$ 至少为 $c'i$，超时的普通概率 $\ll e^{-ci}$。

将两个坏事件合并，对每个段首只从**原层** $I_r$ 用一次 (55.16)，取该式指数参数 $1/2$。原源实际首降到该层且落在坏集的概率
$\ll e^{-c u^2/i}+e^{-ci}$，常数可改变。设 $M\ge1$，第 $\ell$ 段取 $u_\ell=M\sqrt j\,\beta^{\ell/4}$。则 $u_\ell^2/i_\ell\ge M^2\beta^{-\ell/2}$。对各段求和，总费用 $\ll e^{-c'M^2}+2^{-c'h}$。另外未到 $I_j$ 的概率由 (55.21) 令偏差阈值趋于无穷，至多 $O(2^{-cj})$，若 $r=j$ 则为零。全程没有把后段当作条件独立的公平字。

在所余事件上已降至 $\le2^h$，从那里到全程最低点的余时至多 $B_h=\max_{1\le y\le2^h}\sigma(y)<\infty$。若 $r>j$，则 $\sigma-\rho_j\ge j-1-h\ge L$ 对 $L\ge h$ 成立。若 $r=j$，已有 $\rho_j=0$。所以要查的整段包含在 $[\rho_j,\sigma]$。任意起日截在某段内部时，该段中心化奇次数的差至多 $2u_\ell$。其后各段连加，最大误差至多 $2\sum_\ell u_\ell+B_h\ll M\sqrt L+B_h$。先按所需的失败概率固定 $h,M$，再令 $L\to\infty$，得到 (64.C10)。普通前缀和半幅窗至多由完整二分层加上截层组成，用包含它们的完整层的计数上界，归一化只损失绝对常数。

**同窗的日期。** 由 $\sigma-H-\gamma q_\sigma=O_{\mathbb P}(1)$ 和 (64.C10)，对固定 $A>0$ 一致有
$$
\max_{\substack{|n-H/\theta|\le A\sqrt H\\0\le n\le\sigma}}
 \left|\frac{q_n-n/2}{\sqrt H}-\frac{\theta}{\gamma}Z_H\right|
                   =O_{\mathbb P}(H^{-1/4}),                       \tag{64.C11}
$$
空集的最大值取零。这里先用 (64.C1) 截到 $|Z_H|$ 有界，再用 (64.C10)。

**单日的两半。** 回到 $H=2\theta m$。写
$$
U_m=\frac{2q_{2m}(x)-2m}{\sqrt{2m}},\qquad G_H=Z_H/s.
$$
$G_H$ 和去向联合趋向相互独立的标准正态 $G$ 与极限去向。下式各行的误差均指乘以对应事件指示后的概率误差。
$$
U_m=
 \begin{cases}
  G_H+O_{\mathbb P}(H^{-1/4}),&G_H\ge0,\\
  (\delta_C/\theta)G_H+O_{\mathbb P}(H^{-1/2}),&
                 G_H<0,\ x\text{ 入圈 }C,\\
  \displaystyle\frac{2\sqrt\theta}{\gamma\sqrt H}
         \log_2(T^{2m-\sigma}b)+O_{\mathbb P}(H^{-1/2}),&
                 G_H<0,\ x\text{ 逃逸}.
 \end{cases}                                                       \tag{64.C12}
$$
第一行来自 (64.C11)。后两行用 $U_m=-2\sqrt\theta D_{2m}/(\gamma\sqrt H)$，再分别用 C.1 的圈上等式和逃逸时 $R_{2m}=O(1)$。圈上误差允许直接合并所有圈，因为 $b$ 紧。

对每个固定 $u\ge0$，置 $p_m(u)=\Pr(x\text{ 逃逸},\, G_H<0,\, U_m>u)$。则
$$
\Pr(U_m>u)=\Phi(-u)+p_m(u)+o(1),\qquad
 0\le\limsup_m p_m(u)\le d_{\rm esc}\Phi(-u\theta/(\gamma-1)).
                                                                    \tag{64.C13}
$$
确实，最低点尚未到达的部分提供完整的正态右半边。已经到达且最终进圈者对固定正阈值没有贡献，零阈值用 C.2 的零附近估计。逃逸时令 $j=2m-\sigma>0$，则 $\log_2(T^jb)\le\log_2 b+(\gamma-1)j+C_0$，代入 (64.C12) 给 $U_m\le(\gamma-1)|G_H|/\theta+o_{\mathbb P}(1)$，由 (64.C1) 得上界。另由 C.2 得 $p_m(0)\to d_{\rm esc}/2$。未证明 $u>0$ 时逃逸项有极限。即使严格正的比例不小，归一化后的数值也可能集中到零附近。

**有界均值判据。** 取 $f(t)=\max(-1,\min(t,1))$。记 $\varphi$ 为标准正态密度，
$c_f=\int_{-\infty}^0 [f((\delta_*/\theta)t)-f(t)]\varphi(t)\,dt>0$，正性由 $(-1,0)$ 上严格为正得到。则
$$
c_f(1-d_1)\le\liminf_m\mathbb E f(U_m)
 \le\limsup_m\mathbb E f(U_m)\le1-d_1 .                            \tag{64.C14}
$$
由 (64.C12)，$G_H\ge0$ 或经典圈时 $f(U_m)-f(G_H)$ 的均值贡献趋零。其余事件上 $G_H<0$，且 $U_m\ge(\delta_*/\theta)G_H-o_{\mathbb P}(1)$，故由有界性、单调性和 (64.C1) 得下界。上界用差至多 2、该事件概率趋于 $(1-d_1)/2$。最后 $\mathbb E f(G_H)\to0$。因而只须在一个无界子列上给 $\mathbb E f(U_m)\le o(1)$ 即可推出 G001。此上界未证。

**均值可去掉截断。** 实际上有
$$
\boxed{\displaystyle
 \frac{1-\delta_*/\theta}{\sqrt{2\pi}}(1-d_1)
   \le \liminf_m\mathbb E U_m
   \le \limsup_m\mathbb E U_m
   \le \frac{1+(\gamma-1)/\theta}{\sqrt{2\pi}}(1-d_1).}              \tag{64.C15}
$$
所以 $X_m$ 个普通起点的平均奇次只须在某个无界子列上满足
$\mathbb E q_{2m}\le m+o(\sqrt m)$，即可推出 G001。

先证 $\Pr(|U_m|>t)\le C e^{-ct^2}$ 一致于 $t\ge0$。只需考虑充分大的 $H=2\theta m$ 和 $1\le t\le\sqrt{H/\theta}$，因为 $|U_m|\le\sqrt{2m}$。取小的绝对常数 $\epsilon>0$，令 $h=\lfloor\epsilon t\sqrt H\rfloor$。可使 $1\le h\le H/4$，删去 $x\le2^{H-h}$ 的概率 $O(2^{-h})$。对其余整数按整层 $I_r$ 支配，此时 $H-h<r\le H+1$。给 $\rho=\rho_h$ 用 (55.21)，其中层差 $D=r-h>0$，偏差阈值取 $h$。除去
$$
O\!\left(e^{-ch^2/r}+2^{-ch}\right)=O(e^{-c't^2})
$$
的比例，有 $|\rho-D/\theta|\le h$，因而 $|\rho-2m|\le(1+2/\theta)h$。常数可依赖固定的 $\epsilon$。整层的误差按层大小加权，截层用所在的整层上界。首降路简单且 $T^\rho x\in I_h$，故
$$
|\gamma(q_\rho-\rho/2)|
 =|\log_2 T^\rho x-\log_2 x+\theta\rho-R_\rho|
 \le1+\theta h+C_0 .
$$
每步中心化奇次数只变 $1/2$，于是 $|U_m|\le C_1(h+1)/\sqrt H$，其中 $C_1$ 与 $\epsilon$ 无关。预先取得 $\epsilon$ 足够小便有右边不超过 $t$。这证明尾界和 $U_m$ 的一致可积性。

在 (64.C14) 的证明中先把 $f$ 换成截到 $[-R,R]$ 的恒等函数。差的下界仍由负半轴的 $(\delta_*/\theta)G_H$ 给出，上界由 (64.C13) 证明中的 $(\gamma-1)|G_H|/\theta$ 给出。固定 $R$ 先用 (64.C1)、(64.C12) 取极限，再用刚证的尾界放开 $U_m$ 的截断，对极限正态变量也放开截断。由于 $\int_{-\infty}^0|t|\varphi(t)\,dt=1/\sqrt{2\pi}$，即得 (64.C15)。此做法不要求真实最低点时钟 $Z_H$ 的矩收敛。
