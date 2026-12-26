# R55 正权窗、真实低界首入与未认证质量

## 文献开工检查

2026-12-24（上海）。[T005](../../tasks/T005_effective_mass.md) · [R54](R54_new_mass.md) · [F-41](../FAILURE_ARCHIVE.md)。

**先定量词。** 固定快捷映射 $T(2x)=x,T(2x+1)=3x+2$，$\tau(x)=\inf\{j\ge0:T^jx=1\}$，空集取无穷。沿无界整数 $m$，$Y=2^{2m}$，寻有限期限 $N_m$，使
$$
\sum_x W_Y(x)1_{\tau(x)>N_m}=o(1),\qquad W_Y(x)=(Y-2|x-Y|)_+/(4x^2).
$$
先问不同大小正权窗的真实首入低界 $Z$ 分布能否统一比较，保留不入、首入前路径、低端标签和余下停时。尤其须检验比较是否给出独立的严格减少。独立备选问 (54.12) 带奇步数的有符号混合表能否从有限块控制整个尾和。若旧断点仍在，执行全线深审。

**三路并查及对照。** 本轮实际查询如下，沿用 [R54 检索](R54_new_mass.md) 的已核输入范围。

1. 搜 Collatz first passage location stabilization、fixed target natural density、Tao first passage distribution 与引用链。[Tao v7](https://arxiv.org/html/1909.03562v7) 命题 1.11 用对数源、Syracuse 首过，§7.1 的混合按 [P2101](../../reports/MATH_R21_joint_entrance_clock_clt_v1.md) 接入。Weaver [#12 v1](https://rstation.ai/problems/collatz/papers/12) 给首入奇单位的下界及钟窗，[#102 v1](https://rstation.ai/problems/collatz/papers/102) 给真实源上落点的一致幂上界。两者均保留为先例。按已采用的 [Valbuena 盆地表](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 及项目 V005、L100、L125、L151 的实际范围使用。没有由首入后任意长的后程自动得到终点。
2. 不带题名搜 entrance law infinity first passage renewal undershoots total variation、signed products Dobrushin contraction counterexample。[无负跳 Feller 过程从无穷入界](https://www.sciencedirect.com/science/article/abs/pii/S0167715220301620) 及 [可数状态链](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/01d0892549619cb25d928f15ec7230ed_MIT6_262S11_chap05.pdf) 提示分开跨界与内部演化。未假设真实整数每次过界都会独立更新，未验证共同小集。
3. 搜公开 AI、Lean 及更新。lean_assurance_lab [#275 v1](https://rstation.ai/problems/collatz/papers/275) 有相邻层父子期限损失的条件性证书，[#429 v1](https://rstation.ai/problems/collatz/papers/429) 处理普通靶的密度尾，(3) 是壳上误差先例。Younso [2612.01860 v1](https://hexagonmath.org/pdf/2612.01860v1) 陈述末段期限，单独形式化的是有限下降。另看 [FirstPassageLinearTransport](https://github.com/shaikidris/FirstPassageLinearTransport) 及 Valbuena 的声明表，未把有限下降扩充到 G001。[增量目录](https://rstation.ai/api/v1/problems/collatz/papers?view=abstracts&from_number=434&sort=new&limit=100) 经只读 API 返回空列表。未外部提交，未做本地 Lean。

**仍缺** 能用于真实未认证源的严格减少，尤其须分辨无穷迟到与有限迟到。仅就上述核到的范围比较，不作首创判断。准备就绪。

### 补查一，任意稀疏集合、三进尾与有限块障碍

定向搜 Collatz landing uniform integrability arbitrary sparse sets、conditional ternary entropy、inverse prefix，另查 random walk descending ladder renewal 与 Pinsker chain rule。[#9 v2](https://rstation.ai/problems/collatz/papers/9/v2)、[#135 v1](https://rstation.ai/problems/collatz/papers/135/v1)、[#324](https://rstation.ai/problems/collatz/papers/324) 各有三进律、倾斜熵或路径存活限制。[#102 v1](https://rstation.ai/problems/collatz/papers/102) 对集合的界有随门槛增长的损失。这里须检验稀疏度任意慢趋零、仍统一于真实源的结论，及全体有符号表续接是否真收缩。对照 [Duchi 讲义](https://web.stanford.edu/class/ee377/lecture-notes.pdf)、[随机游走阶梯变量](https://www.uni-muenster.de/Stochastik/lehre/SS15/StRek/StochRekgl.pdf)，标准熵不等式只用于有限随机变量。

### 补查二，精度临界点与首入熵

查 Collatz entropy critical precision、Syracuse fixed total shift、first landing Shannon entropy、visitation finite reciprocal sum。对照 [#427 v1 及其附件](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement) C1333、[#355 附件](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement) 的线性精度与 [#30 v2](https://rstation.ai/problems/collatz/papers/30/v2)。本轮尝试不用其无余量外推，直接测单个新三进位被续字抹去的临界区。[#176](https://rstation.ai/problems/collatz/papers/176) 是折扣首达总变差先例。[#332](https://rstation.ai/problems/collatz/papers/332) 的窄源会聚于少量点，不能把下文定宽权窗任意缩窄。[#322](https://rstation.ai/problems/collatz/papers/322) 的倒数可和访问集合是不同的多层事件。

## 55.1 在不规定低端命运的前提下换源

记 $Z\ge2$ 是整数，$\rho_Z=\inf\{j\ge0:T^jx\le Z\}$，$E_Z(x)=T^{\rho_Z}x$，不入者归单独一个符号 $\partial$。对 $Y\ge2Z$ 记
$$
\mu_{Y,Z}=\kappa^{-1}\sum_x W_Y(x)\delta_{E_Z(x)},\qquad
 \kappa=\tfrac12\log(4/3).
$$
这里 log 无下标取自然对数，总变差一律用绝对值和。保留原权，故总质量是 $1+O(1/Y)$，由积分及分段单调求和得。以下换源是 [#429 (3)](https://rstation.ai/problems/collatz/papers/429) 同类壳估计和 (54.12)–(54.17) 的短推论。

**断言 L152。** 对所有 $X\ge Y\ge2Z$、任意 $A>0$，
$$
\|\mu_{X,Z}-\mu_{Y,Z}\|_1\ll_A (1+\log(Y/Z))^{-A}.                 \tag{55.1}
$$
特别有概率极限 $\mu_{\infty,Z}$，同界有效。可以对落点附加由它决定的任意实际后程标记，含永不命中。首入前所耗的时间没有包括在这个标记里。

**证明。** 令 $f_V(x)=x^{-1}(1-V/x)_+$，$P$ 表示快捷推前。$f_Y-f_X$ 绝对可和，且在 $x\le Y$ 为零。任取 $|a|\le1$，$F(x)=a(E_Z(x))$ 在 $x>Z$ 满足 $F(x)=F(Tx)$，故
$$
\langle (P-I)(f_Y-f_X),F\rangle=0 .
$$
按 (54.17) 逐项展开，每个 $V=Y,X$ 除 $W_V$ 外剩
$g_0(x)x^{-1}(1-3V/(2x))_+$ 和在 $x>3V/2$ 支持的 $O(1/x^2)$。在该支集所交第 $\ell$ 壳取
$t=\max(0,\lfloor(\ell-\log_2 Z)/2\rfloor)$。非零权处的前 $t$ 步不可能先穿界，因为 $T^i x\ge x2^{-i}$。因而 $F(x)$ 可按 $T^t x$ 分组。用 (54.12) 前缀估计及分部求和，每壳为
$$
O(\epsilon_t+2^{t-\ell}+2^{-\ell}).
$$
$t$ 每值只用常数次，从 $\tfrac12\log_2(Y/Z)-O(1)$ 起。由 (54.12) 后的混合估计 $\epsilon_t\ll_D(1+t)^{-D}$，取 $D>A+1$ 求和即可。下文 55.4 另给不依赖外部混合的证明。

## 55.2 首入小集合，允许占比任意慢趋零

**断言 L153。** 写 $\gamma=\log_2 3,\ g=1-H_2(1/\gamma)>0$，$H_2$ 是二进熵。任取 $0<\eta<1$，任意 $D\subset(Z/2,Z]$ 整数集合，统一于 $2Z\le X\le\infty$，
$$
\boxed{\mu_{X,Z}(D\cup\{\partial\})\ll_\eta
       (|D|/Z+Z^{-g})^{1-\eta}.}                                    \tag{55.2}
$$
此处 $g$ 小于 Weaver #102 的改进指数。改进方向是去掉随 $Z$ 增长的集合项前因子，覆盖任意慢稀疏度，不称在所有范围更强。

**证明第一步，有限视野。** $L\ge1$ 是整数，$2Z\le Y\le 2^L Z$，假设 $(L+1)^4\ll Z$。先证
$$
\mu_{Y,Z}(D\cup\{\partial\})\ll
 e^{-cL}+(L+1)^4(|D|/Z+Z^{-g}).                                    \tag{55.3}
$$
从窗内源第一次到 $\le R$，若源已在其中则时刻为零，否则落在 $(R/2,R]$。对固定落点 $y$ 在这半壳，给定时刻 $t\le C(L+1)^2$ 和奇输入数 $p$，由路径全在 $R$ 以上直到最后一步，
$$
y=x\,3^p2^{-t}\prod_{i<t,\ T^ix\ {\rm 奇}}(1+1/(3T^ix)),
 \qquad 1\le\prod\le e^{t/(3R)}.                                    \tag{55.4}
$$
故当 $Z\le R\le 3Y$ 时每个 $t$ 只有常数种 $p$，各有 $O(1+Yt/R)$ 个整数源。用 $W_Y\ll1/Y$，每个指定落点截至该期限共花 $O((L+1)^4/R)$。只须再估未按期入界的源。

若 $\log_2 Z\ge40(L+1)$，在 $t=20(L+1)$ 仍未入，则 $Z<T^t x\le (3Y/2)3^p2^{-t}+(3/2)^t$，迫使 $p>0.59t$。长 $t$ 的奇偶字在模 $2^t$ 上恰好各一个，源窗长 $Y\ge2^t$，故这一部分权 $O(e^{-cL})$。

否则令 $R$ 从第一个盖住 $3Y/2$ 的 $2^jZ$ 起逐次减半，直至 $2Z$。看每个首次入 $\le R$ 的点，若已 $\le R/2$ 就跳过该层。在 $(R/2,R]$ 起再走 $k=\lfloor\log_2 R\rfloor$ 步仍未入 $\le R/2$ 者是坏点。由
$R/2<R3^p2^{-k}+(3/2)^k$ 得 $p\ge k/\gamma-O(1)$。二项计数给坏点数 $O(R^{1-g})$。首次遇坏层以前共走至多 $C(L+1)^2$ 步，由 (55.4) 将各层坏点的费用按 $R^{-g}$ 求和。全好者按期入界，再用 (55.4) 计算 $D$ 即证 (55.3)。此过程无需各层独立。

**第二步，选视野。** 令 $b=|D|/Z+Z^{-g}$，当 $b$ 小时取 $L=\lceil b^{-\eta/4}\rceil$，有 $(L+1)^4\ll Z^{g\eta}$。取 $Y=\min(X,2^L Z)$，换源时 (55.1) 取 $A\ge4/\eta$。于是 (55.3) 推出 (55.2)。$b$ 有固定下界时直接用总质量。

### 补查三，跨层全程访问的临界稀疏度

**目标变更。** 对给定各层比例上限 $q_j$，判断在降到 $H$ 前碰到这些点的质量，是否以 $\sum\sqrt{q_j}$ 为分界。特查 dyadic prescribed densities hitting reciprocal cuts、sharp deadlines、first upward crossing、recent Lean first passage 及 rare excursions negative drift、Kochen–Stone。Freelan Lab [#195 §3–5](https://rstation.ai/problems/collatz/papers/195) 的成功词和末次成功法，在一整段高度可给倒数成本 $O(1/\log Y)$ 的必经截集。其成功词端点同余计数可直接用，特别是 $q_j\asymp j^{-2}$ 的可遇性不应记作新想法。[#322](https://rstation.ai/problems/collatz/papers/322) 的求和分界针对统一期限，使用 [Weaver #146 §7](https://rstation.ai/problems/collatz/papers/146) 的有限柱弱二次尾。下文将该尾单列为条件，另给不取此条件的版本。[#249](https://rstation.ai/problems/collatz/papers/249) 的不同上穿点数量、[#7 v3 更正](https://rstation.ai/problems/collatz/papers/7/v3) 的避低界与此处直接命中指定逐层稀疏度不同。跨域参照 [Blanchet–Glynn](https://www-leland.stanford.edu/~glynn/papers/2006/BlanchetG06.pdf) 及 [二次矩法](https://www.stat.berkeley.edu/users/pitman/s205f02/lecture6.pdf)。这里必须在真实整数上证明高、低两次试验之间的联系，不能在长于二进字长后假定奇偶再次独立。

## 55.3 纯有限的带标记混合

接下来去掉 55.1 所需的外部混合输入，并为较远两次试验保留早段的整段余数。以下只用公平有限字。与 #427 附件 C1333 比，那里清空线性长的整块三进尾，留固定线性余量。这里能定量处理单个最高位的临界窗、次线性长的整块，未声称后者达到 C1333 全部精度。

**定义。** 长 $s$ 字 $v$ 有 $Q$ 个奇输入，$2^sT^sx=3^Qx+B_v$。在前段三进深度 $p\ge0$ 上，输入两个相差 $3^p$ 的剩余类，续字后同看 $Q$ 和模 $3^{p+Q+1}$ 的分子。写
$$
a_{q,p}=\tfrac12\|\mathcal L(B_v\bmod3^{q+p+1}\mid Q=q)
        -\mathcal L(B_v+3^{q+p}\bmod3^{q+p+1}\mid Q=q)\|_1,
 \qquad \eta_{p,s}=\mathbb E a_{Q,p}.                                \tag{55.5}
$$
这里半绝对值和是两概率的最小不配对概率。若有旧字长 $t$，续接式为 $3^q c+2^t B_v$。除掉单位 $2^t$ 后差仅可能变号，故系数仍为 (55.5)。每个模 $3^p$ 纤维内总和零的有符号表，逐纤维匹配正负质量，得到绝对值和至多乘 $\eta_{p,s}$。单纤维一对单位质量达到此界。续接后每个新纤维仍有零和。保留旧、新奇数次数再合并，只会降低范数。因此
$$
\eta_{p,s+u}\le\eta_{p,s}\max_{0\le j\le s}\eta_{p+j,u},\quad
 \epsilon_{t+u}\le\epsilon_t\max_{0\le p\le t}\eta_{p,u}.               \tag{55.6}
$$
第二式用 (54.12) 每个旧字在最后三元纤维内的 $g_0$ 和为零。两序列随总步数单调不增，$\epsilon_0=2/3$。

**有限熵预算。** $n=\lfloor s/\gamma\rfloor,\ L_s=\log_2(s+1)+\log_2(e(1+3s/4))$。给定 $Q$ 时 $B_v$ 唯一恢复字，因为
$B_v=\sum_{i=1}^Q3^{Q-i}2^{b_i}$ 的二进赋值读出首个奇位置 $b_1$，减后迭代。因此 $H(B_v\mid Q)=s-H(Q)$（此段用比特）。从常数项除以分母后的仿射递推，平均斜率为 1，平均偏移为 $1/4$，故 $\mathbb E B_v/2^s=s/4$。写 $B_v=3^n J+C,\ 0\le C<3^n$。由 $\mathbb E J\le3s/4$ 和同均值几何分布的熵上界，得
$$
n\gamma-H(C\mid Q)\le L_s,\qquad
 \sum_{p\ge0}\left(\sum_{q:q+p<n}\Pr(Q=q)a_{q,p}\right)^2
 \le2\ln 2\, L_s.                                                    \tag{55.7}
$$
第二式把 $C$ 从低位向高位使用熵链式法则。固定 $q$ 和所有较低位，第 $q+p$ 位的条件分布与自身循环移位的半绝对差至多是相对均匀半绝对差的两倍。由 Pinsker 不等式，平方至多是以比特计的该位熵亏损乘 $2\ln2$。对前缀和 $q$ 用 Jensen，再对 $p$ 加总。每个 $q$ 的同一位最多收一次。

**从总预算抽出单个深度。** 取整数 $0\le K\le r<s$。先读至第 $k$ 个 1，$0\le k\le K$，$k=0$ 不读。超过 $r$ 位先付失败概率。否则保留所读的具体字，深度增加 $k$，余长至少 $s-r$，用 (55.6) 的单调性。把所得上界对 $k$ 平均，用 (55.7) 和 Cauchy。记 $Q_h\sim{\rm Bin}(h,1/2)$，则
$$
\eta_{p,s}\le \Pr(Q_r<K)
 +\Pr(Q_{s-r}+p+K\ge\lfloor(s-r)/\gamma\rfloor)
 +\sqrt{2\ln2\,L_{s-r}/(K+1)}.                                      \tag{55.8}
$$
反过来，若 $Q+p\ge s/\gamma+u$ 且 $B_v<2^s3^u$，则在对应圆周上原值和位移后的保留值分离。丢弃部分按期望控制，两份都付，得到
$$
\eta_{p,s}\ge\Pr(Q_s+p\ge s/\gamma+u)-s/(2\cdot3^u),\qquad u>0.       \tag{55.9}
$$
令 $r=\lceil(s\log s)^{1/3}\rceil,\ K=\lfloor r/3\rfloor,\ u=2\log_3 s$。由二项最大原子 $O(s^{-1/2})$ 及 $Q_s=Q_{s-r}+Q'_r$，两侧门槛移动 $O(r+\log s)$ 至多付 $O((r+\log s)/\sqrt s)$。故统一于 $p$，
$$
\boxed{\eta_{p,s}=\Pr(Q_s+p\ge s/\gamma)
                 +O(s^{-1/6}(\log s)^{1/3}).}                        \tag{55.10}
$$
特别当 $p=(1/\gamma-1/2)s+v\sqrt s+o(\sqrt s)$ 时极限为标准正态分布函数 $\Phi(2v)$。这描述最坏纤维，不能把它当真实 $\epsilon_t$ 的下界。

## 55.4 从有限块控制整个尾和

**断言 L154。** (55.5)–(55.10) 连同下述推论均不需 S007 或平台预印本。对 $t\ge32768$，$s=16t,\ r=\lfloor3t/2\rfloor,\ K=\lfloor2t/3\rfloor$，(55.8) 给
$$
\max_{p\le t}\eta_{p,16t}\le
 \beta(t):=2e^{-t/200}+\sqrt{3\ln2\,(2\log_2 t+10)/t}
 \le 1/19 .
$$
前两项相对均值的偏差至少为 $0.08t,0.2t$，用 $1/\gamma>0.63$ 及二项 Hoeffding 界，另有 $L_{s-r}\le2\log_2t+10$。所以
$$
\epsilon_{17t}\le\beta(t)\epsilon_t,\qquad
 \sum_{u\ge t}\epsilon_u\le152t\epsilon_t,\qquad
 \epsilon_u\ll\exp(-c(\log(2+u))^2)                                 \tag{55.11}
$$
对某绝对 $c>0$。中式按长度 $16\cdot17^jt$ 的区间加总，末式在几何层上乘 $\beta(17^jt)\ll_t\sqrt{1+j}\,17^{-j/2}$，再用单调性。因此 (55.1) 的右端亦可换成 $C\exp(-c'\log^2(2+\log(Y/Z)))$。在 (55.3) 选 $L=\lceil\exp(C'\sqrt{\ln(1/b)})\rceil$，常数充分大，即把 (55.2) 加强为 $b\exp(O(\sqrt{\ln(1/b)}))$（小 $b$）。(55.2) 还给首入 Shannon 熵 $\ln Z+O(1)$。确实按概率降序排，前 $k$ 项不超过 $C_\eta[(k/Z)^{1-\eta}+Z^{-g(1-\eta)}]$，第 $k$ 项至多再除 $k$。任取 $1<q<1/(1-g)$，选充分小的 $\eta$ 后得 $\sum p_i^q\ll_q Z^{1-q}$，用 Jensen 和支集大小即得。

**明确数值。** 在 (54.14) 和 (54.17) 中可使用
$$
\widetilde R_m=2\ln 2\sum_{t\ge m}\epsilon_t+18\,2^{-m}+6\,2^{-2m}.
$$
令 $t_j=2^{15}17^j,\ m=t_6=790939860992$。前六步 $\beta(t_j)$ 依次至多为 $1/19,1/64,1/256,1/1024,1/4096,1/16384$，其后 $\le1/289$。故 $\epsilon_m\le(2/3)/(19\cdot2^{50})$，尾和 $\le17m\epsilon_m$。这给出低于 $0.0042$ 的统一密度误差 $\widetilde R_m/\kappa$。数量级是**二进位长**约 $1.58\cdot10^{12}$ 的整个窗，仍无法枚举，未给 $d(G)$ 的新数值。

**下文所需的余数忘却。** 令 $0<a<1$ 固定。对长 $s$ 公平字，保留 $Q$，在 $B_v\bmod3^{Q+p}$ 将最高 $p$ 位均匀独立重抽，若 $p\le s^a$，变化的绝对值和为 $O_{a,D}(s^{-D})$ 对任意 $D$ 成立。逐位从高到低均匀化，代价至多 $2\sum_{i<p}\eta_{i,s}$，因为已均匀的更高位不再影响本位比较。对每个 $i$ 从 $t=\max(32768,\lceil s^a\rceil)$ 开始，初始深度 $\le t$，续 $16t$ 步后深度 $\le17t$，再续 $16\cdot17t$ 步，至下一段装不下。由 (55.6) 连乘至少 $\gg_a\log s$ 个因子 $\ll\sqrt{\log s/s^a}$，即得所需结论。

在正实区间 $I$ 上，对任意模 $3^p$ 的指定剩余 $b$，以及 $|F|\le1$ 且 $F(y)=F(T^s y)$ 的测试（只要求在 $I$ 上），相应有
$$
\left|3^p\!\!\sum_{y\in I,\ y\equiv b(3^p)}F(y)
              -\sum_{y\in I}F(y)\right|
 \ll_{a,D}|I|s^{-D}+O(3^p 2^s).                                     \tag{55.12}
$$
按 (54.12) 的真实字反算，对每字输出的模 $3^{Q+p}$ 残数由 $B_v+3^Q b$ 乘单位给出。移走两端平移、补整周期，每字在指定类付常数个点，乘回 $3^p$。全源先平均所有指定类，得到同样端点界。完整周期部分恰比较平移的字直方图与均提的直方图，代价由上段给出。更明确地，对每个 $Q=q$ 共同像区间长 $3^q|I|/2^s$，完整周期数至多 $|I|/(2^s3^p)$，还原因子和总字数恰消掉分母。特别留意主误差没有乘 $3^p$。

## 55.5 跨层访问定理

记 $I_j=(2^{j-1},2^j]$，$q_j=|D\cap I_j|/2^j$。用自然抽样，写
$$
M_H(D)=\sup_{X\ge1}\frac1{\lfloor X\rfloor}
 \#\{x\le X:\rho_H(x)=\infty\ \text{或}\ 
                     \exists t<\rho_H(x),\ T^t x\in D\}.
$$
先降到 $H$ 以后的访问不计。这个次序至关重要。

**L155，稀疏上界。** 任意 $0<\delta<1/2$，有某个 $b>0$ 使
$$
M_{2^h}(D)\ll_\delta 2^{-bh}+\sum_{j>h}q_j^{1/2-\delta}.             \tag{55.13}
$$
**另列条件 J146。** 若采用 Weaver [#146 §7](https://rstation.ai/problems/collatz/papers/146) 的有限三进柱一致弱二次尾，则
$$
\sum_j\sqrt{q_j}<\infty\ \Longrightarrow\
                 M_H(D)\longrightarrow0 .                            \tag{55.14}
$$
(55.13) 不用这个条件。

**L156，反方向（55.6 节证明）。** 对任意非增序列 $0<d_j\le1$，若 $\sum_j\sqrt{d_j}=\infty$，存在一个固定集合 $D$ 满足 $q_j\le d_j$ 且对每个固定 $H$，
$$
\lim_{X\to\infty}\frac1{\lfloor X\rfloor}
 \#\{x\le X:\exists t<\rho_H(x),\ T^t x\in D\}=1 .                    \tag{55.15}
$$
此方向不用 J146，且明确要求真的碰到 $D$。对 $d_j=j^{-\alpha}$，$\alpha>2$ 时 (55.13) 给出避免，$\alpha\le2$ 时有 (55.15) 的构造。取 $d_j=1/(j\log(j+1))^2$（最初几项截为 1）仍可命中。该例在每层都比 $1/j^2$ 小一个趋零的因子。这里只定存在性，不是说任意满足上限的集合都会被访问。

### 证明 (55.13)

以 $X$ 位于 $I_n$ 的全体整数源为例，统一于整层 $I_n$ 均匀分布的界通过正权支配及对各层求和即适用于前缀。对 $i=n,n-1,\ldots,h+1$ 分段。从首次到 $\le U=2^i$ 的点 $y\in I_i$ 开始，止于首次到 $\le U/2$ 之前。未到本段者不计，永远停在某段内的情形对该段按超时收费。

对于 $E\subset I_i$，实际进入该集合的概率至多
$$
C_\eta (|E|/U+U^{-g})^{1-\eta}.                                    \tag{55.16}
$$
当 $n-i\ge2$ 时，在 $I_n$ 上 $W_{3\cdot2^n/4}\gg2^{-n}$，用 (55.2)。$n=i$ 直接计数，$n=i+1$ 时源长可比 $U$，仍要避免逐层法的损失随层数增长。令 $b'=|E|/U+U^{-g}$，仍取 $L=\lceil (b')^{-\eta/4}\rceil+2$，按 (55.3) 两种情况原地证明，无需换源。由此得到统一 (55.16)。

先在 $I_i$ 上按普通均匀整数计数。令 $m=\lfloor i/2\rfloor$。在段内留过 $t\le m$ 步的比例 $\ll e^{-ct}$，由 $T^t y>U/2$ 和奇偶字计数立得。所有晚于 $m$ 或永不出段的源，传回 (55.16) 后对 $i$ 合计为 $O(2^{-b h})$。其余只看 $0\le t\le m$ 步。在段内升到 $I_j,\ j\ge i$ 需要
$3^{p_t}2^{-t}\gg2^{j-i}$，因实际乘积修正 $\le\exp(2m/(3U))$。公平字下 $3^{p_t}2^{-t}$ 的期望为 1，故单时刻概率 $\ll2^{i-j}$。另对每个指定终点 $z\in D\cap I_j$ 用 (55.4) 反算，给定 $t$ 只有常数种 $p_t$，每种的候选初值区间长 $O(t)$，故比例又 $\ll(1+t)2^{j-i}q_j$。

由三界取小，分给指数尾任意小正幂再对 $t$ 求和，整段碰到该层的比例至多
$C_\eta\min(2^{i-j},2^{j-i}q_j)^{1-\eta}$。先在普通整数上对 $j$ 作并集，再用一次 (55.16)，使 $U^{-g}$ 只收一次。由次可加性和几何级数
$$
\sum_{i\le j}\min(2^{i-j},2^{j-i}q_j)^{(1-\eta)^2}
 \ll_\eta q_j^{(1-\eta)^2/2}
$$
即得 (55.13)。先取 $\eta$ 足够小。此法同时处理非奇点和奇点。

### 条件性端点 (55.14)

**短时输入。** 对 $A\subset I_j,\ 1\le t\le j/10$，所有起点中在 $t$ 步内到达 $A$ 的倒数和
$$
\ll (1+t)\sqrt{|A|/2^j}.                    \tag{55.17}
$$
这是 [#322 式 (2) 前后](https://rstation.ai/problems/collatz/papers/322) 单层论证。写明转换以便识别唯一条件。纯偶路付 $2\sum_{z\in A}1/z$，否则最后奇源 $v=(2^f z-1)/3,\ f\ge1$。去初始偶步至多倍增费用。前面 $k<t$ 个 Syracuse 奇步逆词的修正倒数和为 $\rho_k(v)/v$，$\rho_k$ 为独立几何赋值的 $k$ 位三进密度，$\rho_0=1$。这由每个逆词倒数乘 $\prod 3u/(3u+1)$ 后得到 $3^k2^{-\sum e}/v$ 并按整除相加。真实短路各点至少 $2^{j-1-t}$，去修正至多费常数。对固定 $f$，候选 $v$ 沿步长 $2^f$ 取值，$3^k\le 2^j$。J146 即
$\Pr_{v\bmod 3^k}(\rho_k(v)>r)\ll r^{-2}$ 一致于 $k$。积分 $\min(|A|,C2^j/r^2)$ 再用 $1/v\ll 2^{-f-j}$，对 $f,k$ 求和给 (55.17)。

**去掉时间损失。** 仍用整层 $I_n$ 均匀源。取一个大整数 $B$，后令 $B\to\infty$。对最高 $B$ 个下降段，先只看至各自层上方 $B$ 层。固定 $B$，(55.13) 证明中的逐段估计和 $q_j\to0$ 使这一部分在 $h\to\infty$ 时消失。更高上穿的代价 $\ll B2^{-cB}+O(2^{-bh})$，由上述段内鞅的最大值不等式和 (55.16) 得到。若不足 $B$ 段，也同样处理。

其余各段定义 $m_i=\min(i,n-i)$，取 $a=10^{-4}$。舍去段内曾升过 $2^{i+a m_i}$ 的路径。按同样的鞅估计，含超时合计 $\ll\sum_{i>h,n-i\ge B}(2^{-c a m_i}+2^{-bi})$，随 $B,h$ 增大趋零。剩余在 $I_j$ 的访问满足 $0\le j-i\le a m_i+1$，故写 $m=\min(j,n-j)$ 时，必有 $m\ge B/2$（取 $h\ge B$）且 $j-i\le 2am+2$。特别必在首达 $2^j$ 后、首达 $2^{j-d}$ 前发生，$d=\lceil2am\rceil+4$。此事件只依赖首入 $2^j$ 的标签。

用 $W_{3\cdot2^n/4}$ 支配整层，再以 (55.1) 换为 $W_{2^{j+\ell}}$，在整数 $am\le\ell\le 2am$ 上平均。每个 $j$ 的代价 $O(m^{-3})$，总共 $O(B^{-2})$。从这些新源出发，首达 $2^{j-d}$ 在 $t=\lceil m/20\rceil$ 步以内，除去 $O(e^{-cm})$ 的权。确实若仍未入，$T^t x>2^{j-d}$ 强迫 $p_t>0.59t$（对充分大的 $B$，用 $\ell+d+1\le4am+6$），且源长远大于 $2^t$。平均后的源权逐点 $\ll1/(mx)$，因为每个 $x$ 只在常数个窗中出现。故用 (55.17) 每个 $j$ 只花 $O(\sqrt{q_j})$。先令 $h\to\infty$，再令 $B\to\infty$，即得 (55.14)。

## 55.6 稀疏度上限发散时构造真的访问

以下证明 (55.15)。全部概率均从实际整数极限取得。只比较有限个层的事件，无需先构造一条从无穷出发的随机轨道。

### 固定低界测试有自然均值

若有界函数 $F$ 在某一固定界以上满足 $F(x)=F(Tx)$，则 (55.1) 给出 $\kappa^{-1}\sum W_Y F$ 的极限。永不入界时若 $F$ 的值不唯一，同一证明直接用不变性即可。写 $A(R)=R^{-1}\sum_{x\le R}F(x)$。按偶、奇推前一次，
$$
A(R)=\tfrac12[A(R/2)+A(3R/2)]+o(1).
$$
奇像的模 3 偏差用 (55.12)，丢掉 $y<\sqrt R$，取 $s=\lfloor\log_2 R/3\rfloor$。迭代固定 $N$ 次，所得二项平均与其乘 3 后的平均相差 $O(N^{-1/2})+o_N(1)$（二项分布平移一格）。先 $R\to\infty$，再 $N\to\infty$，得 $A(3R)-A(R)\to0$。由递推也有 $A(2R)-A(R)\to0$。因 $\log_2 3$ 无理，$2^a3^b$ 对整数 $a,b$ 在正实数中稠密，且 $A$ 对比例接近 1 的变化一致连续到 $O(1/R)$。故 $A(cR)-A(R)\to0$ 对每个固定 $c>0$ 成立。在 $[1/2,3/2]$ 上用有限分割逼近 $W_1$，即得 $\kappa^{-1}\sum W_R F=A(R)+o(1)$。此自然均值记作 $\mathbb P(F)$ 或 $\mathbb E F$。特别地，若均值为 $d$，则在 $[V/4,4V]$ 内任意子区间上 $\sum(F-d)=o(V)$ 一致成立。

### 每一层的试验与代价

取 $R_k$ 为不小于 $C/\sqrt{d_{2k}}$ 的最小 2 的幂，$C$ 是下文取大的绝对常数。只保留充分大且 $R_k\le k^2$ 的 $k$。由于 $d_j$ 非增，保留集上 $\sum 1/R_k=\infty$（删去的尾至多 $\sum k^{-2}$）。

令 $U=2^k$。从首次到达 $\le U$ 的实际整数点开始，读后续奇偶字，记前 $r$ 位乘数 $M_r=3^{p_r}/2^r$。若 $M_r$ 先达到 $R_k$ 而未曾 $<1$，且 $r\le b_k=\lceil2000\log_2(k+1)\rceil$，称 $E_k$ 成功。未到、从 $\le U/2$ 开始或超时均算失败。该事件在 $x>U$ 有不变性。它是首次低界以后、下一次降至 $\le U/2$ 以前就能判定的试验，因为成功前所有未决的 $M_r\ge1$。

在公平字上成功概率记 $\pi_k$。有
$$
c/R_k\le\pi_k\le1/R_k.                         \tag{55.18}
$$
上界由 $M_r$ 非负鞅。下界可先要求第一位为 1，概率 $1/2$。此后从 $3/2$ 走到 $<1$ 或 $\ge R_k$，上界超调至多 $3R_k/2$，下界退出时小于 1。停时几乎处处有限（负对数漂移），停止的鞅有界，故不限时成功概率至少 $1/(6R_k)$。到 $b_k$ 仍未停的概率至多 $\Pr(M_{b_k}\ge1)\le\exp(-2(1/\gamma-1/2)^2 b_k)=o(k^{-2})$。

设 $V=2^k R_k$。每个实际成功终点在 $(V/2,2V]$，因为最终倍率在 $[R_k,3R_k/2]$，且偏移 $\le(3/2)^{b_k}=o(U)$。对每个成功词 $v$，把该区间中满足
$2^{|v|}y\equiv B_v\pmod{3^{p(v)}}$
的所有整数加入 $D$。这是 [Freelan Lab #195 引理 1–2](https://rstation.ai/problems/collatz/papers/195) 的端点节约。所占比例至多常数倍
$$
\sum_v 3^{-p(v)}+O(2^{b_k}/V)
       \le R_k^{-1}\sum_v 2^{-|v|}+O(2^{b_k}/V)\ll R_k^{-2}.
$$
成功词前缀互斥。因 $R_k$ 非减，受影响的两层指标 $k+\log_2 R_k,\ k+\log_2 R_k+1$ 至多重叠两次，且都 $\le2k$。取 $C$ 充分大并舍去有限个初层，便有所有 $q_j\le d_j$。

### 真实试验之间的联系

要证的三个估计如下。对于每个预先固定的低界事件 $F$（其指标在某固定界以上不变），
$$
\begin{split}
 \mathbb P(E_k)&=\pi_k+O_D(k^{-D}),\\
 \mathbb P(E_k\cap E_j)&\le C_0\pi_k\pi_j+O_D(k^{-D}),\quad j<k,\\
 \mathbb P(E_k\cap F)&=\pi_k(\mathbb P(F)+o_F(1)).
 \end{split}                                                         \tag{55.19}
$$
第二行统一于保留的 $j$，第三行只用于固定的有限组事件。没有假定整个过程的奇偶独立。

**共同起点。** 置 $L=\lceil k^{1/8}\rceil,\ Y=2^{k+L}$。对每项，$k$ 足够大后都可把自然极限按 (55.1) 换成 $\kappa^{-1}W_Y$ 源，误差 $O_D(k^{-D})$。在 $t_0=20(L+1)$ 步还未到 $U$ 的源由 (55.3) 的公平字段证明花 $O(e^{-cL})$。

**近距离。** 对 $k-j\le\sqrt k$，读 $N=\lceil100(\sqrt k+L+b_k+1)\rceil$ 位。为估计这段的事件，可以暂令实起点服从密度 $W_Y/\kappa$，并独立用公平位选定每一步的实仿射分支。确实对每个给定字，在实起点上比较 $T^r x$ 与两个门槛及其一半只切出 $O(N)$ 个区间，整数源还须取模 $2^N$ 的一个剩余类。按分段单调求和，合计误差 $O(N2^N/Y)$。在实模型中由同样的二项下降界，至 $N-b_k$ 仍未达两个门槛的概率 $O(e^{-c\sqrt k})$。各首入都是关于实起点与已读位的停止时刻，随后未读位公平。较高层试验至迟在首次进入下一层时已经决定，较低层试验不会复用已读位。故第一行及第二行的近距离部分成立。只看第一行时取一个门槛即可。

**远距离和固定事件。** 取 $k-j>\sqrt k$ 时 $F=1_{E_j}$，或取任一固定低界测试 $|F|\le1$。读首次入 $U$ 的前缀 $w$，长 $t\le t_0$，再读成功词 $v$。暂在实起点上选出满足前缀首次入界的区间 $I_w\subset[Y/2,3Y/2]$，每个前缀给一个区间。写
$$
y=T^{t+|v|}x=d x+e,\qquad d=(3^{p(w)}/2^t)M_{|v|}.
$$
这里只在指定字上使用实仿射延拓。非空时 $3^{p(w)}2^{-t}\asymp U/Y$，$d\asymp V/Y$，像区间 $J\subset[V/2,2V]$。整数真像在 $J$ 上恰是一条模 $3^p$ 的剩余类，$p=p(w)+p(v)$。这是按字逆算的充分必要条件。取 $s=\lfloor k^{2/5}\rfloor$，有 $p\le s^{1/2}$ 对充分大的 $k$ 成立，整个 $J$ 上 $F(y)=F(T^s y)$，因为 $y2^{-s}$ 仍高于较低门槛。整个成功路径尚未先过较低门槛，故 $F(x)=F(y)$。

按 (55.12) 在 $J$ 上去剩余类。对 $W_Y((y-e)/d)/\kappa$ 分部求和，其上确界及总变差均 $O(1/Y)$。对每对字，原贡献可换成
$$
\frac1{3^p}\sum_{y\in J\cap\mathbb Z}
              W_Y((y-e)/d)F(y)/\kappa                                \tag{55.20}
$$
且误差至多 $O_D(2^{-t-|v|} k^{-D}+2^s/Y)$。这里用 $V/(3^pY)\asymp2^{-t-|v|}$。

**求和时不损失稀有概率。** 所有可能的 $w$ 满足
$\sum_w 2^{-|w|}=O(1)$。左边至多为公平对数乘数随机游走落在 $-L+[-C_1,C_1]$ 的期望总次数。首次到该带后从带内出发，第 $r$ 步仍在带内的概率 $\ll e^{-cr}$（小 $r$ 用常数），由负漂移和二项尾即得。又 $\sum_v2^{-|v|}=\pi_k$，且字对数至多 $2^{O(t_0+b_k)}$，故总误差为 $O_D(k^{-D})$。

若 $F=1_{E_j}$，则 $\sum_{V/2\le y\le2V} F(y)\ll V(\pi_j+O_D(k^{-D}))$。这由有限个中心正权窗覆盖、(55.1)、第一行及 $\pi_j\gg j^{-2}$ 给出，因各窗离 $2^j$ 至少 $\sqrt k-O(1)$ 个二进层。代入 (55.20) 并使用刚才的求和界即证第二行。若 $F$ 固定，在每个 $J$ 上以自然均值替换 $F$，分部求和的总误差是 $o_F(1)\pi_k$。与 $F=1$ 比较即证第三行。

### 二次矩把正比例升至自然密度一

固定 $k_0$，仅用保留的 $k\ge k_0$。对 $k\le m$ 都未成功的事件 $F_m$ 有自然均值 $a_m$，因它是固定低界事件。假设 $a_m\downarrow a>0$。固定 $m$ 后，取 $S=\sum_{m<k\le n}1_{E_k}$，$P=\sum_{m<k\le n}\pi_k\to\infty$。由 (55.19) 逐项用自然均值，
$$
\mathbb E(S1_{F_m})=(a_m+o_m(1))P,\qquad
 \mathbb E S^2\le C_2 P^2+O(P+1)
$$
（第二行的误差按 $k$ 加 $k$ 次仍可和）。Cauchy 给 $a_m-a_n\ge(\mathbb E(S1_{F_m}))^2/\mathbb E S^2$。先 $n\to\infty$ 再 $m\to\infty$ 矛盾。故 $a=0$。取 $2^{k_0-1}>H$，每个成功都保证在首见 $\le H$ 前已到 $D$，用有限并集逼近即得 (55.15)。没有用自然密度的可数可加性。

### 补查四，回到真实期限与移动剩余类

查 shortcut Gaussian deviations first passage uniform moving target、affine progression five steps deadline、shrinking cylinders stopping law。对照 [#7 v3 更正](https://rstation.ai/problems/collatz/papers/7/v3)、[Shaik](https://shaikidris.github.io/polylog/paper/)、[Nashida](https://github.com/harappa/collatz-fixed-barrier-power-saving)、[#191 v2](https://rstation.ai/problems/collatz/papers/191/v2)、[Younso](https://hexagonmath.org/pdf/2612.01860v1)、[#427 附件 C1333](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement)。固定目标普通密度的慢命中结论已有 [R12](../../reports/MATH_R12_sharp_clock_snapshot_v1.md) L032，依赖 R11/V008。以下取 (55.16) 给移动界时钟的直接证明，目的是去掉这项依赖并保留任意有限日期测试。跨域 [稀有事件多次命中](https://webusers.imj-prg.fr/~bassam.fayad/DFS_shrinking.pdf) 只作比较。

## 55.7 回到有限期限

**L157。** $x$ 在 $I_n$ 上按普通计数，$1\le h<n,\ D=n-h,\ \theta=1-\gamma/2$。有绝对正数 $C,c$，一致于 $r\ge0$，
$$
\Pr\left(\left|\rho_{2^h}-D/\theta\right|>r\right)
 \le C\left(e^{-c r^2/(D+r)}+2^{-ch}\right),                         \tag{55.21}
$$
未到按失败计。特别以 $r\to\infty$ 可回收避低幂界。此处用 (55.16) 和有限字，未用 J146、V008 或其他首达定理。

**证明。** 在首次落入 $I_i$ 后，下降 $d$ 层，$1\le d\le i/40$。先在 $I_i$ 按普通计数。除去绝对有界的 $i$，对 $t\le i/2$，真轨的
$$
\log_2(T^t y)=\log_2 y-\theta t+\gamma(p_t-t/2)+O(i2^{-i/2})
$$
由 $T^a y\ge y2^{-a}$ 一致成立。奇偶字在前 $\lfloor i/2\rfloor$ 步严格公平。若比 $d/\theta$ 晚 $u$ 步，在 $\lfloor d/\theta+u\rfloor$ 检验是否已下穿，超过 $i/2$ 时改在 $\lfloor i/2\rfloor$ 检验。若早 $u$ 步，则截至 $\lfloor d/\theta-u\rfloor$ 的某个时刻中心化和至少向下偏离 $(\theta u-O(1))/\gamma$。由二项尾及其最大值界（对 $\exp(\lambda(p_t-t/2))$ 用最大值不等式再优化 $\lambda$），双侧合计
$$
\ll e^{-c u^2/(d+u)}+2^{-ci}.
$$
用 (55.16) 取固定 $\eta=1/2$ 从任意上层源传回，只改变常数和正指数。零长度误差用平凡界覆盖。

现在从 $i_0=n$ 起每次下走 $d_l=\min(\lfloor i_l/40\rfloor,i_l-h)$ 层，直至 $h$，若 $h<100$ 可直接放大常数。若只有一段已经得证。否则 $n\le 40D$，每个非末段 $i_{l+1}\le\lambda i_l$，可取 $\lambda=1-1/80$。分配容许偏差 $u_l=(1-\lambda^{1/4})r\lambda^{l/4}$。各段的 $2^{-ci_l}$ 加总受 $O(2^{-ch})$ 控制。若某段 $u_l>i_l/4$，用上面的固定 $i_l/4$ 偏差界即可收 $O(2^{-c'i_l})$。其余段
$u_l^2/(d_l+u_l)\gg (r^2/D)\lambda^{-l/2}$。当 $r^2/D\ge1$ 时指数尾求和即可，反之用平凡界。因每层都以真实**首次**下穿为起点，各时间相加给实际总钟，无需独立。

**推论 L158。** 对任何 $0<a<1$、任意 $B>0$，给定第 $n$ 层，任意 $p\le n^a$，任一非空剩余类集合 $C\subset\mathbb Z/3^p\mathbb Z$，以下对每个日期 $N\ge0$ 一致成立，
$$
\Pr_{I_n}(\tau>N\mid x\bmod3^p\in C)
       =\Pr_{I_n}(\tau>N)+O_{a,B}(n^{-B}).                            \tag{55.22}
$$
更一般可同时比较 $\tau$ 的整张分布（含无穷）及任意实际分量标记的绝对差总和。取 $s=\lfloor n/2\rfloor$，此前不可能到 1。对任意有界标记测试，初值在本层上都可写成 $f(T^s x)$，日期用 $s+\tau(T^s x)$。用 (55.12) 的证明直接测试这个末端函数即可，对应指数取 $a'\in(a,1)$。每个类的相对归一化误差 $O(3^p2^{s-n})$，先对单类再作凸组合。

最后，固定 $h$，所有 $\le2^h$ 且最终到 1 的点有共同有限剩余时间上界 $B_h$，不需要知道其数值。用 (55.21) 和 $1/\theta<5$，先 $n\to\infty$ 后 $h\to\infty$，得
$$
\Pr_{I_n}(5n<\tau<\infty)\to0,\qquad
 \Pr_{I_n}(\tau>5n\mid x\bmod3^p\in C)\to 1-d(G).                     \tag{55.23}
$$
$G$ 的自然均值由 55.6 开头得到。故开工目标确可固定 $N_m=10m$ 来试，$W_{2^{2m}}$ 所跨两层的有限迟到同样为 $o(1)$（另一层用 $5n-O(1)$）。**还没有把右边证明为零。**

## 55.8 真正剩余的一步

取 55.6 的标记集 $D$，例如 $d_j=1/(j\log(j+1))^2$（开头截断）。令 $B\subset D$ 是未能确认收敛的标记，可按层给任何有限证书。若对某 $\delta>0$ 可证
$$
\sum_{j\ge1} (2^{-j}|B\cap I_j|)^{1/2-\delta}<\infty,      \tag{55.24}
$$
则 $d(G)=1$。因为对每个 $H$ 几乎所有源先遇 $D$，其中不去 1 的必在低界前碰到 $B$。取 (55.13) 再令 $H\to\infty$，最后用 V005/H001 得 G001。取 J146 可用平方根版本。这个证书只需在指定稀疏集合上工作，但**目前没有 (55.24) 所需的额外节约**。

实际上每一个非空的 $D\cap I_j$ 都是模 $3^{O(\log j)}$ 的若干完整剩余类在该层上的并集。若存在正密度坏分量，(55.22)–(55.23) 表明它在这些层上仍占原比例，误差趋零。甚至对任意按层选择的这类并集都成立。因而仅凭成功词终点同余、首次入界法和几何稀疏度，无法生成缺少的节约。(55.19) 真正支持多次命中同一**局部事件**，却不能把“上次没到 1”当成新的独立试验。下一次应针对同一标记点的实际未来找可单独认证的结构，或改用前后都不由短字决定的观测。

### 补查五，回到原方案 A002

重开 [R03](../../reports/MATH_R03_first_passage_b5_v1.md) L008、[T004](../../tasks/T004_density_existence.md) 的自然密度存在问题。搜 generalized Collatz 3x+5 natural density all basins、3x+c natural density theorem、Lean fixed parameter，以及非格点 Choquet–Deny。最直接先例为 Sultanow [Same Shadows, Different Forests v4](https://www.preprints.org/manuscript/202610.2552)（2026-11-30，定理 1、2 及引言），覆盖全部奇 $c\ge-1$ 的对数密度和基于 Allikvere 传输的自然密度，Lean 范围不包括密度。对照 Petojević–Tamura [第 5–9 节](https://borowiecki.dev/pdf/2611.39424) 的更新与混合判据、[Lalley 讲义](https://galton.uchicago.edu/~lalley/Courses/383/Renewal.pdf) 的非格点机制。目标是消除项目 W001–W003 依赖，不声称这一定理的陈述首次出现。

## 55.9 重新接上参数 5，消除 A002 的外部传输假设

**L159。** 对每个固定奇数 $b\ge-1$，$T_b(2x)=x,\ T_b(x)=(3x+b)/2$（后一式限奇输入）。若有界 $F$ 在某固定界以上满足 $F=F\circ T_b$，则 $N^{-1}\sum_{x\le N}F(x)$ 有极限。特别地所有吸引域、每个固定点的前驱集都有自然密度。取 $b=5$ 得原方案的两个奇循环 $(1)$ 和 $(19,31,49)$ 对应的完整吸引域均有自然密度。以下是项目内直接证明，不取 W001–W003、V008、J146、S007 或外部混合定理。

**第一步，$3\nmid b$。** 每个长 $s$ 真实字仍对应恰一个模 $2^s$ 的输入类，因 $b$ 奇，延长一位时两个提升的当前位置相差奇数。其分子为 $3^Qx+bB_v$。乘 $b$ 是每个三幂模数的单位。故 (55.5)–(55.12) 的直方图差、上层均提和指定类比较不变，端点修正的常数允许依赖 $|b|$，因为 $|bB_v|/2^s\le |b|(3/2)^Q$。对本文所用的大正区间，实像不越过零；若仅有实平移越界，同一端点估计覆盖它。

令 $P_b$ 为 $T_b$ 的推前。沿用 (54.17) 的 $f_Y$。当 $Y>2|b|$ 时直接分解
$$
(P_b-I)f_Y(x)=W_Y(x)+
 \frac{3\,1_{x\equiv 2b\ (3)}-1}{2x}(1-3Y/(2x))_++e_{b,Y}(x),
 \qquad \sum_x |e_{b,Y}(x)|\ll |b|/Y.                              \tag{55.25}
$$
奇原像只可能是 $(2x-b)/3$ 且要为正。在 $2x/3$ 处展开平移项，低于 $3Y/2-|b|$ 两项同为零，以上由分段导数估计给 $O(|b|/x^2)$。主项三进符号随 $x\bmod3$ 也正是将 (54.12) 的输入标号乘 $b$。所以 (55.1) 中的望远镜和逐壳消去均成立。对固定低界 $Z$ 只要 $Y$ 充分大，$T_b^r x\ge x2^{-r}$ 保证短前缀未碰界。因此 $\kappa^{-1}\sum W_Y F$ 有极限。

**第二步，自然计数。** 对 $A(R)=R^{-1}\sum_{x\le R}F(x)$ 按 $T_b$ 推一次，奇像恰在模 3 的 $2b$ 类，上端 $3R/2+O_b(1)$。由 (55.12) 去掉该类限制，得 55.6 开头的同一个二项递推。那里逐次取极限的证明原样给出自然均值等于正权窗极限。这里额外用到了模 3 误差与乘 3 的渐近不变性，所以 [T004 §5](../../reports/T004_density_existence_v1.md) 的只具倍 2 性质的振荡反例不适用。

**第三步，$b=3b'$。** $T_b(3z)=3T_{b'}(z)$，由归纳 $G_*(z)=F(3z)$ 有自然均值 $d$。对充分大的奇数 $u$，
$F(u)=G_*((u+b')/2)$，故奇源平均趋 $d$，因为 $(u+b')/2$ 走过连续整数。对固定 $r$，$x=2^ru$ 那部分的平均也趋 $d$，而 $2$ 进赋值至少 $r_0$ 的部分比例至多 $2^{-r_0}$。令 $r_0\to\infty$ 即证。前驱集指标只可能在目标本身不满足一步不变性，故也覆盖。

**控制对照。** $T_5$ 的奇循环 $(1)$ 对应 $1,4,2$，$(19,31,49)$ 对应 $19,31,49,76,38$，另有从 5 出发的循环 $5,10$。按 $T_5(5x)=5T_1(x)$，且非 5 倍数保持非 5 倍数，第三者吸引域密度恰为 $d(G)/5$。前两者密度存在并未给出各自数值或严格正下界。T004 的 A002 到此有不依赖旧分析假设的证明，原 H007 的特定定量误差仍按原状态。
