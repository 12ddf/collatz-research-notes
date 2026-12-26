# R24、R38　两条真实路径能否只改几个符号就互换？

**Edit-distance lower bounds for inverse Syracuse words and forward Collatz paths**

**Abstract.** For two fixed odd roots with disjoint preimage sets, the draft gives an $\Omega(\log\log X)$ lower bound on the edit distance between long prefixes of their reversed first-hit words. It holds for every remaining pair after removing sets of vanishing harmonic mass. A second, deterministic bound applies to forward parity words ending at the first common vertex.

**Keywords**　Syracuse map, inverse itineraries, Levenshtein distance, parity vectors, harmonic sampling

[成果目录](README.md) · [仓库首页](../README.md) · [R24 完整原稿 P2401–P2403，2026-12-01](../archive/reports/MATH_R24_inverse_word_edit_barrier_v1.md) · [R38 完整原稿 §R38.4，2026-12-03](../archive/research/line_b/R38_finite_sources_fresh_cuts.md)

**工作证明，待独立复核。** 两个下界都允许插入、删除和替换。真正起作用的约束是，无论插删把两个读取位置错开多远，后继的共同片段仍会强迫当前位置满足整除关系。

## 1　两种路径与两种字母表

对正整数用快捷映射 $T$，偶数除以 2，奇数取 $(3x+1)/2$。对正奇数用

$$
e(x)=\nu_2(3x+1),\qquad S(x)=(3x+1)/2^{e(x)}.
$$

$e(x)$ 是这一次从奇数到下一奇数共除以 2 的次数。令 $P(v)=\{n:\exists k\ge0,\ T^kn=v\}$。若起点和目标都为奇数，可等价地用 $S$ 检查命中。

- **R24 反读。** 从固定奇目标 $v=b_0$ 沿真实首次命中路径往回读。第 $j$ 个字母是正整数 $r_j=e(b_j)$，满足 $b_j=(2^{r_j}b_{j-1}-1)/3$。合法要求每一步都得到正奇数。
- **R38 正读。** 从两个整数各自正向走 $T$ 到首次共有节点。每一步只写出发点的奇偶性，末端节点本身不写。

标准编辑距离是使两词相同所需的最少单字插入、删除、替换次数。第 4 节还会用到按字母数值收费的另一种代价。

## 2　固定两根的反读定理

固定两个正奇数 $v,w$ 且 $P(v)\cap P(w)=\varnothing$。设 $X\to\infty$，$H=\ln X$。在 $[X,X^\alpha)$ 的奇数上取概率

$$
W_X(n)=\frac{1/n}{\sum_{X\le m<X^\alpha,\ m\ {\rm odd}}1/m}.
$$

这里 $\alpha>1$ 固定且充分接近 1，满足 R08、R09、R12 的共同窗口条件，包括 $\alpha^4<101/100$ 与下文首达传输允许的参数范围。记 $A_v=P(v)\cap\operatorname{supp}W_X$，$A_w$ 类同。

**L075，P2401–P2402。** 存在常数 $c,c'>0$ 和子集 $G_v\subseteq A_v,\ G_w\subseteq A_w$，使

$$
W_X(A_v\setminus G_v)+W_X(A_w\setminus G_w)=o(1).
$$

对充分大的 $X$，两侧保留路径都有至少 $L=\lfloor cH\rfloor$ 个逆奇步。对**每一对** $n\in G_v,\ m\in G_w$，对应逆词前 $L$ 项的标准编辑距离至少为 $c'\ln\ln X$。

删去的是整个窗口中的小质量，未先除以命中给定目标的概率。因此若某一根本来就很少被命中，结论可能没有可比较的样本。要解释成两侧各自的内部例外比例趋零，还需各侧窗口质量有正下界。原稿对两根均与 3 互素的情形另用 V005 和 L056。编辑下界的推导不依赖这个正性结论。

## 3　证明的两步

### 先控制反读高度

P2401 的作用是同时保证路径足够长，并在删去上述例外后给出

$$
\ln b_j\le C(j+\sqrt H),\qquad 0\le j\le L .
$$

另一根同理。以下说明怎样从首达估计得到这条界。

取 $l_0=\exp(\sqrt H)$、$l_i=l_0^{\alpha^i}$，取最大 $I$ 使 $l_I\le X^{1/(2\alpha)}$。令 $Q_h$ 为从原起点首次到达的不超过 $h$ 的奇数。对 $h=l_i,\ l=l_{i-1}$，在靠近门槛的窗口上，[R12 P1201 式 (5) 后的奇步编号](../archive/reports/MATH_R12_sharp_clock_snapshot_v1.md) 给出

$$
J_i=\frac{\ln(h/l)}{\ln(4/3)}+O(1+\varepsilon\ln l)
$$

个奇步。因 $\ln(h/l)=(\alpha-1)\ln l$，固定足够小的 $\varepsilon$ 后有 $J_i\ge c_1\ln l$。从 $Q_h$ 到 $Q_l$ 的后程完全由 $Q_h$ 决定。[R08 P0802](../archive/reports/MATH_R08_first_passage_tail_v1.md) 因而可把该事件从近窗传回 $W_X$，无需传输 $Q_h$ 之前的路径。[R09 L023、P0902](../archive/reports/MATH_R09_return_and_clock_v1.md) 又控制这段最高值不超过 $h^2$。各层失败概率为 $O((\ln l)^{-c_2})$，对几何增长的 $\ln l_i$ 求和仍是 $o(1)$。

最低一段先固定大 $M\ge v$，从 $Q_{l_0}$ 到 $Q_M$ 的高度同样不超过 $l_0^2$，代价为 $O((\ln M)^{-c_3})$。能继续命中 $v$ 的 $Q_M$ 只有有限个，对每个取至首次 $v$ 的有限路径。先令 $X\to\infty$，这些高度终将小于 $l_0^2$，然后令 $M\to\infty$。

最高完整层已有 $\gg H$ 个奇步，因为 $\ln l_{I-1}>H/(2\alpha^3)$。取小 $c$ 足以使逆向前 $L$ 步都落在这些受控层内。若第 $j$ 步在第 $i\ge2$ 层，往回已读过第 $i-1$ 个完整层，于是 $j\ge c_1\ln l_{i-2}$，而 $\ln b_j\le2\ln l_i=2\alpha^2\ln l_{i-2}$。底部剩余层给 $O(\sqrt H)$。这就得到高度界。

### 每次编辑后，共同片段仍不能太长

设两词已经读到 $b_i,c_j$，再往后恰有一段长度 $q$ 的共同字，字母和为 $R$。把逆映射逐步相减得到

$$
b_{i+q}-c_{j+q}=\frac{2^R}{3^q}(b_i-c_j).
$$

因左侧为整数，$3^q\mid b_i-c_j$。两根的前驱集不交，所以差不能为零。由高度界，

$$
q\le\log_3|b_i-c_j|\le C_1(\max(i,j)+\sqrt H).
$$

在任一对齐中令 $s=\max(i,j)$。读过这段再做至多一次编辑，$s$ 增加至多 $C_1(s+\sqrt H)+1$。故 $s+\sqrt H$ 每轮至多乘以某固定 $A>1$。若总编辑数为 $e$，整条对齐最多拆成 $e+1$ 轮，从而

$$
L+\sqrt H\le A^{e+1}\sqrt H,\qquad
e\ge\frac{\ln H}{2\ln A}-O(1).
$$

这一步对错位的 $i,j$ 同样有效，也解释了为何结论可以在删除例外源后对所有剩余配对同时成立。

## 4　若只控制一侧，另一侧能选任意路径吗？

**P2403 的加权版本。** 插入或删除字母 $r$ 收费 $r$，替换 $r$ 为 $s$ 收费 $|r-s|$。从 $G_v$ 任取一条路径的前 $L$ 字，改成从 $w$ 出发的任意有限合法逆词，最低总费用仍为 $\Omega(\ln\ln X)$。另一词可有不同长度，也可很不典型。

设某次对齐总费用为 $E$。任何中途位置都有 $|i-j|\le E$ 和 $|R_i-R'_j|\le E$，其中 $R_i,R'_j$ 是已读字母和。真实逆步给

$$
\ln b_i=\ln v+R_i\ln2-i\ln3-\sum_{a=1}^i\ln(1+1/(3b_a)).
$$

首次命中前没有重复状态，最后的非负修正和为 $O(\ln(i+2))$。另一侧修正和只需非负，故

$$
\ln c_j\le\ln b_i+\ln(w/v)+E\ln6+O(\ln(H+2)).
$$

$E>\sqrt H$ 时结论已成立。否则右侧仍受 $C(i+\sqrt H)$ 控制，沿用共同片段的论证，每次非零编辑至少收费 1。若换回每次替换只收 1 的标准距离，这个单侧推理不能限制一次改动极大的字母。

## 5　正向版本无需概率输入

取两个真实快捷轨段，从 $a,q$ 到同一个终点，要求各自终点以前的两列状态互不相交。设较长的奇偶词长为 $N$，两词标准编辑距离为 $e$，令

$$
A=\log_2(\max(a,q)+1),\qquad
\beta=\log_2(3/2),\qquad D=(A+1)/\beta .
$$

**R38 式 (38.9)** 给出确定性界

$$
N+D\le (1+\beta)^{e+1}D .
$$

若当前较大的读取长度为 $s$，两个未到终点的状态均不超过 $2^{A+\beta s}$，因为 $T(x)+1\le(3/2)(x+1)$。下一段 $\ell$ 个相同奇偶符号使两状态之差被 $2^\ell$ 整除。这也可从快捷仿射式得到，走完相同片段后差乘了 $3^j/2^\ell$，其中 $j$ 为片段奇次数。两状态不相同，故 $\ell\le A+\beta s$。于是每段加一次编辑后，$s+D$ 至多乘 $1+\beta$。重复即得。

该界在 $N$ 远大于起点的对数高度时才强。若两条路径在终点以前已经共享状态，非零差这一步会失效。它和 R24 的固定根、反向赋值词条件不能互换。

## 6　怎样核对，哪些问题仍未解决

可从 $v=7,w=29$ 手算。两者的奇后继均为 $11$，其后为 $17,13,5,1$，所以两根互不可达，也不可能有共同前驱。从 $29$ 用指数 1 反推得到 $19$，再把 $7$ 与 $19$ 各用指数 2 反推，得到 $9$ 与 $25$。这是一处错位匹配，$7-19=-12$ 可被 3 整除，且 $9-25=4(-12)/3$。

在仓库根目录运行

```text
python check.py r24
```

[本版复核脚本](../checks/r24.py) 从 1 至 1023 的正奇数出发，按前 1 至 7 步的相同指数分组。每对起点 $a,b$ 经 $q$ 步到达 $x,y$ 后，核对 $(y-x)2^R=(b-a)3^q$ 及 $\nu_3(y-x)=q+\nu_3(b-a)$。这正是第 3 节共同片段的正向写法。[预期输出](../expected/r24.txt) 中，共同长度为 7 的配对有 13 个。

[R24 原稿末尾第一段 JavaScript](../archive/reports/MATH_R24_inverse_word_edit_barrier_v1.md) 另从 7、29 出发反向枚举字母不超过 8、深度为 5 的路径。原记录为两侧各 136、224 条，检查 92,376 个起始位置配对上的非空匹配段，最长为 3。第二段程序另查改边模型。有限枚举不验证窗口例外概率或渐近距离。R38 的 (38.9) 可直接按第 5 节逐行核算。

跨窗口首达传输使用 [GGM v2 命题 3.5](https://arxiv.org/html/2111.06170v2#S3.SS1)。相邻研究包括 [逆词路径计数 #10](https://rstation.ai/problems/collatz/papers/10/v3) 与 [相邻块同步 #124](https://rstation.ai/problems/collatz/papers/124/v1)。值得单独核查的是容许插删后的统一下界，以及改变费用规则后的单侧版本。整除事实、奇偶词编码和首达传输各有既有来源。

**留下的缺口。** R24 先固定目标再放大起点窗口，不能直接把目标移到一条假想逃逸轨道的越来越晚的位置。R38 限制两条既有路径之间要改多少字，未给出有多少条新的路径。要接上 [R38 (38.4)](../archive/research/line_b/R38_finite_sources_fresh_cuts.md)，还要找到足够多真正绕过早期目标、抵达晚期目标的起点，使各批已认证的起点比例之和发散。
