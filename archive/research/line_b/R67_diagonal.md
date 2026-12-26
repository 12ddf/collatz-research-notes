# R67 附录 F　从实轴偏离处读整数逃逸

## 文献开工检查

2026-12-24 上海。沿用[本轮三路检查](R67_integer_trace.md)以及[R66 附录 F](R66_freq.md)。目标是在 (66.F9) 中由实侧非零偏移后的质量控制原点，对所有深度比较，三进坐标仍为给定整数，不平均三进平移。补查 Collatz integer real density critical local tail real offset products sample integer jump discontinuity Valbuena trace 和 site:rstation.ai/problems/collatz integer real offset fibres shift stationary laws 3-adic near diagonal arithmetic localization。[#353 C1353](https://rstation.ai/problems/collatz/papers/353) 给单深度整数反演，[实三投影](https://rstation.ai/r/collatz/posts/33) 讨论给定三进纤维，此处切在与整数距离固定的实侧区间，保留全部奇次日期。采用 (66.F1–2) 与[简单轨倒数界 R39.1](R39_R40_signed_short_preimages.md)。未采用未核定的新稿。准备就绪。

### 补查一　向右的区间及两种缩放

查 Collatz real right shift joint ternary law integer fibre escaping orbit one sided stationary density real offset periodic points、3x+1 positive integer inverse tree escape weighted local law real projection ternary cut odd targets positive displacement。[Applegate–Lagarias 的逆树计数](https://websites.umich.edu/lagarias/doc/3x%2B1bound.pdf)及[#96 v1](https://rstation.ai/problems/collatz/papers/96/v1)针对前驱，不能直接评价固定偏移的实三测度。结合本轮三路查及 [R66 附录 F](R66_freq.md) 区间取样。检验奇终点和固定右偏移、介于 $(3/4)^d$ 与 $(9/10)^d$ 的右偏移能否分别剔除全部周期或经典周期。准备就绪。

## F.1 右侧区间的反演

沿用 (66.F6) 的联合律 $(R,Z)$ 及 (66.F1) 的实密度版本 $f$。记 $Sx=(3x+1)2^{-\nu_2(3x+1)}$ 为奇加速映射，$x_i=S^ix$，$\mathcal O$ 为全体正奇数。设 $0\le u<v<\infty,\ a>0$，定义
$$
H_d(a;u,v)=\frac{3^d}{a(v-u)}
 \sum_{y\in\mathcal O}\Pr\big[ Z\equiv y\bmod3^d,\quad R\in y+a[u,v]\big].
$$
若 $av<1$，可将 $y$ 取遍全体奇整数，因 $R>0$。令
$$
A_d(x)=\frac{2^{\sum_{i<d}\nu_2(3x_i+1)}}{3^d}
       =\frac{x}{x_d}\prod_{i<d}\left(1+\frac1{3x_i}\right).
$$
有精确恒等式
$$
H_d(a;u,v)=\sum_{x\in\mathcal O}
       \frac1{v-u}\int_u^v f(x+aA_d(x)s)\,ds .                      \tag{67.F1}
$$
更一般地，左边对 $y$ 加任意有界标记，右边加同一标记于 $x_d$。

**证明。** 见 [#353 C1353](https://rstation.ai/problems/collatz/papers/353) 及 (66.F7) 的反读。自外向内停在第 $d$ 个 1，记其日期 $t$，相应实仿射映射 $z\mapsto (B+3^d z)/2^t$。所取字概率 $2^{-t}$。因 $Z$ 余项含因子 $3^d$，三进条件等价 $x=(2^t y-B)/3^d$ 为整数；末位为 1 故 $x$ 奇。沿反读顺序每步由奇偶强制，要点是在任一中间整数处，分母余下的 2 的幂强制下一支的奇偶，取完后仍整除。于是该字从 $x$ 走 $t$ 日到奇数 $y$，$t$ 恰是从奇输入到下一奇输入的头 $d$ 段总时长。负数在 $T$ 下仍负，所以 $x>0$。反过来每个 $x\in\mathcal O$ 恰给一个这样的字和一个 $y$。以余下独立实级数的密度积分，雅可比 $2^t/3^d$ 与概率及归一化正好抵消。由非负性可交换求和。

## F.2 整数右侧的局部取样

这里仅需两个实测度事实，下面从 (66.F1–2) 给短证明，避免依赖全局点值上界。若主文另有更强上界，也可直接用于控制尾项。对每个正整数 $x$，
$$
\lim_{\delta\downarrow0}\frac1\delta\int_0^\delta |f(x+s)-f(x)|\,ds=0,
 \qquad
 \sup_{\delta>0}\frac1\delta\int_0^\delta f(x+s)\,ds\ll x^{-\beta}
 \quad\text{某个 }\beta>1.                                            \tag{67.F2}
$$

**证明。** 固定 (66.F1) 的光滑种子，记截断推前为 $h_q$，$e_q=C e^{-c\ln^2(2+q)}$。按该式的证明，$h_{q+1}$ 中只保留前 $q$ 次总日期 $\le q^3$、末次间距 $\le q$ 的项，所得函数与 $h_q$ 一致差至多 $e_q$。剩项非负，$L^1$ 至多 $O(2^{-q})$。为把这个上界加强到 $O(e^{-c q^3})$，改留末次间距 $\le q^3$，并临时用 $t_{q+1}\le 2q^3$ 替换 $(q+1)^3$；两种截止之间的 $L^1$ 差由二项分布尾为 $O(e^{-c q^3})$。在这项临时截止中漏掉的字同样只占 $O(e^{-c q^3})$，且零质量末段的变差仅由 $O(q)$ 变成 $O(q^3)$，不影响 (66.F2) 的超多项式界。故可写
$$
h_{q+1}-h_q=g_q+b_q,\qquad
 \|g_q\|_\infty\le e_q,\qquad \|b_q\|_1\le C e^{-c q^3}.
$$
在每个正整数点，二者原差本身也一致 $\le e_q$（充分大 $q$）。事实上按 R66 F.1 的有理分离，非零项的各间距都 $\le C(1+q)$，故总日期 $O(q^2)$，常数与正整数无关，所有删项在整点皆零。又有 $\|h_q'\|_\infty\le C e^{Cq^3}$，由逐字微分即得。单靠这最后两个粗指数无法兼顾积分误差和微分误差，因此再利用整点分离。

取 $q=\lfloor(\ln(1/\delta))^{2/5}\rfloor$ 且 $\delta$ 充分小。在 $[x,x+\delta]$ 上，$h_q$ 有效各字的日期仍 $\le C_0 q^2$。由外向内，若上次日期 $s_{i-1}\le C_1(i-1)q$，则前缀和与 $x$ 的距离 $\ge 2^{-s_{i-1}}$，因非空前缀是奇分子二幂分母，空前缀为零。此距离至少 $2\delta$，故与区间中任一点的距离至少一半。在有效字上此距离又至多 $C3^q2^{-s_i}$，推出间距 $\le C_1 q$，$C_1$ 取充分大即闭合归纳。对导数非零的字相同。故区间上导数界改为 $C e^{Cq^2}$。分解余项并用 Fatou 得
$$
\frac1\delta\int_0^\delta |f(x+s)-f(x)|\,ds
 \ll\delta e^{Cq^2}+\sum_{j\ge q}\left(e_j+\delta^{-1}e^{-c j^3}\right)
 \ll_B (1+\ln(1/\delta))^{-B}
$$
对任意 $B>0$ 成立且与 $x$ 无关。

为估尾，先有 $h_q(y)\le C q^3 y^{-3/2}\ (y\ge1)$。确实，对任意日期截止 $k\le q^3$ 与奇次 $j\le q$，格点比较给相应截断推前上界 $C q^3$，包括 $j=0$。在 $y$ 大于固定常数时，依最外间距和余下的 $j-1$ 个奇位归纳，使用
$$
\frac13\sum_{s\ge1}\left(\frac{2^s y-1}{3y}\right)^{-3/2}
 \ \longrightarrow\ \frac{\sqrt3}{2^{3/2}-1}<1.
$$
紧区间和种子由粗界处理。令 $m=\lceil x^{1/16}\rceil$，在整点由前述一致可和差得 $f(x)\ll x^{-21/16}$。若 $\delta<e^{-m}$，由已证局部估计取足够大的 $B$ 即得同一均值界。若 $\delta\ge e^{-m}$，用 $h_m$ 的幂尾界及其后 $g_j,b_j$ 的均值之和，误差 $\ll_B m^{-B}$。这就证明 (67.F2)，可取 $\beta=21/16$。

## F.3 两种右偏移区分经典、其他周期和逃逸

令 $E\subset\mathcal O$ 为不入任何周期的正奇数集合，$G$ 仍指最终到 1 的正整数。设 $m(F)=\sum_{x\in F\cap\mathcal O}f(x)$。对任意固定 $0\le u<v<\infty$，
$$
\boxed{\begin{aligned}
 \lim_{d\to\infty}H_d(1;u,v)&=m(E),\\
 \lim_{d\to\infty}H_d(a_d;u,v)&=m(G^c)
 &&\text{若 } (4/3)^d a_d\to\infty,\quad(10/9)^d a_d\to0 .
 \end{aligned}}                                                     \tag{67.F3}
$$
故第二式取 $a_d=(4/5)^d$ 即可，极限为零等价 G001。第一式只与逃逸有关，无需承诺不存在其他周期。两式相减即其他周期盆地的质量。第一式也可取任何固定正 $a$；若需免去 $y>0$ 的限制，两式可取 $0<u<v<1$ 及充分大 $d$，奇整数 $y<0$ 时事件要求 $R<0$，而 0 不是奇数。正终点在 (67.F1) 中已排除所有负起点。由 (66.F4) 之前的正性，每个正整数的奇部都被检测到。

**证明。** (67.F2) 控制 (67.F1) 的每项，统一被 $C v x^{-\beta}/(v-u)$ 支配。若 $aA_d(x)\to0$，其极限为 $f(x)$，趋无穷时由 $\int f=1$ 得零。对 $x\in E$，$x_d\to\infty$，且 [R39.1](R39_R40_signed_short_preimages.md) 给出 $A_d(x)\ll x/x_d\to0$。其余正轨最终有界而乘积趋无穷。对 $x\in G$，从某次起 $A_d(x)=c_x(4/3)^d,\ c_x>0$。所有 $x\notin G$ 则有 $A_d(x)\le x(10/9)^d$，因奇输入至少 3。逐项取极限即可。

**临界处。** 若 $a_d=t(3/4)^d$，固定 $t>0$，同法得到
$$
\lim_d H_d(a_d;u,v)=m(G^c)+
       \sum_{x\in G\cap\mathcal O}\frac1{v-u}\int_u^v f(x+t c_xs)\,ds .
                                                                    \tag{67.F4}
$$
这里 $c_x=2^{\sum_{i<j}\nu_2(3x_i+1)-2j}$，其中 $x_j=1$。此项无需每个 $x$ 的收敛时长上界。

### 补查二　从全尺度质量和边际估计读取符号

查 Collatz joint real ternary law reciprocal damping real tail Lq integer fibres、stationary fair law Lq ternary conditioned real density positive offset right tail moments。对照 [#19](https://rstation.ai/problems/collatz/papers/19) 和[联合律与实壳讨论](https://rstation.ai/r/collatz/posts/33)，实壳的三进 $L^q$ 是 Haar 底的量，不能直接作固定纤维用。需检验两项边际本身能否控制 (67.F3) 或所有尺度的正权积分。准备就绪。

## F.4 严格障碍　所有深度与右偏移同时保留两项真实边际

以下用主文 (67.2) 的 $f(y)\gg y^{-2}\ (y\to\infty)$。仅由 $R,Z$ 各自的**全部真实边际分布**，即便保留三进柱之间的嵌套关系，也不能得到 (67.F3) 右边为零所需的上界。具体地，给定任意 $M>0$，存在**一个**具有这两项边际的耦合 $\widetilde{\mathbb P}$，及 $d_0(M)$，使对所有 $d\ge d_0$ 和一切 Borel 集 $I\subset[0,1.001^d]$ 同时有
$$
3^d\sum_{y\in\mathcal O}
 \widetilde{\mathbb P}\{ Z\equiv y\bmod 3^d,\ R-y\in I\}
              \ge M |I| .                                         \tag{67.F5}
$$
因此任何在此范围只加非负权的深度求和、实尺度平均和单调增加的正能量，不能靠两项边际把实三联合右侧质量压到零。这不反驳真实联合律的消失，也不保证替换后的律有原来的仿射不变性。下证特别给出一组容易漏掉的正奇数目标，$y\asymp 3^{0.49d}$。

**第 1 步，真实三进边际在单位点的下界。** 写 $\nu=\operatorname{Law}(Z)$。对任意三进单位 $z$，令反读一步的随机间距为 $s$，取概率 $2^{-s}$，只有 $2^s z\equiv1\bmod3$ 才合法，之后改为 $(2^s z-1)/3$。任何单位点，连续 9 步合法且末点仍为单位的概率至少 $(7/30)^9$。这是有限层的精确有理不等式，只留每步 $1\le s\le22$ 的正项。下面是本轮在工作目录执行的 Python 整数递推及第二次对结果的整数比较，合写作一段。

~~~python
f=[0,1,1]
for j in range(9):
    n=3*len(f)
    def w(i):
        t=i
        a=0
        for s in range(1,23):
            t=2*t%n
            if t%3==1:
                a+=f[t//3]<<(22-s)
        return a
    f=[w(i) for i in range(n)]
m=min(min(f[1::3]),min(f[2::3]))
print(m)
print(m*30**9>7**9*2**198)
print(3**100*7**51*1000**100>2**49*30**51*1001**100)
~~~

输出

~~~text
878958411261395007247864897705005252077727702530551424
True
True
~~~

初值为模 3 单位指示，递推一次将精度由 $3^j$ 增至 $3^{j+1}$，分母乘 $2^{22}$。长度 9 已含所需全部余数类。按完整 9 步块重复，末端不足一块时可继续走满一块，故对任意 $h\ge1$
$$
\nu(z+3^h\mathbb Z_3)\ge (7/30)^{h+8}.
$$
确实，前 $h$ 个间距合法即保证随机级数与 $z$ 同余至深度 $h$，之后的级数任意。

**第 2 步，同时有足够质量的两种边际。** 令 $k=2\lfloor49d/200\rfloor$，$y_d=2\cdot3^k-1$，$B_d=y_d+3^d\mathbb Z_3$，$L_d=1.001^d$。前 $k$ 次间距都取 1，反读至 $2^{k+1}-1$，因 $k$ 偶而为三进单位。于是
$$
\nu(B_d)\ge 2^{-k}(7/30)^{d-k+8}\gg
       [2^{-0.49}(7/30)^{0.51}]^d \gg L_d3^{-d},
$$
且最后一个比值趋无穷，由代码最后一式。真实实边际在 $J_d=y_d+[0,L_d]$ 上的密度至少 $c3^{-0.98d}$，与 $3^{-d}$ 的比值也趋无穷。

**第 3 步，叠加。** 同一个 $k$ 至多出现五次。不同 $k$ 的 $B_d$ 两两不交，因柱内 $z$ 满足 $\nu_3(z+1)=k<d$。不同 $k$ 的实区间 $J_d$ 对大 $d$ 也不交，因为相邻中心至少增长九倍而 $L_d=o(y_d)$。取 $d_0$ 足够大，则以下正测度的两项边际均不超过真实边际
$$
\sum_{d\ge d_0} M3^{-d}\,\mathbf1_{J_d}(r)\,dr\ \otimes
                                       \frac{\nu|_{B_d}}{\nu(B_d)} .
$$
两端余量质量相等，以余量的乘积除以该质量补成概率耦合。单取本层 $y=y_d$ 和本层乘积项即得 (67.F5)。证毕。

**尚缺。** (67.F3) 给出无需识别周期目标的非负量。其真实联合律上界需保留同一随机字对两个坐标的关联。(67.F5) 还让造成障碍的目标趋于无穷，故只控制固定有限个目标不够。没有从它推出 (66.F9) 所需符号。

**补强，第二个尺度甚至能预先指定一条终点序列。** 对 (67.F3) 的 $a_d=d(3/4)^d$，任给一列正奇数 $y_d$，只需 $3\nmid y_d,\ y_d\le C(3/2)^d$。则 (67.F5) 可只取本层指定的单个 $y=y_d$，区间改为 $I\subset [0,a_d]$。这是每条固定奇起点真轨都满足的终点限制，因为 $Sx+1\le(3/2)(x+1)$，且第一步后均为三进单位。

为此将上述计数程序的 9 层改成 12 层，生成列表时用 $i\equiv0\bmod3$ 处必为零这一点加速。本轮实跑所改两行及末层检查如下。

~~~python
for j in range(12):
    # n 和 w 同上
    f=[w(i) if i%3 else 0 for i in range(n)]
    m=min(min(f[1::3]),min(f[2::3]))
    print(j+1,m, (m/2**(22*(j+1)))**(1/(j+1)),m*4**(j+1)>2**(22*(j+1)))
~~~

末层输出

~~~text
12 1906495480418646694588578964404877003155716047254653079135511836441343760 0.25158982733228885 True
~~~

只用末列的精确比较。令 $b=(m/2^{264})^{1/12}>1/4$，得到每个单位点的柱质量 $\ge b^{d+11}$。用相同的乘积项，取 $J_d=y_d+[0,a_d]$，上式每一项的三进边际相对真实边际的密度至多 $M d\,4^{-d}b^{-d-11}$。实边际相对密度由 (67.2) 至多 $O_C(M(3/4)^d)$。两列上界的尾和皆趋零，因此不论柱、区间如何重合，都可同时补成一个耦合。此补强允许将 $y_d$ 取为任意指定真实正轨的奇终点，甚至 $y_d\equiv1$。无法用两个边际分别研究再按实际终点标签筛选来消去同字条件。
