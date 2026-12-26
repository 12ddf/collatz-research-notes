# 首次到达 1 与合并损失的临界幂估计

*First hits and coalescence at the endpoint exponent for the Syracuse map*

7 和 29 经过一个奇步都到 11，再走一步都到 17。第一次有两支，第二次只有一支。怎样在任意长的时间段里只扣掉新发生的合并？

在正奇数上令 $`S(u)=(3u+1)/2^{\nu_2(3u+1)}`$，$`\tau(u)`$ 为首次到 1 的奇步数，永不到达时取无穷。起点权重为 $`u^{-2}`$。记

```math
\begin{gathered}
\gamma=\log_2 3,\quad q=1/\gamma,\\
h=-q\log_2 q-(1-q)\log_2(1-q),\\
p=h/2=0.47497776\ldots .
\end{gathered}
```

## 结论

任取互不重叠的整数时间段 $`[a_i,b_i)`$，$`0\le a_i\lt b_i`$。每段独立取截止 $`1\le X_i\le\infty`$。留下 $`u\le X_i`$ 且 $`\tau(u)\gt a_i`$ 的所有奇数源，按段首位置 $`z=S^{a_i}u`$ 合并权重，记为 $`v_i(z)`$。总权为 $`T_i=\sum_z v_i(z)`$。

将各支推到段末，写 $`Y_i(z)=S^{b_i-a_i}z`$。到 1 的全计，其他终点各扣掉最重一支。空组贡献零。

```math
\begin{gathered}
c_i(y)=\sum_{Y_i(z)=y}v_i(z)\\
{}-\mathbf 1_{\{y\gt 1\}}\max_{Y_i(z)=y}v_i(z),\\
B_i=\sum_y c_i(y).
\end{gathered}
```

**绝对量可和。** 允许看完数据后把终点分成至多 $`C(2+a_i)^A`$ 类，$`A\ge0,C\ge1`$ 固定。记分割为 $`\mathcal P_i`$，则

```math
\sum_i B_i^p\ \le
\sum_i\sum_{D\in\mathcal P_i}\left(\sum_{y\in D}c_i(y)\right)^p
\ \ll_{A,C}1 .
```

**相对量判据。** 若时间段首尾相接、无限延伸，且 $`X_i`$ 非降趋于无穷，则

```math
\begin{gathered}
\text{每个正整数最终到 1}\\
\Longleftrightarrow\quad\sum_i(B_i/T_i)^p=\infty\\
\Longleftrightarrow\quad\sum_i(c_i(1)/T_i)^p=\infty .
\end{gathered}
```

也可把各类权分别除以 $`T_i`$，取幂后相加。$`T_i=0`$ 时，整段相对贡献记 1。

**等号为什么有用。** 早期估计要求指数严格大于 $`h/2`$。若能证明每个充分大的 $`i`$ 都有 $`B_i/T_i\ge c\,i^{-2/h}`$，取 $`p=h/2`$ 就给出调和级数下界。任何更大的指数作用在这条下界上都会得到收敛级数。目前没有证明这条下界，也没有证明这个指数最优。

## 从绝对量推出相对判据

若有永不到 1 的奇数 $`u_0`$，则最终 $`T_i\ge u_0^{-2}`$。绝对量可和使各相对级数收敛。

反过来，若只计首达的相对级数收敛，记 $`r_i=c_i(1)/T_i`$。空段只有有限个，此后 $`\sum r_i\le\sum r_i^p\lt \infty`$。从足够晚、$`r_i\lt 1/2`$ 时开始，

```math
T_{i+1}\ge T_i-c_i(1)=T_i(1-r_i).
```

右侧连乘有正下界。按起点做支配收敛，$`T_i\to\sum_{\tau(u)=\infty}u^{-2}\gt 0`$，从而存在反例。又 $`c_i(1)\le B_i`$，分组取幂只会增加总贡献。

## 证明绝对量可和

### 一、同一层起点聚集到多少个像

用快捷映射 $`T`$，偶数减半，奇数取 $`(3x+1)/2`$。记 $`J_i`$ 为前 $`i`$ 步中奇输入数，$`D_i=i-\gamma J_i`$。令 $`\lambda=q\log_2(q/(1-q))\in(0,1)`$。用[有限图一文中的计数引理及三段证明](finite-components.md)，对长 $`r`$ 的公平奇偶字有

```math
\begin{gathered}
\Pr_{1/2}(\max_{i\le r}D_i\le b)\\
\ll (1+b)2^{\lambda b-(1-h)r}(1+r)^{-3/2},\\
b\ge0.\quad(1)
\end{gathered}
```

记 $`I_k`$ 为 $`[2^k,2^{k+1})`$ 中的奇数。对 $`d\ge s_k=k+(k+3)^2`$ 个奇步，

```math
\begin{gathered}
E_{k,d}:=\sum_y\left(\sum_{u\in I_k:S^du=y}u^{-2}\right)^p\\
\ll (1+\log(k+2))^{2+p}\\
{}\cdot (1+k)^{-3/2+\lambda/2}.\quad(2)
\end{gathered}
```

右侧按 $`k`$ 可和，因为 $`\lambda\lt 1`$。这里恰取端点 $`p=h/2`$。

**第一步，重述所需的像数估计。** 沿用 [Weaver 的对称边界法](https://rstation.ai/problems/collatz/papers/28)。记

```math
G(l)=\#\{(T^{l^2}x,J_{l^2}(x)):1\le x\le2^l\}.
```

则

```math
G(l)\ll 2^{hl}(1+l)^{-3/2}(1+\log(l+2))^2.\quad(3)
```

增加步数不会增加这种带标记像的数目，因为后续值与累计奇次由当前二元组决定。

具体地，取充分大的固定整数 $`A`$，在前 $`l`$ 步考察首次 $`D_j\ge B_j=A+2\log_2(1+\min(j,l-j))`$。没有穿过的字满足全程 $`D_i\le B=A+2\log_2(1+l)`$ 且 $`D_l\lt A`$。用 (1) 证明中的三段估计，将 $`A-D_l`$ 分入 $`[s,s+1)`$。两端的上界分别用 $`B`$ 和 $`B-A+s+1`$，换权中只付 $`2^{\lambda(A-s)}`$。乘字数 $`2^l`$ 后至多为 (3) 右侧的 $`O_A(1)`$ 倍。

在第一次穿过的 $`j`$ 处，$`B_j\le D_j\lt B_j+3`$，故 $`J_j`$ 至多三种。因 $`D_i\lt B_i`$ 对 $`i\lt j`$ 成立，精确式

```math
T^jx=2^{-D_j}\left(x+\tfrac13
                  \sum_{i\lt j:\,T^ix\ \text{ 为奇数}}2^{D_i}\right)
```

给 $`T^jx\le 2^{l-B_j+1}`$（对固定 $`A`$ 和充分大 $`l`$，括号内新增项为 $`O_A(l^3)`$）。令 $`b_j=\lceil l-B_j+1\rceil`$，则 $`l/2\le b_j\le l-A+2`$，$`j+b_j^2\le l^2`$。固定 $`j,J_j`$ 以后，可能的带标记像至多有 $`G(b_j)`$ 个。把 (3) 对较小下标的归纳界代入，所有这些项相对归纳右侧至多是

```math
3\cdot 2^{3/2}2^{-h(A-2)}\,2\sum_{t\ge1}t^{-2h}.
```

取 $`A`$ 使它小于 $`1/2`$，再调大归纳常数覆盖小下标与没有穿过的字。这证明 (3)，这里无需引用更精细的像数界。

**第二步，保留每个像有多少源。** 令 $`a=\lfloor\max_{0\le i\le k}D_i\rfloor`$，把层中的源按 $`a`$ 分组。由 (1) 整组源数至多

```math
C\,2^{hk}(k+1)^{-3/2}(a+2)2^{\lambda a}.
```

在最大值处取 $`j`$（可为零），则
$`T^ju\le2^{k+1-a}+k/3`$，因为精确式中每个 $`2^{D_i-D_j}\le1`$。给定 $`a,j`$，$`J_j`$ 至多一个可能值，因 $`\gamma\gt 1`$。对 $`a\le k/2`$，可用 (3) 的 $`l=k-a+2`$ 处理这些中间值。知道后面的 $`l^2`$ 步所给二元组 $`(z,r)`$，则

```math
S^du=S^{d-J_j-r}(\mathrm{oddpart}\,z).
```

这里 $`\mathrm{oddpart}\,z`$ 是把 $`z`$ 的因子 2 除尽后所得的奇数，而 $`J_j+r\le k+l^2\le d`$。对各个 $`j`$ 的像数上界求和，另对整层直接用 $`G(k+1)`$，取两者较小。故整组像数至多

```math
\begin{gathered}
C\,2^{hk}(k+1)^{-3/2}(1+\log(k+2))^2\\
{}\cdot \min(1,(k+1)2^{-ha}).
\end{gathered}
```

只拿整层像数和总权直接用凹性会损失指数 $`p(1-h)\gt 0`$；这里小 $`a`$ 靠源少，大 $`a`$ 靠像少。

**第三步，求和。** 由凹性，每组的幂和至多为像数的 $`1-p`$ 次幂乘以总权的 $`p`$ 次幂。总权至多为源数乘 $`2^{-2k}`$。用 $`2p=h`$，除公共因子 $`(k+1)^{-3/2}(1+\log(k+2))^2`$ 外，只须算

```math
\begin{gathered}
\sum_{a\le k/2}(a+2)^p 2^{p\lambda a}\\
{}\cdot \min(1,(k+1)2^{-ha})^{1-p}\\
\ll (1+\log(k+2))^p(k+1)^{\lambda/2}.
\end{gathered}
```

在 $`a=\log_2(k+1)/h`$ 两侧分别求几何和，右段衰减由 $`h(1-p)-p\lambda\gt 0`$ 保证。对余下所有 $`a\gt k/2`$，最大值处的 $`T^ju`$ 至多 $`O(2^{k/2})`$，累计奇次至多 $`k`$。因此像数至多 $`O((k+1)2^{k/2})`$，总权 $`O(2^{-k})`$。所得上界是多项式乘 $`2^{(1-3p)k/2}`$，指数严格负。组间用次可加性，(2) 得证。

### 二、跨段累加

先构造一个辅助过程。第 $`k`$ 层在第 $`s_k`$ 步才加入，按该步的真实位置合并，跳过已到 1 的源。(2) 保证所有新增权的幂和合计有限。

在段首已有的各支中，若到同一终点的最大权为 $`m\gt 0`$，其余为 $`t_j\le m`$，则

```math
\begin{gathered}
m^p+\sum_jt_j^p-(m+\sum_jt_j)^p\\
\ge (1-p)\sum_jt_j^p\ge(1-p)(\sum_jt_j)^p .
\end{gathered}
```

第一步由凹函数的切线界和 $`m^{p-1}t_j\le t_j^p`$ 给出。到 1 的支全部删去，幂和下降得更多。段内才加入的源对段末幂和的增加不超过加入时的幂和。把各段首末幂和之差相加，有空隙时补齐再丢弃非负项。故辅助过程即使逐个终点取幂再相加，总和也有限。

对实际截止，先从段首删去超过 $`X_i`$ 的源，只会使损失减小。再把尚未加入的源补回。总和减最大项对每一项单调，增量不超过补回的总权，合计至多

```math
O\left(\sum_{s_k\gt a_i}2^{-k}\right)=O(2^{-\sqrt{a_i}}).
```

合类后，额外幂和至多 $`O((\#\mathcal P_i)^{1-p}2^{-p\sqrt{a_i}})`$。各 $`a_i`$ 互异，故可和。

## 为什么不能无限细分

取首段 $`[0,1)`$ 与全部奇源。每个奇数 $`y\gt 1`$、$`3\nmid y`$ 都有两个不同奇前驱 $`(2^s y-1)/3\lt 6y`$。依模 3 余数取 $`s=1,3`$ 或 $`s=2,4`$。扣掉最大项仍有 $`c_1(y)\gg y^{-2}`$。因为 $`2p=h\lt 1`$，逐个终点取幂求和，第一段就发散。

对一般权 $`u^{-\sigma}`$，$`\sigma\gt 1`$，严格范围 $`h/\sigma\lt p\lt 1`$ 的[证明](https://github.com/12ddf/collatz-research-notes/blob/0efd2c05192c0a2a7daed27a06bb6bf05a305e66/results/collatz-r70-first-hits-and-coalescence.md)采用线性等待。这里的端点证明只取 $`\sigma=2`$。允许不同步数相遇的情形见[有限图中的合并](finite-components.md)。

[返回目录](../README.md)
