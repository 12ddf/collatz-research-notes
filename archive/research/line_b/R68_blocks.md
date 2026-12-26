# R68 附录 B　奇步段的块限制

## 文献开工检查

2026-12-24 上海。承接 [本轮三路检索](R68_sparse_growth.md)、[R67 §67.11–12](R67_integer_trace.md)、[T007](../../tasks/T007_cycle_arithmetic.md)。对正奇输入 $x$，奇步为 $Sx=(3x+1)/2^{\nu_2(3x+1)}$，检验能否用真字中相邻块的整除与重复，将 $\#\{i<d:\nu_2(3S^i x+1)>1\}$ 的下界改进到 $\log d\log\log d$ 之上，$x\le d^N$ 且 $N$ 固定。另查能否对周期或其他受限真实段得到独立新限制。

查 Collatz consecutive runs odd growth、p-adic logarithms Baker valuation run counts。[Weaver #174](https://rstation.ai/problems/collatz/papers/174) 已有上升组及少数组集中，[#15 v2](https://rstation.ai/problems/collatz/papers/15/v2) 允许可变字典，[#192](https://rstation.ai/problems/collatz/papers/192/v1) 研究小谷增益的循环。查 linear forms in two m-adic logarithms、sparse digits Stewart 的邻域，[Bugeaud 双对数型](https://www.cambridge.org/core/journals/compositio-mathematica/article/linear-forms-in-two-madic-logarithms-and-applications-to-diophantine-problems/C29F69887B6E1FDAFA5557110BBA8433) 的量级与[稀疏数字](https://aixiv.online/pdf/2612.02954) 的底数条件须另外比较。AI 与 Lean 核对见本轮主文。准备就绪。

### 补查一　同时检验汇总不等式和真实局部窗口

查 Collatz local shadow parity word、growth sparse schedule、nonlinear factor complexity、logarithmic horizon、effective dictionary complexity sharpness。核对 [#15 v2，Theorem 9](https://rstation.ai/problems/collatz/papers/15/v2)、[#174 v1，Theorems 1–5](https://rstation.ai/problems/collatz/papers/174/v1) 与 [#173](https://rstation.ai/problems/collatz/papers/173) 的局部因子数口径。[#208](https://rstation.ai/problems/collatz/papers/208)、[#388](https://rstation.ai/problems/collatz/papers/388) 涉及二进制打分或自动识别，[#276](https://rstation.ai/problems/collatz/papers/276) 对两个真实窗口的同质量改动岛给限制。另对照 [Bugeaud–Evertse 的实数展开问题](https://arxiv.org/abs/0709.1560)，整数轨不能预设展开代表代数无理数。下面检验上述几类组数和描述长度不等式、局部大因子数、每个晚窗口都存在一段真实整数轨能否合起来排除稀疏高速增长。准备就绪。

## B.1 同一份模型，所有移位同时满足

下述为**符号模型的严格障碍**。模型中的 $X_a$ 只作形式实数状态。局部整数见证另外给出，并没有构造反例整数轨。所有数量级比较只使用不等式的形式及统一性，不声称文献中某个特定的数值常数。

设 $g=\log_2(3/2),\ \ell=\log_2 3$。可构造一份无穷赋值字 $e_i\in\{1,2\}$ 与正实数轨
$$
X_0=3,\qquad X_{i+1}=(3X_i+1)/2^{e_i},\qquad H_i=\log_2(X_i+1)
$$
使得

1. 每条尾字都不能由任何正奇整数开始实现，但
$$
k_d=\#\{i<d:e_i=2\}\sim(\log_2 d)\ln\log_2 d,\qquad
 \log_2 X_d=g d-k_d+O(1).                                        \tag{68.B1}
$$
2. 任意移位、任意长度的子段都通过下文 B.2 的上升计数及集中不等式、B.3 的任意可变周期字典检验。在所有充分晚的长度与位数成比例的快捷奇偶窗口内，因子数甚至可以达到相应长度的最大可能值。
3. 每一充分晚的长度接近 $H_i$ 的奇步窗口可由真实正奇整数轨跟踪，**整段指数完全相同**，全段状态的相对误差比任何给定的负幂还小，详见 B.4。

**构造。** 取充分大固定 $m_0$，当 $m\ge m_0$ 时，
$$
z_m=\left\lfloor2^{m/\ln m}\right\rfloor+\epsilon_m,\qquad
 \epsilon_m\in\{0,1\}.
$$
只在 $i=z_m$ 处置 $e_i=2$，其他处为 1。对 $F(u)=2^{u/\ln u}$，有 $F'(u)\sim(\ln2)F(u)/\ln u$，$F''(u)\sim(\ln2)^2 F(u)/(\ln u)^2\to\infty$。故可从 $m_0$ 起保证任意选择的相邻间距严格递增，且
$$
z_{m+1}-z_m\asymp z_m/\ln\ln z_m .
$$
每个充分晚的 $[2^n,2^{n+1})$ 都有 $\asymp\ln(n+2)$ 个位置为 2，穿过该区间的每一个相邻间距均为 $\asymp 2^n/\ln(n+2)$。这些结论一致于所有选择。反解 $m/\ln m\sim\log_2 d$ 得 (68.B1) 的计数式。实状态满足 $X_i\ge3\cdot 2^{gi-k_i}$，因此加法修正 $\sum_i\log_2(1+1/(3X_i))$ 有限，得其余一式。特别 $H_i\asymp i+1$。

枚举全体 $(a,x)$ 其中 $a\ge0$ 且 $x$ 为正奇数。依次取尚未使用且 $\lfloor F(m)\rfloor\ge a$ 的新下标 $m$，以 $i=\lfloor F(m)\rfloor$。在 $e_i=1$ 或 2 间选一个不同于 $\nu_2(3S^{i-a}x+1)$ 的值，由 $\epsilon_m$ 控制即可。其他下标任取。于是每条尾字都被排除。构造只要计算已知次数的迭代，未预设收敛。

## B.2 组数、残量和集中

任取 $[a,a+d)$ 的字，$P$ 为其中 1 的个数。把相邻 1 的极大连续串称作上升组，允许在两端截短。任选 $s$ 组标记，记未选的 1 总数为 $U$。则
$$
s\gg (\ln R)\ln\ln R,\qquad R=\frac P{H_a+U+1}
              \quad(R\ \text{充分大}).                            \tag{68.B2}
$$
全标记给出同阶的总组数下界。这与 #174 的 Theorems 1、4 在同一量词层面。

**证明。** 设 $h=a+U+1,\ Q=d/h$，则 $Q\gg R$。对所有包含于 $[\sqrt{dh},d)$ 的二进壳 $[2^n,2^{n+1})$，共有 $\gg\ln Q$ 个，均在所取区间内，且 $\ln(n+2)\gg\ln\ln Q$。每壳未标记的 1 至多 $U\le h\le 2^n/\sqrt Q$，而 2 的个数仅 $O(\ln(n+2))$。故至少半壳须靠标记组覆盖。由间距上界，需 $\gg\ln(n+2)$ 组。一组不能跨越完整的晚壳，至多计两次，合并即得。

记 $A_m$ 为前 $m$ 大上升组总长，不足取全部。对 $H_a\le P$ 时 $a=O(P)$，因间距充分大，$P\ge d/2-O(1)$。故
$$
A_m\ll \frac{m P}{\ln\ln P}\quad(P\ \text{大}).
$$
同理不加 $H_a\le P$ 条件时以 $H_a+P$ 替换右侧两处 $P$ 也成立。若 $\ell A_m>H_a+(g+\varepsilon)P$，自动有 $H_a\le P$，必有 $\ln\ln P\ll m+1$。于是所有移位合并后，含有此类 $P$ 的二进壳数不超过
$$
\exp(C(m+1)).                               \tag{68.B3}
$$
这覆盖 #174 Theorem 3 的例外壳数限制。对任意固定 $r,s$，任取 $r$ 段上升和 $s$ 个下降，前者总长 $A$ 至多 $A_r$，后者总赋值 $B\le2s$，所以 $\ell A+B=o(H_a+P)$ 一致成立，满足该文 Theorems 2、5 中开放前缀的集中限制。这里只比较一般开放段，不把周期断言套给模型。

## B.3 同时容许任意有限字典和最大局部因子数

令任意字典 $\mathcal W$ 的各字都含非 1，总代价 $B$ 是各字所有赋值之和。如 #15 v2，用任意字的无穷周期重复中的连续因子作一件，允许从任意相位开始和结束，单个非 1 也算一件，连续 1 免费。只要 $[a,a+d)$ 的字可用 $k$ 件加免费段拼接，便有
$$
d+1\le \exp\!\left(C\frac{k+1}{\ln(k+2)}\right)
                    (H_a+B+1).                                    \tag{68.B4}
$$
常数与字典、分割、起点和长度无关。这是 #15 v2 Theorem 9 相同形式的数量级条件，且从本模型可直接证明。

**证明。** 任何周期 $p$ 的字典因子如果长至少 $3p$，任取其中完整的三个连续周期。因模型只含 1、2，完整周期必含 2。于是同一个相邻 2 间距至少出现两次，矛盾。故每件长至多 $3(B+1)$。令 $h=a+B+1,\ Q=d/h$。只须处置 $Q$ 大的情形。取 B.2 同样的那些壳，所有 2 必由计费件覆盖。每件在第 $n$ 壳中至多覆盖
$1+C(B+1)\ln(n+2)/2^n$ 个 2，故至少需
$$
\gg\min(\ln(n+2),2^n/(B+1))\gg\ln\ln Q
$$
件。每件最多跨两个这样的壳，因为 $2^n/(B+1)\ge\sqrt Q$。因此 $k\gg(\ln Q)\ln\ln Q$，反解得 (68.B4)。$Q$ 有界时加大常数即可。

再把每个 1 展为单一快捷奇位 1，每个 2 展为 10。快捷字中相邻 0 的间距也严格递增。对任意固定整数 $K\ge2$，充分大 $n$ 时前 $Kn$ 个快捷位中，每个长度 $n$ 的因子都至少含两个 0，因为最大间距为 $O_K(n/\ln\ln n)=o(n)$。两个相同因子会重复第一个相邻 0 间距，因此一共有 $(K-1)n+1$ 个不同因子。把 $Kn$ 窗口的起点改在任意 $O(n)$ 处仍成立，特别包括 $n=\lfloor\log_2 X_a\rfloor$ 从第 $a$ 个奇状态开始的窗口。故 [#173 的局部复杂度检验](https://rstation.ai/problems/collatz/papers/173) 所要求的任意固定倍下界仍能满足。

## B.4 接近完整二进制位长的真实见证，以及差一个常数的粘合条件

定义 $R_i=\sum_{j<i}e_j$，取 $f(i)=(\log_2(i+2))^2$。令 $L_i$ 为满足
$$
R_{L_i}\le R_i+\log_2 X_i-f(i)
$$
的最大整数。充分晚时 $L_i>i$，置 $\delta_i=2^{1+R_{L_i}-R_i}$。则
$$
\begin{split}
 L_i-i&=\log_2 X_i-f(i)+O(\ln\ln i),\\
 \text{存在正奇整数 }w_i:\quad
 \nu_2(3S^j w_i+1)&=e_{i+j}\quad(0\le j<L_i-i),\\
 \max_{0\le j\le L_i-i}
       \frac{|S^j w_i-X_{i+j}|}{X_{i+j}}&\le 2^{-f(i)}.             \tag{68.B5}
 \end{split}
$$
这是每一充分晚日期都有见证，可同时要求任意指定的有限批日期各自成功。没有要求相邻两个起点由 $S$ 精确连接。

确实，截止处余量小于 2，$[i,L_i)\subset[i,2i)$ 对大 $i$ 成立，其中 2 的个数 $O(\ln\ln i)$，得首式。实现这段赋值的正奇数恰为模 $\delta_i$ 的一个奇剩余类。因为 $R_{L_i}-R_i$ 个快捷位及其后一个奇位指定一个完整二进制类，这由每增加一位的两个提升奇偶相反得到。取最靠近 $X_i$ 的代表，其距离至多 $\delta_i/2\le X_i2^{-f(i)}$，且为正。两段用相同仿射分支，正加法使相对误差不增。

**精度分界。** 若同一份形式轨（$e_i\in\{1,2\}$）的每一充分晚日期都能把上述距离改进到
$$
|w_i-X_i|<\delta_i/11,                    \tag{68.B6}
$$
则必有一条尾字由真实正整数轨连续实现。本模型不满足此强化条件，故有无穷多个日期在 $\delta_i/11$ 内无解。

为证，截止实数 $R_i+\log_2 X_i-f(i)$ 的日增量为
$\log_2(3+1/X_i)-(f(i+1)-f(i))$，充分晚时在 $(0,2)$ 中，因而 $0\le R_{L_{i+1}}-R_{L_i}\le3$，利用了前次截止余量小于 2 及整性。$S w_i$ 与 $w_{i+1}$ 在公共前缀上必须属于同一奇剩余类，其步长为 $\delta_i/2^{e_i}$。但
$$
\frac{|S w_i-w_{i+1}|}{\delta_i/2^{e_i}}
   <\frac{3+2^{R_{L_{i+1}}-R_{L_i}}}{11}\le1 .
$$
于是 $S w_i=w_{i+1}$ 对所有充分大的 $i$ 成立，矛盾。进一步，若 (68.B6) 在所有晚日期成立，从首个持续粘合日期 $i_0$ 起，$(w_i-X_i)2^{R_i}3^{-i}$ 就严格为常数。此量由 (68.B1) 和相对误差趋零而趋零，故每个 $w_i=X_i$。反向若从某日起形式状态均为正奇整数，则赋值被下一个奇状态强制，直接给出零误差。这里 $1/11$ 只是充分常数，未主张最优。由截止余量小于 2，有
$\delta_i/X_i>2^{-f(i)-1}$，故本模型在无穷多个日期连 $2^{-f(i)}/22$ 的相对误差都达不到，尽管 (68.B5) 在所有晚日期都成立。

**结论的边界。** 单用 (68.B2)–(68.B4) 的汇总形式、最大局部因子数和 (68.B5) 的逐窗整数见证，不能推出 $k_d/(\ln d\ln\ln d)\to\infty$。同一正式实轨还满足 $X_d=(3/2)^d2^{-\Theta((\ln d)\ln\ln d)}$。模型不能否定真实整数版的更强结论，也没有保留 #15、#174 证明中的每一个中间约束。下一步若用窗口重叠，有用的信息应能控制公共剩余类中**哪一个**代表被选中，或给出迫使代表一致的额外算术关系。

### 补查二　见证误差的分布

查 Koksma metric equidistribution、subexponential frequencies、Weyl criterion。[Weyl 判别法](https://www2.math.upenn.edu/~gressman/analysis/09-equidistribution.html) 可配合二阶矩，不能直接当作统一隔离的频率列，因窗口尾端可以随初值变动。检验同一模型的逐窗最小误差能否在正比例日期上接近半个模步长。准备就绪。

## B.5 最小误差在日期上的满分布

保持上面的同一条赋值字不动。另取形式实起点 $X_0=u\in[3,4]$ 并把 $f(i)$ 换为 $(\log_2(i+2))^3$。B.1–4 的各估计保留，所涉误差对 $u$ 一致。对充分晚的 $i$，令
$$
D_i(u)=\delta_i^{-1}\min_{w}|w-X_i|,
$$
其中 $w$ 取在 $[i,L_i)$ 完整实现所给赋值的所有正奇整数。$L_i,\delta_i$ 都按 B.4 算，允许依赖 $u$。则对几乎每个 $u$，每个 $0\le c\le1/2$ 都有
$$
\lim_{n\to\infty}\frac1n\#\{i<n:D_i(u)\le c\}=2c.                \tag{68.B7}
$$
起初有限个日期可以不计。即使只把自动给出的半个模步长误差削小一个固定比例，也会在这份模型上筛掉正比例日期。这里的几乎处处仅对形式实初值而言，不声称对 $X_0=3$ 或真实整数轨存在这样的分布。

**证明。** 写 $X_i=3^i2^{-R_i}(u+b_i)$，则 $0\le b_i=O(1)$ 一致成立，由 (68.B1) 的加法修正可知。因 $\log_2 X_i$ 在全参数区间变动小于 1，每个 $L_i$ 只有至多两段常值。各段取公共剩余类代表 $r_i$，令
$$
V_i(u)=(X_i-r_i)/\delta_i,\qquad
      \lambda_i=3^i2^{-1-R_{L_i}} .
$$
每段的 $V_i$ 为斜率 $\lambda_i$ 的仿射函数，$D_i=\|V_i\|_{\mathbb R/\mathbb Z}$。由截止余量小于 2 得 $\log_2\lambda_i=f(i)+O(1)$，常数一致。对每个固定非零整数 $h$ 和充分大的 $j$，若 $j-i\ge Cj/(\ln j)^2$，则 $f(j)-f(i)$ 足够大，所有段上 $\lambda_j\ge2\lambda_i$。把参数区间拆到两个函数都仿射，至多三段，直接积分有
$$
\left|\int_3^4\exp(2\pi\mathrm i h(V_j-V_i))\,du\right|
                    \ll_h2^{-f(j)} .
$$
其余对用 1。故 $n^{-1}\sum_{i<n}\exp(2\pi\mathrm i hV_i)$ 的二阶矩为 $O_h((\ln n)^{-2})$。沿 $n_m=\lfloor\exp(m^{2/3})\rfloor$ 可和，且 $n_{m+1}/n_m\to1$。由二阶矩可和及各项有界，得几乎处处所有整数 $h\ne0$ 的平均均趋零。应用 Weyl 判别法即得所述结论。
