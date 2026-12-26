# Collatz R43｜固定正质量轨道的旁支增量

2026-12-04（Asia/Shanghai）。项目发起人授权恢复数学研究。沿 [R23 N2302](R23_high_mass_sibling_branches.md#n2302-只在除一次-2-的高质量点上证明旁支下界便足够)，主攻同一条真实轨道的旁支质量。

## 文献开工检查

| 字段 | 实际核对 |
| --- | --- |
| 攻关目标与影响 | $S(x)=(3x+1)/2^{\nu_2(3x+1)}$，$P(a)$ 是实际命中 $a$ 的正整数源，$d(a)$ 为其对数密度。固定 $\varepsilon>0$，设同一条假想逃逸奇单位轨道 $a_j$ 的 $d(a_j)\ge\varepsilon$。想从正下比例的 $r_j=\nu_2(3a_j+1)=1$ 位置迫使不交新质量 $d(a_{j+1})-d(a_j)$ 累到发散。优先检查真实高质量来源能否经整数同余、仿射比较或可控的路径搬运，进入 $4a_j+1,16a_j+5$ 的实际盆地。只要求同一指定轨，允许筛掉调和权有限的时刻。 |
| 直接检索 | 查询 Collatz predecessor density first odd doubling sibling mass same forward trajectory lower fixed epsilon、Collatz predecessor d(a) positive fixed density smallest labels inverse kernel incoming sibling divergent、Collatz adjacent coalescence Said Duran original。#200 v2 已明确记有 Weaver 的 $d(s(x))\gtrsim d(x)/\log x$ 原始思路，且给弱情形反例；#202 v1 Cor. 2 排除任意固定幂的 $xd(x)$ 门槛，§7 把 $d(x)\ge\varepsilon$ 缩到有限多条实际前轨并明确留下沿同一轨的增量问题。#179 v1 给相隔 4 的实际首次会合和保护前缀，量词是构造的源族、共享固定目标，不是把指定高质量根的盆地送进它的指定旁支。Petojević–Tamura §11 的有限平移 coalescence 描述的是同尾，若两个源预先会合则不能分进互斥的两个首次旁支。[#200 v2](https://rstation.ai/problems/collatz/papers/200) · [#202 v1](https://rstation.ai/problems/collatz/papers/202/v1) · [#179 v1](https://rstation.ai/problems/collatz/papers/179/v1) · [coalescence 主稿](https://arxiv.org/html/2611.39424v1#S11) |
| 跨领域检索 | 去题名查询 atomic boundary harmonic measure tree conditional probability off ray Borel Cantelli flow atom uniform irreducibility tree ray nonhomogeneous、finite mass distribution nested partitions diffuse atoms inverse transition summable tree probability Lyons Peres effective resistance conductance bottleneck。Lyons–Peres 第 16 章把树边界质量写为流及沿射线的条件转移；随机树的调和测度非原子／维数论要求特定随机树和流；它们缺少将实际整数前驱密度识别成那种带统一非退化的流的步骤。若要用条件小化，仍须验证真实同依赖路径、保护旧分支和加权来源条件。可复用的是条件概率乘积的组织方式。[树上流与条件律](https://www.stat.berkeley.edu/~aldous/206-SNET/Papers/lyons_peres.pdf) · [偏随机游走边界定理](https://arxiv.org/abs/1707.01811) · [前轮跨领域定向对照](../LITERATURE_FRONTIER_2026-12-03.md#跨领域检索) |
| 近期 AI／Lean | 查询 AI Lean Collatz December 2026 high mass predecessor set branch increment first doubling Collatz December 4 rStation、site:rstation.ai first doubling fixed density、site:rstation.ai December Collatz sibling mass。12 月 2 日 Lean Assurance Lab #275 v1 比较到 1 的截时认证在二进源树邻层的流失；在超中央时钟下任一反例迫使累计增长至少为迭代对数，目标仍不同。#166 v1 的 missing-sibling 指有限深度模 $3^j$ 原子及纤维，#269 v2 提升总体 Syracuse 平均混合，两者无实际沿轨增量接口。继续采用 Mazur V005 和 Valbuena 已核验第 6、22 项的精确正密度与倒数下界；未定位到覆盖本目标的公开 Lean 声明。[#275](https://rstation.ai/problems/collatz/papers/275/v1) · [#166](https://rstation.ai/problems/collatz/papers/166) · [#269 的下游审查](https://rstation.ai/r/collatz/posts/149) · [Mazur 核验](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) · [Valbuena 逐项 Lean 对照](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/basin-lean-claims.md) |
| 决策与开工状态 | **准备就绪。** 不重推小祖先有限前轨缩减、弱质量反例、同词三进阻塞、已知固定根下界或平均混合。最小余缺是固定正质量在实际主轨上会不会强迫绕过旧盆地的新增来源。以真实主轨和实际前驱为验收对象。平台预印本依证据标为对照，据已接受外部输入及工作区已有结论开展。更早全景与证据等级沿用 [12 月 3 日检索档](../LITERATURE_FRONTIER_2026-12-03.md)。 |

## 定向刷新：仿射源搬运与真实旁支标签

- 当轮查询 Collatz growing nearest shifted starts block synchronization different basins affine surgery mass transfers、Collatz first hit time law two affine rays Duran proposition 2.2、Collatz predecessor basin finite affine branch linear slope first-hit protection。Valbuena 的 ct-basin-adjacent-variation 已用 Duran 的 Lean 桥接证明相邻固定盆地指标的 $o(X)$ 变差，不重推该结论。11 月 #124 Theorems 1、7 处理增长源块一致融合及短前缀选择。12 月 3 日 #287 已有固定差的存在柱和最短合流钟，新一步是考察**同一源参数的整个有限仿射族**逐点保留哪一条真旁支，以及任意选择器能否从异常中取得固定质量。只用 Duran 的已核验定性限作为无条件输入，#124 的速率另列条件工具。[Valbuena 公开原证](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/tao-basin-densities.tex#L1622-L1668) · [#124](https://rstation.ai/problems/collatz/papers/124/v1) · [12 月 #287](https://rstation.ai/problems/collatz/papers/287)
- 开工检查并行补查。去题名查 unimodular directed functional graph finite ancestor mass infinite succession、predictable Hellinger process discrete time、Markov chains on trees almost lower upper directed cases。Baccelli–Khezeli Theorem 1.12 的 Green 判别要求有平衡权的 unimodular 随机根及其特定选边机制。Fredes–Marckert 的不变测度思路需要不可约树核。Kabanov–Liptser–Shiryaev Theorem 1 可在同一递增过滤上比较局部绝对连续路径律，但需要实际条件损失，不能自动比较各移动根。Sultanow 11 月 30 日 v4 的 Proposition 7 是另一个固定根守恒先例，Claude 和 ChatGPT 参与，Lean 仅覆盖有限部分。[合流林原稿](https://arxiv.org/html/2603.19717v3) · [树链原刊](https://doi.org/10.1214/26-EJP1475) · [Hellinger 原刊](https://doi.org/10.1070/SM1977v033n02ABEH002421) · [Sultanow v4](https://www.preprints.org/manuscript/202610.2552)
- 刷新后继续。这里要保留的是实际首达旁支标签，量词包括选择器可读完整轨道以及书写时选定的有限仿射族。已有共同尾结论先采用，再检查它是否对这种质量搬运形成直接障碍。

## R43.1 同一仿射源族的大质量搬运障碍

固定有限族 $f_i(n)=A_i n+B_i$，其中 $A_i$ 为正整数，$B_i$ 为整数。设每个 $A_i$ 去掉 2、3 的因子后都等于同一个整数 $R$，写成 $A_i=2^{s_i}3^{r_i}R$。仍用快捷步 $T$。对正整数起点 $z$，将全程快捷轨按时间顺序投影到 $[1,Y]$，所得实际访问序列记作 $V_Y(z)$，保留重复访问；无访问则为空。

令 $E_H$ 为从 $q,q+1$ 同走 $H$ 个快捷步之后数值及奇出发次数都相同的 $q$ 集合，$p_H=2^{-H}|E_H\bmod 2^H|$。直接调用 Said Duran 的已核验合流输入 $p_H\to1$，精确接口是 Valbuena 所列 MartasGao.martas 和快捷有限余数桥接。[定理原始工件](https://doi.org/10.5281/zenodo.23003500) · [可访问的精确量词与来源](https://raw.githubusercontent.com/x1xhlol/collatz-two-coordinate-obstruction/main/paper/tao-basin-densities.tex#L1622-L1668)

**有限截止。** 对整数 $X,Y,H\ge1$，排除 $f_i(n)$ 不全为正的固定初段后，在 $1\le n\le X$ 中所有 $V_Y(f_i(n))$ 同时等于 $V_Y(Rn)$ 的例外比例至多
$$
C_{\{f_i\}}\left(1-p_H+\frac{2^H(Y+1)}{X}\right). \tag{43.1}
$$
因此对任何 $Y=Y(X)=o(X)$，该比例为 $o(1)$。在共同好集上，可以根据源或其整个未来任意选择 $i$，原结论照用。这里要控制的是被搬运源的总比例，选择器无须只读前几个二进位。

**证明。** 写 $h(m)=3m+2=T(2m+1)$，并用 $T(2m)=m$。若 $2m\in E_H$，则 $T^{H-1}(m)=T^{H-1}(h(m))$。令 $u_j=h^j(Rn)=3^j Rn+3^j-1$。检查有限组 $2u_j(n)\in E_H$，对所有需要的 $r_i$ 得
$$
T^{H-1}(u_{r_i}(n))=T^{H-1}(Rn).
$$
再设 $g_i(n)=2^{s_i}u_{r_i}(n)$，故 $f_i-g_i$ 为固定整数。检查 $g_i(n)$ 与 $f_i(n)$ 之间固定多个相邻点的低端都在 $E_H$，即得 $T^H(f_i(n))=T^H(g_i(n))$。向前补 $s_i$ 步并用 $T^{s_i}(2^{s_i}u)=u$，便有
$$
T^{H+s_i}(f_i(n))=T^H(u_{r_i}(n))=T^H(Rn).
$$
对每个需要检查的 $A n+B\bmod2^H$，一个坏余数至多有 $2^{v_2(A)}$ 个源余数。数完整源周期并保留最后不完整周期的误差 $2^H$，有限并集的坏点数至多 $C_{\{f_i\}}\bigl(X(1-p_H)+2^H\bigr)$。

对 $n> C_{\{f_i\}}2^H(Y+1)$，由 $T^k(z)\ge z/2^k$，每支在所用会合钟以前始终严格大于 $Y$。会合以后的全部访问逐项一致，完成 (43.1)。取 $H=\lfloor\tfrac12\log_2(X/(Y+1))\rfloor$ 即得移动截止结论。在 $Y$ 固定时，也可先取源极限再取 $H\to\infty$。

在同一好集上还能保留相对时钟。每次比较 $2m,2m+1$ 时去掉第一步，$m$ 臂多一次奇出发。故 $f_i$ 的低层访问相对 $Rn$ 晚 $s_i$ 个快捷步、少 $r_i$ 次奇出发。低层奇目标在通常时钟的偏移为 $s_i-r_i$。这里的奇目标避免把快捷步略去的中间偶点误当成同一访问记录。

**接入 R23。** 设参考源 $x$ 可命中 $a_j$，要送它到 $P(a_{j+1})\setminus P(a_j)$。同一个固定比率为 $2^u3^v$（$u,v$ 可为负）的有理仿射式，在其取正整数值的整数源同余类上，可写成参数 $n$ 的两个整数仿射式，两个斜率的去 2、3 因子部分相同。固定有限个这样的规则，不管如何按实际轨道选，在普通计数下最多送出 $o(X)$ 个属于该前驱差集的源，取 $Y\ge\max(a_j,a_{j+1})$ 即知。固定 $j$ 的普通零密度亦给调和零密度。若有限规则族随 $j$ 变，先固定 $j$ 后取源极限，零调和密度的结论仍成立。移动 $j=j(X)$ 时，(43.1) 的一致结论要求固定族，或对规则规模另付显式常数。整条 $d(a_j)\ge\varepsilon$ 的来源即使已给出，有限这类改源也不能重配出要求的非零旁支比例。这也覆盖先从有限真实短词走到中间状态、按固定仿射式换端点、再从有限合法短词倒读为新源的搬运。其源公式是三个仿射式的复合。若编辑在深度无界的实际前缀之后，就不能以同一固定规则族估计。若要以 $O(X)$ 的普通源规模交付真实新事件，必须换机制。

这是 Duran–Valbuena 现成合流的旁支接口，邻近的仿射式和低位族在 Said Duran Proposition 2.2、Weaver #124 已有所用。这里记录没有在原件定位到的用途为成族、可按全轨选择的真旁支排除，不作原创优先权判断。应用也不要求 $d(a_j)>0$，因此是方法禁区，未给真旁支质量下界。

## R43.2 可扩张的规则族及适用边缘

以下扩大版以 Weaver #124 的平台预印本为条件输入，保留两条明确引用。取普通源壳 $X\le x<2X$。对有限组 $r\ge0$，各给整数偏移区间 $C_r=[c_r,c_r+D_r-1]$，$D_r\ge1$。它们可以随 $X$ 变化。要求对所有这些源和偏移，$3^rx+c\ge X/2$。允许每个 $x$ 阅读全轨后任选 $r,c\in C_r,s\ge0$，输出 $2^s(3^rx+c)$。若 $Y<X/2^{t+1}$，则它在 $[1,Y]$ 的访问序列与 $x$ 不同的源比例至多
$$
\frac{2^t}{X}
 +\frac{C}{\sqrt{t+1}}
  \sum_{r}\left[(1+\log D_r)^4+
     \sqrt{1+r^2+\log(2+|c_r|/3^r)}\right]. \tag{43.2}
$$
具体是 #124 Lemma 2 式 (5) 先把 $x$ 和 $3^r x+c_r$ 作为初始奇计数差 $r$ 的仿射对耦合；Theorem 1 将该参考点和它后续的整个 $D_r$ 元素区间同钟融合。因为 $3^r$ 为奇，参考点低 $t$ 位在 Haar 二进源上均匀。每个条件的有限好坏依靠带计数的等斜率会合，在源参数 $x\bmod 2^t$ 上决定。其坏事件并集也只数一次不完整周期，成本为 $2^t/X$。任意额外的 $s$ 次初始除二，在达到 $3^rx+c\ge X/2$ 前不可能见低层。之后两路至会合钟都高于 $Y$，从共同状态继续即得证。[#124 Theorem 1、Lemma 2](https://rstation.ai/problems/collatz/papers/124/v1)

例如固定有限个 $r$，允许 $|c|\le D$，其中 $\log D=o((\log(X/(Y+1)))^{1/8})$。若 $Y=o(X)$，取 $t=\lfloor\tfrac12\log_2(X/(Y+1))\rfloor$ 可继续把因搬运改变真实标签的源压到 $o(X)$。增长规则即使有很多偏移，只要处在这个范围并保持源尺度，仍无正比例的可搬运质量。这一速率是已知同钟定理在旧盆地标签上的应用。即使规则数和参数固定，在多项式源截止 $X=a_j^A$ 且取与 $a_j$ 同阶的 $Y$ 时，可得的坏比例通常只由 $O((\log a_j)^{-1/2})$ 控制，尚大于待证的 $1/\log a_j$ 尺度。固定 $j$ 后取源极限的零密度结论，与这个移动有限截止的误差要分别使用。

**另一种自适应量词。** 仍以 #124 Lemma 2 为条件，若 $r,c$ 只读取 $x\bmod 2^m$，则不必枚举选择器的全部可能输出。每个源柱先固定 $r,c$，走 $m$ 步后，当前整数锚点是该柱剩余变量的奇系数仿射式。绝对奇计数差至多 $r+m$，归一化偏移由 #124 式 (4) 至多增长到 $(3/2)^m(1+|c|/3^r)$。在 $t\ge m$ 的截止下，坏比例至多
$$
\frac{2^t}{X}
 +C\sup_{\text{源柱}}\sqrt{\frac{1+(r+m)^2+m+\log(2+|c|/3^r)}{1+t-m}}.
$$
各柱上的未会合率由其余 Haar 位给出，合并后仍只是一个模 $2^t$ 的坏余数集。取 $Y<X/2^{t+1}$，且继续要求选中的未偶提升值至少为 $X/2$。若 $r,m=o(\sqrt t)$、归一化偏移的对数为 $o(t)$，便再得 $o(X)$。因此在这个量词下，即使按短前缀自适应选择、规则数很多，也保不住由旧盆地移出的正比例质量。[#124 式 (4)–(5)、Theorem 7 的短前缀先例](https://rstation.ai/problems/collatz/papers/124/v1)

**有不同素因子的两斜率。** 若 $F(n)=A n+B$ 和 $G(n)=A'n+B'$ 的去 2、3 因子部分不同，快捷钟都至多 $H$ 的实际会合，在任意整数截窗总至多 $O((H+1)2^H)$ 个参数 $n$。对一对钟 $u,v$ 固定模 $2^{\max(u,v)}$ 的参数类，两条实际状态是参数的仿射式，斜率分别为 $A3^a/2^u,A'3^b/2^v$，故永不相等。相等的状态仅可能来自同一个孤立参数。将至多 $2^m$ 个参数类按 $m=\max(u,v)$ 相加，每个 $m$ 有 $2m+1$ 对钟。这个有限截止加总采用外部 #204 Proposition 1 已有的逐柱斜率判别机制。它禁止在这段短钟内解释大量会合，留下长钟以后如何遇到指定旁支的问题。[#204 Proposition 1](https://rstation.ai/problems/collatz/papers/204/v1)

## R43 接续

- 现在有一个全质量尺度的淘汰条件。凡主张从已知高质量源出发，以固定有限、只含 2 和 3 的相对仿射伸缩产生新旁支，须先解释怎样逃过 (43.1)。特定增长菜单还受 (43.2) 的条件界。
- 这里仅证明了一个方法障碍，未对固定正质量根的真正新增旁支取得不可求和下界。仍有价值的是**保留不同真实低标签与最后合流的联合分布**，例如 R35–R36 的反向首出窗；固定仿射参考的共同尾会把想要区分的标签一并抹去。
- 下一轮若继续相同目标，优先问是否可直接利用高质量条件限制真实低标签到反向首出窗的联合形态。需先写清真正 $d(b)\ge\varepsilon$ 的条件与旧盆地排除是否同时进入估计。一条待证的成对接口是第一臂先到 $a_j$，第二臂与它的首次实际相遇在 $a_{j+1}$ 或指定的更晚块，并控制第二臂的源重数。#179 已有异步前缀保护的真会合构造，其指定固定目标位于共同尾；不供应上述先访旧点的次序。[#179](https://rstation.ai/problems/collatz/papers/179/v1)避免以更大的有限规则库重试相同机制。未作本地 Lean 重构，R43.1 有同轮独立推导者复核，R43.2 的速率仍沿用公开平台输入。

- 实际核对。用内存整数脚本测试四组斜率及截距、三个快捷时窗的 13,200 个候选。其中 183 个通过所需的成组相邻合流前件，均满足会合值及奇计数偏移。此检查只核对公式和时钟。另校验 7 份 Markdown 的 113 处本地链接。
