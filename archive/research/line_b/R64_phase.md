# R64 附录 A　每个起点只计一次的逆字表

沿用[本轮开工与补查二、三](R64_sparse_cuts.md)、[R63 (63.1)–(63.8)、(63.22)](R63_short_residues.md) 和 [R63 附录 C](R63_positive_test.md)。全篇用真实正整数、快捷映射 $T$。$q_t$ 数第 0 至第 $t-1$ 日的奇输入。写
$$
\gamma=\log_2 3,\quad\eta=11/20,\quad\lambda=1-\gamma\eta,\quad
 \theta=1-\gamma/2,\quad\kappa=\theta\ln2,\quad
 K=\theta/\lambda,\quad c=\gamma/(20\lambda)=K-1 .
$$
$N_{n,k}(z)$ 数 $T^nx=z,\ q_n(x)=k$ 的所有正整数 $x$，等价地数 R63 开头的全部合法逆字。下文不对 $x$ 加额外截止，不给不同起点加不同权。沿用 (63.6) 的 $G_D$，令 $\mathcal G=\sum_{D\ {\rm 逃逸}}G_D$。该和收敛，按 V005 和 (63.6)，它为零当且仅当没有逃逸。不能直接用 $\kappa d_{\rm esc}$ 代换它。

## A.1 一张表和一个实相位

**L248。** 令
$$
H_t(x)=20q_t(x)-11t,\qquad
 h_z=\min_{1\le j\le m}H_j(z),\qquad
 Y_m=\{3\le z\le 2^{m/20}:h_z>0\}.
$$
在 $Y_m$ 上 $1\le h_z\le9$。每个 $z$ 查 $0\le u<h_z$ 的整数 $u$。每次只取一个日期 $n$，令
$$
\begin{split}
 n&=\max\{j\in\mathbb Z:j\le m-\log_2z/\lambda-cu,\ 
                                   -11j\equiv8-u\pmod {20}\},\\
 k&=\lceil\eta n\rceil=(11n+8-u)/20,\qquad
 s=m-\log_2z/\lambda-cu-n\in[0,20).
 \end{split}                                                       \tag{64.A1}
$$
只用充分大 $m$，此时 $0.60m<n\le m$。和 (63.23) 中 $n_z$ 的差有绝对常数界。日期及任意有理端点的相位测试可用整数幂比较。例如 $s\ge0$ 等价于 $z^{20}3^{u+11(m-n)}\le 2^{20(m-n)}$。

对 $I=[a,b)\subset[0,20)$，$a<b\le20$，写
$$
S_m(I)=2^{-\lambda m}\sum_{z\in Y_m}\sum_{0\le u<h_z}
                   1_{s\in I}N_{n,k}(z),\qquad
 J(I)=2^{-\lambda a}-2^{-\lambda b}.
$$
整张表计入的真实起点两两不同。固定相位窗有
$$
\boxed{\qquad
 \lim_{m\to\infty}\frac{S_m(I)}{J(I)}
             =2^{-8\gamma/20}\frac{\mathcal G}{\kappa} .\qquad}       \tag{64.A2}
$$
特别可用全窗 $[0,20)$。这是另一套日期的极限，未断言 (63.23) 原日期的无权计数有同一极限。

**单射。** 被计起点满足 $H_n(x)=8-u\le8$。对 $1\le j\le m$，有 $H_{n+j}(x)\ge8-u+h_z>8$。因此它不可能在更晚日期再出现，同日则 $z=T^nx$ 和 $u=8-H_n(x)$ 都唯一。这里的 8 使全部九种可能的超越量仍给 $k=\lceil\eta n\rceil$。还可直接核对
$$
\begin{split}
 U_{n,k}(z)&=3^k2^{-n}N_{n,k}(z)/z,\qquad
 W_n(x)=3^{q_n(x)}x/(2^nT^nx),\\
 2^{-\lambda m}N_{n,k}(z)&=2^{-8\gamma/20-\lambda s}U_{n,k}(z),\\
 x&=2^{\lambda m-8\gamma/20-\lambda s} W_n(x).
 \end{split}                                                       \tag{64.A3}
$$
所以相位限制的是 $x/W_n(x)$ 的位置。对含重复点的路径，不能据此给 $x$ 同样窄的下界。

## A.2 旋转的计数误差

记 $[v]_{20}$ 为 $v$ 在 $[0,20)$ 中的代表。取无理数
$$
\beta=-(11+c)/20=(6\gamma-11)/(20-11\gamma).
$$
无理性由 $2^j\ne3^i$（正整数 $i,j$）和此分式的一一性得到。设 $p/q$ 既约且 $|\beta-p/q|\le q^{-2}$。给连续 $N$ 个整数 $l$ 配上不增的 $0<w_l\le1$。设
$$
s_l=[20\beta l+\rho+\lambda^{-1}\log_2 w_l]_{20}.
$$
任意实数 $\rho$、任意相位窗 $I$ 都有
$$
\left|\sum_l w_l 1_{s_l\in I}-\frac{|I|}{20}\sum_l w_l\right|
                       \ll N/q+q .                                  \tag{64.A4}
$$
指示函数换成 $2^{-\lambda s_l}1_{s_l\in I}$ 时，右侧不变，平均值换成 $J(I)/(20\lambda\ln2)$。这是把该单调因子分层积分得到的。

**证明。** 分成 $q$ 格的整块和一个余块。整块先固定首格相位，用 $p/q$ 推进，得到间距 $20/q$ 的等距格。若块首尾权为 $w_0,w_1$，真实相位与之相差至多 $20/q+\lambda^{-1}\log_2(w_0/w_1)$ 的圆周距离。只有窗端点的相应邻域能改变读数。先用首权再换回真权，每块误差
$$
\ll 1+q w_0\min(1,\lambda^{-1}\log_2(w_0/w_1))+q(w_0-w_1)
 \ll 1+q(w_0-w_1).
$$
加总用单调性，余块按 $q$ 计。若只选了部分整数 $l$，而只需上界，可在缺口把 $w_l$ 作常数延拓，保持不增，再按非负性补全。不能用补全去作下界。

## A.3 压后来源的精确中心与一致尾估计

对每个表项把 [R63 (63.1)](R63_short_residues.md) 乘 (64.A3) 的因子和相位指示。记 $b_j(i)=2^{-j}\binom ji$，非法指标给零。按起点壳 $2^r\le x<2^{r+1}$，先走 $\sigma=\lfloor r/200\rfloor$ 步，压到 $y=T^\sigma x,\ i=q_\sigma(x)$。与 R63 的 $s$ 区别，这里 $\sigma$ 表示压缩长度，$s$ 始终是相位。对 $t\ge\sigma$ 用
$$
\begin{split}
 z_t=T^{t-\sigma}y,\quad Q_t=i+q_{t-\sigma}(y),\quad
 w_t=W_{t-\sigma}(y),\qquad H_t=20Q_t-11t,\\
 f_{r,y,i}=\frac{3^i}{2^\sigma y}
 \sum_{\substack{x\text{ 在该壳}\\T^\sigma x=y,\ q_\sigma(x)=i}}
 \tfrac12(3\,1_{x\equiv2\bmod3}-1).
 \end{split}
$$
每个合法的 $z=z_t,t<n,u$ 的项是
$$
f_{r,y,i}\, w_t\,2^{-8\gamma/20-\lambda s}1_{s\in I}
                  b_{n-1-t}(k-1-Q_t).                               \tag{64.A5}
$$
由 (63.2)、(63.22) 所用的 [R54](R54_new_mass.md) 和 [R55](R55_boundary_mass.md) 壳估计，
$\sum_{r\ge P,y,i}|f_{r,y,i}|\le\Phi_P=C\exp[-c_0\ln^2(2+P)]$。

首项及 $t<\sigma$ 的费用指数小，$t>n-m/100$ 的总费用为 $O_B(m^{-B})$ 对每个固定 $B>0$ 成立。具体地，首项只需按 $1/z$ 求和，所有来源 $x\le2^tz_t\le2^{1.05m}$，故 $\sigma\le .006m$，早于压缩日时 $k-n/2\ge.03m$ 给线性余量，按 $1/x$ 求和即可。晚段若核非零，$Q_t\le k-1$，路径未经过 1、2，故
$$
\log_2 x\ge t+\log_2 z_t-Q_t\log_2(10/3)
 \ge (1-\eta\log_2(10/3))n-m/100-O(1)>m/100 .
$$
按大壳压缩后乘 $9m$ 即可。全部限制都由压后来源决定。这里只需 (63.C5)–(63.C7) 的同一估计，$n$ 移动 $O(1)$ 不影响余量。

对给定来源的选中日记 $l=H_t+u$，再置
$$
\alpha_t=\frac{\log_2 y+\sigma-\gamma i-\log_2 w_t}{\lambda}.
$$
仿射高度关系、日期同余及核偏差给出精确式
$$
\begin{split}
 \log_2 z_t/\lambda&=\alpha_t+cH_t-t,\qquad n-t=m-cl-\alpha_t-s,\\
 n-t&\equiv-11(8-l)\pmod {20},\qquad
 s=[m+88+20\beta l-\alpha_t]_{20},\\
 k-1-Q_t-\tfrac12(n-1-t)&=(m-Kl-\alpha_t-s-2)/20 .
 \end{split}                                                       \tag{64.A6}
$$
第一式保留了 $\sigma-\gamma i$，丢掉它会移动不同壳的中心。若 $t<t'\le m$ 两日都有项，$H_{t'}\ge H_t+h_{z_t}$。故 $l$ 随 $(t,u)$ 字典序严格递增，$w_t$ 不增，可以用 (64.A4)。

令 $e_m(q)=1/q+q/\sqrt m$。每个来源在 $t\le n-m/100$ 上，去掉 $f_{r,y,i}$ 后的非负核总和至多
$$
C\big(|I|+e_m(q)\big).                     \tag{64.A7}
$$
事实上 $w_t<m^{-2}$ 的部分粗计 $O(m^{-1})$。其余令 $\alpha_0'=(\log_2 y+\sigma-\gamma i)/\lambda$，则 $\alpha_t-\alpha_0'=O(\log m)$。按 $l$ 距离 $(m-\alpha_0')/K$ 每 $\sqrt m$ 一块分组。第 $j$ 块的二项点核由 (64.A6) 至多 $C m^{-1/2}\exp(-c_1 j^2)$，两侧分开编号 $j=0,1,\ldots$。每块补齐缺格，用 (64.A4) 后加总即得 (64.A7)。只取距中心 $A\sqrt m$ 外的项另得因子 $O(e^{-c_2 A^2})$，加上删去的 $O(m^{-1})$。这些估计不随来源变化，因而大壳总误差至多
$$
O\big((|I|+e_m(q))\Phi_P\big)+O_B(m^{-B}).                           \tag{64.A8}
$$

## A.4 固定来源把整个中心窗填满

设 $I=I_m$，且有上述逼近分母 $q=q(m)$ 满足 $e_m(q)=o(|I|)$。先证在这些日期上 (64.A2) 仍成立。固定 $P$ 后只余有限壳，可展开回各个真实来源 $x$，即在 (64.A6) 取 $y=x,\ \sigma=i=0$。若最终入圈，$W_t(x)$ 在入圈以后指数衰减，$t\le m/100$ 时二项核又指数小。该来源除以 $J(I)\asymp |I|$ 后趋零，因为 $e_m(q)\ge2m^{-1/4}$。

若 $x$ 逃逸，$W_t(x)\to W_\infty(x)>0$，$\alpha_t$ 有有限极限。固定 $A>0$。每个
$$
|l-m/K|\le A\sqrt m                          \tag{64.A9}
$$
的整数水平恰好有一对 $(t,u)$ 在测试相位以前将它覆盖。证明如下。由 [R39.1](R39_R40_signed_short_preimages.md) 与 $T^t x\ge1$，
$$
H_t(x)\ge(20/\gamma-11)t-O_x(1).
$$
该斜率大于 $1/K$。取最后一个 $H_t(x)\le l$ 的日期，必有 $t<m$。下一步使 $H$ 上升 9，故 $u=l-H_t(x)\in[0,8]$ 且 $h_{z_t}>u$。由 $t\ge(l-8)/9$ 和 (64.A6)，
$$
\log_2 z_t\le(\gamma/20-\lambda/9)l+O_x(1)<.041m,\qquad
 n-t=m/K+O_{x,A}(\sqrt m).
$$
逃逸轨上每点至少 3，故全部条件满足。唯一性由前述水平不交给出。

在 (64.A9) 内写 $v=(l-m/K)/\sqrt m$。由 (64.A6) 与二项局部极限，一致有
$$
b_{n-1-t}(k-1-q_t(x))
 =m^{-1/2}F(v)+o_{x,A}(m^{-1/2}),\qquad
 F(v)=\sqrt{2K/\pi}\exp(-2K^3v^2/400).
$$
相位选中后的权和由 (64.A4) 至多 $O_A(\sqrt m\, |I|)$，所以局部误差合计 $o_{x,A}(|I|)$。在任一固定的 $v$ 子区间，(64.A4) 的误差为 $O_A(\sqrt m/q+q)=o(\sqrt m\, |I|)$，可先把 $F$ 用阶梯函数夹住，应用带 $2^{-\lambda s}$ 的计数式。相位中的 $w_t$ 保持原值，只有平均项中的 $w_t$ 才换成极限。于是去除 $g_0(x)/x$ 后，该中心窗的核和除以 $J(I)$ 收敛到
$$
2^{-8\gamma/20}\frac{W_\infty(x)}{20\lambda\ln2}
                       \int_{-A}^{A}F(v)\,dv .
$$
用 (64.A7) 后的高斯尾放开 $A$，全积分是 $20/K$。固定来源的极限因此为 $2^{-8\gamma/20}W_\infty(x)/\kappa$。按壳加回 $g_0(x)/x$，再由 (64.A8) 放开 $P$，(63.6) 即给 (64.A2)。固定窗可对每个 $m$ 取分母趋于无穷且不超过 $m^{1/4}$ 的连分数收敛分数，故 L248 得证。

## A.5 收缩相位窗及临界宽度

**L249。** 上述证明给出三项结论。

1. 对可移动相位窗，只要有既约 $|\beta-p/q|\le q^{-2}$ 满足 $1/q+q/\sqrt m=o(|I_m|)$，就有 (64.A2) 的同一极限。这包括全日期 $|I_m|\ln m\to\infty$ 的情形，也包括沿逼近分母 $q\to\infty,\ m=q^4$ 时的 $|I_m|m^{1/4}\to\infty$。
2. 取任意一列这样的逼近分母 $q\to\infty$，令 $\mathcal M_q=\{q^2,\ldots,2q^2-1\}$，在这批日期内统一取 $I_q=[0,80/q)$。则
$$
\boxed{\quad
 \text{无逃逸}\quad\Longleftrightarrow\quad
 \liminf_{q\to\infty}\frac1{q^2}\sum_{m\in\mathcal M_q}
                                  q S_m(I_q)=0 .\quad}              \tag{64.A10}
$$
   该日均总为 $O(1)$，无逃逸时趋于零。
3. 无逃逸时，对每个 $\epsilon>0$，$qS_m(I_q)>\epsilon$ 的日期只有 $o(q^2)$ 个。若有逃逸，则存在 $c_*>0$，除 $o(q^2)$ 个日期外均有 $q S_m(I_q)\ge c_*$。这里的“几乎每一天”只指所选日期批次内的相对比例趋于 1。临界宽度没有断言逐日收敛或日均的确切常数。

**第一项的全日期例。** 取 $L=\lfloor m^{1/4}\rfloor$，用抽屉原理并约分，得到 $1\le q\le L,\ |q\beta-p|\le1/L$。因 $\beta=(6\gamma-11)/(20-11\gamma)$，有 $|q\beta-p|\gg\exp(-Cq)$。事实上分子为 $(6q+11p)\gamma-(11q+20p)$，两个整数系数不同时为零且均为 $O(q)$。乘 $\ln2$ 后是两个不同正整数的对数差，清掉负幂后这两个整数至多 $\exp(Cq)$。故 $q\gg\ln m$，符合第一项。沿 $m=q^4$ 则直接代入。

**临界宽度的日均上界。** 对 (64.A5) 中每个压后来源，暂去掉 $f_{r,y,i}$。只处理 $t\le n-m/100$，其他部分已由 A.3 删去。用同一个压缩长度覆盖整批日期。把 $t$ 分成 $[0,q^2)$、$[q^2,2q^2)$ 两段，仅取 $t\ge\sigma$。对每一段用共同候选
$$
z_t\ge3,\qquad
 0\le u<\min_{1\le j\le q^2}H_j(z_t).
$$
这是原表中会出现的 $(t,u)$ 的超集，特意去掉了随 $m$ 变化的高度上限。每段内 $l=H_t+u$ 仍严格递增，跨度 $O(q^2)$。再按 $m\bmod20$ 分组，给定 $(t,u)$ 时 (64.A6) 的 $s$ 在该组中恒定。该对在组中所有合格日期的二项核之和至多
$$
\frac Cq\sum_{m\in\mathcal M_q}
       \exp\!\left(-c_3(m-Kl-\alpha_t-s-2)^2/q^2\right)\ll1.
$$
所以每段每组只须估计 $\sum_{t,u}w_t1_{s\in I_q}$。补全缺格，用 (64.A4) 至多 $C(q^2|I_q|+q)=O(q)$。全部日期的总费用乘 $q/q^2$ 后一致有界。于是 $r\ge P$ 的壳贡献绝对值为 $O(\Phi_P)+o(1)$。固定来源若最终入圈，仍由 A.4 的指数估计得到零极限。若无逃逸，先取有限来源再放开即得日均趋零，按非负性也得第三项的前半。

**临界宽度的逐日下界。** 若有逃逸，固定一个逃逸起点 $x$，设分量为 $D$。沿这条轨道把各个足够大的 $l$ 指派到最后一个 $H_t(x)\le l$ 的日期。这一指派与 $m$ 无关，$t=t(l)$ 不减且趋于无穷。把整数轴分为 $[jq,(j+1)q)$ 的整块，只看与 $[q^2/K,2q^2/K]$ 相交的块。其上 $\alpha_{t(l)}$ 不减且总变差为 $o(1)$，因为 $W_\infty(x)>0$。故块内变差大于 $1/q$ 的坏块只有 $o(q)$ 个，中心 $m/K$ 落入坏块的日期只有 $o(q^2)$ 个。

对其余每个 $m$，取包含 $m/K$ 的好块。所有 $l$ 满足 (64.A9) 且 $A=1$，逐一给出合法的 $(z_t,u)$。在此块，真实相位与用块首相位和斜率 $20p/q$ 得到的等距格相差至多 $21/q$。等距格必有一点在 $[30/q,50/q]$，所以至少有一个真相位落在 $[0,80/q)$。该项在 $t\to\infty,\ n-t\sim m/K$ 上，由 [R63 (63.8)](R63_short_residues.md) 和 (64.A6) 得
$$
U_{n,k}(z_t)=G_D b_{n-t}(k-q_t(x))+o(m^{-1/2})
                  \gg G_D/\sqrt m.
$$
此处 $k=\lceil\eta n\rceil$，核偏差为 $O(\sqrt m)$，(63.8) 的证明适用于任一这样的逃逸尾点序列，故下界对这些好日期一致。V005 与 (63.6) 保证 $G_D>0$。其余表项非负，(64.A3) 给 $qS_m(I_q)\ge c_*>0$，得第三项后半和 (64.A10) 的逆向。

**余下问题。** (64.A10) 把相位限制到了和单格二项概率同阶的宽度。此时一个合格终点上的一格真实逆字就能维持所需的正下界。尚未证明这些格在共同的日期批次上具有所需的额外节省，因而没有推出 (63.23) 的小 $o$。
