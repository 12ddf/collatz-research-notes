# 一个三进位在什么尺度上还能被辨认？

*A Gaussian transition for distinguishing one ternary digit of a Collatz parity word*

给定一串奇偶字的总奇步数，再看输出的低位，能多好地区分两个相差一位的输入？以下给出有限概率模型中的过渡曲线。

## 1　观察了什么

记 $`T(x)=x/2`$（偶数），$`T(x)=(3x+1)/2`$（奇数）。长 $`s`$ 的奇偶字 $`w`$ 顺次记录出发点的奇偶，奇为 1。若其中 $`Q`$ 个 1 出现在 $`0\le b_1\lt \cdots\lt b_Q\lt s`$，定义

```math
B_w=\sum_{i=1}^{Q}3^{Q-i}2^{b_i},\qquad
2^sT^s x=3^Q x+B_w
```

其中等式用于真正产生该字的起点。每个长 $`s`$ 的字恰好对应一个模 $`2^s`$ 剩余类。取 $`2^s`$ 个字等概率，相当于起点遍历完整的二进周期。若还要固定起点的三进余数，可用中国剩余定理同时实现。

令 $`p\ge0`$ 为整数，三进位从 0 数起。取两个模 $`3^{p+1}`$ 的输入，相差 $`3^p`$。给定 $`Q=q`$，分子之差为 $`3^{q+p}`$，所以只需比较模 $`3^{q+p+1}`$ 的两个分布。乘上 $`2^{-s}`$ 是同一余数空间的置换，不改变距离。

记 $`\mathrm{TV}(\mu,\nu)=\tfrac12\sum_x|\mu(x)-\nu(x)|`$，$`\mathcal L`$ 表示分布。定义

```math
\begin{gathered}
a_{q,p} =\mathrm{TV}\bigl(\\
\mathcal L(B_w\bmod 3^{q+p+1}\mid Q=q),\\
\mathcal L((B_w+3^{q+p})\bmod 3^{q+p+1}\mid Q=q) \bigr),\\
\eta_{p,s}=\sum_{q=0}^s 2^{-s}\binom sq a_{q,p}.
\end{gathered}
```

$`Q`$ 本身保留在输出中，故按 $`q`$ 分层后才平均距离。若 $`\eta_{p,s}=0`$，两个输出分布完全相同。若 $`\eta_{p,s}=1`$，从输出总能辨认输入。两种输入等可能时，最优猜中概率为 $`(1+\eta_{p,s})/2`$。

例如 $`s=3,\ p=0`$ 时，$`Q=1`$ 的三个分子为 $`1,2,4`$。模 9 加 3 后为 $`4,5,7`$，共同点只有 4，这一层距离为 $`2/3`$。其他层距离为 1，故总距离是 $`1-(3/8)(1/3)=7/8`$。

## 2　临界位置与曲线

令 $`\gamma=\log_2 3`$，$`Q_s\sim\mathrm{Bin}(s,1/2)`$。有对**全部整数 $`p\ge0`$ 一致**的估计

```math
\begin{gathered}
\eta_{p,s}=\Pr\{Q_s+p\ge s/\gamma\}\\
{}+O\left(s^{-1/6}(\log s)^{1/3}\right).
\end{gathered}
```

典型的 $`Q_s`$ 约为 $`s/2`$，一个二进字总共只有 $`s`$ 比特，约合 $`s/\gamma`$ 个三进位。这解释了临界深度 $`(1/\gamma-1/2)s\approx0.13093s`$。更精确地，若

```math
p=(1/\gamma-1/2)s+v\sqrt{s}+o(\sqrt{s}),
```

则 $`\eta_{p,s}\to\Phi(2v)`$，其中 $`\Phi`$ 是标准正态分布函数。因二项标准差为 $`\sqrt{s}/2`$，参数是 $`2v`$。在临界位置极限为 $`1/2`$，向深处增加一个 $`\sqrt{s}`$ 后约为 $`0.977`$。这是渐近值，并非短字的精确概率。

## 3　为什么能控制指定的一位

### 3.1　续接后的距离可以相乘

在模 $`3^{p+1}`$ 的有符号质量表中，假定每个模 $`3^p`$ 的剩余类内正负总量相等。每一类只有三个提升，可以将正量与负量两两匹配。对其中一对，差为 $`\pm3^p`$，续接长 $`s`$ 的字后，差升到 $`\pm3^{p+Q}`$。若前面已有长 $`t`$ 的字，新分子为 $`3^Q c+2^t B_w`$。乘以二的单位的逆只会改变最高一位平移的方向，两个方向的总变差相同。

因此，保留 $`Q`$ 后，每对的剩余绝对质量至多为原来的 $`\eta_{p,s}`$ 倍。新表在每个低位类内仍然零和，可以再匹配一次。保留两段各自的奇次再丢弃分段信息，距离只会减小，于是有

```math
\eta_{p,s+u}\le\eta_{p,s}\max_{0\le j\le s}\eta_{p+j,u}.
```

特别地，固定 $`p`$ 时该距离随字长不增。这个乘法步骤将在后面把一次收缩变成任意负幂精度。

### 3.2　低三进位的总熵亏损

本节的熵用比特。给定 $`Q`$，从 $`B_w`$ 可以恢复全部奇位置。若 $`Q\gt 0`$，$`\nu_2(B_w)=b_1`$，减去 $`3^{Q-1}2^{b_1}`$ 后依次恢复其余位置。因此

```math
H(B_w\mid Q)=s-H(Q),\qquad \mathbb E B_w=2^s s/4.
```

期望式由仿射递推得到，下一步平均斜率为 1，平均平移为 $`1/4`$。令 $`n=\lfloor s/\gamma\rfloor`$，写 $`B_w=3^n J+C`$，$`0\le C\lt 3^n`$。由于 $`\mathbb E J\le3s/4`$，用同均值非负几何分布的最大熵性质，得到

```math
\begin{gathered}
n\gamma-H(C\mid Q)\le L_s\\
:=\log_2(s+1)+\log_2\big(\mathrm e(1+3s/4)\big).
\end{gathered}
```

逐位从低到高使用条件熵链式法则。给定更低位后，当前位循环平移的距离至多是当前位到均匀分布距离的两倍。由 Pinsker 不等式，前一个距离的平方至多是该位熵亏损乘 $`2\ln 2`$。对低位条件和 $`q`$ 用 Jensen 不等式，固定 $`q`$ 时每个位置 $`q+p\lt n`$ 只计一次。得到

```math
\sum_{p\ge0}
\left(\sum_{q:q+p\lt n}\Pr(Q=q)a_{q,p}\right)^2
\le 2\ln 2\,L_s .
```

这个平方和只给许多位置的整体控制。若直接指定某一位，全部亏损仍可能集中在那里。

### 3.3　改变切点，把指定位置变成一段位置

取整数 $`0\le K\le r\lt s`$。对每个 $`0\le k\le K`$，先读到第 $`k`$ 个 1，$`k=0`$ 时什么都不读。若 $`r`$ 步内仍读不到，就按距离上界 1 计费。成功时保留已读的具体前缀，后续公平位仍然独立，待比较的深度变成 $`p+k`$。余长至少为 $`s-r`$，由单调性可统一使用这个长度。

将上述 $`K+1`$ 个上界平均。对超过信息范围的位用二项尾概率，对其余位用第 3.2 节的平方和及 Cauchy 不等式。结果为

```math
\begin{gathered}
\eta_{p,s}\le \Pr(Q_r\lt K)\\
{}+\Pr\{Q_{s-r}+p+K\ge\lfloor(s-r)/\gamma\rfloor\}\\
{}+\sqrt{\frac{2\ln2\,L_{s-r}}{K+1}}.
\end{gathered}
```

### 3.4　反向界来自不相交的区间

若 $`q+p\ge s/\gamma+u`$，$`u\gt 0`$，则 $`3^{q+p}\ge2^s3^u`$。保留 $`B_w\lt 2^s3^u`$ 的部分，原值位于模数圆周的前三分之一，平移后在第二个三分之一，两部分支集不交。两侧各扣除一次丢失质量，用 Markov 不等式和上述期望式得到

```math
\eta_{p,s}\ge \Pr\{Q_s+p\ge s/\gamma+u\}-\frac{s}{2\cdot3^u}.
```

最后取 $`r=\lceil(s\log s)^{1/3}\rceil`$，$`K=\lfloor r/3\rfloor`$，$`u=2\log_3 s`$。第一个失败概率指数小。将 $`Q_s`$ 拆成 $`Q_{s-r}`$ 与独立的 $`Q'_r`$，两种门槛相差至多 $`O(r+\log s)`$。二项分布最大单点概率为 $`O(s^{-1/2})`$，移动门槛的误差和平方和项都不超过第 2 节所列误差。此处各估计都不依赖 $`p`$。

## 4　离开临界窗后能做什么

将上述平均上界用在 $`s=16t,\ r=\lfloor3t/2\rfloor,\ K=\lfloor2t/3\rfloor`$，得到对 $`t\ge32768`$ 的具体界

```math
\begin{gathered}
\max_{p\le t}\eta_{p,16t} \le 2e^{-t/200}\\
{}+\sqrt{3\ln 2\,(2\log_2 t+10)/t}\le1/19.
\end{gathered}
```

一段开始时若深度不超过 $`t`$，读完后最多升到 $`17t`$。在尺度 $`t,17t,17^2t,\ldots`$ 上重复，收缩系数可逐段相乘。固定 $`0\lt a\lt 1`$，从 $`t=\max(32768,\lceil s^a\rceil)`$ 起步，可容纳与 $`\log s`$ 同阶的段数。上式给出每段的系数都为 $`O(s^{-a/2}\sqrt{\log s})`$，所以乘积比任意固定负幂衰减得更快。

因此保留 $`Q`$，将 $`B_w\bmod3^{Q+p}`$ 中最高 $`p\le s^a`$ 位从高到低独立均匀重抽，分布绝对差之和至多为 $`2\sum_{i=0}^{p-1}\eta_{i,s}=O_{a,D}(s^{-D})`$，任意固定 $`D\gt 0`$ 都成立。

**回到整数。** 取正实轴上的有界区间 $`I`$，固定 $`0\lt a\lt 1`$、$`D\gt 0`$。若 $`|F|\le1`$ 且 $`F(y)=F(T^s y)`$ 对区间中的正整数成立，则对每个整数 $`0\le p\le s^a`$ 和任意余数 $`b`$ 有

```math
\begin{gathered}
\left|3^p\sum_{\substack{y\in I\\y\equiv b\bmod3^p}}F(y) -\sum_{y\in I}F(y)\right|\\
\ll_{a,D}|I|s^{-D}+O(3^p2^s).
\end{gathered}
```

按字和奇次数分组，给定输入余数后，输出在模 $`3^{Q+p}`$ 的一个类中等距排列。完整周期用刚才的分布比较，每字截去两端至多损失常数个点。第一项没有额外的 $`3^p`$，第二项则要求区间足够长才有意义。这个区别正是 [逆路径耦合](inverse-paths.md) 把有限字估计用于真实逆路径时要处理的。

## 文献与边界

[Weaver–Wren #48](https://rstation.ai/problems/collatz/papers/48)、[Plasma AI 三进位章节](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/paper/parts/p07_machinery/ternary_digits.tex)和 [#427 附件 C1333](https://rstation.ai/api/v1/papers/collatz_427/versions/1/supplement)提供相邻的混合与精度背景。本文重点是指定平移、保留奇次数时的临界曲线及对 $`p`$ 一致的误差。以上推导使用有限熵不等式、二项尾界和中心极限定理，无须假定其他混合工作稿成立。$`\eta_{p,s}`$ 给出同一低位类中成对比较的最坏情况，不能据此下界每条真实轨道的信息保留量。

应用见[吸引域的自然密度](basin-density.md)。

[完整推导](https://github.com/12ddf/collatz-research-notes/blob/0efd2c05192c0a2a7daed27a06bb6bf05a305e66/archive/research/line_b/R55_boundary_mass.md) · [返回目录](../README.md)
