# 两条轨道至少要改动多少个符号才能互换？

*Edit-distance lower bounds for inverse Syracuse words and forward Collatz paths*

两条轨道即使插入、删除若干步，剩下的相同片段仍会迫使端点差满足整除条件。正向版本给确定性下界，逆向版本还需控制从高处首次回落的路径。

## 1　两种路径与两种字母表

对正整数用快捷映射 $`T`$，偶数除以 2，奇数取 $`(3x+1)/2`$。对正奇数用

```math
\begin{gathered}
e(x)=\nu_2(3x+1),\\
S(x)=(3x+1)/2^{e(x)}.
\end{gathered}
```

$`e(x)`$ 是这一次从奇数到下一奇数共除以 2 的次数。令 $`P(v)=\{n:\exists k\ge0,\ T^kn=v\}`$。若起点和目标都为奇数，可等价地用 $`S`$ 检查命中。

- **反读。** 从固定奇目标 $`v=b_0`$ 沿真实首次命中路径往回读。第 $`j`$ 个字母是正整数 $`r_j=e(b_j)`$，满足 $`b_j=(2^{r_j}b_{j-1}-1)/3`$。合法要求每一步都得到正奇数。
- **正读。** 从两个整数各自正向走 $`T`$ 到首次共有节点。每一步只写出发点的奇偶性，末端节点本身不写。

标准编辑距离是使两词相同所需的最少单字插入、删除、替换次数。第 4 节还会用到按字母数值收费的另一种代价。

## 2　固定两根的反读定理

固定两个正奇数 $`v,w`$ 且 $`P(v)\cap P(w)=\varnothing`$。设 $`X\to\infty`$，$`H=\ln X`$。在 $`[X,X^\alpha)`$ 的奇数上按倒数抽样，令

```math
W_X(n)=\frac{1/n}{\sum_{X\le m\lt X^\alpha,\ m\ {\rm odd}}1/m}.
```

固定充分接近 1 的 $`\alpha\gt 1`$，使 $`\alpha^4\lt 101/100`$，并满足下节所用首达估计的窗口条件。记 $`A_v=P(v)\cap\mathrm{supp}\,W_X`$，$`A_w`$ 类同。

**反向编辑下界。** 存在常数 $`c,c'\gt 0`$ 和子集 $`G_v\subseteq A_v,\ G_w\subseteq A_w`$，使

```math
W_X(A_v\setminus G_v)+W_X(A_w\setminus G_w)=o(1).
```

当 $`X`$ 充分大时，两侧保留的路径都至少有 $`L=\lfloor cH\rfloor`$ 个逆奇步。对**每一对** $`n\in G_v,\ m\in G_w`$，相应逆词前 $`L`$ 项的标准编辑距离至少为 $`c'\ln\ln X`$。

例外质量以整个窗口为分母。若要断言在命中各自目标的起点中，例外比例也趋于零，还需两侧命中概率有正下界。

## 3　反向下界的证明

### 先控制反读高度

先说明如何在删去小质量的例外后，保证路径足够长，且从 $`v`$ 反读得到的状态满足

```math
\ln b_j\le C(j+\sqrt H),\qquad 0\le j\le L .
```

从 $`w`$ 反读的状态 $`c_j`$ 同理。取 $`l_0=\exp(\sqrt H)`$、$`l_i=l_0^{\alpha^i}`$，令 $`I`$ 为使 $`l_I\le X^{1/(2\alpha)}`$ 的最大整数。记 $`Q_h`$ 为沿奇步首次到达的不超过 $`h`$ 的奇数。对 $`h=l_i,\ l=l_{i-1}`$，先从靠近门槛的窗口抽样。由[首次穿越的步数界](https://github.com/12ddf/collatz-research-notes/blob/0efd2c05192c0a2a7daed27a06bb6bf05a305e66/archive/reports/MATH_R12_sharp_clock_snapshot_v1.md)，除小概率例外，从 $`Q_h`$ 到 $`Q_l`$ 需要

```math
J_i=\frac{\ln(h/l)}{\ln(4/3)}+O(1+\varepsilon\ln l)
```

个奇步。因 $`\ln(h/l)=(\alpha-1)\ln l`$，固定足够小的 $`\varepsilon`$ 后有 $`J_i\ge c_1\ln l`$。从 $`Q_h`$ 到 $`Q_l`$ 的后程完全由 $`Q_h`$ 决定。[首达分布传输](https://github.com/12ddf/collatz-research-notes/blob/0efd2c05192c0a2a7daed27a06bb6bf05a305e66/archive/reports/MATH_R08_first_passage_tail_v1.md) 因而可把该事件从近窗传回 $`W_X`$，无需传输 $`Q_h`$ 之前的路径。[路径最高值估计](https://github.com/12ddf/collatz-research-notes/blob/0efd2c05192c0a2a7daed27a06bb6bf05a305e66/archive/reports/MATH_R09_return_and_clock_v1.md) 又控制这段最高值不超过 $`h^2`$。各层失败概率为 $`O((\ln l)^{-c_2})`$，对几何增长的 $`\ln l_i`$ 求和仍是 $`o(1)`$。

最低一段先固定大 $`M\ge v`$，从 $`Q_{l_0}`$ 到 $`Q_M`$ 的高度同样不超过 $`l_0^2`$，代价为 $`O((\ln M)^{-c_3})`$。能继续命中 $`v`$ 的 $`Q_M`$ 只有有限个，对每个取至首次 $`v`$ 的有限路径。先令 $`X\to\infty`$，这些高度终将小于 $`l_0^2`$，然后令 $`M\to\infty`$。

最高完整层已有 $`\gg H`$ 个奇步，因为 $`\ln l_{I-1}\gt H/(2\alpha^3)`$。取小 $`c`$ 足以使逆向前 $`L`$ 步都落在这些受控层内。若第 $`j`$ 步在第 $`i\ge2`$ 层，往回已读过第 $`i-1`$ 个完整层，于是 $`j\ge c_1\ln l_{i-2}`$，而 $`\ln b_j\le2\ln l_i=2\alpha^2\ln l_{i-2}`$。底部剩余层给 $`O(\sqrt H)`$。这就得到高度界。

### 每次编辑后，共同片段仍不能太长

设两词已经读到 $`b_i,c_j`$，再往后恰有一段长度 $`q`$ 的共同字，字母和为 $`R`$。把逆映射逐步相减得到

```math
b_{i+q}-c_{j+q}=\frac{2^R}{3^q}(b_i-c_j).
```

因左侧为整数，$`3^q\mid b_i-c_j`$。两根的前驱集不交，所以差不能为零。由高度界，

```math
q\le\log_3|b_i-c_j|\le C_1(\max(i,j)+\sqrt H).
```

在任一对齐中令 $`s=\max(i,j)`$。读过这段再做至多一次编辑，$`s`$ 增加至多 $`C_1(s+\sqrt H)+1`$。故 $`s+\sqrt H`$ 每轮至多乘以某固定 $`A\gt 1`$。若总编辑数为 $`e`$，整条对齐最多拆成 $`e+1`$ 轮，从而

```math
L+\sqrt H\le A^{e+1}\sqrt H,\qquad
e\ge\frac{\ln H}{2\ln A}-O(1).
```

这一步对错位的 $`i,j`$ 同样有效，也解释了为何结论可以在删除例外源后对所有剩余配对同时成立。

## 4　若只控制一侧，另一侧能选任意路径吗？

**加权版本。** 插入或删除字母 $`r`$ 收费 $`r`$，替换 $`r`$ 为 $`s`$ 收费 $`|r-s|`$。从 $`G_v`$ 任取一条路径的前 $`L`$ 字，改成从 $`w`$ 出发的任意有限合法逆词，最低总费用仍为 $`\Omega(\ln\ln X)`$。另一词可有不同长度，也可很不典型。

设某次对齐总费用为 $`E`$。任何中途位置都有 $`|i-j|\le E`$ 和 $`|R_i-R'_j|\le E`$，其中 $`R_i,R'_j`$ 是已读字母和。真实逆步给

```math
\begin{gathered}
\ln b_i=\ln v+R_i\ln2-i\ln3\\
{}-\sum_{a=1}^i\ln(1+1/(3b_a)).
\end{gathered}
```

首次命中前没有重复状态，最后的非负修正和为 $`O(\ln(i+2))`$。另一侧修正和只需非负，故

```math
\begin{gathered}
\ln c_j\le\ln b_i+\ln(w/v)+E\ln6\\
{}+O(\ln(H+2)).
\end{gathered}
```

$`E\gt \sqrt H`$ 时结论已成立。否则右侧仍受 $`C(i+\sqrt H)`$ 控制，沿用共同片段的论证，每次非零编辑至少收费 1。若换回每次替换只收 1 的标准距离，这个单侧推理不能限制一次改动极大的字母。

## 5　正向版本无需概率输入

取两个真实快捷轨段，从 $`a,q`$ 到同一个终点，要求各自终点以前的两列状态互不相交。设较长的奇偶词长为 $`N`$，两词标准编辑距离为 $`e`$，令

```math
\begin{gathered}
A=\log_2(\max(a,q)+1),\\
\beta=\log_2(3/2),\\
D=(A+1)/\beta .
\end{gathered}
```

**正向编辑下界。** 由此得到

```math
N+D\le (1+\beta)^{e+1}D .
```

若当前较大的读取长度为 $`s`$，两个未到终点的状态均不超过 $`2^{A+\beta s}`$，因为 $`T(x)+1\le(3/2)(x+1)`$。下一段 $`\ell`$ 个相同奇偶符号使两状态之差被 $`2^\ell`$ 整除。这也可从快捷仿射式得到，走完相同片段后差乘了 $`3^j/2^\ell`$，其中 $`j`$ 为片段奇次数。两状态不相同，故 $`\ell\le A+\beta s`$。于是每段加一次编辑后，$`s+D`$ 至多乘 $`1+\beta`$。重复即得。

该界在 $`N`$ 远大于起点的对数高度时才强。若两条路径在终点以前已经共享状态，非零差这一步会失效。正向证明要求终点前两段互不相交，反向证明则固定两个前驱集不交的根。

## 文献与边界

跨窗口首达传输使用 [GGM v2 命题 3.5](https://arxiv.org/html/2111.06170v2#S3.SS1)。相邻研究包括 [逆词路径计数 #10](https://rstation.ai/problems/collatz/papers/10/v3) 与 [相邻块同步 #124](https://rstation.ai/problems/collatz/papers/124/v1)。值得单独核查的是容许插删后的统一下界，以及改变费用规则后的单侧版本。整除事实、奇偶词编码和首达传输各有既有来源。

这里先固定目标再放大起点窗口，不能直接把目标移到一条假想逃逸轨道的越来越晚的位置。

[反向推导](https://github.com/12ddf/collatz-research-notes/blob/0efd2c05192c0a2a7daed27a06bb6bf05a305e66/archive/reports/MATH_R24_inverse_word_edit_barrier_v1.md) · [正向推导](https://github.com/12ddf/collatz-research-notes/blob/0efd2c05192c0a2a7daed27a06bb6bf05a305e66/archive/research/line_b/R38_finite_sources_fresh_cuts.md) · [返回目录](../README.md)
