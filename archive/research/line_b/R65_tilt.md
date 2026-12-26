# R65 附录 B　临界短前缀在轻微偏置下的质量

**L258。** 沿用 [R65 开工检查与偏置补查](R65_critical_sign.md)。本附录试用偏置控制 [R64 (64.C9)、(64.C15)](R64_clock.md) 所需的单侧差。输入为 [R54 (54.12)](R54_new_mass.md)、[R55 (55.11)、(55.21) 与 L159](R55_boundary_mass.md)、[R39.1](R39_R40_signed_short_preimages.md) 和 V005。末段偏置时显式保留截断。全文为工作证明。

## B.1 两种偏置

快捷映射 $T(2a)=a,\ T(2a+1)=3a+2$。$q_t(x)$ 计前 $t$ 个输入中奇数的个数，即 $0\le i<t$ 中 $T^ix$ 为奇数的次数。置 $\gamma=\log_2 3,\ \theta=1-\gamma/2,\ p=1/2-\delta,\ \theta_p=1-\gamma p$，以下 $\delta>0$ 趋零。写
$$
W_t(x)=(2p)^{q_t(x)}(2-2p)^{t-q_t(x)}
       =\exp[-a(q_t(x)-t/2)-bt],
 \quad a=\ln\frac{1-p}p,\quad b=-\tfrac12\ln(1-4\delta^2).
$$
这里 $W$ 是概率权，与 R64 的修正积不同。记 $\mathbb E_h$ 为 $1\le x\le 2^h$ 上普通均值。令 $G\sim N(0,1)$，$\Phi,\varphi$ 分别为其分布函数和密度，$d_1$ 为经典盆地自然密度，$B$ 为任意固定实数，置
$$
V=-\frac{B+\gamma G/2}{\theta}.
$$

**全程轻微偏置。** 存在绝对常数 $c_0>0$，当
$\delta\sqrt n\to\infty,\quad \delta\sqrt n\le c_0\ln n,\quad h=\theta_p n+B\sqrt n$
时，
$$
\mathbb E_h W_n\ \longrightarrow\
       \Pr(V<0)+d_1\Pr(V>0)
      = \Phi(2B/\gamma)+d_1\Phi(-2B/\gamma).                        \tag{65.B1}
$$
在长度 $n$ 的奇偶字上以独立概率 $p$ 取奇，给每个字配其在 $[1,2^n]$ 的唯一正整数代表。左边正是代表落在 $[1,2^h]$ 的概率，除以 $\lfloor2^h\rfloor/2^n$。例如取 $\delta=\sqrt{\ln n/n}, B=0$，只要一个无界子列上这个比值至少 $1-o(1)$，就有 $d_1=1$，由 V005 得 G001。证明给出的比值极限为 $(1+d_1)/2$，尚缺所需的下界。

**只在末段偏置。** 取
$$
L=\lfloor\sqrt n\ln n\rfloor,\qquad h=\theta n+B\sqrt n,\qquad
 \delta\sqrt n\to\infty,\qquad \delta^2\sqrt n\to\rho\in[0,\infty).
$$
对于所有充分大的固定 $A=A(\rho)$，有
$$
\mathbb E_h \min\{n^A, W_L(T^{n-L}x)\}
   \ \longrightarrow\
     \Pr(V<0)+d_1\,\mathbb E[1_{V>0}\exp(-2\rho V)].                  \tag{65.B2}
$$
例如 $B=0$ 时右边为 $1/2+d_1\int_0^\infty e^{-\rho\gamma v/\theta}\varphi(v)\,dv$。两种测试中，下降到低处后额外圈与逃逸都受抑制，经典圈可在第二种测试中看见临界的指数损失。并未声称将 (65.B1) 的全程偏置扩大到 $\delta\asymp n^{-1/4}$，也未直接从 (65.B2) 去掉截断。

## B.2 一致的短源矩界

首要问题是对 $W_t$ 作真实区间换源时，未配平部分可能携带大权。对所有 $h\ge2,\ t\ge0$，有
$$
\begin{split}
 \Pr_h(q_t-t/2<-u)&\ll\exp(-c u^2/h),\\
 \Pr_h(q_t-t/2>u)&\ll\exp(-c u^2/h)\quad (\theta t\le h),
                     \qquad u\ge0.                                 \tag{65.B3}
 \end{split}
$$
事实上 $T^t x\le 4^{q_t}2^{-t}x$，第一项只须看 $u\le h/2$。第二项也只须看 $u\le h/(2\theta)$。令 $v=\lfloor\varepsilon u\rfloor$，$\varepsilon>0$ 取充分小的固定常数，$v$ 有界时可增大隐常数。丢弃 $x\le2^{h-v}$，其余按整层 $I_r=(2^{r-1},2^r]$ 估计，$h-v<r\le h+1$。若 $t\le C_0 v$ 取 $\varepsilon<1/C_0$ 后事件为空，此处可取 $C_0=10/\theta$。否则令 $j=\lfloor(h-\theta t)_+\rfloor+v<r$。由 (55.21)，首达 $\le 2^j$ 的日期 $\tau$ 除概率 $O(\exp(-c v^2/h)+2^{-cv})$ 外满足 $|\tau-(r-j)/\theta|\le v$。整层误差按层长加权，截层用所在整层支配。

首达路无重复，且落点在 $I_j$。由 R39.1 的有界修正，
$\gamma(q_\tau-\tau/2)=j-r+\theta\tau+O(1)=O(v)$。
若 $\theta t\le h$，则 $|\tau-t|\ll v$ 同时控制两侧。其余情形 $\tau\le t+O(v)$，若 $\tau<t$，从 $\le 2^j$ 再出发的任意时间奇次减去半时长至少为 $-j/2=-v/2$。先使 $\varepsilon$ 足够小，得 (65.B3)。

因 $a=O(\delta)$，取任意固定 $s\ge1$，积分可得
$$
\mathbb E_h W_t^s\ll_s e^{C_s\delta^2 h}.
                                                                    \tag{65.B4}
$$
对跳过 $r$ 日再取 $t$ 日权，若 $\theta r\le h$，亦有
$\mathbb E_h W_t(T^r x)^s\ll_s e^{C_s\delta^2h}$。
因为指数中带入的奇次差是 $q_{r+t}-(r+t)/2$ 减 $q_r-r/2$，对前者用下尾，对后者用上尾，再用 Cauchy。只在普通前缀上使用这项矩界。

## B.3 带权的一步替换

记 $M_{r,t}(h)=\mathbb E_h W_t(T^r x)$，其中 $r$ 日不带权，$t$ 日带权。对 $r=0,\ t\ge1$ 有
$$
M_{0,t}(h)=(1-p)M_{0,t-1}(h-1)+p M_{0,t-1}(h-1+\gamma)
              +O\big(\exp[-c\ln^2 h+C\delta^2h]\big).               \tag{65.B5}
$$
若 $r\ge1,\ \theta r+2\le h$，则
$$
M_{r,t}(h)=\tfrac12 M_{r-1,t}(h-1)+\tfrac12 M_{r-1,t}(h-1+\gamma)
               +O\big(\exp[-c\ln^2 h+C\delta^2h]\big).              \tag{65.B6}
$$
这里及以下 $\delta$ 足够小，常数绝对。偶支准确，奇支在 $y\le3\cdot2^h/2+O(1)$ 的 $y\equiv2\bmod3$ 上取值。个别端点及归一化取整可吸收，因为 $q_s(z)-s/2\ge-\log_2 z/2$，且上式余程开始偏置时的整数 $z\le2^{O(h)}$。权逐点至多 $e^{O(\delta h)}$。

设余程权为 $F(y)$。选取分组时须保留偏置与不带权之间的切点。设 $s=\lfloor h/8\rfloor$。具体取 $s_0=\lfloor h^{1/2}\rfloor$。当 $r-1\ge s_0$ 时取 $s_0$ 日分组即可。若 $0\le r-1<s_0$ 且余程至少 $s$，先取长 $r-1$ 的字，后取 $s-r+1$ 日。在每个初字上，起始模 3 的两类所给的仿射分子相差 $3^{q_{r-1}}$ 的单位倍。后段依 [R55 (55.5)–(55.6) 和 (55.12) 前](R55_boundary_mass.md) 的估计，按后段奇次保留时，位移的绝对差系数
$\eta_{q_{r-1},s-r+1}\ll e^{-c\ln^2 h}$。确实 (55.12) 前的连乘中可取初始尺度 $h^{2/3}$，有 $\gg\ln h$ 个因子 $\ll h^{-1/4}$。把每个初字的费用按其公平概率加总。转回真实区间时，固定整字的输出区间平移量和末端不足一周期的误差均按 (54.12) 至多付常数个点，所有字合计 $O(2^s)$。初字仅在字表内保留，不先按真实起点截成孤立子序列。若余程不足 $s$，直接按全部字展开，每个模 $2^{r+t-1}$ 的字内再看模 3 的差为 $O(1)$，归一化费用指数小。无切点的 (65.B5) 用 (54.12)、(55.11) 即可。综上，总能选定使 $F$ 组内恒定的分组 $\mathcal C$，满足
$$
2^{-h}\sum_{C\in\mathcal C}
           \left|\sum_{y\in C}(3\,1_{y\equiv2(3)}-1)\right|
          \ll e^{-c\ln^2 h}.
$$
在每组记带符号内和为 $\Delta_C$。用 $|\Delta_C|\le2|C|$，归一化后的 $\sum_C |\Delta_C| F(C)$ 至多为上一界与两倍普通二阶矩乘积的平方根。代入 (65.B4) 即得 (65.B5)–(65.B6)。

## B.4 展开到低高度

全程偏置，或在最后 $L$ 日偏置时，令 $h_0=\lfloor n^{1/6}\rfloor$。先说明已经进入只剩偏置日的阶段后如何处理。当前高度 $u$，剩余日数 $t$，每步以概率 $p$ 加 $-1+\gamma$，以概率 $1-p$ 加 $-1$。第一次降到 $\le h_0$ 或日期用完时停止。

在 (65.B1) 中全程高度不超过 $3n$，取绝对常数 $c_0$ 充分小，使 $\exp[-c\ln^2 u+C\delta^2u]\ll e^{-c'\ln^2 n}$ 对 $h_0\le u\le3n$ 一致成立。在 (65.B2) 中只对高度 $u=O(L)$ 的剩余偏置阶段用此估计，$\delta^2 L=O_\rho(\ln n)$，仍成立。故 (65.B5) 至多 $n$ 步的合计费用为 $o(1)$，每一步的两个系数之和为 1。未到低高度即用完日期者付 1。到达时高度 $v\in(h_0-1,h_0]$，余日 $d$，末值 $M_{0,d}(v)\le e^{O(\delta h_0)}=1+o(1)$。

如果 $d/\sqrt n\to w>0$，则
$$
M_{0,d}(v)\ \longrightarrow\ d_1 e^{-2\rho w},\quad
 \rho=\lim\delta^2\sqrt n\quad\text{在 (65.B1) 中取 }0.               \tag{65.B7}
$$
证明如下。普通起点 $x\le 2^v$，先截全程最低点 $b(x)$ 于有限集合。根据 (64.C1)，除任意小的比例外 $\sigma=O(h_0)$，且此截断损失可任意小。到最低点前有 $a|q_\sigma-\sigma/2|=O(\delta h_0)=o(1)$。经典圈后续累计奇次减半时长为 $O_{b(x)}(1)$，故指数损失仅 $bd\to 2\rho w$。额外圈后续奇次率严格大于 $1/2$，逃逸时由 (R39.1) 至少为 $1/\gamma$ 乘时长再减 $O_{b(x)}(1)$，两者均因 $\delta d\to\infty$ 而失去全部权。放开截断，使用上面的点态界与 L159，得 (65.B7)，且在 $w$ 的正紧区间一致。

对 (65.B1)，令 $Q_j$ 为 $j$ 个独立概率 $p$ 的奇次。未停止时的形式高度为 $h-j+\gamma Q_j$，第 $n$ 日除以 $\sqrt n$ 依分布趋 $B+\gamma G/2$。由二项最大偏差界，提前超过 $K\sqrt n$ 日停止的概率随 $K\to\infty$ 一致趋零。末 $K\sqrt n$ 日中，高度相对末日的线性插值误差在除以 $\sqrt n$ 后依概率趋零，因为这段的中心化最大偏差为 $O_{\mathbb P}(n^{1/4})$。所以未停止部分的极限权为 $\Pr(V<0)$，停止时的 $d/\sqrt n$ 在正半轴趋向 $V$ 的相应限制。分界点概率为零，按 (65.B7) 得 (65.B1)。

## B.5 前段不带权，末段的平方根尺度相变

设 $F(y)=\min(n^A,W_L(y))$，$\delta^2\sqrt n\to\rho$。在 (65.B2) 的前段，从日数 $n-L$ 上的 $F$ 开始，先迭代普通的 (64.7) 至去掉 $N=n-2L$ 步。实际展开中若当前剩余不带权日数 $r\ge L$ 而高度 $u$ 不在
$$
|u-\theta(r+L)|\le \theta L/4
$$
就提前截断。公平路径上 $u=h-j+\gamma Q_j,\ Q_j\sim\operatorname{Bin}(j,1/2)$，越界概率 $O(e^{-c\ln^2 n})$，乘 $n^A$ 仍可忽略。在界内 $u\gg L,\ r\ge u/2$，每步 (64.7) 取任意高次幂误差，乘 $n^A$ 并求和仍为 $o(1)$。这里 $Q_j$ 是公平二项展开的标签，未把真实长轨道当作独立字。

到第 $N$ 步，$u=2\theta L+B\sqrt n+\gamma(Q_N-N/2)$。界内 $u>\theta L$，以 (65.B4) 的跳过 $L$ 日版和二阶矩除以 $n^A$，去掉**剩余普通均值内**的截断至多损失
$O(n^{-A}e^{C\delta^2 L})=o(1)$，其中 $A$ 对给定 $\rho$ 足够大。所得正是 $M_{L,L}(u)$。再用 (65.B6) 展开余下 $L$ 个不带权日，附加的公平路径高度涨落若超过 $\theta L/4$，概率 $O(e^{-cL})$，即使用 $e^{O(\delta L)}$ 粗界也可删。其余各步满足 $\theta r+2\le u$，且高度与 $L$ 可比，逐步费用为 $O(e^{-c'\ln^2 n})$。最后达到只剩 $L$ 个带权日的高度
$$
u'=\theta L+B\sqrt n+\gamma(Q_{n-L}-(n-L)/2).
$$

现在按 B.4 的带权二项展开。由于 $\delta L=o(\sqrt n)$，这一段的平均高度变化与 $-\theta L$ 只差 $o(\sqrt n)$，其整个阶段的中心化涨落 $O_{\mathbb P}(\sqrt L)=o_{\mathbb P}(\sqrt n)$。故未停止部分概率趋 $\Pr(V<0)$，停在低高度且余日为正的部分按 $\sqrt n$ 标度仍给 $V$ 的正半轴。应用 (65.B7) 即得 (65.B2)。

**边界。** $\rho=0$ 时两式的右端相同，左边使用不同的偏置日历与源高度。固定 $\rho>0$ 时经典圈上的权损失在余时为 $\sqrt n$ 级时已经可见。(65.B2) 的第一段截断仍有实际作用，单靠普通源上极小的早到概率，未证明能控制它乘全部偏置权后的总量。两种偏置测试都还不能证明 $d_1=1$。

## B.6 回到原来的普通源，罕见下尾中恰有经典密度系数

以下结论不带任何偏置或截断。取 $h=\theta n$，普通均匀抽取 $1\le x\le2^h$。存在绝对常数 $c_1>0$，对任意 $u=u_n\to\infty,\ u\le c_1\ln n$，令
$$
D_n(u)=\{2q_n(x)-n<-u\sqrt n\}.
$$
则
$$
\begin{split}
 \Pr_h(D_n(u))&=(d_1+o(1))\Phi(-u),\\
 \Pr_h(D_n(u),\ T^nx\notin\{1,2\})&=o(\Phi(-u)),\\
 2^{-n}\sum_{j<(n-u\sqrt n)/2}\binom nj&=(1+o(1))\Phi(-u).
 \end{split}                                                       \tag{65.B8}
$$
第三行只对 $0\le j\le n$ 求和。于是 [R64 (64.C9)](R64_clock.md) 可改成取 $u=\sqrt{\ln n}$ 的**相对**下界。对此只需查 $n=2m$，普通源仍是前 $\lfloor(4/3)^m\rfloor$ 个整数。若真实下尾在一个无界子列至少为公平下尾的 $1-o(1)$ 倍，便有 G001。它只要求估计一个渐趋稀少的集合，允许的误差也随之变小。

### 普通计数的带标记展开

置 $h_0=\lfloor n^{1/6}\rfloor$。对尚有 $t$ 日的普通前缀 $x\le2^v$，取标记 $(q_t(x),1_{T^t x\in\{1,2\}})$。当 $v>h_0,\ t\ge1$ 时，第一步用两份权各 $1/2$ 的较小表代替，前缀高度 $v-1,v-1+\gamma$，余日 $t-1$，奇次在后一表加 1。总变差误差 $\ll e^{-c\ln^2 v}$。这是 (65.B5) 的无权证明，余程至少 $\lfloor v/8\rfloor$ 时记录早段终点与奇次即可。若余程更短，在像区间内可能到 1 或 2 的点全都 $\le2^t$，其比例指数小，余者的奇次由整字确定，可直接数模 3。

从 $h=\theta n$ 开始迭代，令 $Q_j$ 是公平二项游走，$H_j=h-j+\gamma Q_j$。在 $\tau=\inf\{j\ge0:H_j\le h_0\}$ 停止，未在 $n$ 日内停止则日期用完为止。总误差 $O(e^{-c'\ln^2 n})$，取 $c_1$ 小便是 $o(\Phi(-u))$。未停止者 $H_n=\gamma(Q_n-n/2)>h_0$，不可能处于所求下尾。若停止，条件于展开路径，剩下的是 $v=H_\tau\in(h_0-1,h_0]$ 上的**普通**整数 $y$，日期 $d=n-\tau$。整条展开的奇次偏差为
$$
Q_\tau+q_d(y)-n/2
       =(v-\theta d)/\gamma+(q_d(y)-d/2).                           \tag{65.B9}
$$
注意 $\tau$ 是展开系数中的停止日，保留的末段是重新取普通前缀，不是对同一真实路径按其罕见停止事件再假设独立。

### 停止概率的相对精度

设 $d_0=\gamma u\sqrt n/(2\theta)$，$w=\lfloor n^{1/4}\rfloor$。由 $q_d(y)-d/2\ge-v/2$ 和 $1/\gamma>1/2$，(65.B9) 要小于 $-u\sqrt n/2$ 必须 $d>d_0$。同时
$$
\begin{split}
 \Pr(\tau\le n-d_0+O(w))&=(1+o(1))\Phi(-u),\\
 \Pr(\tau\le n-3d_0/2)&=o(\Phi(-u)).
 \end{split}                                                       \tag{65.B10}
$$
非整数日期向下取整。为证此式，在任意一个所列整数日 $r$ 有
$$
\Pr(H_r\le h_0)\le\Pr(\tau\le r)
             \le\Pr(H_r\le 2h_0)+O(e^{-c h_0}).
$$
上界因停止后接续的独立增量有负均值，存在固定 $s>0$ 使 $\mathbb E e^{s(H_1-H_0)}<1$，故上抬 $h_0$ 的概率至多 $e^{-s h_0}$，一致于余日。令 $r=n-\alpha d_0+O(w)$，$\alpha=1,3/2$。把 $H_r\le h_0$ 或 $2h_0$ 改用标准化的 $2Q_r-r$，所得门槛均为
$-\alpha u+O((h_0+w+u^2)/\sqrt n)=-\alpha u+o(1/u)$。
在标准化绝对值不超过 $\ln^2 n$ 的范围，Stirling 公式展开给单格概率 $(1+o(1))\,2\varphi(z)/\sqrt r$ 一致成立，范围外用二项尾界指数忽略。单调部分的积分与格和之差至多首格，除以下尾为 $O((1+u)/\sqrt n)$。由正态尾比得 (65.B10)，同样给出 (65.B8) 最后一行。

### 剩下的真实低端

除去在 (65.B10) 中相对可忽略的部分，可以限定
$d_0+w\le d\le3d_0/2$。对每个 $v\in(h_0-1,h_0]$，普通前缀 $y$ 的最低点首达日期 $\sigma(y)\le 2h_0/\theta$ 的概率一致趋 1，由 (64.C1)。若该点是 1，则 $T^d y\in\{1,2\}$，且 $q_d(y)-d/2=O(h_0)$。因 $w/h_0\to\infty$，(65.B9) 确实落在下尾。反过来，任何不归经典圈的 $y$ 全程取值至少 3，故
$$
q_d(y)-d/2\ge \left(\frac1{\log_2(10/3)}-\frac12\right)d
                                 -\frac{v}{\log_2(10/3)} .
$$
括号内常数大于 $\theta/(3\gamma)$，代入 (65.B9) 及 $d\le3d_0/2$ 就排除了该下尾。故每个保留的展开末段上，所求下尾比例为 $d_1+o(1)$，且当天未到经典圈者的份额为 $o(1)$。这里用 L159 和 (64.C1) 对普通末段作一致估计，误差只乘本身已是 $\asymp\Phi(-u)$ 的总系数。由此得 (65.B8)。未要求最低点后各个未知圈的入圈时间有共同上界。
