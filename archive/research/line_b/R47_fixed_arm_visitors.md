# R47｜固定旧臂的真实晚接入

2026-12-13（上海）。[R46 接续卡](R46_late_exit_high_minima.md) · [R44 配对](R44_ordered_first_meeting.md) · [T006](../../tasks/T006_predecessor_decay.md)

## 文献开工检查

**目标。** 给定任意一条假想逃逸的正整数快捷轨 $v_t=T_1^t(v_0)$，选定依次出现的奇数后缀最低点 $b_i=v_{s_i}$，$3\nmid b_i,\ d(P(b_0))\ge\epsilon>0$。记 $E_i=P(b_i)\setminus P(b_{i-1})$，按全体源普通计数。检验 #322 两臂替换能否固定旧臂，保持该层首次接入、绕开 $b_{i-1}$，并对每层可分别选择的有限截止 $X_i$ 供给可认证的不同正整数源 $y\in E_i\cap[1,X_i]$，使各层个数除以 $X_i$ 的和发散。根据 L081，这足以矛盾。重点检查短替换的有效范围，奇出发计数与快捷钟分别记录。先对给定主轨检验，不能用逐例可换轨的总体计数。仅排除逃逸仍需另证 C002。

**直接同题与引文。** 查询 Collatz inverse words protected endpoint smaller source conditional fixed trajectory branches predecessor lower bound odd count first meeting，另查 fixed orbit predecessors side branches reciprocal sum tail、9/8 growing block all-odd replacement。查 [Lean Assurance Lab #322 v1](https://rstation.ai/problems/collatz/papers/322) 正文 “Meetings later in the excursion” 及引文 [8–11]。文中 $w=8^r M-5,\ V=9^rM-5\equiv13\bmod256$，用 $z=4^rM-1$ 的全奇段到 $V+4$，再接八步合流。可换原轨，二进提升选后缀。原文将此替换归 [C511](https://github.com/phiferd/Collatz/blob/bfcec70/parity/strict_half_size_separator.md)，该短哈希的 raw 请求返回 404，原记录单独待查。对照 [#230 v1](https://rstation.ai/problems/collatz/papers/230) 的长全奇上升与额外奇出发预算、[#248](https://rstation.ai/problems/collatz/papers/248) 的 Mersenne 族、[Weaver #180 v1 Thm 1](https://rstation.ai/problems/collatz/papers/180) 的指定层内超过 99% 与多来源。后者结论为层内抽样，尚缺给定旧轨的发生保证。原文检索未给同一晚切分的比例下界。 

**跨领域。** 去掉题名查 subshift prescribed future connecting any admissible past specification property bounded gap synchronized words beta shift failure theorem。[Thompson 已刊稿 p.14](https://www.ams.org/tran/2012-364-10/S0002-9947-2012-05540-1/S0002-9947-2012-05540-1.pdf#page=14) 对照一致有界长度连接两合法词的 specification，β 移位中还需对应零串有界。二进奇偶字可拼接不保证固定正整数终值及来路整除，不能据此调用。 

**近期 AI、Lean 与修订。** 实查 rStation 较小访客、[同组 #334 v1 Thm 1](https://rstation.ai/problems/collatz/papers/334) 及 GitHub formal Collatz natural density predecessors positive theorem fixed target。#334 是特定字在有限奇出发预算内保护，不限来臂快捷钟，量词见 [R46 记录](../../04_SOURCES.md#12-月新稿对路线的影响)。#322、#334 入口仍 v1，未据平台身份推断核验。网页直查 #335–343 未得可用正文，未判断是否有后续。[Valbuena 覆盖第 22 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) 为正三进单位的逐根下界，[Lau Challenge](https://raw.githubusercontent.com/AxiomMath/CollatzPositiveDensity/main/Challenge/Basic.lean) 是固定给定目标和限定奇源时钟。沿用原登记状态，不会为给定差集找出低根。

**准备就绪。** 先检查 #322 已刊在平台的具体替换能对哪些指定整数起作用。组合隔离和源比例估计可独立推导。使用 L081、L088、L091、L093 和 L100 时分别注明。不给未获原件的部分作原创判断。项目目录读写可用，Python 3.11 可用，未在当前命令路径找到 Lean/Lake。同轮可分工查错，独立会话验收及本地形式化后置。

## 定向补检 01｜指定旧臂、负循环与访客个数

网页直查未覆盖后续编号，通过只读请求取到 #335–344 原文，#345–347 返回 404。特别核对 [#337 v1 §§1、4](https://rstation.ai/problems/collatz/papers/337) 与 [#339 v1 §§1、3](https://rstation.ai/problems/collatz/papers/339)。#337 对每个 $m\ge30$ 的 $(110)^m0^5$ 给显式 $z=(n+5)/8-5$ 替换和全时较小访客首遇在第五次额外减半的正比例。#339 对负十七周期重复及特定延长给全时保护的相对自然密度，详见台账。两者均为平台先例。对照 [#207 §§1–3](https://rstation.ai/problems/collatz/papers/207/v1) 的给定基点二进提升、[#108](https://rstation.ai/problems/collatz/papers/108) 的负周期逆最小值、[#178](https://rstation.ai/problems/collatz/papers/178) 的有符号计数、[#229](https://rstation.ai/problems/collatz/papers/229) 的最坏根最优奇比例、[#21 v2](https://rstation.ai/problems/collatz/papers/21/v2) 的可选延伸柱。#207 更换了终点，#108 的最小源与全部访客的计数有别。

补查 Collatz number distinct smaller visitors incoming odd budget repeated negative cycle 110、3x-1 inverse tree number of even steps stopping time fixed root、odd count surplus；去题名查 tree growth renewal count variable cost prefix coding unequal letter costs。[不等字母成本的前缀码](https://escholarship.org/uc/item/7jv1g23j) 有固定字母成本，这里的每个节点可选指数取决于三进同余，某次增量还可为零。另检索 Lean signed Collatz 3x-1 positive predecessor density clock，并对照 [El Jaouhari](https://github.com/neljaouh/ConjectureA)、[本项目 R42](R42_ai_prior_art_and_low_sources.md)。一般前驱正性和最快轨不提供带准确偶出发成本且指定首次公共点的总数。准备就绪。将 #322 的具体例子与可从同一个旧整数导出的整族实际接入区分。未核查 C511 独立原档，以下均不主张优先权。

**再次核对。** 以 cross-cycle merger、negative-five arbitrary continuation 和 bounded odd count 查 [#330 §1](https://rstation.ai/problems/collatz/papers/330) 及 [#1](https://rstation.ai/problems/collatz/papers/1)。按 #339 的引文另取 [#21 v3 §§4、6 及 Thm 8](https://rstation.ai/problems/collatz/papers/21)，替换上面 v2 的比较。它已有不同循环间切换、两相位的奇步率差和壳内成功比例。特别是 [Weaver #178 §§6–7](https://rstation.ai/problems/collatz/papers/178) 已按到达 $1$ 的负号路径的奇、偶成本枚举，并在五周期比较中对增益逐因子定界。下文只考察附加**任意短后缀以后**，用末段的有限等式同时控制指定整数的全部来臂及扣旧比例。未将有符号比较、替换实例或逐层祖先枚举作为新机制。

## R47.1 固定起点的末段判别

用 $T=T_1$，零步计入。给两个正整数 $r,M$，置
$$
w=8^r M-5,\qquad V=9^rM-5=T^{3r}(w).
$$
起点的奇偶字必以 $(110)^r$ 开头，每个块送 $8a-5$ 到 $9a-5$。再走实际的 $L$ 步，字为 $U$，奇出发数 $j$，终点 $Y=T^L(V)$。假设 **$Y$ 非周期**。定义
$$
P=2r+j,\quad
 J_H(w,Y)=\sup_{X\ge1}X^{-1}\#\{y\le X:y\in P_1(Y)\setminus P_1(w),\
  \text{首次到 }Y\text{ 前的奇出发数}\le H\}.
$$
一切源取正整数，允许任意长的偶段。符号 $P$ 单独作为数值。设 $M=3^k m,\ k\ge0,\ m\ge1$，不要求 $3\nmid m$，故可任取 $0\le k\le\nu_3(M)$。写 $N=2r+k$，$H=P+k=N+j$。

给定任何字 $Q$，记 $j_Q$ 为其中的 1 数，写 $T_Q(x)=(3^{j_Q}x+C_Q)/2^{|Q|}$ 为形式仿射式。$C$ 从零起，在下标 $i=0,1,\ldots$ 的 0 处不变，在 1 处更新为 $3C+2^i$。考察下列**只依赖 $U$** 的有限测试
$$
\mathcal A(U)=\{Q\in\{0,1\}^L:C_Q-3^{j_Q}=C_U-5\cdot3^j\}.                 \tag{47.1}
$$
等号比较的是两个形式仿射像，负数不必在正向真的走这些字。

**L103。** 令 $\rho=\sqrt{9/8}$。先令 $k=0$。在 $r\ge3,\ 0\le L\le r$ 时，有绝对 $C>1$ 使
$$
C^{-L-1}\frac{a^N}{3^N m}
 \ \le\ J_H(w,Y)\ \le\
 C^{L+1}\frac{a^N}{3^N m},\qquad
 a=\begin{cases}3/2&\mathcal A(U)\ne\varnothing,\\
                  \rho&\mathcal A(U)=\varnothing .
 \end{cases}                                                     \tag{47.2}
$$
上式先取 $k=0$，有 $\mathcal A(U)\ne\varnothing$ 时还可取所有允许的 $k$。对一般 $k$ 用下面的 (47.3)，无命中字时不能直接保留 (47.2) 第二行的下界。

**一般式与三进余量。** 对每个长度 $L$ 的 $Q$，置
$$
n_Q=N+j-j_Q,\qquad D_Q=(C_U-5\cdot3^j-C_Q)/3^{j_Q}.
$$
只保留整数 $D_Q$。在有符号整数上仍用同一快捷映射。若 $D_Q$ 是负周期点，设其最短一圈有 $d_Q$ 次奇出发、$t_Q$ 个快捷步，记
$\lambda_Q=(3^{d_Q}2^{-t_Q})^{1/d_Q}$。
在 $r\ge3,\ 0\le L\le r$ 下，一般答案是
$$
\boxed{\quad C^{-L-1}B\le J_H(w,Y)\le C^{L+1}B,\qquad
 B=\max\left\{\frac1w,\
 \max_{\substack{Q\ne U\\ D_Q\ \text{负周期点}}}
       \frac{\lambda_Q^N}{3^N m}\right\}.\quad}                     \tag{47.3}
$$
空内层取零。这里没有对负整数全部周期作分类。还可把内层改为仅取 $d_Q\le n_Q$ 的负周期点，允许调整绝对常数。故可用有限检查，不需要判定超出奇步预算后是否回返。若要有限检查，走满相应奇步数后还需检查随后纯除二段，直到下一奇点。$D_Q=0$ 单独排除。

**为何需要扣旧。** 取 $L=0,\ k>0$。在原点 $V$ 继续沿负五周期反读完整 $r$ 圈，就实际经过 $w$。更多三进精度不能用来继续收取这条旧路的增益。此时 (47.3) 仍仅为 $\asymp1/w$，将 (47.2) 第二行不加区别地外推会多出 $\rho^k$。这是本轮检查中修正的量词。

### 证明

1. **末段及整性。** 若总快捷钟小于 $L$，这样的源至多 $2^L$ 个，且 $y+1\ge (2/3)^L(Y+1)$，$Y\ge V/2^L$，故对任意截止贡献 $\ll 6^L/(3^N m)$。其余源按最后 $L$ 位 $Q$ 分组。进入这段的状态必为
$$
b_Q=3^{n_Q}m+D_Q.
$$
因为 $n_Q\ge N-L\ge r$，整数性迫使 $D_Q$ 为整数。反之若整数，$b_Q$ 恰走字 $Q$ 到 $Y$。事实上形式末值为整数时，模 2 确定第一位，除 2 后递推。由 $0\le C_Q\le3^L-2^L$（全 1 取最大），有
$$
|D_Q|\le 7\cdot3^L,\qquad
 |D_Q|/(3^{n_Q}m)\le7\cdot3^{L-N}\le 7/27.
$$
故 $b_Q>0,\ b_Q\asymp3^{n_Q}m$。当 $Q\ne U$ 时，任何通过 $b_Q$ 的这种来路必绕开 $w$。否则由 $Y$ 非周期，$w$ 到 $Y$ 的到达时间唯一，末字必为 $U$。在 $Y$ 之后再遇 $w$ 也会使 $Y$ 重复。

2. **来臂的全部前段。** 令到 $b_Q$ 的前段用 $p$ 步、$h\le n_Q$ 个奇出发。读倒序字，把 $b_Q$ 换成 $D=D_Q$，每次偶逆 $x\mapsto2x$ 保同余，每次奇逆 $x\mapsto(2x-1)/3$ 至多损一位三进精度。故得到一条真实有符号整数路 $s\to D$。若 $D=0$，只能连续偶逆，源为 $2^p b_Q$，任意截止贡献 $\ll1/b_Q$。否则路径保持符号。写 $G=3^h/2^p$。在任意不重复的非零整数段上，
$$
c_0\le\prod_{x\text{ 为奇出发点}}\left(1+\frac1{3x}\right)\le C_0.       \tag{47.4}
$$
这是 [R39.1](R39_R40_signed_short_preimages.md) 的正负两号估计，常数绝对。为便于复查，在壳 $[2^a,2^{a+1})$ 按绝对值计。末尾不足 $a$ 步的点至多 $a$ 个，其余的 $a$ 步像互异。奇出发数 $\le3a/5$ 时像高 $O(3^{3a/5})$，其余二进字共 $O(2^{H_2(3/5)a})$ 个，每字在壳中至多一源。两指数均低于 1，故全段倒数绝对和有绝对上界，取对数即得 (47.4)。一整圈只计出发点，同界成立。真实正路因 $Y$ 非周期而简单，故 $b_Q\le C_0 Gy$。

3. **同一符号源的重数。** 符号路分为首次到 $D$ 和其后 $l$ 个完整圈。非周期时只取 $l=0$。设一圈的齐次增益是 $g$，无圈时令 $g^0=1$。首段由 (47.4) 得
$$
G\le c_0^{-1}|D|g^l/|s|,\qquad
 |s|\le C_0 c_0^{-1}|D|g^l X/b_Q\qquad(y\le X).
$$
每个 $s,l$ 确定唯一前段字，反读回 $b_Q$ 至多一个正整数源。故每组源比例 $\ll |D|g^l/b_Q$，没有对 $X$ 的对数损失。若为正圈，$g<1$，且 $1-g\gg1/|D|$；若为负圈，$g>1$，且 $1-g^{-1}\gg1/|D|$。由一点绕一圈的乘积公式即可见，圈中至少有一个绝对值不超过 $|D|$ 的奇点。又由 (47.4) 有 $g\asymp1$。求和后，对于非周期和正周期，比例为 $O((1+|D|)^2/b_Q)$；对负周期多乘 $g^{\lfloor n_Q/d_Q\rfloor}$。

4. **只在原末字截去旧路。** 若 $Q=U$，则 $D=-5,\ b_Q=V$。该负圈的字为 $110$，$g=9/8$。倒读末尾 $r$ 圈把 $V$ 送回 $w$，于是必须 $l<r$。此组比例至多 $O((9/8)^r/(9^r M))=O(1/w)$。其余负周期的 $g^{\lfloor n_Q/d_Q\rfloor}$ 介于绝对常数倍的 $\lambda_Q^{n_Q}$ 与 $\lambda_Q^{n_Q}$ 之间，$1<\lambda_Q\le3/2$。若 $d_Q>n_Q$，该幂就是 1。把 $|n_Q-N|\le L$、$|D_Q|$ 的上界、至多 $2^L$ 组并入 $C^{L+1}$，得 (47.3) 上界。

5. **真实下界。** $T(w)$ 在差集内且不超过 $2w$，满足预算。对每个其他末字的负周期 $D_Q$，在 $b_Q$ 倒读 $\lfloor n_Q/d_Q\rfloor$ 个完整圈。三进同余保证整除，正整数上合法逆步保持正性。所得源至多 $b_Q/g^{\lfloor n_Q/d_Q\rfloor}$，因为正路的乘积至少为 1。由步骤 1 绕旧，在以该源自身为截止时给出所需下界。这也证明可以只测试预算内回返的版本。

6. **简化到 (47.1)。** 唯一达到 $3/2$ 的负周期是 $-1$。其余负周期中，绝对值 $1,2,3,4$ 在负号映射下均通向 1。包含 5 的周期就是 $5,7,10$，其每奇步增益为 $\rho$。别的周期每个奇绝对值至少 7，因而每奇步的修正倒数至多 $21/20<\rho$。由此 (47.3) 在 $k=0$ 给 (47.2)。若有 $D_Q=-1$，其字必不同于 $U$，任意 $k$ 也给 (47.2)，显式来源为
$$
z_Q=2^{n_Q}m-1\xrightarrow{1^{n_Q}} 3^{n_Q}m-1
       \xrightarrow{Q} Y.                                           \tag{47.5}
$$
若 $n_Q$ 和 $m$ 使额外奇步可行，式中只算指定的 $n_Q$ 步。整个证明不需要对给定轨作随机假设。

## 定向补检 02｜固定总赋值的源数和负一原子

**接点。** 若在给定接入路的源之前再放宽 $e$ 个奇出发，要求对任意有限截止控制损失。R39.3 朴素逐词为 $3^e$。要降到 $O((3/2)^e)$，尝试将 L091 的定总赋值计数对偶出发数求和，且允许各总赋值取不同的最坏终点。此时 (47.5) 的全奇臂对应三进 $-1$ 原子。

**检索。** 查询 Collatz Syracuse maximal atom exact fixed total Valbuena uniform sharp、Pratiher largest atom、even steps inverse tree，复查 [Valbuena 第 12 项](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md)、[Weaver #9](https://rstation.ai/problems/collatz/papers/9)、[#12](https://rstation.ai/problems/collatz/papers/12)、[#178 §6](https://rstation.ai/problems/collatz/papers/178)。前者有线性因子，后者已有倒读固定点、去圈和按偶成本枚举。核对 [Pratiher v8 Prop 4.2(d)、Remark 5.5](https://arxiv.org/html/1608.03600v8) 的极限数值猜测及 [Gaylord、Chadwick、Claude #336 v1 §5 Prop 3(ii)](https://rstation.ai/problems/collatz/papers/336) 后的原问题，作者明确未证 $\sup_m2^m\mu_m(-1)<2$，其系数比较只给 $m\le18$ 的数值输入。取到正文及署名，未据平台身份假设证明完备。另见 [#339 的 signed uniqueness 段](https://rstation.ai/problems/collatz/papers/339)，已比较三条已知负圈相位的末字等式；(47.3) 允许其它圈，对所有来臂计数并扣除 $w$。[跨领域小球检索](https://arxiv.org/abs/1203.6763) 使用 multiscale concentration small ball Littlewood Offord affine geometric，独立求和的浓度界不能直接处理依前缀决定的权重。另查 functional digraph walk generating function 的圈分解，与 (47.3) 的圈数加总作对照。

**准备就绪。** 用定长奇偶字和整数间隔作一致估计。另以有符号倒读、解析余项及有限精确计算尝试上述严格常数，明确区分原子上界、最大原子位置和真实新增质量。

**最大值位置补检。** 查询 Syracuse geometric atom maximum at -1 all levels Pratiher terminal bias、GitHub Lean Syracuse max cylinder、rStation Pratiher largest atom。最接近的原式仍为 Pratiher v8 表 2、#336 v1 §5，分别看到有限深度 12 与 18 的报告。将尝试保留逆字第一次偏离全 1 的位置，给出全层结论。

## R47.2 固定两种步数的最大重数可以按偶步求和

**L104。** 对正整数 $z$，令 $N_{h,d}(z)$ 计经过恰好 $h+d$ 个快捷步到 $z$、其中 $h$ 次奇出发和 $d$ 次偶出发的不同正整数源。这里允许非首达、重复点和两种步数为零。令 $\xi=(2/3)^{1/4}$。则
$$
N_{h,d}(z)\le4(2\xi)^d,\qquad
 \sup_{h\ge0}\sum_{d\ge0}2^{-d}\sup_{z\ge1}N_{h,d}(z)
 \le \frac4{1-\xi}.                                               \tag{47.6}
$$
内层甚至允许每种偶步数更换实际终点。

令第 $a$ 个奇出发位置为 $i_a$（从零标时，$a$ 从 1 数起）。由展开式，任一源 $y$ 都满足
$$
y=2^{h+d}3^{-h}z-\sum_{a=1}^h2^{i_a}3^{-a}.
$$
因 $i_a\le d+a-1$，修正量在 $[0,2^d)$ 中。令最初 $d$ 个快捷步有 $q$ 次奇出发。若 $q<d/4$，二进字确定 $y\bmod 2^d$，在上述区间至多一源。字数至多 $(4/3^{3/4})^d\le (2\xi)^d$，由二项展开代 $1/3$ 可得。其余 $q\ge d/4$ 一起估。前 $q$ 项有 $i_a\le d-q+a-1$，其余用原界，总修正不超过
$$
2^{d-q}+2^d(2/3)^q\le 2(2\xi)^d.
$$
所有这些源落在**同一**短区间，故至多 $3(2\xi)^d$ 个。$d=0$ 时也成立。二进字的唯一类可由逐位提升验证，增加 $2^s$ 不变更前 $s$ 位，却令第 $s$ 步像改变一个奇数。

**源比例传输。** 对任意正整数集 $A$ 记 $\mathcal D(A)=\sup_{X\ge1}\#(A\cap[1,X])/X$。令 $P_{\le e}(A)$ 表示可以在至多 $e$ 个奇出发内访问 $A$ 的全部正整数，允许零步和任意偶步。则
$$
\boxed{\quad \mathcal D(P_{\le e}(A))
   \le \frac{24}{1-\xi}(3/2)^e\mathcal D(A).\quad}                  \tag{47.7}
$$
若 $\mathcal D(A)\ge(2/3)^e/2$，用左边至多 1。否则每个 $z\in A$ 必 $>2(3/2)^e$。从 $y\le X$ 用 $h\le e,d\ge0$ 到 $z$，由前式
$z\le(3/2)^h(2^{-d}X+1)$，故可用 $z\le2(3/2)^h 2^{-d}X$ 截止。依次对终点数用 $\mathcal D(A)$，对单点用 (47.6)，对 $d$ 及 $h$ 作几何求和，即得所述。空集直接成立。$A=\{2\cdot3^e-1\}$ 的源 $2^{e+1}-1$ 给出增长底数不可降低。L091 先例处理单目标，直接逐目标相加会引入 $\sum 1/z$；(47.6) 消掉了这一损失。

令 $A$ 取 $J_H$ 所计的整个差集子类。若一源已绕旧并在 $H+e$ 个奇出发内接入，按超过 $H$ 的奇出发数截去其前段，余下起点属于 $A$。故
$$
J_{H+e}(w,Y)\le\frac{24}{1-\xi}(3/2)^e J_H(w,Y).                 \tag{47.8}
$$
不必假设任意前驱都会保留绕旧。这里仅用单向包含。

## R47.3 实际例子与同轨加总

**给定旧臂的区分。** 下列 $k=0$，取 $r\ge\max(3,L)$，并保留非周期末端条件。比较中所有比例均为任取有限截止的上确界。

| 固定旧臂的实际后缀 $U$ | 判别与结果 |
| --- | --- |
| $10010001$，即 #322 取 $V\equiv13\bmod256$ | (47.1) 恰有 $10000100,10100100$ 两解。相应正源 $2\cdot4^r M-1,\ 4^rM-1$。后者即原稿构造。所有预算内绕旧源的最优比例 $\asymp2^r/w$。 |
| $00000$，即 #337 第五次额外减半 | 无解，故为 $\asymp1/w$。#337 的 $z=(w+5)/8-5$ 不产生指数倍提升。 |
| $00001$ | 有 $00100,01100$ 两解，比例 $\asymp2^r/w$。这是最短的命中长度，长为 5 的旧字中也只有这一种。 |
| $0011$ | 整数相位依次为 $-25,-11,-5,-9,-4,-2$。额外三进精度 $k>0$ 时，非原字的周期只有 $-25$，可能使 (47.3) 出现第三种尺度 $(3^7/2^{11})^{N/7}/(3^N m)$。它在 $k/r$ 足够大时超过 $1/w$。 |

末行按符号绝对值验 $25\to37\to55\to82\to41\to61\to91\to136\to68\to34\to17\to25$，其余非原相位进入 1 或 5 但本身不在圈上。各字可在正整数中实现且令 $Y$ 非周期。例如令 $R=C_U-5\cdot3^j$，上表各例 $3\nmid R$。取任意充分大且满足 $2^{L+a}\equiv R\bmod3^{N+j}$ 的 $a$，令 $m=(2^{L+a}-R)/3^{N+j}$。这样的指数无穷多，因 2 模 $3^l$ 为本原根。于是 $Y=2^a>2$，由形式末值整性保证字确实是 $U$。这些例子只检验机制。

**同轨累计。** 给一条无限无重复真实快捷轨，任取其上互异的起点 $w=8^rM-5$（每个 $w$ 只选一次，以下固定 $k=0$），$r\ge3,\ 0\le L\le r$，按前述定义取 $Y,U,P$。不要求各 $w$ 的相应段两两不交。记 $\theta$ 为任意严格介于 $\max((3/5)\log_2 3,H_2(3/5))$ 与 1 之间的常数，故 (47.4) 证明给每壳 $O_\theta(Z^\theta)$ 个轨上点。允许 $L=o(\log w)$，或下式中显式保留 $C^{L+1}$。取 $0<\eta<2(1-\theta)/3$ 且
$C^{L+1}(3/2)^e\le w^\eta$。则
$$
\sum_{w\ge W} J_{P+e}(w,Y)
 \ll_{\theta,\eta} W^{-\{2(1-\theta)/3-\eta\}}.                  \tag{47.9}
$$
在 $Z\le w<2Z,\ Z$ 为二幂时，由 (47.2)、(47.8) 统一用 $O(Z^{\eta-1}2^r)$。固定 $r$ 还受 $8^r\mid w+5$ 限制，故个数至多 $O(\min(Z^\theta,Z8^{-r}))$，其中 $8^r\le2Z+5$。在 $8^r=Z^{1-\theta}$ 分开两边几何求和，壳界为 $O(Z^{\eta-2(1-\theta)/3})$，再加所有壳即得。对无解末字单独取和，可将指数中的 $2(1-\theta)/3$ 换成 $1-\theta$。这是 L103–104 的应用；全体混合的粗式还可由 L091 型快捷计数和同余壳直接得到。无解时的增强保留了额外 $2^{-r}$。

若只选几何高度 $w_i\ge\exp(ci)$ 的点，无解时即使允许 $e_i\le(1-\varepsilon)\log_{3/2} w_i$ 及 $L_i=o(\log w_i)$，(47.8) 仍给指数可和的尾。命中时换为 $(1-\varepsilon)\log_{3/2}(w_i/2^{r_i})$，仍有 $w_i/2^{r_i}\gg w_i^{2/3}$。此处 $0<\varepsilon<1,\ c>0$ 固定。

**限制。** 这些界压住的是从**指定起点 $w$ 绕行、在指定 $Y$ 以前接入、入 $Y$ 奇步数在预算内**的整数。若 $w$ 是层的旧点而 $Y$ 尚未超过新点，确在相应差集内。若 $w$ 比旧点更早，要另验旧点未被经过；若 $w$ 更晚，则可能漏掉此前已接入的源。若一层内取许多 $w$，合并上界仍可用并集界，但须对每个来源核验其确属所计的绕行。#322 还可从 $w$ 以前的标记选择原起点，不能把其所有访客自动换成上述预算。不能将已知短接入的整个无限前驱盆地计在短预算内。L100 也不能用于访问已发生在低点之后的路径。

## R47.4 负一原子与实际剩余问题

(47.6) 在任一模 $3^h$ 类取一个正奇代表，将合法赋值词按 $d=\sum(a_i-1)$ 分组。每词同一目标反读为唯一奇源，固定两种计数时源互异。对真实快捷字，正向次序为倒读指数序的反向，每奇步后补 $a_i-1$ 个偶步。合法性等价于目标落在相应 Syracuse 偏移类。故最大原子为 $O(2^{-h})$，不必付原有线性因子。为确定最大值位置，另走负一的精确计数。**L105** 给每个 $h\ge1$ 唯一峰在 $-1$，且缩放极限介于 1.462 与 1.463，补足 #336 的一项全层常数。另查 [El Jaouhari 原记录](https://zenodo.org/records/23377671)，其中的统一原子估计给的是单位类下界。[独立可读的证明及所用文献](../../reports/MATH_R47_syracuse_largest_atom_v1.md) · [整数复算](../../runs/R47_checks.md)

**参数核对。** 对正奇 $b=3^t c,\ 3\nmid c$，2 和 3 都是模 $c$ 的单位，故每步保持 $\gcd(x,c)$。达到 $3^t\mid x$ 前每个奇出发恰增加一位三进赋值，除二不变；此后逐步约化到 $T_c$。奇 $b$ 在二进空间的乘法共轭由两分支直接验得，不能宣称覆盖全部正整数。$T_5(5x)=5T_1(x)$ 与 gcd 不变给 $B_{5,(5)}=5P_1(1)$，自然、对数上下密度均乘 $1/5$。$S_5$ 有 $1\to1$、$19\to31\to49\to19$，同属单位层；$S_{-1}$ 有 $1\to1$、$5\to7\to5$。L103 的特定 $-5,-1$ 相位只用于经典常数项。L104 的区间计数对固定 $b$ 需按 $|b|$ 放大修正，L105 的有限偏移类在 $3\nmid b$ 时只是乘 $b$ 的置换；都不给统一整数归宿。

**复核与下一步。** 同轮分工先找反例再审有符号截断、最大值归纳、来臂加长。同轮复算不视为独立会话验收。下一个值得验证的问题是对已给定的长接入，追踪它在三进一致深度耗尽时的所有实际整数前驱，特别是已经过低点的来臂。仅在一个给定的短后缀中再找更多替换字，仍受 (47.9) 限制。B001、C002、G001 皆未证明。
