# R63 附录 C　按终点调整日期的非负稀疏测试

## 文献开工检查

2026-12-24 上海。沿用 [本轮主文的开工与补查六、七](R63_short_residues.md)。未来极小选择对照 [R50 (50.1)–(50.3)](R50_true_absorption.md)、[单边时钟 #324](https://rstation.ai/problems/collatz/papers/324)、[末次穿越及游走背景](https://www.math.univ-toulouse.fr/~bmallein/publications/theseBastienMallein.pdf)。本附录用实高度修正奇步盈余，使正权仅落在幂稀疏终点。仍查恰好 55% 向上取整的奇步数，读表日期由终点决定。下面核对从原始正整数倒数表恢复的总质量及相应的源高度。准备就绪。

## C.1 测试和极限

**L244。** 快捷映射 $T(2x)=x,\ T(2x+1)=3x+2$。$q_n(x)$ 数第 0 至第 $n-1$ 日的奇输入。令
$$
\gamma=\log_2 3,\quad \eta=11/20,\quad d=\eta-1/2=1/20,\quad
 \theta=1-\gamma/2,\quad \lambda=1-\gamma\eta,\quad h=d/\lambda,
 \qquad \kappa=\tfrac12\ln(4/3).
$$
$G$ 为最终到 1 的点集，$d_1$ 为其自然密度。对整数 $m\ge1$、$3\le z\le 2^{m/20}$，取
$$
\begin{split}
   n(z)&=m-\lfloor\log_2 z/\lambda\rfloor,\qquad k(z)=\lceil\eta n(z)\rceil,\\
   w_m(z)&=\left(\min_{1\le j\le m}
       \left[q_j(z)-j/2+h\log_2(T^jz/z)\right]\right)_+,\\
   A_{n,k}(z)&=\sum_{T^n x=z,\ q_n(x)=k}1/x.
 \end{split}                                                        \tag{63.C1}
$$
范围外令 $w_m(z)=0$。仅计算有限步，允许重复到达，未对日期或奇次做平均。权重的正部在最小值之后取。日期中的取整可用正整数幂比较，$\log_2 z\ge\lambda a$ 等价于 $z^{20}3^{11a}\ge 2^{20a}$。

有
$$
\boxed{\quad P_m:=\sum_{3\le z\le2^{m/20}}w_m(z)A_{n(z),k(z)}(z)
                      \ \longrightarrow\ \kappa(1-d_1).\quad}        \tag{63.C2}
$$
任意 $Y\ge1$，有 $\#\{z\le Y:w_m(z)>0\}\ll Y^{H_2(\eta)}$，其中 $H_2$ 为二元熵，$H_2(\eta)<1$。权有绝对上界，所有项非负。由 V005，$\liminf P_m=0$ 等价于 G001。这里只证明了极限表达式，未得到趋零上界。

**源的尺度。** 记 $R(x,n)=\prod_{0\le j<n,\ T^j x\ {\rm odd}}(1+1/(3T^jx))^{-1}$。每条计入的路径满足
$$
x=z2^{n(z)-\gamma k(z)}R(x,n(z)),\qquad
       -\gamma\le\log_2 z+n(z)-\gamma k(z)-\lambda m<\lambda .
                                                                    \tag{63.C3}
$$
故所有源均 $\le2^{\lambda m+\lambda}$。路径各点不重复时，[R39.1](R39_R40_signed_short_preimages.md) 给 $R\ge c>0$，于是全部这类源在同一个常数倍区间 $c2^{\lambda m-\gamma}\le x\le2^{\lambda m+\lambda}$。固定额外圈的主要来源却在指数更低处，见 C.5。

## C.2 权重的两个性质

对一条轨道记
$$
F_t(x)=q_t(x)-t/2+h\log_2 T^t x,\qquad y_t=T^t x.
$$
在目标范围内，$w_m(y_t)=(\min_{1\le j\le m}F_{t+j}-F_t)_+$。取 $j=1$ 即得 $w_m\ll1$，偶数权恒为零。对同一 $x$ 的全部 $0\le t<m$，非空区间
$$
[F_t,F_t+w_m(y_t))                                \tag{63.C4}
$$
两两不交，因为稍后的 $u<m$ 有 $F_u\ge F_t+w_m(y_t)$ 对每个较早的正权 $t$ 成立。这个结论允许轨道重复经过同一终点。

在壳 $2^r\le z<2^{r+1}$ 上，$r\le m/20$。有 $T^i z\ge2^{-i}z$，故头 $r$ 日的修正对数和为 $O(\sum_{i<r}2^i/z)=O(1)$。因此
$$
q_r(z)-r/2+h\log_2(T^rz/z)
         =(1+h\gamma)(q_r(z)-\eta r)+O(1).
$$
权为正时 $q_r(z)\ge\eta r-O(1)$。每个长 $r$ 的奇偶字在该壳恰有一个整数源，因逐步奇偶分支对应模 $2^r$ 的各唯一类。二项尾计数给 $O(2^{H_2(\eta)r})$，加总各壳即得稀疏性。

## C.3 统一删去高源

令 $b_s(j)=2^{-s}\binom{s}{j}$，非法指标为零。用
$$
g(x)=\frac{3\,1_{x\equiv2(3)}}{2x-1}-\frac1{2x}
$$
及偶奇前驱的一步倒数分解，不扣回返，得到
$$
\begin{split}
 P_m&=\sum_z w_m(z)b_{n(z)}(k(z))/z+\sum_{x\ge1}g(x)K_m(x),\\
 K_m(x)&=\sum_{\substack{0\le t<m,\ 3\le y_t\le2^{m/20}\\ t<n(y_t)}}
 w_m(y_t)\ b_{n(y_t)-1-t}\big(k(y_t)-1-q_t(x)\big).
 \end{split}                                                        \tag{63.C5}
$$
事实上 $A_{n+1,k}(z)$ 的第一步偶支给 $A_{n,k}(z)/2$，奇支给 $A_{n,k-1}(z)/2$ 加第 $n$ 日奇次 $k-1$ 的 $g$ 推前。迭代并代入逐终点选取的 $(n,k)$ 即得。这里 $0.60m<n(z)\le m$，第一项为 $O(m e^{-c m})$。

**较早日期。** 取 $\epsilon=1/100$，先只看 $t\le n(y_t)-\epsilon m$。在每个核中，二项参数与其中心的偏差为
$$
k(y_t)-1-q_t-\tfrac12(n(y_t)-1-t)=d m-F_t+O(1).
$$
使用二项点概率高斯上界，此部分的核和至多
$$
C\sum_t \frac{w_m(y_t)}{\sqrt m}
                      \exp\!\left(-c(F_t-dm)^2/m\right)\ll1.         \tag{63.C6}
$$
最后一步在互不重叠的 (63.C4) 上积分，区间宽一致有界。相同估计还把 $|F_t-dm|>A\sqrt m$ 的部分控制在 $O(e^{-c'A^2})$，$A\ge1$。

**较晚日期。** 若 $t>n(y_t)-\epsilon m$ 且核非零，则 $q_t\le k(y_t)-1$。终点至少为 3，沿途不可能进过经典圈。每个奇输入 $u\ge3$，对应的分子乘子 $3+1/u\le10/3$，故
$$
\log_2 x\ge t+\log_2 y_t-q_t\log_2(10/3)
    \ge (1-\eta\log_2(10/3))n(y_t)-\epsilon m-O(1)>m/100
$$
对大 $m$ 成立。晚核和可粗用 $O(m)$。

**全部壳的误差。** (63.C5) 的第二项只涉及 $x\le2^{1.05m}$，因 $x\le 2^t y_t$。在 $2^r\le x<2^{r+1}$ 取 $s=\lfloor r/200\rfloor$。$t<s$ 时，$k-n/2\ge .03m$，而 $s\le .006m$，因而各核指数小，所有这些项即使逐源取绝对值也只付 $O(m^2e^{-cm})$。$t\ge s$ 时，整个内和及早晚分割均由 $(T^s x,q_s(x))$ 决定，包括根据终点选择的额外 $m$ 日测试。由 [R54 (54.12)–(54.13)](R54_new_mass.md) 和 [R55 (55.11)](R55_boundary_mass.md)，该壳先按此二元组汇总 $g$ 再取绝对值，其和为 $O(\exp[-c\ln^2(2+r)])$。早段乘 (63.C6) 的常数求和。晚段只在 $r\ge m/100-1$ 出现，乘 $O(m)$ 后仍趋零。因此
$$
P_m=\sum_{x\le2^M}g(x)K_m(x)
            +O(\exp[-c\ln^2(2+M)])+o_{m\to\infty}(1).                \tag{63.C7}
$$
可在边界壳取部分区间。所有估计允许再按任意终点子集筛选，特别是一个固定圈。若同时对每个终点取绝对值再求和，不可逐终点重复使用同一份大源误差。

## C.4 固定源上的正核恰好收满一单位

固定 $x$。若 $x\in G$，则在经典圈外只有有限多个日期，各项指数小，故 $K_m(x)\to0$。否则每个 $T^u x\ge3$，由 $T^u x\le x(10/3)^{q_u}2^{-u}$ 得
$$
F_u\ge (1/\log_2(10/3)-1/2)u-O_x(1)>.075u-O_x(1).
$$
取固定 $A>0$，令 $I_m=[dm-A\sqrt m,dm+A\sqrt m]$。对充分大 $m$，每个 $v\in I_m$ 都有最后一个 $F_t\le v$ 的日期，且 $t<m$。因为 $F_0$ 固定而 $u\ge m$ 时已高于整个窗口。该 $t$ 满足 $F_{t+j}>v$ 对所有 $j\ge1$ 成立。又 $F_{t+1}-F_t$ 有绝对上界，故 $F_t=v+O(1)$。下面证明这些日期的目标确在范围内，且 $t\le n(y_t)-\epsilon m$。由此每个 $v\in I_m$ 落入某个被计入的 (63.C4)，与不交性合用得到精确覆盖。

**逃逸。** 轨道无重复，修正总量一致有界。写 $L=\log_2 y_t$，则
$$
L=\gamma q_t-t+O_x(1),\qquad
 F_t=\theta q_t+(1/2+h)L+O_x(1)
     =\frac\theta\gamma\,t+\frac{\theta}{\gamma\lambda}L+O_x(1).
$$
因 $t\ge q_t$，有 $L\le(\gamma-1)q_t+O_x(1)$，所以 $F_t\ge (1/(2(\gamma-1))+h)L-O_x(1)$。在 $F_t=dm+O_A(\sqrt m)$ 内，
$$
L\le (0.041)m+O_{x,A}(\sqrt m)<m/20,\qquad
       n(y_t)-t=\frac{\lambda}{\theta}\,m+O_{x,A}(\sqrt m).           \tag{63.C8}
$$
这解释了为何要让读表日期随终点移动。固定同一天会让不同末次过线所余的二项方差可能相差线性量。

**额外圈。** 若 $x$ 最终落到额外圈 $\mathcal C$，圈长 $\ell$，每周有 $i$ 个奇输入，令 $\alpha=i/\ell$。由一周连乘，
$$
1/\log_2(10/3)\le\alpha<1/\gamma .
$$
在所取窗口，$t\to\infty$，终点已在该圈，$L=O_x(1)$，$F_t=(\alpha-1/2)t+O_x(1)$。因此
$$
n(y_t)-t=\xi_{\mathcal C}m+O_{x,A}(\sqrt m),\qquad
      \xi_{\mathcal C}=1-\frac{d}{\alpha-1/2}>0.33.                   \tag{63.C9}
$$
(63.C8) 和 (63.C9) 同时证明所需目标范围与日期余量。两种情形的剩余长度系数通常不同。

**积分。** 将相应系数记为 $\xi$，在窗口内由二项局部极限定理或 Stirling 一致得到
$$
b_{n(y_t)-1-t}(k(y_t)-1-q_t)
   =m^{-1/2}\sqrt{\frac{2}{\pi\xi}}
             \exp\!\left(-\frac{2(F_t-dm)^2}{\xi m}\right)
        +o_{x,A}(m^{-1/2}).
$$
窗口内的权和 $O_A(\sqrt m)$，因为 (63.C4) 不交。把宽度除以 $\sqrt m$，这组区间在 $[-A,A]$ 的最大网格趋零。边缘被截的至多两个区间只付 $O(m^{-1/2})$。因此内核和在该窗上的极限为
$\int_{-A}^{A}\sqrt{2/(\pi\xi)}\,e^{-2u^2/\xi}\,du$。由 (63.C6) 放开 $A$，固定 $x$ 的晚段已为空。无论取哪种 $\xi$，全积分都为 1。即
$$
K_m(x)\longrightarrow 1_{x\notin G}.             \tag{63.C10}
$$
现在先令 $m\to\infty$，再在 (63.C7) 放开 $M$。对沿 $T$ 不变且有自然密度的集合 $D$，[R61 (61.21) 的调和消去](R61_prefix_cutoff.md) 给按整数递增求和的 $\sum_{x\in D}g(x)=\kappa d(D)$。用 $D=\mathbb N_{>0}\setminus G$ 即证 (63.C2)。若只保留固定额外圈 $\mathcal C$ 上的终点，(63.C10) 换成进入该圈的指示，得到该圈测试总量趋于 $\kappa d_{\mathcal C}$，其中 $d_{\mathcal C}$ 是进入该圈的正整数自然密度。

## C.5 固定额外圈的源高度定位

若存在额外圈，记
$$
\omega=i-\ell/2>0,\qquad D=\ell-\gamma i>0,\qquad
   E_{\mathcal C}=\frac{dD}{\omega}>0,\qquad
   \lambda-E_{\mathcal C}=\theta\xi_{\mathcal C}.
$$
在 (63.C2) 中只保留一个固定额外圈 $\mathcal C$ 的终点，按每条路径 $w_m(z)/x$ 归一为概率。该圈密度为正，由 V005 应用于任一圈上非三倍数即可。则
$$
\boxed{\quad
 \frac{\log_2 x-\theta\xi_{\mathcal C}m}{\sqrt m}
      \ \Longrightarrow\
       \mathcal N\!\left(0,\frac{D^2\xi_{\mathcal C}}{4\omega^2}\right).
       \quad}                                                       \tag{63.C11}
$$
因此这类来源的主体比 (63.C3) 的简单源低 $E_{\mathcal C}m+O_{\mathbb P}(\sqrt m)$ 比特。极限只对固定圈声称。

**证明。** 对 $z\in\mathcal C$，按首次到 $z$ 后绕圈的整周数 $a\ge0$ 分组。写 $n=n(z), k=k(z), r=n-a\ell,\ v=k-ai$。这一组的原始倒数质量恰为首次层 $A^*_{r,v}(z)$。固定圈的中央局部式为
$$
A^*_{r,v}(z)=\kappa d_{\mathcal C} b_r(v)+o(r^{-1/2})
              \quad (|v-r/2|\le B\sqrt r,\ B\ \text{固定}).          \tag{63.C12}
$$
为说明周期目标的校正，使用 [R62 (62.30)–(62.31)](R62_signed_losses.md)。初项和回返扣项合为 $(b_r(v)-b_{r-\ell}(v-i))/z=O_{\mathcal C,B}(1/r)$。在来源到达日 $t>(1-\epsilon)r$ 时，核非零要求其奇次 $\le v-1$，故来源至少 $2^{cr}$，由 C.3 晚段同样的不等式即可。由 (62.30) 这些整格的误差为任意幂小。其余二项核 $O(r^{-1/2})$，(62.30) 允许先截有限小源再放开。每个固定小源仅使二项核平移固定量，而全部曾到 $z$ 的来源按递增顺序求 $g$ 的和正是 $\kappa d_{\mathcal C}$。这证明 (63.C12)。

取 $a=dm/\omega+s\sqrt m$，在任意固定有界的 $s$ 窗中，$r=\xi_{\mathcal C}m+O(\sqrt m)$，$v-r/2=-\omega s\sqrt m+O(1)$。依 (63.C12)，每组的质量乘 $\sqrt m$ 一致趋于
$$
\kappa d_{\mathcal C}\sqrt{\frac{2}{\pi\xi_{\mathcal C}}}\,
                     e^{-2\omega^2s^2/\xi_{\mathcal C}} .
$$
当 $m\ge\ell$ 且范围已含全圈，$\sum_{z\in\mathcal C}w_m(z)=\omega$。事实上，取圈上一点起步，令 $H_t=\min_{u\ge t}F_u$。因 $F_{u+\ell}=F_u+\omega$，未来最小值在一周内取到，$w_m(y_t)=H_{t+1}-H_t$，加满一周即得。对 $a$ 求黎曼和并按终点权重求和，上式密度再乘 $\omega$ 后的全积分为 $\kappa d_{\mathcal C}$，恰等于 C.4 已证的整圈总量极限。由非负性，先取任意固定窗口再放开即可控制全部窗外来源。故 $s$ 的极限为方差 $\xi_{\mathcal C}/(4\omega^2)$ 的中心正态。首次到 $z$ 前修正对数和一致有界，此后每周增加 $D$。由 (63.C3)，$\log_2 x=\lambda m-aD+O(1)$，即得 (63.C11)。

**未闭合处。** 终点的个数虽幂稀疏，来源仍可能在许多终点上集中。用每点 $O(m^{-1/2})$ 的首次层界直接求和，既付不起指数多个终点，也漏掉 (63.C11) 的重复部分。尚需对 (63.C2) 的实际正权总量证明某个无界子列上的 $o(1)$。
