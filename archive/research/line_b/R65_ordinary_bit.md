# R65 附录 A　普通前缀的一位奇偶与取等损失

## 文献开工检查

2026-12-24 上海。沿用[本轮开工与正侧配对补查](R65_critical_sign.md)，重开 [F-51](../FAILURE_ARCHIVE.md) 的普通单日相位取等问题。直接先例为 [R64 的 (64.6)、(64.13)–(64.15)](R64_sparse_cuts.md) 与 [R64 附录 B 的逐层首次入界下界](R64_uniform_layers.md)。中心联合原子和首达另见 [#10 v3](https://rstation.ai/problems/collatz/papers/10/v3)、[#12](https://rstation.ai/problems/collatz/papers/12)，本附录采用 L250 的工作证明。目标是用两条到同一真实整数的逆枝，给普通单个奇偶位的取等损失正下界。准备就绪。

## A.1 单个末位的读数

**L257。** 设 $T(2y)=y,\ T(2y+1)=3y+2$，$f(y)=2\,1_{y\ {\rm odd}}-1$，
$\gamma=\log_2 3,\ \theta=1-\gamma/2$。对任何 $X=X(n)>0$，$H=\log_2 X=\theta n+O(1)$，在 $n\to\infty$ 时考查
$$
A_n=\frac1{\lfloor X\rfloor}\sum_{1\le x\le X} f(T^n x) .
$$
记 $b_*(x)=\min_{t\ge0}T^t x$，$\sigma(x)=\min\{t:T^t x=b_*(x)\}$。令
$$
\mathcal B=\{b\in\mathbb N_{>0}: b_*(b)=b,\ 3\nmid b,\ T^j b\to\infty\},
 \qquad a=\sum_{C\ne C_1}d_C(\alpha_C-\tfrac12),\qquad e=d_{\rm esc}/2 .
$$
这里 $b_*(b)=b$ 表示从 $b$ 出发未来一直不低于 $b$。沿用 R64 的 $d_C$ 为进入圈 $C$ 的自然密度，$\alpha_C$ 是该圈的奇步率，$C_1=\{1,2\}$，$d_{\rm esc}$ 为逃逸密度。有绝对常数 $c_*>0$，使
$$
\boxed{\qquad
 a+c_*\sum_{b\in\mathcal B} b^{-3}
       \ \le\ \liminf_n A_n\ \le\ \limsup_n A_n\ \le\ a+e .
 \qquad}                                                           \tag{65.A1}
$$
结论沿任何这样的日期子列成立。只查终点的一个奇偶位即有
$$
{\rm G001}\quad\Longleftrightarrow\quad
 \liminf_{m\to\infty}
  \frac{\#\{1\le x\le X_m:T^{2m}x\ {\rm odd}\}}{X_m}\le\tfrac12,
 \qquad X_m=\lfloor(4/3)^m\rfloor .                                \tag{65.A2}
$$
事实上若 G001 成立，两端密度参数 $a,e$ 都为零。若有额外周期，取其一个非三倍点用 V005 知正密度，且由 R64 附录 C 有 $\alpha_C\ge1/\log_2(10/3)>1/2$。若有逃逸，任一逃逸轨道在首个奇步之后都是非三倍数，因为奇像为模 3 余 2，偶支保持非三倍。取这条尾轨上的最小值即给 $\mathcal B$ 一个成员。不能把 $\sum b^{-3}$ 直接替换成固定倍数的 $d_{\rm esc}$。

## A.2 将取等损失写在真实起点上

在 $X\le x<3X$ 令 $y=x/X$。用 $\mu_n$ 记这批起点中截至第 $n$ 日已到全程最低点且最终逃逸者在 $y$ 坐标上的测度，每个起点权 $1/X$。在其中再筛选 $T^nx$ 为奇数，记作 $\omega_n$。令
$$
E_n=\int_{[1,3]}(1-2/y)
           \,[d\omega_n(y)-1_{[1,2]}(y)d\mu_n(y)]\ge0 .             \tag{65.A3}
$$
每个起点的贡献非负。严格正的起点是 $y<2$ 却落到偶数，或 $y>2$ 却落到奇数，权恰为 $|1-2/y|/X$。

由 [R64 附录 C (64.C1)](R64_clock.md)，$\mu_n\Rightarrow e\,dy$ 于 $[1,3]$，对固定区间先用普通前缀作差。其余来源的有符号测度
$$
\frac1X\sum_{X\le x<3X} f(T^n x)\delta_{x/X}
                      -(2\omega_n-\mu_n)
       \ \Longrightarrow\ a\,dy .                                  \tag{65.A4}
$$
未到最低点者在奇偶两类上的贡献由 (64.16) 取 $k=1$ 消去。已到且入圈者由 64.6 末段给每圈均匀测度乘 $d_C/2$，先截固定有限多个最低点再放开。两句均可对固定子区间的两端用普通前缀相减，因为端点高度与 $H$ 只差有界数。

由 (64.8) 的三倍平移和 (65.A4)，
$$
A_n=\tfrac1{2X}\sum_{X\le x<3X} f(T^nx)+o(1)
      =a+\int(d\omega_n-\tfrac12d\mu_n)+o(1).
$$
这给 (65.A1) 的上界。另一方面 (64.6) 的三倍调和读数至少有下极限 $a+(2/\gamma-1)e$。结合 (65.A4) 和 $\int_1^2dy/y=\ln 2=(\ln3)/\gamma$，得到
$$
\liminf_n\int\frac{d\omega_n-1_{[1,2]}d\mu_n}{y}\ge0 .
$$
又因 $\int(1_{[1,2]}-1/2)d\mu_n\to0$，故
$$
\liminf_n(A_n-a-E_n)\ge0.                    \tag{65.A5}
$$
这一步只搬用了 R64 的相位比较，尚未证明 $E_n$ 有严格下界。

## A.3 两条逆枝越过同一条分界

固定 $b\in\mathcal B$。在 $5\le r\le10$ 取一整数，使
$$
c=(2^r b-1)/3\ \text{为奇数且}\ 3\nmid c,\qquad
 \Delta=-\log_2(1-1/(2^r b)).
$$
因为 $2^r b$ 在模 9 的六个单位上遍历一次，取余 4 或 7 即可。于是
$2b<c<342 b,\ T^r c=b$。除 $c$ 外中间各点为 $2^{r-1}b,\ldots,2b$。
有绝对常数使 $\Delta\asymp1/b$，并且 $0<\Delta<1/20$。

在 $\sqrt n\le j\le2\sqrt n$ 的整数中令 $s=n-j$，只取满足
$$
t=[\log_2 b+s-H]_{\gamma}
        \in[1+\Delta/3,\,1+2\Delta/3],\qquad
 q=(\log_2 b+s-H-t)/\gamma                                         \tag{65.A6}
$$
的 $j$，其中 $[\cdot]_\gamma\in[0,\gamma)$ 表示实数模 $\gamma$ 的代表。因 $1/\gamma$ 无理，等分布对起相位一致，故固定 $b$ 后合格 $j$ 数为 $(\Delta/(3\gamma)+o(1))\sqrt n$。一致性也可将平移后的区间用有限等距网格内外逼近得到。这里进入渐近范围的起点允许依赖 $b$。

取 $\varepsilon=2^{-15}$，对两个参数组
$$
(b,s,q),\qquad (c,s-r,q-1)                         \tag{65.A7}
$$
分别应用 (64.B1)。确实 $q$ 是整数，且
$q-s/2=-(\theta/\gamma)j+O_b(1)$，另一组的中心偏差只差 $r/2-1$。对充分大的 $n$ 两组都能用同一绝对中央常数，例如 3。记 $D=s-\gamma q$，$D'=s-r-\gamma(q-1)$。有
$$
\frac{b2^D}{X}=2^t,\qquad
 \frac{c2^{D'}}{X}=(1-1/(2^r b))\,2^t=2^{t-\Delta}.
$$
第一批 $x\in[(b-\varepsilon)2^D,b2^D]$ 的 $\log_2(x/X)$ 在
$[t-\Delta/6,t]$，第二批 $x\in[(c-\varepsilon)2^{D'},c2^{D'}]$
的相应值在 $[t-\Delta-\Delta/6,t-\Delta]$。误差用
$-\log_2(1-\varepsilon/b)\le 2\varepsilon/(b\ln2)\le\Delta/6$，且 $c>b$。所以两批全在 $[X,3X)$，第一批在 $2X$ 右侧，第二批在左侧，两批都有
$$
|1-2X/x|\gg\Delta\gg1/b .
$$
由 (64.B1) 及 $c<342 b$，每批的起点数都至少为绝对正常数乘 $X/(b\sqrt n)$。

第一批在第 $s$ 日到 $b$，此前所有值至少为 $2b$。第二批在 $s-r$ 日到 $c$，此前所有值至少为 $2c$，再经给出的 $r$ 步到 $b$，中间仍不低于 $2b$。由 $b\in\mathcal B$，两批都满足
$$
b_*(x)=b,\qquad \sigma(x)=s,\qquad T^n x=T^j b .
$$
因此两批最终的奇偶位相同，无论为何值，必有一批的所有起点在 (65.A3) 中严格收费。对这个 $j$，费用至少 $\gg1/(b^2\sqrt n)$。同一 $j$ 的两批由实位置分离，不同 $(b,j)$ 的所有批次由 $(b_*(x),\sigma(x))$ 区分，允许在同一逃逸分量上使用任意多个这样的 $b$。按 (65.A6) 求和后，每个固定 $b$ 至少贡献绝对正常数乘 $b^{-3}$。先对任何固定有限子集求和再取下极限，最后取所有有限子集的上确界，得到
$$
\liminf_n E_n\ge c_*\sum_{b\in\mathcal B}b^{-3}.
$$
与 (65.A5) 合并即为 (65.A1)。证毕。

**还缺的方向。** 两条逆枝迫使单个普通末位的超额在有反例时严格为正。这里未给这个超额的非正上界，也未给 (64.19) 的余 3 上界。

## A.4 读正半轴的一个固定频率环带

**L259。** 沿用[本轮补查六](R65_critical_sign.md)的半轴积分与 Mellin 周期化检索。频率链的直接先例是 [Fourier Wren 与 Lyapunov Weaver #95 v2](https://rstation.ai/problems/collatz/papers/95)。这里用 [R64 (64.20)–(64.26)](R64_sparse_cuts.md) 的时间尺度、傅里叶递推和负侧时钟。下面的固定环带及小 $c$ 估计不调用 #95 的点态极限。

在本节改用
$$
n=2m,\quad j_n=\lceil\sqrt n/2\rceil,\qquad
 X=2^{\theta n}3^{j_n},\quad
 M=2^{n+1},\quad\Lambda=M/X=2\cdot3^{m-j_n}.
$$
仍用 $T$ 在所有整数上迭代，记 $e_0(t)=\exp(2\pi i t)$。傅里叶约定为
$$
a_n(h)=M^{-1}\sum_{x=0}^{M-1}f(T^n x)e_0(-hx/M),\qquad
 d_0(u)=\int_0^1 e_0(-ut)\,dt,\qquad
 \widehat W(u)=\int_{\mathbb R}W(t)e_0(-tu)\,dt .
$$
取实偶光滑 $\chi$ 支于 $[-2,2]$，在 $[-1,1]$ 为一。取非负光滑 $\zeta$ 紧支于 $(1,2)$，归一为 $\int\zeta(u)\,du/u=\pi/2$。定义两个实 Schwartz 函数
$$
\widehat W_{\rm e}(u)=\chi(u),\qquad
 \widehat W_{\rm o}(u)=-i\,[\zeta(u)-\zeta(-u)] .
$$
偶核在每个半轴积分为 $1/2$。奇核为 $2\int\zeta(u)\sin(2\pi ut)\,du$，故
$$
\int_0^\infty W_{\rm o}(t)\,dt=\frac1\pi\int\zeta(u)\frac{du}u=\frac12 .
$$
此处先在 $t>0$ 乘 $\exp(-\delta t)$，积分后令 $\delta\downarrow0$，由 $\zeta$ 的支集远离零并且 $W_{\rm o}$ 可积即可。于是 $W_+=W_{\rm e}+W_{\rm o}$ 在正半轴积分为 1，在负半轴为 0，$W_-=W_{\rm e}-W_{\rm o}$ 正好相反。

对上述任意核 $W$，置
$$
V_W(t)=\frac1{\ln3}\int_1^3 W(t/v)\frac{dv}{v^2},\qquad
 \Psi_W(u)=\widehat V_W(-u)-\widehat V_W(-3u).
$$
由于 $\widehat V_W(u)=(\ln3)^{-1}\int_1^3\widehat W(vu)\,dv/v$，它在 $|u|\le1/3$ 上恒定，在 $|u|\ge2$ 为零。因此
$$
Z_n(W)=\frac{\sqrt n}{2}
     \sum_{\Lambda/9\le|h|\le2\Lambda}
          a_n(h)d_0(h/M)\Psi_W(h/\Lambda)                           \tag{65.A8}
$$
已包含整个支集，且为实数。写
$$
B_\pm(n,Y)=\frac1{\ln3}\sum_{Y\le x<3Y}\frac{f(T^n(\pm x))}{x},
 \qquad
 L_n^\pm(Y)=\frac{\sqrt n}{2}[B_\pm(n,Y)-B_\pm(n,3Y)] .
$$
则
$$
Z_n(W_\pm)=L_n^\pm(X)+o(1).                            \tag{65.A9}
$$
其中正侧满足 (64.20)，负侧满足
$$
\liminf_n Z_n(W_-)\ge c_-:=(2/\gamma-1)\varphi(1)>0                 \tag{65.A10}
$$
（$\varphi$ 为标准正态密度）。特别由 R64 的两类反例下界和 V005，
$$
{\rm G001}\quad\Longleftrightarrow\quad
                 \liminf_n Z_n(W_+)\le0.                            \tag{65.A11}
$$
下极限沿这里的偶数日。该判据与 (65.A2) 都只使用单个奇偶位，前者把规模提高了约一个时钟标准差并取三倍窗差。它只需一个固定宽度比的频率环带，没有第二个截频参数。

**证明 (65.A9)。** $P(t)=f(T^n\lfloor Xt\rfloor)$ 以 $\Lambda$ 为周期，第 $h$ 个傅里叶系数恰为 $a_n(h)d_0(h/M)$。故 (65.A8) 等于
$$
\frac{\sqrt n}2\int_{\mathbb R}V_W(t)[P(t)-P(3t)]\,dt
 =\frac{\sqrt n}2\int_{\mathbb R}W(v)\frac1{\ln3}
                \int_1^3 [P(vu)-P(3vu)]\frac{du}u\,dv.              \tag{65.A12}
$$
第一步可把 $V_W$ 周期化后作 $L^2$ 配对，频率和有限。第二步用绝对可积性换序。

当 $v\ne0,\ Y=X|v|\ge2$，内积分除以 $\ln3$ 等于
$B_{\operatorname{sgn} v}(n,Y)-B_{\operatorname{sgn} v}(n,3Y)+O(1/Y)$。
按整数格积分时，负侧取负的向上整值，整格权 $\ln(x/(x-1))=1/x+O(x^{-2})$，正侧同理。边界格费用 $O(1/Y)$。当 $X^{-1/4}\le|v|\le X^{1/4}$ 时，内积分乘 $\sqrt n$ 后一致有界。用 (64.20) 前的第一阶差证明即可，块长取 $\lfloor\theta n/8\rfloor$，使全部中间高度为正且与 $n$ 可比，余下日期满足 (64.7) 的时间要求。负侧的同一估计见 R64 §64.8。区间外用 $|P|\le1$，其总费用 $O(\sqrt n\int_{|v|<X^{-1/4}\ \text{或}\ |v|>X^{1/4}} |W(v)|\,dv)=o(1)$。

在 $0<c\le|v|\le C<\infty$ 上，由 (64.20) 的积分表示及其负侧版本，$L_n^\pm(|v|X)=L_n^\pm(X)+o(1)$ 一致。各侧主项虽未必收敛，却各自不依赖于固定比例。先在此紧区间应用该式，再由一致有界性和 $W$ 可积放开截断。于是 (65.A12) 为
$$
L_n^+(X)\int_0^\infty W(v)\,dv
 +L_n^-(X)\int_{-\infty}^0 W(v)\,dv+o(1).
$$
代入 $W_\pm$ 即证。此论证用的是整格尺度平均，并未假设 $P$ 在每个点趋向同一常数。

## A.5 小 $c$ 区间不能承载反射差

设 $Z_n^{\le D}(W)$ 为 (65.A8) 中只保留 $h=c3^k,\ k\ge0,\ 3\nmid c,\ 0<|c|\le D$ 的部分。$Z_n^{>D}$ 表示其补集。这里 $c$ 允许带符号，并未要求奇数。对 $1\le D\le\sqrt n$，有
$$
|Z_n^{\le D}(W_{\rm o})|\ll\sqrt D\,n^{-1/4}.           \tag{65.A13}
$$
因此任意 $D=o(\sqrt n)$ 的部分对 $Z_n(W_+)-Z_n(W_-)$ 的贡献趋零。若 G001 成立，则由 (65.A9)–(65.A11)
$$
\limsup_n Z_n^{>D}(W_{\rm o})\le-c_-/2.              \tag{65.A14}
$$
这是一位测试的必要条件。即使对每个固定 $c$ 获得任意精确的中心剖面，也不能直接去掉其余频率。

**证明。** 环带宽度比为 18，故每条 $c3^k$ 链最多三项。对固定 $c\ne0$，有
$$
\sum_{k\in\mathbb Z}\Psi_W(c3^k/\Lambda)=\widehat V_W(0)
 =\begin{cases}1,&W=W_+,W_-,W_{\rm e},\\0,&W=W_{\rm o}.\end{cases}  \tag{65.A15}
$$
对 $|c|\le D$ 和充分大的 $n$，所有非零项的 $k\ge n/8$。于是对奇核，每条链可以先减去一个共同系数，余下只需控制相邻 $k$ 的差。这里 $d_0(h/M)$ 可先改成 1，因为单项改变量至多 $O(1/X)$ 乘有界系数和 $\sqrt n$。

取 $s=\lfloor n/10\rfloor$。由 [R64 (64.23)](R64_sparse_cuts.md) 对 $3\mid h$ 的实除分支，从 $a_n(h)$ 向后展开 $s$ 步。每一步都可以用 $j=h/3$，所有中间频率的绝对值至多 $2\Lambda$，模长至少 $M/2^s$。每个相位与 1 之差为 $O(2^s/X)$，因 $\theta>1/10$ 可以吸收线性步数。因此在带内
$$
a_n(c3^k)=\sum_{\ell=0}^{s} b_s(\ell)
          a_{n-s}(c3^{k-\ell})+O(\exp(-c_0 n)),\qquad
              b_s(\ell)=2^{-s}\binom{s}{\ell},                     \tag{65.A16}
$$
其中 $c_0>0$ 为绝对常数。对两个相邻的 $k$，减法把 $b_s$ 换成其平移一格的差。差的 $\ell^2$ 范数为 $O(s^{-3/4})$，例如将二项律拆成两半，对一半用一阶差 $\ell^1$ 范数 $O(s^{-1/2})$，另一半用 $\ell^2$ 范数 $O(s^{-1/4})$。

把同一条链在比较中用到的 $a_{n-s}$ 系数收集起来，记其平方和的平方根为 $E_c$，相同下标只算一次。不同 $c$ 的整数下标互异，绝对值至多 $2\Lambda$，而 $4\Lambda<M/2^s$。因此在模 $M/2^s$ 下也互异。Parseval 及 $|f|\le1$ 给 $\sum E_c^2\le1$。用 (65.A15) 和每链至多三项，
$$
|Z_n^{\le D}(W_{\rm o})|\ll
     \sqrt n\,s^{-3/4}\sum_{0<|c|\le D} E_c
          +O(\sqrt n\,D e^{-c_1n})
     \ll\sqrt D\,n^{-1/4}.
$$
证明没有使用逐链极限。对于偶核，(65.A15) 的常数为 1，同样做法不能消去共同系数。

## A.6 在临界日前读一段，大 $c$ 贡献可无条件测出

沿用本轮变长末段补查。下文保持 $X=2^{\theta n}3^{j_n}$ 和 $j_n=\lceil\sqrt n/2\rceil$，改读**第 $n-r$ 日起的 $r$ 个输入**，共读到第 $n-1$ 日。令
$$
r=\lfloor\sqrt n\ln n\rfloor,\qquad w=\sqrt n/\ln n,\qquad
 F_n(y)=1_{\{q_r(y)>r/2+w\}},\qquad G_n(x)=F_n(T^{n-r}x).
$$
这里 $q_r(y)$ 数 $0\le i<r$ 的奇输入，负整数也仍用同一 $T$。此时 $G_n$ 的周期可用 $M'=2^n$，相应 $\Lambda'=M'/X$。以 $G_n,M',\Lambda'$ 代替 $f(T^n\cdot),M,\Lambda$，得到 (65.A8) 的算式 $\widetilde Z_n(W)$，傅里叶系数记为 $\widetilde a_n(h)$。对
$$
D_n=\exp\big(\sqrt n/(\ln n)^3\big)
$$
有
$$
\boxed{\quad
 \lim_n\widetilde Z_n^{>D_n}(W_+)=(1-d_1)\varphi(1),\qquad
 \lim_n\widetilde Z_n^{>D_n}(W_-)=\varphi(1),\qquad
 \lim_n\widetilde Z_n^{>D_n}(W_{\rm o})=-d_1\varphi(1)/2<0.
 \quad}                                                            \tag{65.A17}
$$
严格不等式用 V005 在 1 的正下密度。这是新测试的无条件结论，未将 (65.A14) 对单个位的条件去掉。

**末段读数。** 记 $R=\gamma\sqrt n/(2\theta)$。若 $Y>0$ 满足 $(\log_2Y/\theta-n)/R\to v\in\mathbb R$，在 $Y\le x<3Y$ 按调和权抽样。由 R64 §64.8 两号的最低点联合钟，$(\sigma-n)/R$ 趋于与最低点独立的 $N(v,1)$。负侧用 $T(-x)=-T_-(x)$，其中 $T_-$ 在奇支取 $(3x-1)/2$。故 $\Pr(\sigma<n-r)=o(1)$。在 $\sigma\ge n-r$ 时，读入段内最低点以前的部分，中心化奇次数为 $O_{\mathbb P}(\sqrt r)$，由两号版 (64.C10) 先截 $|\sigma-n|\le C\sqrt n$ 再取最后 $2r$ 日的最大差。这里 $\sqrt r=o(w)$。

若 $j=n-\sigma>0$，最低点后的部分正好包括从 $b$ 起的头 $j$ 个输入。对正号入经典圈者，中心化奇次为 $O_b(1)$。对正号的其余落点 $b$，轨道全在 3 及以上，
$$
b\le T^j b\le (10/3)^{q_j(b)} 2^{-j} b .
$$
故 $q_j(b)-j/2\ge (1/\log_2(10/3)-1/2)j$。对负号，$T_-^j b\le3^{q_j(b)}2^{-j}b$ 给至少同样的下界。先截有限 $b$ 再放开，且 $w=o(\sqrt n)$，所以
$$
\widetilde B_\pm(n,Y)
    :=\frac1{\ln3}\sum_{Y\le x<3Y}\frac{G_n(\pm x)}x
        \longrightarrow p_\pm\Phi(-v),\qquad
            p_+=1-d_1,\quad p_-=1.                                \tag{65.A18}
$$
在 $j/\sqrt n$ 靠近 0 的部分用极限正态的连续性去掉。这个证明允许任意多圈及无极限奇步率的逃逸轨道。

**高度差分。** 对任意固定 $t>0$，以 $\widetilde B_\pm$ 代入 (65.A9) 对应的相邻三倍窗差。采用 (64.20) 的二阶差方法仍合法，因 $F_n$ 一致有界，传递只需展开 $n-r$ 步中的 $\lfloor\theta n/8\rfloor$ 步，时间余量足够。具体地 $|\Delta^2\widetilde B_\pm|\ll n^{-1}$。对 $0<\delta<1,\ d_n=\lfloor\delta\sqrt n/2\rfloor$，缩放后的一阶差与
$$
\frac{\sqrt n}{2d_n}\big[\widetilde B_\pm(n,tX)-
                         \widetilde B_\pm(n,3^{d_n}tX)\big]
$$
相差 $O(\delta)$。由 (65.A18)，此式趋于 $p_\pm[\Phi(-1)-\Phi(-1-\delta)]/\delta$。令 $\delta$ 下降到 0 得 $p_\pm\varphi(1)$。对固定正比例的紧区间一致，故 (65.A12) 的积分论证给 $\widetilde Z_n(W_\pm)\to p_\pm\varphi(1)$。

**删频率。** 完整模 $2^n$ 上的前 $n$ 位奇偶字各一次，故根据 Parseval 和公平二项尾
$$
\sum_{h\bmod M'}|\widetilde a_n(h)|^2
 = 2^{-n}\sum_{x\bmod M'}G_n(x)
 \le \exp(-2w^2/r)\le\exp(-2\sqrt n/(\ln n)^3).
$$
环带内小 $c$ 至多 $6D_n$ 项，且对充分大 $n$ 各不相同模 $M'$。Cauchy 不等式使其合计为
$O_W(\sqrt{nD_n}\exp(-\sqrt n/(\ln n)^3))=o(1)$，对偶核、奇核都成立。这就证明了 (65.A17)。完整周期的概率极小，所关心的真短区间却保留正负侧之差。

## A.7 线性末段与宽度比 2 的环带

另取固定 $0<\rho<1$，$1/2<\lambda<1/\log_2(10/3)$，例如 $\rho=1/2,\ \lambda=0.55$。重新令
$$
r=\lfloor\rho n\rfloor,\quad X=2^{\theta(n-r)},\quad
 M'=2^n,\quad\Lambda'=M'/X,\quad
 G_n(x)=1_{\{q_r(T^{n-r}x)>\lambda r\}}.
$$
仍取 $\widetilde a_n$ 为 $G_n$ 的归一化傅里叶系数，令
$I=\lambda\ln(2\lambda)+(1-\lambda)\ln(2(1-\lambda))>0$。
任取固定 $0<\epsilon<I$，有
$$
\boxed{\quad
 \lim_n
 \sum_{\substack{\Lambda'\le|h|\le2\Lambda'\\
          h=c3^k,\ k\ge0,\ 3\nmid c,\ |c|>\exp((I-\epsilon)r)}}
    \widetilde a_n(h)d_0(h/M')\,\widehat W_{\rm o}(-h/\Lambda')
          =-d_1/2 .
 \quad}                                                            \tag{65.A19}
$$
这里只用一个奇核，未再作高度差分。每条频率链至多有一项。G001 等价于左端极限为 $-1/2$。

事实上对每个固定 $u>0$，从前 $\lfloor uX\rfloor$ 个正整数普通抽样，两号的 $\sigma=n-r+O_{\mathbb P}(\sqrt n)$。末段从第 $n-r$ 日开始，故与自最低点起的头 $r$ 日相比，奇次数相差至多 $|\sigma-(n-r)|$。由 (65.A18) 证明中的逐路率界和经典圈的交替性，正负两侧 $G_n(\pm x)$ 的普通均值分别趋于 $1-d_1$ 和 1。按固定比例区间作差，利用 $W_{\rm o}$ 可积及有界测试的紧区间逼近，
$$
\int_{\mathbb R}W_{\rm o}(t)G_n(\lfloor Xt\rfloor)\,dt
                         \longrightarrow -d_1/2 .
$$
此积分的傅里叶展开给未限制 $c$ 的左侧算式。完整模 $2^n$ 上的二项大偏差界给 $\sum|\widetilde a_n(h)|^2\le e^{-Ir}$，故删掉的小 $c$ 总费 $O(e^{-\epsilon r/2})$。证毕。该式对 $d_1$ 给出一个保留正负方向的读数，未证明其值为 1。

## A.8 仍检测单个奇偶位的掩码版本

回到 A.6 的 $r,w,G_n$ 及 A.4 的 $X,M=2^{n+1},\Lambda$。在 (65.A8) 中以
$$
J_n(x)=G_n(x) f(T^n x)
$$
的归一化傅里叶系数代替 $a_n(h)$，所得记为 $Z_n^{J}(W)$。则对 $W=W_\pm$ 和 A.6 的 $D_n$，
$$
(Z_n^{J})^{>D_n}(W)=Z_n(W)+o(1).               \tag{65.A20}
$$
亦即通过末段奇次筛选再保留最后的奇偶符号，仍读出原单比特环带和。能够直接删去指数多个小 $c$ 的是 $J_n$ 的频率；此处没有证明原始 $f(T^n x)$ 逐链也能作相同删除。

**证明。** 在 (65.A18) 的任一固定 $v$ 下，先看三倍调和窗中 $(1-G_n(x))f(T^nx)$ 的均值，负侧用相同反射约定。对复合终端测试
$y\mapsto (1-1_{q_r(y)>r/2+w})f(T^ry)$
将第 $n-r$ 日换成 $n-r-l$ 日，$1\le l\le L=\lfloor\delta\sqrt n\rfloor$，(64.9) 的二项错位证明给 $O(\delta)+o(1)$ 误差，因为可供展开的余程仍有 $n-r$ 日。在每个换后的日期，(65.A18) 的事件判别证明表明，$1-G_n$ 相应的移位测试，除 $o(1)$ 比例外，等于「尚未到最低点，或已到最低点且属于正号经典圈」的指示。这里的 $o(1)$ 一致于 $l\le L$，否则抽出 $l/\sqrt n$ 收敛的子列，用平移后的固定钟参数即可矛盾。

对 $l$ 平均时，未到最低点那一段的奇偶符号和为 $O_{\mathbb P}(n^{1/4})$，由两号版 (64.C10) 先截到 $|n-\sigma|\le C\sqrt n$。正号经典圈一段在截有限 $b$ 后只有固定长度前导和其后的交替，除以 $L$ 后也趋零。先放开截断，再令 $\delta\downarrow0$，故未乘掩码和已乘掩码的三倍窗读数相差 $o(1)$。

对这两份读数的差采用 A.6 的二阶差商，得到相邻三倍窗差乘 $\sqrt n/2$ 后仍相差 $o(1)$。用 (65.A12) 即得 $Z_n^{J}(W)-Z_n(W)\to0$。又 $J_n^2=G_n$，故在模 $2^{n+1}$ 下 A.6 的 Parseval 与小 $c$ 删除估计仍成立，得到 (65.A20)。
