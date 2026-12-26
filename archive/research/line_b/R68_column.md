# R68 附录 C　移动三进柱与真实日期

## 文献开工检查

2026-12-24 上海。已核对 [主文三路检查](R68_sparse_growth.md)、[R67 §67.9–10](R67_integer_trace.md)、[T006](../../tasks/T006_predecessor_decay.md)、L284 与 F-54。补查 tilted Syracuse 3-adic law cylinder arithmetic integer targets、orbit compression and first passage、Collatz distinct trajectory states。[#135](https://rstation.ai/problems/collatz/papers/135) 讨论熵和临界参数，[#422](https://rstation.ai/problems/collatz/papers/422) 讨论倾斜律的正则性和生成函数关系，[#9 v2](https://rstation.ai/problems/collatz/papers/9/v2) 以公平律为主。均未据此取得参数 $3/4$ 下移动正整数的峰值上界。[#28 v3](https://rstation.ai/problems/collatz/papers/28) 处理离散时钟下的不同像，可用于减小首越日期的上限，仍需逐个目标的估计。目标对正奇整数 $x$ 的奇步 $Sx=(3x+1)/2^{e(x)}$、$e(x)=\nu_2(3x+1)$ 及 (67.17) 的 $B=2^b,\ B\le y<3B/2$ 考查增长较慢时能否排去移动峰。要保留同一条真实字和整数目标。准备就绪。

### 补查一，标量矩先例及改看相位

查 tilted Syracuse reciprocal moments escaping occupancy，回读 [R49](R49_signed_depth.md) 已引 [Weaver #176 v1 §5.1](https://rstation.ai/problems/collatz/papers/176/v1) 的后文。该页明确给出间距 $3\cdot4^{-g}$ 下的倒平方矩，以及指数 $1+\xi/n$ 的过渡。上轮 (67.14)–(67.15) 的倾斜倒平方极限已有先例，§5.3–5.5 也有首段筛法的相关更强界。此处不重做标量极限。另查 tilted law endpoint Benford、log phase、leading digits 和 [#203](https://rstation.ai/problems/collatz/papers/203) 与 [#175](https://rstation.ai/problems/collatz/papers/175)。前者研究单轨领先位，后者为全起点的最低点标记。本次改用同一目标及同一奇步日期的三进柱标记，观察跨日期是否能只测一次固定测试的平稳性。准备就绪。

### 补查二，固定统计量的日期分布

查 Collatz logarithmic leading digits、arithmetic endpoint、phase tilted Syracuse reciprocal moments、Benford、empirical distribution。重看 [#176](https://rstation.ai/problems/collatz/papers/176) 的奇代表和倾斜矩、[#203](https://rstation.ai/problems/collatz/papers/203) 与 [R63 §63.3](R63_short_residues.md) 的单日目标排序。检索中未见下面的固定有理测试与跨日分布结论，不作原创判断。区间估计将从有限个跳点的上下穿越数直接推导，避免要求极限函数分段光滑。准备就绪。

## C.1 只取每层的一个数

用 (67.14) 的记号，$\sigma>1$ 固定，$\nu_{\sigma,d}(y)$ 为独立间距律 $(2^\sigma-1)2^{-\sigma s}$ 下的三进柱概率，$\mathcal O$ 为正奇数，$x_i=S^i x$，$D_d(x)=\prod_{i<d}(1+1/(3x_i))$，
$$
L_d(y;\sigma)=\left(\frac{3^\sigma}{2^\sigma-1}\right)^d
  \frac{\nu_{\sigma,d}(y)}{y^\sigma}
  =\sum_{x\in\mathcal O:\ S^d x=y}(xD_d(x))^{-\sigma}.
$$
设
$$
z(y)=y\,2^{-\lfloor\log_2 y\rfloor},\qquad
 T(z)=z^2(9-9z+2z^2),\qquad
 F_d=\sum_{\substack{y\in\mathcal O\\ y<2\cdot 3^d}} L_d(y;\sigma) T(z(y)).
                                                                    \tag{68.C1}
$$
此处字母 $T$ 仅在带实变量 $z$ 时表示测试多项式。对 $\sigma=2$ 且 $k=\lfloor\log_2 y\rfloor$，系数为
$$
y^{-2}T(z(y))=9\cdot 2^{-2k}-9y\,2^{-3k}+2y^2\,2^{-4k}.
$$
故从 (67.17) 下的有限三进递推得到整张表后，只需逐个二进高度区间内的零、一、二次矩。测试自身无奇分母，不用对目标取最大值或排序。

写 $E$ 为逃逸的正奇整数集。若 $E=\varnothing$，则 $F_d\to0$。若 $E\ne\varnothing$，则存在概率测度 $\lambda_\sigma$，任取连续有界测试 $\varphi$ 有
$$
\lim_{n\to\infty}\sup_{a\in\mathbb Z_{\ge0}}
 \left|\frac1n\sum_{d=a}^{a+n-1}\varphi(F_d)-
         \int\varphi\,d\lambda_\sigma\right|=0.                    \tag{68.C2}
$$
这个概率的均值为零，支持是跨越零点的非退化闭区间，具有密度 $h$。记 $W=\sum_{x\in E}(xD_\infty(x))^{-\sigma}$。对任意 Borel 集 $A\subset\mathbb R$，
$$
\lambda_\sigma(A)\ll_\sigma W^{-1}|A|^{1-1/\sigma},
 \qquad h\in L^{\sigma,\infty},\qquad h\in L^p\ (1\le p<\sigma).   \tag{68.C3}
$$
其中 $|A|$ 为 Lebesgue 测度。特别在 $\sigma=2$，任一宽度为 $\delta$ 的区间能容纳的长期比例至多 $O(W^{-1}\sqrt{\delta})$。这个界是存在逃逸时的必要条件，并未证明在真实三进递推下它一定违反。

## C.2 相位逼近

令 $\gamma=\log_2 3,\ \tau(u)=T(2^{\{u\}})$，按周期 1 延伸。右连续，并且
$$
\tau(0)=2,\qquad \tau(1-)=-4,\qquad
 \int_0^1\tau(u)\,du=\frac1{\ln2}\int_1^2(9z-9z^2+2z^3)\,dz=0 .
$$
每个整数点跳升 6。开区间内 $\tau'(u)=(\ln2) z^2(18-27z+8z^2)$，其中 $z=2^{\{u\}}$。括号内凸二次式在 $[1,2]$ 最大为 $-1$，最小大于 $-5$，故 $-20\ln 2\le \tau'\le-\ln2$。

若 $x\in E$，由 [R39.1](R39_R40_signed_short_preimages.md) 的无重复轨估计，$D_\infty(x)$ 一致有界。若 $x\notin E$，则 $D_d(x)\to\infty$。写
$$
w_x=(xD_\infty(x))^{-\sigma},\quad c_x=\log_2(xD_\infty(x))
     \quad (x\in E),\qquad
 G(u)=\sum_{x\in E}w_x\tau(u+c_x).
$$
这是绝对一致收敛的级数。由
$$
\log_2 x_d=d\gamma+\log_2(xD_d(x))-\sum_{i<d}e(x_i)
$$
可得
$$
\lim_{n\to\infty}\sup_{a\ge0}\frac1n\sum_{d=a}^{a+n-1}
                       |F_d-G(d\gamma)|=0.                        \tag{68.C4}
$$
事实上，去掉 (68.C1) 的目标上限费用 $O_\sigma((2^\sigma-1)^{-d})$。每个模 $3^d$ 剩余类只少算从第二个正奇代表开始的尾，其倒 $\sigma$ 次幂之和 $\ll_\sigma 3^{-d\sigma}$，再用柱概率和为 1。改成起点求和后，$x>M$ 的总费用 $O_\sigma(M^{1-\sigma})$ 一致；每个固定非逃逸起点的权都趋零。固定逃逸起点的相位偏移趋于 $c_x$，但不能在所有日期直接忽略整数点的不连续。给定 $\epsilon>0$，省去有限初段及 $\|d\gamma+c_x\|_{\mathbb R/\mathbb Z}<\epsilon$ 的日期，其余日期上的测试误差至多 $20(\ln2)\epsilon$。无理旋转的弧长频率在任意平移的长度 $n$ 日期窗上一致收敛，故省去日期的比例上极限至多 $2\epsilon$。这可由非零整数谐波的几何和界与连续上下逼近直接得到。先令 $\epsilon\downarrow0$ 再令 $M\to\infty$，即证。

因此无逃逸时由每项权趋零直接得 $F_d\to0$。有逃逸时，$G$ 为黎曼可积的周期函数，$\varphi(G)$ 亦然。用无理旋转一致等分布与 (68.C4)，即得 (68.C2)，$\lambda_\sigma=G_\#du$ 为均匀圆周测度的推前，且均值为零。

## C.3 密度、跳点与定量反集中

固定 $M$ 充分大，用下标 $M$ 表示 $G,W$ 仅保留 $x\le M$ 的部分，$W_M\ge W/2>0$。每个跳点 $-c_x\bmod1$ 处增加 $6w_x$，重合者合并。跳点之间函数严格下降，斜率绝对值在 $W_M\ln2$ 与 $20W_M\ln2$ 之间。令 $J_x$ 为相应跳升在值轴上扫过的区间；若重合，按任意顺序把总跳升拆成这些长度为 $6w_x$ 的区间。

除有限个端点值外，对每个水平 $t$，沿一整圈严格下降穿过 $t$ 的次数恰等于向上跳过 $t$ 的次数 $\sum_{x\le M,\ x\in E}1_{J_x}(t)$。逐个下降段换元，有限推前测度 $\lambda_M=(G_M)_\#du$ 的密度满足
$$
\frac{1}{20 W_M\ln2}\sum_x1_{J_x}(t)
 \ \le\ h_M(t)\ \le\
 \frac{1}{ W_M\ln2}\sum_x1_{J_x}(t) .
$$
于是
$$
\lambda_M(A)\le\frac{2}{W\ln2}\sum_{x\in E}\min(|A|,6x^{-\sigma})
        \ll_\sigma W^{-1}|A|^{1-1/\sigma},
$$
末步在 $x\asymp |A|^{-1/\sigma}$ 处分开，$|A|\ge1$ 时直接用可和性。由一致收敛得 $\lambda_M\Rightarrow\lambda_\sigma$，先对开集取极限下界 $\lambda_\sigma(A)\le\liminf_M\lambda_M(A)$，再对一般有限测度的 Borel 集用开集外逼近。故 $\lambda_\sigma$ 绝对连续，设密度为 $h$。代入 $A=\{h>T_0\}$ 得 $|A|\ll_\sigma (WT_0)^{-\sigma}$；密度支于 $[-4W,2W]$，对水平积分即得 (68.C3)。此步先证弱端点，C.6 再给强端点。

再记 $m_-=\inf G,\ m_+=\sup G$，有限截断上下端由一致收敛趋于这两数。任一严格介于截断上下端的非端点水平必被穿过，下密度界在该范围至少为 $1/(20W\ln2)$。对 $(m_-,m_+)$ 内任一紧支非负连续测试取极限，得
$$
h(t)\ge (20W\ln2)^{-1}\quad\text{几乎处处于 }(m_-,m_+),\qquad
 m_+-m_-\ge 6\sup_{x\in E} w_x>0 .                                 \tag{68.C5}
$$
最后的不等式直接用有限截断的最大跳高。均值为零，故 $m_-<0<m_+$。全证明只对有限截断数跳点，未假定无穷级数有相邻跳点。

## C.4 哪些日期检验足够

令 $\overline{\mathrm{BD}}(\mathcal D)=\limsup_{n\to\infty}\sup_{a\ge0}
\#(\mathcal D\cap[a,a+n))/n$，日期与平移均为整数。下列各项均与无逃逸等价，允许任意多个额外周期。

1. 存在 $\overline{\mathrm{BD}}(\mathcal D)>0$ 的日期集，$F_d$ 沿该集趋于某个实数，极限值无需指定。
2. 存在 $n_j\to\infty$、任意起点 $a_j$、任意中心 $c_j$ 和 $\epsilon_j\downarrow0$，使窗内 $|F_d-c_j|\le\epsilon_j$ 的比例有正的上极限。
3. 或者 $\limsup_d F_d\le0$，或者 $\liminf_d F_d\ge0$。更弱地，只需在某列长度趋于无穷的日期窗内，正部或负部的平均趋于零。

确实，第一项推出第二项，若 $E\ne\varnothing$，第二项可先取子列使 $c_j\to c$（$F_d$ 有界且取正比例的子列）。对固定 $\epsilon>0$ 用 (68.C2)–(68.C3) 于 $[c-2\epsilon,c+2\epsilon]$，再令 $\epsilon\downarrow0$ 即矛盾。第三项在有逃逸时由 (68.C5) 不可能成立。无逃逸时直接用 $F_d\to0$。单纯的**有号均值**沿任意长窗都无条件趋零，不能换成第三项中的单侧检验。即使只取一个固定模数的一个日期剩余类，沿该类检验连续长窗仍有相同结论，因为步长乘 $\gamma$ 仍无理。

### 补查三，删去快慢两端后的窗口

重查 distinct orbit zeta sums、Collatz interval compression、first crossings，参照 [#28 v3](https://rstation.ai/problems/collatz/papers/28) 的幂压缩以及 [#249](https://rstation.ai/problems/collatz/papers/249) 的首次越线。下面只用 [R39.1](R39_R40_signed_short_preimages.md) 的简单计数和 (67.20) 的真实段限制。要先定观察窗长，再取低目标截止，不能把起始日期也当作窗长。准备就绪。

## C.5 内部目标的版本

固定 $A>0,\ 0<\alpha<1/\theta$，其中 $\theta=\max((3/5)\log_2 3,H_2(3/5))<0.971$，例如取 $\alpha=1.02$。在长 $n$ 的任意日期窗中，(68.C1) 可以只留
$$
n^\alpha < y < (3/2)^d(1+d)^{-A}.                \tag{68.C6}
$$
此时统计量写作 $F_{d,n}^{\rm mid}$。有
$$
\lim_{n\to\infty}\sup_{a\ge0}\frac1n\sum_{d=a}^{a+n-1}
                |F_d-F_{d,n}^{\rm mid}|=0.                         \tag{68.C7}
$$
因此 (68.C2)、C.4 的第 2 项与第 3 项的单侧窗均值版本保持不变。这里只断言长窗观测等价，不能据此宣布每个低目标在每个晚日的峰都小。

上端用 (67.20)，对每个固定 $x$ 和充分大的 $d$，$x_d<(3/2)^d(1+d)^{-A}$。对 $x^{-\sigma}$ 求和支配即可。下端对入圈的每个固定 $x$ 用权趋零，再支配求和。对 $x\in E$，全部日期中 $x_d\le n^\alpha$ 的次数至多
$O((1+\ln n)n^{\alpha\theta})$。这是 R39.1 的无重复估计，常数与起点无关，也可直接把快捷轨在二进高度 $2^j$ 处的点各向前走 $j$ 日，像互异，分奇次不超过 $3j/5$ 的各个实高范围与其余字的二项尾。按所有 $j$ 求和后除以 $n$ 再乘 $4\sum x^{-\sigma}$，得所需的 $o(1)$。这给比 (67.17) 更慢增长端的**日期平均**处理，不需 #28 的非有效改进。对 $a=0$ 的前缀均值，还可以用 $d^\alpha$ 代替 $n^\alpha$ 作各日独立的下截止。

**停点。** #176 的正矩与 (67.17) 的单日最大值若趋零可直接排逃逸。这里一列长窗里的单侧上界或固定正比例上的聚集都足够，实质新要求是对明确的二进有理符号测试控制正部、负部或接近同一个值的日期比例。已有无条件有号均值为零，同时容许一个均值为零、横跨两号的绝对连续极限律。不能由均值直接推出正部均值为零。未得到真实三进递推所需的单侧界，也未排除非经典圈。

### 补查四，合并同一相位

回查 [#28 v3](https://rstation.ai/problems/collatz/papers/28) 的带奇次区间压缩。这里只需基础熵指数以上任意固定幂次，下面短证直接数不同相位，不调用该稿的额外幂改进。准备就绪。

## C.6 密度实际在强 $L^\sigma$

记 $h_0=H_2(1/\log_2 3)$。对所有 $\theta>h_0$，
$$
\#\{c_x\bmod1:x\in E,\ x\le X\}\ll_\theta X^\theta,\qquad
 \lambda_\sigma(A)\ll_{\sigma,\theta} W^{-1}
             |A|^{(\sigma-1)/(\theta+\sigma-1)}.                   \tag{68.C8}
$$
因此 $h\in L^p$ 对 $1\le p<1+(\sigma-1)/h_0$ 成立，特别 $p=\sigma$ 可取。对 $\sigma=2$ 可取 $p=2$。

**证明。** 对正整数 $a$ 的奇核在 $E$ 时，将其相位定义为该奇核的 $c$ 模 1。快捷偶步不改变此相位，奇步使相位加 $\gamma$，由 $xD_\infty(x)=(2^{e(x)}/3)Sx\,D_\infty(Sx)$ 直接给出。记第一式左端为 $P(X)$。只考虑 $h_0<\theta<1$，取 $1/2<r<1/\gamma$ 足够靠近 $1/\gamma$ 使 $H_2(r)<\theta$。对全部 $x\le X$ 读 $m=\lceil\log_2 X\rceil$ 个快捷步。奇次 $q>rm$ 的字按模 $2^m$ 编码至多给 $O(2^{mH_2(r)})$ 个整数。其余字的终点至多
$$
3^q 2^{-m}X+\sum_{j=1}^q 3^{q-j}2^{-(q-j+1)}
 \le 2\cdot 3^{rm}.
$$
其相位连同 $q$ 决定源相位。于是
$P(X)\le C X^{H_2(r)}+(m+1)P(C X^{r\gamma})$。
因 $r\gamma<1$，对充分大的 $X$ 以强归纳即得第一式。

在 C.3 中对 $x\le X$ 先合并同相位的跳高，每个合并跳点与 $A$ 的交长至多 $|A|$；余下各项按跳高之和付费，若与先前跳点重合则在其中单列其子段。故上界改为 $O_{\sigma,\theta}(W^{-1}(X^\theta |A|+X^{1-\sigma}))$。当 $|A|\le1$ 取 $X=|A|^{-1/(\theta+\sigma-1)}$，其余直接用概率上界。按 C.3 的水平集积分得所述增强。这里的相位数估计只需要有限短字，对逃逸集合的大小没有作先验假设。

**直接推论，双窗近等次数。** 取 $\sigma=2$，任意两列长度分别趋于无穷的连续日期窗，允许两窗相同或重叠。各独立均匀抽一日 $d,d'$。若有逃逸，对每个固定 $\epsilon>0$，
$$
\Pr(|F_d-F_{d'}|\le\epsilon)\ \longrightarrow\
 \int_{-\epsilon}^{\epsilon}\int h(t)h(t+v)\,dt\,dv
      =2\epsilon\big(\|h\|_2^2+o(1)\big)
                 \quad(\epsilon\downarrow0).                      \tag{68.C9}
$$
先用 (68.C2) 的乘积弱收敛，边界零质量，再用 $L^2$ 平移连续性。无逃逸时每个固定正容差的极限为 1。对各用自己窗长的 (68.C6) 同样成立。这里两日独立抽取，固定时差不在此列。此版把单窗的反集中幂次改成双窗线性率，未知中心消去，但仍缺实际递推下违反该线性率的证明。
