# R70　未到 1 的轨道中，有多少在这一段首次到达或彼此合并？

**First hits and merger losses on disjoint time intervals for the Syracuse map**

**Abstract.** Give every positive odd start $u$ weight $u^{-\sigma}$. On each interval, group the surviving starts by their actual position at its left endpoint. Count all mass arriving at 1 and, elsewhere, all but the largest incoming group. The draft proves a uniform fractional-power bound over disjoint intervals and obtains an equivalence with the Collatz conjecture after normalization on consecutive intervals. Divergence of the normalized series remains open.

**Keywords**　Syracuse map, first hitting time, coalescence, fractional moments, Collatz conjecture

[成果目录](README.md) · [仓库首页](../README.md) · [完整原稿 §§70.12–13，L309–310，2026-12-25](../archive/research/line_b/R70_fresh.md) · [前置计数估计 R69](collatz-r69-ternary-fractional-moments.md)

**工作证明，待独立复核。** 这里的“损失”是从不同段首位置到同一终点后，若只保留最重一支，会舍去多少原始权重。它给出了一个检验经典猜想的办法。**证明绝对量可和之后，仍须证明相对量发散。**

## 1　为何要在段首先合并

在正奇数集 $\mathcal O$ 上用

$$
S(u)=\frac{3u+1}{2^{\nu_2(3u+1)}},\qquad
\tau(u)=\inf\{j\ge0:S^ju=1\}.
$$

$\nu_2$ 表示因子 2 的重数，永不命中时 $\tau=\infty$。由于 $S(1)=1$，段首位置大于 1 就等同于尚未到 1。记 G001 为每个正整数都到达 1，去掉初始的因子 2 后，只需证明所有 $u\in\mathcal O$ 的 $\tau(u)$ 都有限。全文对起点、段首和段末位置的求和都只取正奇数。原始权 $u^{-\sigma}$ 全程不变。

取 $\sigma=2$，截止为 29。一步后 $7$ 和 $29$ 都到 11，$5$ 和 $21$ 都到 1。在段 $[0,1)$ 中，终点 11 的两支权为 $1/49,1/841$，计入较轻的 $1/841$。终点 1 收下 $1/25+1/441$，起点 1 在段首已被剔除。下一段 $[1,2)$ 从位置 11 只收到一支 $1/49+1/841$，这两源在 17 处不会再次贡献合并损失。以下量词均以一步 $S$ 为一天。

## 2　只看首次到达的判据

设 $H_2(t)=-t\log_2 t-(1-t)\log_2(1-t)$，并置

$$
h=H_2(\log_3 2)=0.9499555\ldots,\qquad \sigma>1,\qquad h/\sigma<p\le1.
$$

任选无限严格递增的非负整数列 $n_1<n_2<\cdots$，任选 $1\le X_i\le\infty$，要求 $X_i$ 不降且趋于无穷。设

$$
T_i=\sum_{\substack{u\le X_i\\ \tau(u)>n_i}}u^{-\sigma},\qquad
H_i=\sum_{\substack{u\le X_i\\ n_i<\tau(u)\le n_{i+1}}}u^{-\sigma},\qquad
r_i=\begin{cases}H_i/T_i&T_i>0,\\1&T_i=0.\end{cases}
$$

**原式 (70.30)** 在上述任意一组选择下给出

$$
\sum_i H_i^p\ll_{\sigma,p}1,\qquad
\mathrm{G001}\quad\Longleftrightarrow\quad \sum_i r_i^p=\infty.
$$

第一式单独成立的范围更大，可用任意两两不交的正整数日期集合代替 $(n_i,n_{i+1}]$，各组截止也可独立选取。段内计入的最后一次转移从第 $n_{i+1}-1$ 日走到第 $n_{i+1}$ 日。

**证明。** [R69 §§69.1–3 的 (69.5)](../archive/research/line_b/R69_competition.md) 取指定轨道 $\{1\}$，把按最后父点与日期划分的组仅按日期合并。因为 $p\le1$，合并不增加幂和，得到

$$
\sum_{m\ge1}\left(\sum_{\tau(u)=m}u^{-\sigma}\right)^p<\infty .
$$

再按所选日期合组并删去超过截止的起点，即得绝对量上界。$p=1$ 时直接对全体起点求和就够了。

若有一个永不到 1 的奇数 $u_0$，则 $T_i\ge u_0^{-\sigma}$ 最终成立，故 $\sum_i r_i^p<\infty$。反之，若此和有限，则空表只出现有限次，最终 $r_i<1/2$ 且 $\sum_i r_i<\infty$。日期相接和截止不降保证

$$
T_{i+1}\ge T_i-H_i=T_i(1-r_i).
$$

从足够晚的某个正 $T_i$ 开始，右侧连乘有正下界。又因 $\sigma>1$，逐个起点用支配收敛可得 $T_i\to\sum_{\tau(u)=\infty}u^{-\sigma}$。极限为正说明存在反例。空表约定使无限次清空足以触发发散，单次清空没有这样的含义。

## 3　计入任意非 1 终点的合并

现取严格范围 $h/\sigma<p<1$。任取两两不交的整数时间段 $[a_i,b_i)$，$0\le a_i<b_i$。各段独立选择 $1\le X_i\le\infty$，允许空隙和截止回落。记

$$
v_i(z)=\sum_{\substack{u\le X_i\\ S^{a_i}u=z}}u^{-\sigma}\quad(z>1),\qquad
Y_i(z)=S^{b_i-a_i}z,\qquad T_i=\sum_{z>1}v_i(z).
$$

对每个段末位置 $y$，定义

$$
c_i(y)=\sum_{\substack{z>1\\Y_i(z)=y}}v_i(z)
-\mathbf 1_{\{y>1\}}\max_{\substack{z>1\\Y_i(z)=y}}v_i(z),
\qquad B_i=\sum_y c_i(y).
$$

空组最大值记零。非负可和列若有正项，其上确界能取到。于是 $0\le B_i\le T_i$。

**绝对上界 (70.31)。** 固定任意 $A\ge0$，每段可在看完数据后把段末位置分成至多 $(2+a_i)^A$ 类，记分割为 $\mathcal P_i$。一致地有

$$
\sum_i\sum_{D\in\mathcal P_i}
\left(\sum_{y\in D}c_i(y)\right)^p\ll_{\sigma,p,A}1 .
$$

**相对判据 (70.32)。** 在这些条件下再要求 $a_i=n_i$、$b_i=n_{i+1}$，其中 $n_i$ 如第 2 节，$X_i$ 不降且趋于无穷。则对每一种允许的分割，

$$
\mathrm{G001}\quad\Longleftrightarrow\quad
\sum_i(B_i/T_i)^p=\infty
\quad\Longleftrightarrow\quad
\sum_i\sum_{D\in\mathcal P_i}
\left(\frac{\sum_{y\in D}c_i(y)}{T_i}\right)^p=\infty.
$$

两种相对量都把 $T_i=0$ 的**整段**记作 1。若有反例，分母最终有正下界，(70.31) 保证两级数都收敛。这个方向只需 $X_i\to\infty$，允许空隙和截止回落。若 G001 成立，按 (70.30) 首达项已发散，又有 $H_i=c_i(1)\le B_i$，分组取幂只会让结果更大。

## 4　绝对上界为什么能跨任意多段成立

**先延后起点入账。** 对每个二幂 $X$，将 $X\le u<2X$ 的起点留到 $s_X=\lceil C_\theta\log_2(2X)\rceil$ 日才加入辅助系统。取 $h<\theta<\min(1,\sigma p)$，$C_\theta$ 由 [R69 §69.11 的 (69.23)](../archive/research/line_b/R69_competition.md) 给定。加入时按当天真实所在位置合并，已到 1 的删去。新增幂和至多

$$
e_X\ll_{\sigma,p,\theta}(1+\log X)^5
X^{(1-\sigma)p+\max(0,\theta-p)}.
$$

这是把 (69.23) 中频数除以 $X$ 的权改成每源至多 $X^{-\sigma}$。指数是 $(1-\sigma)p$ 与 $\theta-\sigma p$ 中较大者，二者都严格负，所以 $\sum_{X=1,2,4,\ldots}e_X<\infty$。

**再计算合并时幂和的下降。** 若一组权中最大者为 $m>0$，其他为 $t_j\le m$，凹函数切线给出

$$
(m+\textstyle\sum_j t_j)^p-m^p
\le p m^{p-1}\sum_j t_j\le p\sum_j t_j^p.
$$

故幂和至少下降 $(1-p)\sum_j t_j^p\ge(1-p)(\sum_j t_j)^p$。到 1 的组整组删除，下降更大。记 $U_a$ 为辅助系统在第 $a$ 日含当天新来源的幂和，$c_i^*$ 为仅让段首已在系统里的起点走完这段所得的损失。段内及段尾新增来源到段末的幂和至多各自的入账费用，所以

$$
(1-p)\sum_y c_i^*(y)^p
\le U_{a_i}-U_{b_i}+\sum_{a_i<s_X\le b_i}e_X .
$$

将空隙补成段后相加，各端点的 $U$ 抵消，再删掉空隙的非负损失。先算有限段，随后取极限。

**最后补回段首尚未入账的起点。** 函数 $\sum v-\max v$ 逐坐标不降，增加量至多为新加的总权。先删除超过 $X_i$ 的起点，再把截止内尚未入账的大起点补上。因此

$$
c_i(y)\le c_i^*(y)+t_i(y),\qquad
\sum_y t_i(y)\ll_{\sigma,C_\theta} 2^{-(\sigma-1)a_i/C_\theta}.
$$

这里 $t_i$ 是补回来源按段末位置计算的原权。对其先合类再用凹性，新增幂和至多 $(2+a_i)^{A(1-p)}(\sum_y t_i(y))^p$。各 $a_i$ 互异，指数尾可求和。辅助部分合类只会减小幂和，得到 (70.31)。

## 5　怎样接手这条路线

固定 $i\ge1$，取 $n_i=i,\ X_i=i^2,\ \sigma=2,\ p=19/40$。由于 $h<0.95$，这个 $p$ 合格。可以分别尝试以下两个**未证**的充分条件。

- 若在正上密度的一批 $i$ 上有 $r_i\ge c/i^2$，则这些段至少贡献 $c^p i^{-19/20}$，和发散。这里必须估计真正活到段首的来源。
- 若在正上密度的一批 $i$ 上，每段能找出 $i$ 个不同终点，每个有两个不同段首位置各带至少 $c\,i^{-80/19}T_i$ 的权，单独列出这些终点，其余并成一类。类别数满足 $A=1$。每个终点扣除最重一支后至少保留这一下界，整段至少贡献 $c^p/i$，仍足以发散。

后一条不要求知道谁最重。但只列出抽象的两条前驱边还不够，得在本段实际幸存的起点内找到所需权重。

**类别限制的反例。** 取 $[0,1)$ 和全部奇源。对 $y>1$ 且 $3\nmid y$ 的奇数，按其模 3 余数取 $s=1,3$ 或 $s=2,4$，可得两个不同正奇前驱 $(2^s y-1)/3<6y$，均大于 1。因此 $c_1(y)\gg_\sigma y^{-\sigma}$。当 $\sigma p\le1$ 时，若把所有终点逐一取幂相加，仅这一段已发散。

## 6　复核与出处

在仓库根目录运行

```text
python check.py r70
```

[原脚本](../archive/code/exact/r70_fresh.py) 的 `risk_run` 比对两组各 32 段的首达计数，`charges` 用 6 段和截止 99、511 比较增加起点后的损失，还核对了 2048 以下大于 1 的奇三进单位的两条显式前驱。[原输出与范围](../archive/runs/R70_fresh.md) 前十行数字属于更早的折减权试验，不能用来判断 (70.32) 的发散。

[完整证明](../archive/research/line_b/R70_fresh.md) 从 §70.12 的首次到达开始读即可。§70.13 用 [R69 (69.23)](../archive/research/line_b/R69_competition.md) 的有限日期计数，其基础见 [R68 (68.18)](../archive/research/line_b/R68_sparse_growth.md) 与 [R55 (55.3–4)](../archive/research/line_b/R55_boundary_mass.md)。这一论证不需要 R69 的临界指数定理或额外的正密度假设。

扣除最大项与单次最佳猜测的错误质量有关，见 [Sason–Verdú](https://www.ee.technion.ac.il/people/sason/ISIT17-ISSV-paper.pdf#page=3)。逆树权与相邻差另见 [Weaver #176](https://rstation.ai/problems/collatz/papers/176) 和 [Plasma AI 的逆质量章节](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/p04_backward_tree/inverse_mass.tex)。值得核对的增量是原权、任意不交时间段、段首实际位置合并及有限分类下的统一幂和界。这里不主张这些基本工具的首创权，也没有给出排除反例所需的相对下界。
