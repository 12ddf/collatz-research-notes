# R65 临界前缀的余 3 上界与有向和

## 接续卡

2026-12-24 上海。[全图](../ROUTE_REVIEW_R65.md) · [普通一位](R65_ordinary_bit.md) · [偏置](R65_tilt.md) · [频率链](R65_resonance.md) · [整数检查](../../runs/R65_critical_sign.md) · [F-52](../FAILURE_ARCHIVE.md)。

- 最短结果在附录 A (65.A2)。前 $\lfloor(4/3)^m\rfloor$ 个正整数各走 $2m$ 天，到 1 继续。若有任何例外，当天奇数比例的下极限严格大于一半。还缺某无界子列的上界。
- 频率线按 §65.1–2、附录 C、§65.3–6 阅读。(65.19) 对每个日期给有界误差。(65.25) 只查一个单侧核相隔两天的差，仍缺其非负下极限。#353 有非零和单侧反演先例。
- 附录 B (65.B8) 用公平下尾作分母，实际相对比例趋于经典密度。附录 A 后半区分原信号及掩码后的大频率贡献。
- 本轮原目标 (64.19) 的余 3 子列上界仍未证明。全篇工作证明，未独立复核。

## 文献开工检查

2026-12-24 上海。已读 [STATE](../../../open/README.md)、[L246–256](../../03_CLAIMS.md)、[F-51](../FAILURE_ARCHIVE.md)、[T005](../../tasks/T005_effective_mass.md)、[R64](R64_sparse_cuts.md) 与[全图](../ROUTE_REVIEW_R64.md)。$T(2x)=x,T(2x+1)=3x+2$，全程继续。令 $n=2m,\ X_m=\lfloor(4/3)^m\rfloor,\ \gamma=\log_2 3,\ \theta=1-\gamma/2$。求一个无界子列
$$
\#\{1\le x\le X_m:T^nx\equiv3\bmod4\}\le X_m/8+o(X_m).
$$
对照 (64.11) 两种余数之差、(64.20)–(64.25) 实侧相位与反射。检查可否利用真实正整数限制或把固定 $c$ 的 Fourier 和联到整体，另查 (64.C9)、(64.C15) 的单侧奇次与真实后缀。不能丢弃全程最低点之后的质量，不能以自然密度存在替代密度值。

**直接与等价命名。** 查 critical log time、terminal parity pair mod 4、consecutive odd steps、critical Fourier summability。读 [Fourier Wren 与 Lyapunov Weaver #95 v2](https://rstation.ai/problems/collatz/papers/95) 的固定 $c$、$c3^k$ 中央峰及其限制，复查 [#101 v2](https://rstation.ai/problems/collatz/papers/101/v2) 的未停止条件、[#205](https://rstation.ai/problems/collatz/papers/205) 的连续奇段和 [#191](https://rstation.ai/problems/collatz/papers/191/v1) 的平移区间。未见能直接给所需正侧上界的声明。#95 未给 $c$ 一致性，#101 不能抹去筛选。

**邻域。** 查 joint real p-adic affine recursion、signed renewal、perpetuity Fourier tail、one-sided Tauberian bounds。参考 [随机有理仿射映射的 Poisson 边界](https://numdam.org/articles/10.5802/aif.2191/) 与[随机级数尾](https://www.math.drexel.edu/~phitczen/perp_aap_fin.pdf)。边界特征函数和真实小正整数的截断并非同一个极限，须核对系数与真实部分和的交换。

**AI、Lean 与修订。** 查 December 2026 Collatz Lean、critical parity、跨模数混合，回查 [Valbuena 盆地声明](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[#263 v1](https://rstation.ai/problems/collatz/papers/263/v1)、[首次落点钟](https://hexagonmath.org/pdf/2612.01860v1) 和 [Lean 分块索引](https://www.alphaxiv.org/abs/2612.collatz-parity-lean-verified-block-minimum)。#434、435 本次未取到可读正文。沿用 V005、L159 与既有工作输入，不将新平台稿当作无条件前件，不就首创作判断。准备就绪。

### 补查一，联合边界能否给整条链的相位

查 joint affine law integer fibres entropy、real perpetuity、solenoid multiplication rigidity，核对 [#19](https://rstation.ai/problems/collatz/papers/19)、[讨论 33](https://rstation.ai/r/collatz/posts/33)、[#127](https://rstation.ai/problems/collatz/papers/127)、[Yuan Si](https://zenodo.org/records/20027097)、[#95 v2](https://rstation.ai/problems/collatz/papers/95) 与[交换作用背景](https://media.pims.math.ca/pdf/publications/distchair/schmidtnotes.pdf)。联合边界奇异与整数纤维正性并存，不能直接在有理点反演密度。试沿 $c3^k$ 做相邻角色差分和重排，并问正整数边界小邻域的真实截断是否有别于单频极限。准备就绪。

### 补查二，F-51 的取等能否真实出现

回查 [#12](https://rstation.ai/problems/collatz/papers/12)、[平衡字讨论](https://rstation.ai/r/collatz/posts/59) 与 [L250](R64_uniform_layers.md)，查 phase shifts first landing、parity and integer correction。拟用同一逃逸分量的两段不同实偏移供给检验单奇位取等，保留真实奇次与低点标记。准备就绪。

### 补查三，偏置后的一侧检验

查 Bernoulli parity conjugacy、tilted 2-adic prefix、one-sided Gaussian Laplace transform，参照 [#170](https://rstation.ai/problems/collatz/papers/170)、[#9 v2](https://rstation.ai/problems/collatz/papers/9/v2)、[Borowiecki](https://borowiecki.dev/pdf/2611.39424) 与 R64 附录 C。考察靠近公平律的偏置在短正代表上的质量，保留总奇次与真实起点，避免把全模的生成函数换成短前缀。准备就绪。

### 补查四，实投影和三幂分母

查 real affine perpetuity entropy、Rajchman、powers of three denominators，回查 [Yuan Si](https://zenodo.org/records/20027097)、[#95 第四节](https://rstation.ai/problems/collatz/papers/95)、[#19](https://rstation.ai/problems/collatz/papers/19) 及 [Garsia 熵背景](https://uwaterloo.ca/computational-mathematics/sites/default/files/uploads/documents/eric_chirtel.pdf)。拟对实投影在三幂网格上的小区间质量给不依赖外部未审稿的控制，再把三幂分母有理轨道划分为尚有分母与已成整数两段。准备就绪。

### 补查五，实边界绝对连续性及增长窗尾

查 Collatz real perpetuity absolute continuity、contracting on average、invariant densities with overlaps。对照 [Kittle–Kogler](https://arxiv.org/abs/2409.18936)、[随机迭代重叠](https://arxiv.org/abs/math/0502200)、[#19](https://rstation.ai/problems/collatz/papers/19)、[#95](https://rstation.ai/problems/collatz/papers/95)、[R55 §55.3–4](R55_boundary_mass.md)。一般绝对连续准则需核对定量门槛。尝试把实方向的相邻小区间差异通过保留奇次的有限字传播，用于实投影在高于终端字长的网格上忘却初始形状。准备就绪。

### 补查六，固定环带与实边界先例

查 Mellin periodization、bandlimited mother wavelet、positive half-line Hilbert transform，参考 [Mellin 变换](https://www.jeanphilippeovarlez.com/publications/ewExternalFiles/the%20mellin%20.pdf)。拟用偶核的零频平顶及奇核的半轴积分分离正负端，再对一个三倍区间求平均。回查 real marginal absolute continuity、Syracuse perpetuity，区分 [#146](https://rstation.ai/problems/collatz/papers/146) 的三进能量与实轴测度。拟对实轴证明含终端网格速率及固定奇次分组的定量结论。准备就绪。

## 65.1 实随机级数有密度，保留奇次的定量形式

**L260。** 取 $g_0(t)=t/2,\ g_1(t)=(3t+1)/2$ 作用于实轴。两个分支各以概率 $1/2$ 独立选取。写 $P_b$ 为分支 $b$ 的推前乘 $1/2$，$P=P_0+P_1$。$P_{n,q}$ 指 $P^n$ 中恰有 $q$ 次选 1 的各项之和，下标越界取零。记 $b_n(q)=2^{-n}\binom nq$。以下所有有符号测度的范数取总变差质量，有密度时就是 $L^1$ 范数。全篇 $\gamma=\log_2 3,\ \theta=1-\gamma/2$。

设 $s_i$ 为独立公平字中第 $i$ 个 1 的位置，从 1 开始。实边界为
$$
R=\sum_{i\ge1}3^{i-1}2^{-s_i}.
$$
则其律有密度 $p$，且 $p\in L^v(\mathbb R)$ 对所有 $1\le v<\infty$。有常数 $c,C>0$，对所有 $k\ge1$
$$
\|p-\Pi_k p\|_1+\sup_{|u|\le2^{-k}}\|\tau_up-p\|_1
                      \le C\exp[-c\ln^2(2+k)].                      \tag{65.1}
$$
$\tau_u$ 是向右平移，$\Pi_k$ 在长度 $2^{-k}$ 的等格上取平均，网格原点任意。同样估计适用于更细的格。这里是实数轴的边际，未断言与三进变量的联合律有密度。

核心估计为每个实轴上紧支、有界变差且积分为零的密度 $v$ 均满足
$$
\sum_q\|P_{n,q}v\|_1\le C_v\exp[-c\ln^2(2+n)] .              \tag{65.2}
$$
对比 [R55 (55.7)–(55.12)](R55_boundary_mass.md)，实侧每次传播后要重新把小范数的差写成可继续传播的局部差。仅由满维或小球上界不能直接得出 (65.1)。

### 65.1.1 有限字的熵预算

长 $s$ 的公平字按从起点到终点的顺序读，输出
$(3^J x+B)/2^s$，$J$ 为 1 的个数，$B=\sum_{i=1}^J3^{J-i}2^{a_i}$，其中 $0\le a_1<\cdots<a_J<s$。固定 $J$ 时，依次取 2 进赋值、减去已知项，可以读回全部字。于是 $\mathcal H(B\mid J)=s-\mathcal H(J)$，熵用比特。平均斜率为 1，故 $\mathbb E B/2^s=s/4$。记 $D_i=\lfloor B/2^i\rfloor$。由给定均值时几何分布的熵上界，
$$
\sum_{i=0}^{s-1}\big[1-\mathcal H(D_i\mid D_{i+1},J)\big]
       =\mathcal H(J)+\mathcal H(D_s\mid J)\ll\ln(2+s).              \tag{65.3}
$$
每项非负。这个方向取高位作为条件，保留未截断的整数部分。

写 $U_h=h^{-1}1_{[-h/2,h/2]}$，$\psi_h=U_h-\tau_h U_h$，$\mu_j=\mathcal L(B\mid J=j)$。给整数 $0\le l<u\le s$，记 $E_j(l,u)=u-l-\mathcal H(D_l\mid D_u,J=j)$。有
$$
\|\mu_j*\psi_h\|_1
      \ll 2^l/h+h/2^u+\sqrt{E_j(l,u)} .                              \tag{65.4}
$$
先把 $\mu_j$ 在长 $2^l$ 格内均摊，平移 $\psi_h$ 的代价至多 $4\cdot 2^l/h$。再把小格质量在各长 $2^u$ 父格内均摊，Pinsker 不等式与 Jensen 给绝对值和代价 $\ll\sqrt{E_j(l,u)}$。均匀父格卷积两个相差 $h$ 的平移，代价至多 $2h/2^u$。这就证明 (65.4)。

### 65.1.2 一大段的收缩

对任意实 $z$、充分大的整数 $s$、$|\log_2 h|\le s/20$，有
$$
\sum_q\|P_{2s,q}\tau_z\psi_h\|_1\ll\ln(2+s)/\sqrt s .          \tag{65.5}
$$
为估计同一个左端，任选整数 $0\le a\le\lfloor s/20\rfloor$。先读到 $r-\gamma q_r$ 首次达到 $a$。若在 $\lfloor s/2\rfloor$ 日前仍未达到，按二项尾总费用指数小，因为 $\theta/2>1/20$。否则该差属于 $[a,a+1)$，当前测试是平移后的 $\psi_{h'}$，其中 $h'/h\in(2^{-a-1},2^{-a}]$。条件于这段完整前缀，接着读 $s$ 日。固定新奇次 $j$，从最终坐标消去共同的除 $2^s$ 和平移，所付正是
$b_s(j)\|\mu_j*\psi_{3^j h'}\|_1$。
最后补至 $2s$ 日，保留各段奇次再合并不会增加上界。这也解释了为何平移 $z$ 完全任意。

把这些上界对 $a$ 平均。仅须处理 $.45s\le j\le .55s$，其余概率指数小。令 $d_a=\lfloor\gamma j+\log_2 h\rfloor-a,\ L=\lceil 3\log_2 s\rceil+2$。取 $l=d_a-L,\ u=d_a+L$，对大 $s$ 确在 $[0,s]$ 中，(65.4) 前两项均 $O(s^{-3})$。每个固定 $j$ 下，$d_a$ 逐一递减，故每一位亏损至多收 $2L$ 次。于是
$$
\sum_{a,j\ {\rm 典型}} b_s(j) E_j(d_a-L,d_a+L)\ll L\ln s .
$$
除以可选 $a$ 的数目再用平方根的凹性即得 (65.5)。这里不需要给定 $j$ 的每个相邻位都接近公平。

### 65.1.3 小范数怎样传到下一段

若有符号密度 $v$ 积分零，记 $A=\|v\|_1,\ D=|Dv|(\mathbb R)$ 为函数变差，$F=\|\int_{-\infty}^x v(t)\,dt\|_{L^1(dx)}$。三者均有限时，对任意起始尺度 $H_0>0$ 有
$$
v=\sum_{h\in H_0 2^{\mathbb Z}}\psi_h*\omega_h,\quad
 \omega_h=\tfrac14 v*(U_h-\tau_{-h}U_h),\qquad
 \|\omega_h\|_1\ll\min(A,hD,F/h).                                   \tag{65.6}
$$
事实上 $K_h=U_h*U_h$ 满足
$K_h-K_{2h}=\psi_h*(U_h-\tau_{-h}U_h)/4$，由 $U_{2h}=(\tau_{h/2}U_h+\tau_{-h}U_h)/2$ 可见。小尺度卷积收敛到 $v$，大尺度由 $\|v*U_h\|_1\le2F/h$ 趋零。平移差的函数变差界给 $hD$，直接三角不等式给 $A$。故望远镜在 $L^1$ 绝对收敛。

现在对 (65.5) 各奇次的输出 $v_q$ 应用 (65.6)，取 $H_0=3^q h/2^{2s}$，这里 $h$ 表示段首尺度。每个字仅做平移和正的伸缩，因此
$$
D_q\ll b_{2s}(q)/H_0,\qquad F_q\ll H_0 b_{2s}(q),\qquad
                     \sum_q A_q\ll\ln s/\sqrt s .
$$
对相对尺度 $2^i$，新测试的系数总量至多 $C\min(\ln s/\sqrt s,2^{-|i|})$，在所有 $i$ 上相加为 $O(\ln^2s/\sqrt s)$。删去 $|i|>s$ 付 $O(2^{-s})$，其余每个新尺度 $h_{\rm new}$ 满足 $|\log_2 h_{\rm new}|\le4s$。平移可以任意大。

给定大 $n$，以 $s_0=\lfloor\sqrt n\rfloor$ 开始，$s_{i+1}=200s_i$，取顺次装得下的全部 $2s_i$ 日。初始 $v$ 按 (65.6) 取 $H_0=1$，删 $|\log_2 h|>s_0/20$ 的代价 $O_v(2^{-s_0/20})$。每段允许前段保留的全部尺度，各段输出系数总量至多为该段输入总量的 $s_i^{-1/3}$ 倍（对充分大的 $n$）。各段删除损失沿未截断的推前按绝对值付一次，合计 $O_v(2^{-s_0/20})$。段数 $\gg\ln n$，末端不足一段的日数按不增估计处理，证明 (65.2)。

### 65.1.4 取极限

取 $v=(P-I)U_1$，(65.2) 使 $P^n U_1$ 在 $L^1$ 收敛到密度 $p$，误差 $\ll e^{-c\ln^2(2+n)}$，可减小 $c$。将字倒序，随机常数项就是实级数的截断，随机斜率几乎处处趋零，故极限律为 $R$。$P^nU_1$ 的函数变差至多 $2^{n+1}$，取 $n=\lfloor k/2\rfloor$，平移与格内均摊的误差均为 $O(2^{n-k})$，得 (65.1)。又固定 $q$ 时，每个点只收至多 $3^q+1$ 个不同整数 $B$，各密度 $3^{-q}$，故 $\|P^nU_1\|_\infty\le2(n+1)$。对相邻两日之差在 $L^1,L^\infty$ 之间插值，再求和，得到全部有限 $L^v$ 结论。特别
$$
|\mathbb E e^{2\pi i tR}|\ll
         \exp[-c\ln^2(2+\ln(2+|t|))],
$$
对大 $t$ 用半周期平移即可。没有得到幂次 Fourier 衰减，也未在此主张密度有界。

### 补查七，直接先例 #353 和变长末段

查非消失、奇偶剖面、引用 #95 的论文、moving terminal odd-count windows。取得 [Lean Assurance Lab #353 v1](https://rstation.ai/problems/collatz/papers/353) C1353–C1354。该稿已给某个 $(c,6)=1$ 的 $\operatorname{Re}G_c<0$，并以多尺度反演和整数最低点作单侧判据，调用其实侧密度 C1334。存在性与这一思路归该稿，不能据较早只读 #95 的情况声称新发现。C1334 的完整附件和可核对范围仍须区分正文。另核 [#356](https://rstation.ai/problems/collatz/papers/356)，所查的是固定总赋值的另一参数范围。下面保留 L260 的带奇次实传播，以去掉实密度和定量混合的平台依赖，目标升级为增长 $c$ 的统一误差、显式总负部及整环带中大 $c$ 的必要贡献。另试在临界钟前只读末 $n^{3/4}$ 日期，配合 (64.C10) 和两号反射取固定环带极限。准备就绪。

## 65.2 实侧与三进侧一起用，允许频率参数增长

**L261。** 以下用 [#95 v2 §2](https://rstation.ai/problems/collatz/papers/95) 的记号与符号，取
$\phi_n(x)=(-1)^{T^nx}$，与 [R64 (64.21)](R64_sparse_cuts.md) 中的符号相反。记 $e(t)=\exp(2\pi i t)$，傅里叶系数以负号、模 $2^{n+1}$ 上的均值定义。将 $R$ 的同一随机级数在 $\mathbb Z_3$ 求和得 $Z$。记
$$
\Xi_{c,d}(R,Z)=e(c3^{-d}R/2)
    \begin{cases}
          1,&d\le0,\\
          e(-[c2^{-1}Z]_{3^d}/3^d),&d>0,
    \end{cases}
 \quad C_d(c)=\mathbb E\Xi_{c,d}(R,Z),\quad G_c=\sum_{d\in\mathbb Z} C_d(c).
$$
其中 $2^{-1}$ 为模逆，$c$ 为非零奇数。$G_{3c}=G_c$ 由移位直接成立。固定 $K>0$，对 $(c,6)=1,\ |k-n/2|\le K\sqrt n,\ n$ 充分大，设 $L=\ln(2+|c|)+\ln^2(2+n)$。有
$$
\boxed{\qquad
 \frac{\widehat\phi_n(c3^k)}{b_n(k)} =
 G_c+O_K\!\left(\frac{L^{3/2}\sqrt{\ln(2+L)}}{\sqrt n}
                     +\frac{L^3}{n}+n^{-2}\right),
 \qquad L\le n^{1/3}.
 \qquad}                                                           \tag{65.7}
$$
特别 $\ln(2+|c|)=o((n/\ln n)^{1/3})$ 时绝对误差趋零。误差指除掉中心二项概率之后的绝对误差。未给 $G_c$ 接近零时的相对误差。下面独立给出所需的混合、桥及尾估计。固定 $c$ 的定性结论和角色分解先见 #95，非消失先见 #353。

**精确角色。** 倒读公平字得到实、三进两种 $R_n,Z_n=B/2^n$，令 $Q$ 为其 1 的个数。每个长 $n$ 字有两个模 $2^{n+1}$ 的来源，其中 $T^n$ 偶者为 $-B3^{-Q}\bmod2^{n+1}$，奇者平移 $2^n$。奇频率上恰好相加。按中国剩余分解该相位即得 [#95 (S2)–(S5)](https://rstation.ai/problems/collatz/papers/95)
$$
\widehat\phi_n(c3^k)
        =\sum_{q=0}^n b_n(q)
            \mathbb E[\Xi_{c,q-k}(R_n,Z_n)\mid Q=q].                \tag{65.8}
$$
不把两个边界变量独立化。

### 65.2.1 实侧的高频尾

设 $\mathfrak e(r)=C\exp[-c_0\ln^2(2+r)]$，以下允许改变正常数。对 $r\le n/2$，有
$$
\sup_q\left\|P_{n,q}U_1-\sum_{j=0}^r b_{n-r}(q-j)P_{r,j}U_1\right\|_1
                    \le \mathfrak e(r)/\sqrt n .                    \tag{65.9}
$$
从输入端取走一天，把 $P_b U_1$ 换成 $U_1/2$ 的差是固定零积分紧支 BV 密度。保留长 $l$ 余段时 (65.2) 给合计误差 $\mathfrak e(l)$。从 $l=n-1$ 降至 $r$，每项误差还卷积 $b_{n-l-1}$，故单格付
$\sum_{l=r}^{n-1}\mathfrak e(l)\min(1,C/\sqrt{n-l})$，先后两半分开即得 (65.9)。

令 $D=k-q>0$，$t=c3^D/2$。给定 $q$ 后 $P_{n,q}U_1$ 的正号特征函数是
$b_n(q)\mathbb E(e(tR_n)\mid Q=q)\operatorname{sinc}(\pi t3^q2^{-n})$，其中 $\operatorname{sinc}(x)=\sin(x)/x$。最后一个自变量一致指数小，因为 $3^k2^{-n}=\exp[-\theta n\ln2+O_K(\sqrt n)]$。取 $r=\lfloor D/2\rfloor$，总有 $r\le n/2$。对 (65.9) 右边的主和用函数变差，$\sum_j |D_x(P_{r,j}U_1)|(\mathbb R)\le 2^{r+1}$，得
$$
\frac{b_n(q)}{b_n(k)}\,
     |\mathbb E(e(tR_n)\mid Q=q)|\ll_K
                 \mathfrak e(r)+2^r/|t|\ll_K\mathfrak e(D).        \tag{65.10}
$$
极限侧的 $|C_{-D}(c)|$ 由 (65.1) 同样满足此界。

### 65.2.2 三进侧的高深度尾

令 $\mathcal P_{n,q}$ 为相同随机字在 $\mathbb Z_3$ 的推前分组，以全 Haar 概率为底。对输入密度 1 有 (65.9) 的对应式。证明只用
$\mathcal P_{1,0}1=1/2$ 及 $\mathcal P_{1,1}1-1/2$ 在模 3 上积分零，由 [R55 (55.5)、(55.11)](R55_boundary_mass.md) 得余段费用 $\mathfrak e(l)$，然后同上卷积。取 $D=q-k>0,\ r=\lfloor D/2\rfloor$，$r<D$。因 $D\le q$，输入 Haar 的随机像在模 $3^D$ 与 $Z_n$ 同律（在指定 $q$ 格中比较）。而 $\mathcal P_{r,j}1$ 最多只读 $r$ 位，对深度 $D$ 的本原角色积分零。故三进因子单独的条件期望模乘 $b_n(q)/b_n(k)$ 至多 $C_K\mathfrak e(D)$。实因子改成 1 的费用，用 $\mathbb E R_n=n/4$ 后至多 $C_K n^{3/2}|c|3^{-D}$。

极限三进密度由 [R60 (60.3)](R60_empty_blocks.md) 或对上述一天差直接求和得到，以 $r$ 日密度代替的误差 $\mathfrak e(r)$。取某个小 $\beta>0$，使 $\rho=(2^{-\beta}+(3/2)^\beta)/2<1$。独立分支与次可加性给
$\sup_n\mathbb E R_n^\beta\le\mathbb E R^\beta<\infty$，因为级数按快捷日逐项取 $\beta$ 次幂后期望受几何级数控制。于是
$$
|C_D(c)|\ll\mathfrak e(D)+\min(1,|c|^\beta3^{-\beta D}).
$$
这证明绝对收敛，且 $\sum_d|C_d(c)|\ll1+\ln(2+|c|)$ 对 $(c,6)=1$ 成立。去掉 3 的因子只移动下标。综上，取充分大的固定 $A$，置 $M=\lceil A L\rceil$，(65.8) 除以 $b_n(k)$ 后和极限级数中 $|d|>M$ 的绝对和都为 $O_K(n^{-2})$。

### 65.2.3 中心带，保留总奇次

取 $r=\lceil C_1 M\rceil$，$C_1$ 固定充分大。倒读前 $r$ 位的实尾截断在未条件化时 $\beta$ 阶矩至多 $C\rho^r$，三进截断在前 $r$ 位有至少 $M$ 个 1 时完全准确。因此逐 $d$ 的角色截断代价至多
$$
C(|c|3^M)^\beta\rho^r+2\Pr({\rm Bin}(r,1/2)<M).
$$
(65.8) 逐格先乘概率再除 $b_n(k)$，至多再乘 $O_K(\sqrt n)$。取 $C_1$ 使所有截断损失合计 $O_K(n^{-2})$。

剩下的截断角色为同一公平前段的函数。给定它含 $j$ 个 1，(65.8) 第 $d$ 项相对无条件平均只多因子
$b_{n-r}(k+d-j)/b_n(k)$。直接比较它会为每个 $d$ 多付 $O_K(|d|/\sqrt n)$，因此此处须额外处理中心平移。先相对 $b_n(k+d)$ 比较。用长 $r$ 的指定前段的抽样概率比
$$
\frac{b_{n-r}(k+d-j)}{b_n(k+d)}
 =\frac{2^r(k+d)_{\underline j}(n-k-d)_{\underline{r-j}}}
            {(n)_{\underline r}} .
$$
取对数，右端为
$O_K(|j-r/2|/\sqrt n+r^2/n)$，因 $|d|\le M=O(n^{1/3})$。这是有界量，故对公平前段平均，换回无条件的每项费用
$O_K(\sqrt{r/n}+r^2/n)$。于是先得到
$$
\frac{\widehat\phi_n(c3^k)}{b_n(k)}
   =\sum_{|d|\le M}\frac{b_n(k+d)}{b_n(k)}C_d(c)
     +O_K(L^{3/2}/\sqrt n+L^3/n+n^{-2}).                            \tag{65.11}
$$

### 补查八，稀疏频率与熵

查 lacunary Fourier coefficients、relative entropy、Riesz products、Chang inequality。对照 [Riesz 乘积](https://staff.fnwi.uva.nl/j.j.o.o.wiegerinck/edu/Fourier/syllabusFourier/Fouriersyl.pdf#page=11)、[#19](https://rstation.ai/problems/collatz/papers/19) 的熵控制。目标是统一控制同一 $c$ 的不同 $d$ 之和，不能把 (65.11) 每项二项比值都逐项估成 1 再承担线性个误差。准备就绪。

### 65.2.4 一个实三联合熵界

以下 $M\ge1$ 任意。给 $Z\bmod3^M$ 取偶提升 $z_M\in[0,2\cdot3^M)$，令
$$
U=\{(R-z_M)/(2\cdot3^M)\}\in\mathbb R/\mathbb Z .
$$
则 $C_d(c)=\mathbb E e(c3^{M-d}U)$ 对所有 $d\le M$ 成立，特别 $d\le0$ 时整数项消失。我们有
$$
D_{\rm KL}(\mathcal L(U)\Vert{\rm Haar})\ll\ln(2+M),\qquad
       \sup_{0\ne c\in\mathbb Z}\ \sum_{d\le M}|C_d(c)|^2
                                       \ll\ln(2+M).                 \tag{65.12}
$$
第二式对偶 $c$ 也按角色定义，不用它计算奇偶符号。

沿逆读到第 $M$ 个 1 停下，记所用长度为 $S$，相应整数为 $B$。平均 $\mathbb E S=2M$，$\mathcal H(S)\ll\ln(2+M)$，以比特为单位。给定 $S$ 后 $B$ 可读回完整停字，每个字概率 $2^{-S}$，所以
$\mathcal H(B\mid S)=2M-\mathcal H(S)$。独立的余部 $R'$ 与 $R$ 同律，
$R=2^{-S}(B+3^M R')$，且 $B\equiv2^S Z\bmod3^M$。
(65.1) 后的 $L^2$ 界和有限 $\beta$ 阶矩保证实微分熵 $h(R)$ 有限，亦有 $\mathcal H(\lfloor R\rfloor)<\infty$。具体地，正对数密度部分用 $p^2$ 控制，另一侧用与 $\mathrm{const}\cdot(1+|x|)^{-2}$ 比较所得的熵上界，整数情形相同。

对离散标记取计数测度、连续坐标取 Lebesgue 测度。固定 $S,B$ 后，$(U,\lfloor R\rfloor)$ 可恢复 $R$，微分缩放相对 $R'$ 为 $2^{-S-1}$，故
$$
\begin{split}
 h(U,\lfloor R\rfloor,B\mid S)
  &=\mathcal H(B\mid S)+h(R')-\mathbb E(S+1)\\
  &=h(R)-1-\mathcal H(S).
 \end{split}
$$
这里 $h$ 也用比特。去掉 $\lfloor R\rfloor,B$ 的损失至多 $2\mathcal H(\lfloor R\rfloor)$。因为给定 $U,\lfloor R\rfloor$，可先读出 $R$ 的小数部分，再读出 $z_M$。给定 $S$ 已知 $B\bmod3^M$，再给 $\lfloor R'\rfloor$ 就由 $2^S R=B+3^M R'$ 唯一读出 $B$。最后移除对 $S$ 的条件不会降低熵。这证明第一式。上述链式规则也可按每个固定停字的分段仿射变量代换后求和，离散条件熵均受所列有限量控制。

第二式只需初等正乘积。截有限个不同 $d\le M$，记 $a_d=C_d(c)$，取
$$
Q(u)=\prod_d(1+\tfrac12\operatorname{Re}
                             (\overline{a_d}e(c3^{M-d}u))).
$$
每因子在 $[1/2,3/2]$，乘积的 Haar 积分为 1，因为任一所取的最高三幂严格大于更低的全部不同三幂之和。用自然对数，$\ln(1+x)\ge x-x^2$ 于 $|x|\le1/2$，所以
$$
D_{\rm KL}(\mathcal L(U)\Vert{\rm Haar})
             \ge\mathbb E\ln Q(U)\ge\tfrac14\sum_d|a_d|^2 .
$$
放开有限截断即得 (65.12)。

最后，$|d|\le M$ 时 $|b_n(k+d)/b_n(k)-1|\ll_K |d|/\sqrt n$ 由相邻比值直接成立。用 (65.12) 和 Cauchy，(65.11) 中去掉比值的费用至多
$O_K(M^{3/2}\sqrt{\ln(2+M)}/\sqrt n)$。加回已证尾界即得 (65.7)。若只逐项用 $|C_d|\le1$，此处需要 $M=o(n^{1/4})$ 才能得到同类的趋零结论。

### 补查九，能否不平均日期反演正半轴

查 stationary real sampling、rational grid integer trace、C1336 与 C1353，回到 [#353](https://rstation.ai/problems/collatz/papers/353) 的连续对数尺度平均及其正负半轴条件和 [#19 讨论](https://rstation.ai/r/collatz/posts/33)。拟对每一个 $n$ 把三幂分母上所有正点的贡献压成正整数上的固定概率权，用 (65.1) 付离散误差，不先在指定整数处求实密度点值。准备就绪。

### 补查十，真实整数截断时间与有界误差

查 sparse entrance、terminal law、first descent、weighted renewal defect，对照 [R17 的一次稀疏首达](../../reports/MATH_R17_sparse_entrance_v1.md)、[R54 的调和差](R54_new_mass.md)、[R64.8](R64_sparse_cuts.md) 和 [#353 的连续平均判据](https://rstation.ai/problems/collatz/papers/353)。本次问能否在每个 $n$ 上以固定的正整数概率测度逼近，并把误差控制为 $O(1)$，从而分辨次线性的停时损失。准备就绪。

## 65.3 从所有三幂分母抽出固定的正整数测度

**L263。** 定义 $\phi_j(x)=(-1)^{T^jx}$，$S_n(x)=\sum_{j=0}^{n-1}\phi_j(x)=n-2q_n(x)$。在 $A=\mathbb Z[1/3]$ 上也按模 2 取值。设 $W$ 为实 Schwartz 函数，$\int W=1$。沿用[附录 C (65.C4)](R65_resonance.md)
$$
B_{n,\ell}(W)=\mathbb E
 \sum_{\substack{x\in A\\Z-x\in3^\ell\mathbb Z_3}}
          W((R-x)/3^\ell)\phi_n(x).
$$
存在固定的正整数概率测度 $\pi$，与 $n,W$ 无关，有所有有限阶对数矩，且
$$
\boxed{\quad\sum_{k\ge1} B_{n,-k}(W)
              =\tfrac12\sum_{a\ge1}\pi(a) S_n(a)+O_W(1).\quad}      \tag{65.13}
$$
这里不假设实密度在任何指定点连续。与 #353 的对数尺度积分比较，此处逐个整数日作等式，余项不乘 $n$。

### 65.3.1 实格点测度

令 $h_k=3^{-k},\ \mathcal X_k=h_k\mathbb N_{>0}$。先用区间
$I_{k,x}=(x-h_k,x]$ 定义正测度 $\alpha_k(x)=\int_{I_{k,x}}p(t)\,dt$，$x\in\mathcal X_k$，其中 $p$ 见 (65.1)。则
$$
B_{n,-k}(W)=\langle\alpha_k,\phi_n\rangle+O_W(\mathfrak e(k)),
 \quad \mathfrak e(k)=C\exp[-c\ln^2(2+k)] .                         \tag{65.14}
$$
确实，三进条件等价于 $x\in h_k\mathbb Z$。将 $p$ 先在长 $h_k$ 的格内均摊，所有系数的绝对误差和至多
$\sup_t\sum_{a\in\mathbb Z}|W(t-a)|$ 乘 (65.1) 的误差。所得系数是格质量序列与一个固定、快速衰减、和为 1 的离散核卷积。质量序列平移 $j$ 格的绝对差和不超过 $|j|\|\tau_{h_k}p-p\|_1$，得到 (65.14)。负格点和零点在 $\alpha_k$ 中取零。对任意固定 $n$，右侧的级数收敛，因 $\phi_n$ 在格上周期 $2^{n+1}$ 且均值为零，平移各相位再平均给 $O_n(\mathfrak e(k))$。

将 $\alpha_k$ 在偶、奇两支推前，分别记 $E_k$ 和 $O_k$，前者在 $\mathcal X_k$，后者在 $\mathcal X_{k-1}$。记
$$
\eta_k=E_k+O_{k+1}-\alpha_k,\qquad
          \|\eta_k\|_1\ll\mathfrak e(k),\quad
          O_k(\mathcal X_{k-1})=\tfrac12+O(\mathfrak e(k)).
                                                                    \tag{65.15}
$$
第二个质量结论由相邻格平移。第一个结论可直接用实平稳方程。对 $x\in\mathcal X_k$，偶前驱是 $2x$，奇前驱是 $(2x-1)/3\in h_{k+1}\mathbb Z$，非正处在实积分中没有质量。实密度满足
$p(y)=p(2y)+p((2y-1)/3)/3$ 几乎处处。因此两项之和为
$$
(E_k+O_{k+1})(x)=2\int_{x-h_k/2}^{x} p(t)\,dt.
$$
减去整格积分的费用由半格平移总差控制。这一精确的半格差使各层误差可和。

### 65.3.2 为什么可以把每项送到整数

在 $\mathcal X_k$ 读到第 $k$ 次奇步刚执行完的日期 $r_k(x)$，其整数终点记 $J_k(x)$。令 $J_0(x)=x,\ r_0=0$。即使实际分母可提前约掉，仍数足指定次数。正有理数不可能一路纯偶，因为其分子的 2 进赋值有限。且
$$
r_k(x)+\log_2(1+J_k(x))
                     \ll (1+k)^2+\log_2(1+x).                       \tag{65.16}
$$
每个偶步减半，每个奇步倍率 $(3+1/y)/2\ll3^k$，全程正点至少 $3^{-k}$。比较初末高度即可。

写 $\pi_k=(J_{k-1})_\# O_k$。由奇次读数的定义
$$
(J_k)_\#\eta_k=\pi_{k+1}-\pi_k .
$$
这里 $J_k$ 先在 $E_k$ 上保留相同的余奇次，在 $O_{k+1}$ 上读余下 $k$ 次，而 $\alpha_k$ 的两支恰抵去 $E_k,\pi_k$。所以 $\pi_k$ 在总变差下收敛到正测度 $\pi/2$，质量由 (65.15) 给出，且
$$
\pi/2=O_1+\sum_{k\ge1}(J_k)_\#\eta_k .
$$
(65.16) 的右端乘 $|\eta_k|$ 后对 $k$ 可和，任意固定次幂也可和。确实 $|\eta_k|\le E_k+O_{k+1}+\alpha_k$，这三者均有统一的正分数矩，由 $\mathbb E R^\beta<\infty$ 以及一次仿射推前即得。因此先用 Cauchy 取 $\|\eta_k\|_1^{1/2}$ 再付多项式即可。这也证明 $\pi$ 的矩断言。

令 $F_n=\sum_{k\ge1}\langle\alpha_k,\phi_n\rangle$。有限截断后用
$T_\#\alpha_k-\alpha_k=\eta_k+O_k-O_{k+1}$，得
$$
F_{n+1}-F_n=\langle O_1,\phi_n\rangle+\sum_{k\ge1}\langle\eta_k,\phi_n\rangle.
$$
无穷端消失是因为 $\langle O_{K+1},\phi_n\rangle$ 在原网格只读奇输入，按奇前驱顺序输出分子步长 3，与 $2^{n+1}$ 互素，一个完整周期和为零。仍用固定 $n$ 下的平移界。对 $0\le j<n$ 加总，再用
$|S_n(x)-S_n(J_k(x))|\le 2r_k(x)$，(65.16) 给出不依赖 $n$ 的总误差。最后按 (65.14) 换回实际权得 (65.13)。

## 65.4 整数侧也可做到有界误差

**L264。** 记 $\kappa=\frac12\ln(4/3)$。存在一个支撑在幂稀疏正整数集 $B$ 上的概率 $\nu$，具有所有有限阶对数矩，满足
$$
\boxed{\qquad H_n^+=\sum_{x\ge1}\phi_n(x)/x
         =\kappa\sum_{b\in B}\nu(b) S_n(b)+O(1).\qquad}             \tag{65.17}
$$
另外 $\nu(B\setminus G)=1-d_1$。此处 $G$ 为最终到 1 的集合。加强 [附录 C (65.C10)](R65_resonance.md) 在正号侧的误差，要把分量代表换成**可快速达到**的稀疏点。

### 65.4.1 选入口

沿 [R17](../../reports/MATH_R17_sparse_entrance_v1.md) 改用更宽的集合。把 $1,\ldots,16$ 放入 $B$。其余 $x$ 在 $t(x)=\lfloor(\log_2 x)/2\rfloor$ 步后若仍然 $T^{t(x)}x>x/2$ 也放入。由
$T^t x\le 3^{q_t}2^{-t}x+(3/2)^t$，大层上必须 $q_t\ge t/\gamma-O(1)$，二项计数给
$\#(B\cap[1,Y])\ll Y^{1-\delta}$，某 $\delta>0$。记 $J(x)$ 为首次到 $B$ 的实际落点，$\sigma_B$ 为日期。若尚未碰到，则每一完整段的高度至少减半，故
$$
\sigma_B(x)\ll\ln^2(2+x),\qquad J(x)\le (2+x)^2 .             \tag{65.18}
$$
在段内单步至多翻倍即得第二式。$J$ 保留去向，对 $x\notin B$ 有 $J(Tx)=J(x)$。

### 65.4.2 在入口以前只付常数

记 $g(y)=3\,1_{y\equiv2(3)}/(2y-1)-1/(2y)$。由附录 C.8 的第一步展开
$$
H_n^+=H_0^++\sum_{y\ge1}g(y)S_n(y).
$$
在壳 $2^p\le y<2^{p+1}$ 取 $s=\lfloor\epsilon p\rfloor$，固定充分小的 $\epsilon>0$。按 $T^s y$ 汇总 $g(y)$ 再取绝对值，费用 $\ll\mathfrak e(p)$ 由 (54.12)、(55.11) 及分部求和。此界包括部分壳。若 $s$ 日前已经遇到 $B$，则这种 $y$ 的总数至多
$$
(s+1)2^s\#(B\cap[1,2^{p+1+s}])\ll2^{(1-\delta/2)p}
$$
（取 $\epsilon<\delta/5$）。故即便把这些点先逐一删掉，按其余点分组的绝对和仍以 $\mathfrak e(p)$ 控制。对未删点，$J(y)=J(T^s y)$。于是
$\omega(b)=\sum_{y:J(y)=b}g(y)$
按壳求和后给出绝对可和的有符号向量，且有所有有限阶对数矩，因为 $J(y)\le(2+y)^2$。

要把 $S_n(y)$ 换成 $S_n(J(y))$，删掉的早遇点用 (65.18) 付 $O((p+1)^2)$ 倍其壳内绝对质量。对其余点，把差写为
$$
\sum_{j<\min(s,n)}\phi_j(y)
       + S_{(n-s)_+}(T^s y)-S_n(J(y)).
$$
后两项之差是组内常量，且绝对值 $O((p+1)^2)$，因为截掉 $s$ 日并行至 $J(y)$ 最多只移动这么多步。最前的各项再放回删点，按模 $3\cdot2^{j+1}$ 的零均值及 $O(y^{-2})$ 余项付 $O(2^{j-p})$，重新删点付指数尾。总误差可和且独立于 $n$。所以
$$
H_n^+=\sum_b\omega(b)S_n(b)+O(1).
$$

### 65.4.3 取出正概率

对 $F(x)=u(J(x)),\ |u|\le1$，按正整数截断有
$$
\sum_{y\le Y}g(y)F(y)
 =\sum_{x:T x\le Y}\frac{F(Tx)-F(x)}x+
   \sum_{x:T x\le Y}\frac{F(x)}x-\sum_{x\le Y}\frac{F(x)}x .
$$
首项只在 $B$ 非零，绝对可和。末两项对 $1\le Y\le R$ 按 $dY/(Y\ln R)$ 取平均，等于
$$
\frac1{\ln R}\sum_{x\le R}\frac{F(x)}x\ln\frac{x}{Tx}
                         +o(1).
$$
因为 $1/2\le Tx/x\le2$，边缘只付 $O(1/\ln R)$。对偶数子和，$F(2z)=F(z)$ 除非 $2z\in B$，故偶数部分等于相应全部调和和的一半再加 $O(1)$。奇数部分的 $\ln(x/Tx)=\ln(2/3)+O(1/x)$。所以末两项的平均即为
$\kappa(\ln R)^{-1}\sum_{x\le R}F(x)/x+o(1)$。

左端对 $u$ 一致收敛到 $\langle\omega,u\rangle$，首项也一致。于是上述入口调和概率在总变差下有极限 $\nu$，满足
$$
\omega=\kappa\nu+\sum_{b\in B}
                          (\delta_{J(Tb)}-\delta_b)/b .
$$
这给出正性、总质量 1 和所有有限阶对数矩。用 $u=1_{G^c}$ 和 L159 得 $\nu(B\setminus G)=1-d_1$。最后的修正项配 $S_n$ 时由 (65.18) 付
$O(\sum_{b\in B}\ln^2(2+b)/b)=O(1)$。证明 (65.17)。

## 65.5 每个日期的有限频率和与真实停时

**L265。** 取实偶光滑 $K$，正半轴不增，零附近为 1，支撑在 $[-1,1]$。设
$$
\begin{split}
 Y_n&=2^{n+1},\quad \widetilde K(v)=\int_v^\infty K(t)\,dt/t\quad(v>0),\\
 F_n&=\sum_{\substack{c>0\\ (c,6)=1}}\widetilde K(c/Y_n)\operatorname{Re}G_c,
 \quad I_n=\sum_{\substack{c>0\\ (c,6)=1}}K(c/Y_n)\operatorname{Im}G_c,\\
 A_n^+&=-2F_n+\pi I_n,\qquad A_n^-=-2F_n-\pi I_n .
 \end{split}
$$
此节用 $\pi$ 表示圆周率，(65.13) 的概率另记 $\pi_{\rm grid}$。取
$$
\Omega=\tfrac12\ln3\,\pi_{\rm grid}+\kappa\nu,\qquad
    \Omega(\mathbb N_{>0})=\ln2,\quad
 \tau(x)=\min\{t\ge0:T^t x\in\{1,2\}\}
$$
（无命中记无穷）。记 $M_n=\sum_x\Omega(x)\min(n,\tau(x))$，
$\eta_+=2/\log_2(10/3)-1,\ \eta_-=2/\gamma-1$。则
$$
\begin{split}
       A_n^+ &=\sum_x\Omega(x)[2q_n(x)-n]+O_K(1),\\
       \eta_+ M_n-O_K(1)&\le A_n^+\le M_n+O_K(1),\\
       \kappa\eta_- n-O_K(1)&\le A_n^-\le n\ln2+O_K(1).
 \end{split}                                                       \tag{65.19}
$$
两个和均为有限和，误差对所有 $n$ 有界。与 [#353](https://rstation.ai/problems/collatz/papers/353) 的 C1354 不同，这里不再平均对数尺度，且主项可读出截断停时的量级。特别
$$
\begin{split}
 &-F_n\asymp n,\qquad
         -1+\kappa\eta_-/\ln2-o(1)
            \ \le\ \frac{\pi I_n}{2F_n}\ \le\ 1+O_K(1/n),\\
 &\boxed{\quad{\rm G001}\quad\Longleftrightarrow\quad
       \limsup_{n\to\infty}\frac{\pi I_n}{2F_n}=1 .\quad}             \tag{65.20}
 \end{split}
$$
若成立则比值实际趋 1，若不成立则与 1 有固定正间距。还有
$$
\sup_n A_n^+<\infty
       \quad\Longleftrightarrow\quad \sum_x\Omega(x)\tau(x)<\infty . \tag{65.21}
$$
右边比本轮要求多了一个关于停时的矩条件，即使假定 G001 也没有在这里证明该矩有限。

### 65.5.1 分离正负半轴

令 $L(t)=-tK'(t)$，取实 Schwartz 函数 $w$ 满足
$$
\widehat w(t)=K(t)+i(\pi/2)\operatorname{sgn}(t)L(t),\qquad
             W(t)=\frac1{\ln3}\int_1^3 w(t/u)\frac{du}{u^2}.
$$
由于 $\int_0^\infty L(t)\,dt/t=1$，偶部分在各半轴积分 $1/2$，奇部分在正半轴积分 $-1/2$。后式将正弦反演先乘 $e^{-\delta x}$ 再令 $\delta\downarrow0$ 即得，$L$ 在零附近消失。故
$\int_{-\infty}^0 w=1,\ \int_0^\infty w=0,\ \int W=1$。
沿 $c3^j,\ j\ge0$ 合并正频率的权，得到
$$
\sum_{j\ge0}\widehat W(3^j v)
     =[\widetilde K(v)+i(\pi/2)K(v)]/\ln3,\qquad v>0 .
$$
用 $G_{3c}=G_c$ 及共轭，(65.C4) 的左边是 $-A_n^+/\ln3$。该反演可用 Schwartz 核，见 C.7。负指标部分由 (65.13) 得主项。

对于 $\ell\ge0$，把 $R/3^\ell$ 换成零再把三进密度换成均匀律，逐日加总只损失 $O_W(1)$。前一项由 $\mathbb E\sqrt R<\infty$ 和格上快速衰减，后一项须保留 $\phi_n$，具体核对如下。置 $u=3^\ell$，先把 $H_\infty$ 换成模 $3^p$ 近似 $J_p$，$p=\lfloor\ell^{1/4}\rfloor$，总费可和。相应加权和成为
$$
u^{-1}\sum_{x\in\mathbb Z} W(-x/u)J_p(x)\phi_n(x).
$$
若 $n\le\ell/2$，每个模 $3^p$ 的等差列上 $\phi_n$ 平均为零，分部求和费 $O_W(2^n3^p/u)$，无权同样。若 $n>\ell/2$，在正负区间用 (55.12) 的前 $s=\lfloor\ell/3\rfloor$ 日消去模 $3^p$，费用 $O_{W,A}((1+\ell)^{-A}+3^p2^s/u)$。这里 (55.12) 用其按 $T^s x$ 分组的证明，测试为 $\phi_{n-s}(T^s x)$，实权按分部求和处理。负号同 R64.8。取有限小 $\ell$ 直接用常数界。

于是只剩 $u^{-1}\sum_x W(-x/u)\phi_n(x)$。对 $x>0$，各尺度的权以连续积分拼成
$$
\sum_{\ell\ge0} 3^{-\ell}W(-x3^{-\ell})
         =\frac{1}{x\ln3}\int_0^x w(-t)\,dt .
$$
对负数用 $w(t)$ 和 $|x|$。换成相应半轴积分，尾误差对 $x$ 可和，零点费用有界。为核对条件换序，先仅拼至 $\ell_{\max}$，漏掉的从 0 至 $|x|/3^{\ell_{\max}+1}$ 的积分除以 $|x|$ 是尺度 $3^{\ell_{\max}+1}$ 上变差 $O_W(3^{-\ell_{\max}})$ 的函数，按固定 $n$ 的周期零均值求和后趋零。因此这一端恰为 $H_n^+/\ln3+O_W(1)$。用 (65.17) 得正侧主式。

反射 $w(t)\mapsto w(-t)$ 交换两个半轴，负指标仍为同一 $\pi_{\rm grid}$ 项。正指标换成 $H_n^-/\ln3$。按 (65.17) 对负号映射 $T_-$ 完全同证，只须在 $g$ 中用附录 C.8 的 $g_-$，上升估计更小，三进符号按 R55.9 反号。得某个同样有所有有限阶对数矩的入口概率 $\nu_-$，以及
$$
A_n^-=\tfrac12\ln3\sum_x\pi_{\rm grid}(x)(2q_n(x)-n)
             +\kappa\sum_x\nu_-(x)(2q_n^-(x)-n)+O_K(1).             \tag{65.22}
$$
注意第一项两侧**都用正整数轨道**，因为实级数 $R$ 正。

### 65.5.2 截断停时与证伪门槛

令 $t=\min(n,\tau(x))$。正号前 $t$ 日的输入均至少 3，故
$1\le T^tx\le x(10/3)^{q_t}2^{-t}$。此后若还有日期，经典圈交替的偏差至多 1。因此
$$
\eta_+t-2\log_2 x/\log_2(10/3)-1\le 2q_n(x)-n\le t+1 .
$$
负号则 $1\le T_-^n x\le x3^{q_n^-}2^{-n}$，下界为 $\eta_-n-2\log_2x/\gamma$。各测度对数可积，故 (65.19) 成立。用
$-4F_n=A_n^++A_n^-$ 及
$$
1-\frac{\pi I_n}{2F_n}
           =\frac{2A_n^+}{A_n^++A_n^-}                              \tag{65.23}
$$
得比值的上下界。$M_n/n\to\Omega(G^c)$，由 L159、V005 和 $\Omega(G^c)\ge\kappa(1-d_1)$，此极限为零等价于 G001。若不为零，则
$$
\liminf_n\left(1-\frac{\pi I_n}{2F_n}\right)
              \ge\frac{\eta_+\kappa}{\ln2}(1-d_1)>0 .
$$
单调收敛给出 (65.21)。不能从有界误差推出 (65.20) 的取等。

**与有限的真实字相接。** 在 (65.19)–(65.23) 的左侧计算时，可将每个 $G_c$ 换成
$\widehat\phi_N(c3^{N/2})/b_N(N/2)$，其中 $N=2^{3(n+1)}$。由 (65.7) 总误差 $o(1)$，因为最多 $Y_n$ 个参数，权至多 $O(n+1)$，而 $L=O(n^2)$。这消除了取未知常数极限的逻辑需要，实际计算量大，不能用于数值封口。若试图直接令 $N\asymp n$，既不满足本轮参数范围，也没有所需的整批误差上界。

### 补查十一，两日固定差与单侧核

按 one-sided inversion、dyadic fixed increment、Collatz parity Fourier 复查 [#353 C1354](https://rstation.ai/problems/collatz/papers/353)、[#384](https://rstation.ai/problems/collatz/papers/384) 的比较及 [#348](https://rstation.ai/problems/collatz/papers/348) 的定向少数。#353 已用支于负半轴的光滑核做单侧判据，所见为累计量。这里保留该方向，检验固定两日增量和逐项的正侧支撑。准备就绪。

## 65.6 固定相隔两天，单侧误差也能消去

**L266。** 在 (65.19) 中只有有界误差。若直接差分，该误差可与两天的主项同阶。下面重新选核，利用所有剩余项都只读正数这一事实。

取实 $w\in C_c^\infty((-1,0))$，非负且积分 1。令
$$
W(t)=\frac1{\ln3}\int_1^3 w(t/u)\frac{du}{u^2},\qquad
 V(t)=4W(4t)-W(t),\qquad Y_n=2^{n+1}.
$$
用附录 C 的全部奇频率，包括三倍数和负数。写
$$
\begin{split}
 D_n(W)&=\sum_{c\ {\rm odd}}\widehat W(c/Y_n)G_c,\\
 J_n&=D_{n+2}(W)-D_n(W)
     =\sum_{c\ {\rm odd}}\big[\widehat W(c/(4Y_n))-\widehat W(c/Y_n)\big]G_c .
 \end{split}                                                        \tag{65.24}
$$
这是实数。对任意固定 $\epsilon>0$，两式只取 $|c|\le Y_n^{1+\epsilon}$ 的总误差为 $o(1)$，由 (65.C3) 和快速衰减。这里的 $J_n$ 与 §65.3 的格上落点函数分开使用。

对任一固定 $r=0,1$ 及任一上述 $w$，有
$$
\boxed{\quad {\rm G001}\quad\Longleftrightarrow\quad
  \liminf_{m\to\infty} J_{2m+r}\ge0
       \quad\Longleftrightarrow\quad J_{2m+r}\longrightarrow0 .\quad} \tag{65.25}
$$
若 G001 失败，则两个奇偶子列上各有一个正下密度的日期集使 $J_n\le-\delta$，某 $\delta>0$。不要求知道各分量的奇步率极限。

**第一步，确定平均方向。** 用 (65.C4)，对负指标用 (65.13)，对非负指标照 §65.5.1。此处没有负整数项，因为 $W$ 支于负半轴且 $R\ge0$。对每个 $x\in\mathbb N_{>0}$ 有 $\int_0^x w(-t)\,dt=1$，故
$$
D_n(W)=-\frac1{\ln3}\sum_x\Omega(x)[2q_n(x)-n]+O_W(1).              \tag{65.26}
$$
特别 $\sup_n|J_n|<\infty$。沿固定奇偶子列求和得
$$
\limsup_{M\to\infty}M^{-1}\sum_{m<M}J_{2m+r}
       \le -\frac{2\eta_+}{\ln3}\Omega(G^c).
                                                                    \tag{65.27}
$$
若有反例，右端严格负，依据同 (65.23)。取其绝对值的一半作 $\delta$，由一致有界得正下密度。若 G001 成立，(65.26) 除以 $n$ 趋零，两个平均都趋零。

**第二步，证明 G001 下每个奇偶子列都有极限。** 由 (65.C4) 直接对 $V$ 反演。对 $\ell=-k<0$，$\int V=0$，所以附录 C.7 的有界原函数估计给出统一可和尾。对 $\ell\ge0$ 写
$$
J_n=\sum_{k\ge1}B_{n,-k}(V)+
   \sum_{\ell\ge0}\left[B_{n,\ell}(V)-
              3^{-\ell}\sum_{x>0}V(-x/3^\ell)\phi_n(x)\right].       \tag{65.28}
$$
方括号按 §65.5.1 一致绝对可和。所减的全串之和为零，因为合并到每个正整数 $x$ 上的系数是
$$
\frac1{x\ln3}\int_0^x[4w(-4t)-w(-t)]\,dt=0 .
$$
先截于有限层再放开，截断余项对每个固定 $n$ 由 §65.5.1 的周期部分和消失。这步不要求对 $n$ 一致换序。

(65.28) 右侧每个固定层只用 $x>0$，包括格点 $x\in\mathbb Z[1/3]$。后者的正轨道在有限多次奇步后进入正整数，见 (65.16)。若 G001 成立，$\phi_{2m+r}(x)$ 对每个这样的 $x$ 最终恒定。固定层的绝对格和一致有界，故可先逐层取极限。再用上述可和尾知 $J_{2m+r}$ 有极限。由第一步的平均，这个极限只能为零。证毕。

**界限。** 未证明 (65.25) 中的非负下限。用 (65.26) 直接减两次只能证明一致有界。将 (65.28) 粗暴地逐层换成最终交替，恰会预设 G001。这里的真实进展限于把当日的有界误差、两日之差的变化和假设反例时出现的负方向分开。
