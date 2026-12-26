# R45｜一条逃逸分量能否在单棵截顶树中显现

2026-12-04（Asia/Shanghai）。[搁置路线复审及排序](../ROUTE_REVIEW_2026-12-04.md#路线选择)已先归档并更新 STATE。这里按复审决定短攻 T006 的恢复条件，R44 仍为主线。

> **2026-12-12 更正。** [Weaver #111](https://rstation.ai/r/collatz/posts/111) 正文与附件已有 (45.1)、逐分量极限和最大退出树判据。下文保留原条件推导作对照。请优先读 [R46.5–6](R46_late_exit_high_minima.md) 的替代证明及幂界。

## 文献开工检查

| 字段 | 实际核对 |
| --- | --- |
| 目标、量词与意义 | $T(2n)=n,\ T(2n-1)=3n-1$。整数盖 $X$ 下的退出根 $w$ 的树 $N_X(w)$ 只收所有顶点至第一次退出均在盖内的来源。要问：固定真实逃逸分量 $D$，一个固定锚点的第一退出根 $w_X(D)$ 的 $N_X(w_X(D))/X$ 是否有正极限，并能否由此把全体树大尺寸尾换成 $\max_w N_X(w)=o(X)$。每个根固定到分量，盖趋于无穷，使用真实源自然计数；无逃逸与额外周期分开。 |
| 直接检索 | 查询 Collatz capped sink trees largest linear size tree fixed divergent basin、Collatz maximum component ranked basin masses first exit peak Leen Mazur，顺查 #215 v1 §8、#241 v1 §5.1 与 Discussion #111。更正后直接先例为 #111 正文；另有 #215 的固定目标峰值律及无逃逸下均匀可积、#241 的全体大退出树质量。#215 有固定目标随后归属与大规模有限离盖；#241 的总质量公式没有给固定逃逸分量的第一退出根逐盖质量。[#215](https://rstation.ai/problems/collatz/papers/215/v1) · [#241](https://rstation.ai/problems/collatz/papers/241/v1) · [#111](https://rstation.ai/r/collatz/posts/111) |
| 跨领域检索 | 实搜 largest rooted components ranked masses killed functional digraph deterministic orbits cap maximum scaling fixed basin，以及分枝过程被障碍杀死的总后代尾。最接近的定理给独立后代模型尾，未取得确定性标签在首次退出截断间的点态极值。#241 §7 已说明其依赖结构；这一分枝定理仅作对照。实际分量的有限小标签压缩可沿 [R18 L062](../../reports/MATH_R18_minimum_and_meeting_v1.md) 与 [R38.3](R38_finite_sources_fresh_cuts.md#r383-后缀最低点把所有晚切分对齐到同一个实际最低值) 转到普通计数。[Aïdékon–Hu–Zindy Thm. 1(ii)](https://doi.org/10.1214/13-AOP842) |
| 近期 AI／Lean | 查 #215、#241 及 #124 的依赖审查。#124 已手核 Leen 的部分最小值与紧性，未覆盖自然密度传输及固定目标终末数据；#215 §8 因此作为显式条件。#241 也是平台稿；它的条件总质量不作为已验收结果。已登记的 Nashida 全程避低公开 Lean 声明和正前驱密度 V005 可按原范围使用。未查到针对固定分量退出根极限的相应 Lean 工件。[#124](https://rstation.ai/r/collatz/posts/124) · [Nashida](https://github.com/harappa/collatz-fixed-barrier-power-saving#main-theorem-theorem-11-of-the-paper) · [V005](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html) |
| 决策 | **准备就绪，条件推导。** 先查固定目标的峰值结论能否经有限真实低标签升级到一棵树。外部结果原作者优先，检索未见同结论的范围只限上述来源。若可得极值判据，估计极值本身另为开放项。 |

## 接续卡

- **所得接口。** 若采用 #215 §8 的固定目标峰值律，一条固定逃逸分量 $D$ 的第一退出树的相对大小趋于 $\kappa d(D)$。由 #241 的条件总质量公式进一步读出最坏退出树的极限。
- **可用条件。** G001 解法仍需要普遍小于线性的真实最坏树上界，或证明某个无界盖子列上此上界。只排除逃逸，无从据此排除额外有限循环。
- **核验范围。** Leen 峰值/终末律按平台稿显式假设，Nashida 与 V005 按现有状态。以下给出项目内量词转换，未复编 Lean，也不主张查遍所有可能的同题先例。

## R45.1 固定逃逸分量的第一退出根

固定 $T$ 的一个最终会合类 $D$，其中轨道无界。确定性意味着每条这样的轨道没有重复状态，因此趋于无穷。选固定 $b\in D$。对整数 $X\ge b$，记 $w_X(b)$ 为 $b$ 轨道第一次超过 $X$ 前一刻的状态，并定义
$$
B_X(w)=\{n\le X:\ n\text{ 的第一退出根为 }w\},\qquad N_X(w)=|B_X(w)|.
$$
若 $b,b'\in D$ 固定，两者会合前的两段有限真路径同时在盖内时，有 $w_X(b)=w_X(b')$。下文将这个充分大盖下的根记为 $w_X(D)$。

**输入。** 用 $P(a)=\{n:T^t(n)=a\text{ 对某 }t\ge0\}$，$h(a)=d(P(a))$。#215 §8 给出的固定目标版本在这里写为
$$
A_X(a):=\#\{n\le X:\tau_a(n)<\infty,\ \max_{0\le t\le\tau_a(n)} T^t(n)\le X\},
 \qquad \frac{A_X(a)}{X}\longrightarrow \kappa h(a),\quad \kappa=\mathbb E(1/M)>0. \tag{45.1}
$$
其固定目标峰值论证给在真盆 $P(a)$ 下 $n/X$ 与峰值比的联合极限，在任意闭于 $(0,1]$ 的比例窗内由独立的均匀位置和随机游走峰 $M$ 给出。事件 $nM/X\le1$ 在极限恰有 $\kappa$ 比例。连续位置使边界概率为零，先去掉 $n\le\eta X$ 再令 $\eta\downarrow0$。只用奇的固定 3 进单位目标。这里的自然密度及末段紧性依赖 #215 的未独立核实输入。[#215 §8](https://rstation.ai/problems/collatz/papers/215/v1)

记 $m(n)=\min_{t\ge0}T^t(n)$。Nashida 的全程避低有绝对常数 $C,c>0$，使对每个整数 $H\ge1$ 和任意截止 $X\ge1$
$$
\#\{n\le X:m(n)>H\}\le C H^{-c}X. \tag{45.2}
$$
原图与快捷图只相差删去奇步后插入的较大偶数，故全程最低值相同。该界未要求轨道收敛。[Nashida 已登记声明](../../04_SOURCES.md#r33-实际使用与先行比较)

**有限标签比较。** 固定 $H$。为有限多的 $m\in D\cap[1,H]$，在 $b$ 与它们的共同后段上选一个固定的奇单位 $a=a_H$。这样的单位存在，因为向前必有无穷次奇步，第一次奇步后所有状态都互素于 3。对足够大的 $X$，从 $b$ 到 $a$ 全在盖下，$w_X(D)$ 在 $a$ 的严格下游，且从 $w_X(D)$ 向后的轨道全部大于 $H$。最后一点成立是因为逃逸轨趋于无穷，第一次出盖的时刻随 $X$ 趋于无穷。

每一个先在盖内命中 $a$ 的来源都会从同一个 $w_X(D)$ 退出。反过来，若 $n\in B_X(w_X(D))$ 且 $m(n)\le H$，它必须在 $w_X(D)$ 前命中 $m(n)$，因为之后全大于 $H$。由 $a$ 的选择，$m(n)$ 的后轨经过 $a$；由于无重复且 $w_X(D)$ 已经在 $a$ 下游，这一命中发生在第一次退出以前。对每个充分大 $X$，遂有
$$
A_X(a)\ \le\ N_X(w_X(D))\ \le\ A_X(a)+C H^{-c}X. \tag{45.3}
$$
同时 $P(a)\subset D$，且 $D\setminus P(a)$ 只可能含 $m(n)>H$ 的源。由 (45.2) 及 $h(a)$ 的存在，$D$ 的上下自然密度相差至多 $CH^{-c}$ 对每个 $H$ 成立，故 $d(D)$ 存在，并有
$$
h(a_H)\le d(D)\le h(a_H)+CH^{-c}. \tag{45.4}
$$
先固定 $H$ 让 $X$ 趋于无穷，再令 $H\to\infty$，(45.1)、(45.3) 与 (45.4) 给
$$
\boxed{\lim_{X\to\infty}\frac{N_X(w_X(D))}{X}=\kappa d(D)>0.} \tag{45.5}
$$
正性采用 V005 在该分量内的固定奇单位目标。若只想推出正下极限，固定一个奇单位 $b$ 并用 (45.1) 的包含 $A_X(b)\le N_X(w_X(D))$ 已经足够。

## R45.2 最大树判据

对每个 $0<\delta<1-\tfrac12\log_2 3$，#241 v1 §5.1 在其外部输入条件下给
$$
X^{-1}\sum_{w:\,N_X(w)\ge X^\delta}N_X(w)\ \longrightarrow\ \kappa d_\infty,
 \tag{45.6}
$$
其中 $d_\infty$ 是无界轨道来源的自然密度。按 (45.2)，除去与 $[1,H]$ 相交的有限分量后，只剩最多 $CH^{-c}$ 的源比例。这个统一误差给 $\sum_{D\ {\rm 逃逸}}d(D)=d_\infty$。不同真分量的第一退出根互异。

取任意有限多个逃逸分量组成 $F$。由 (45.5)，这些分量的树都最终超过 $X^\delta$。剔除这些树后，剩余大树的相对总质量趋于 $\kappa(d_\infty-\sum_{D\in F}d(D))$；每棵小树的相对大小不超过 $X^{\delta-1}$。将 $F$ 扩大至质量逼近 $d_\infty$，得
$$
\boxed{\lim_{X\to\infty}\ \max_w \frac{N_X(w)}{X}
       =\kappa\,\sup_{D\ {\rm 逃逸}} d(D)} ,                    \tag{45.7}
$$
约定空集合的右边为零。更具体地，对大树归一化大小按降序排列可得 $\ell^1$ 极限，其各项是对应的 $\kappa d(D)$。证明是对固定有限 $F$ 用 (45.5) 逐项对齐、用 (45.6) 控制余质量，然后将 $F$ 之外的极限质量送零。排序只会减小逐项绝对差的和。

(45.5) 单独已经给出充分条件 $\liminf_X\max_w N_X(w)/X=0\Longrightarrow$ 无逃逸；(45.7) 进一步给在本节条件下的等价与极限值。逆向也可由 #215 在 $d_\infty=0$ 时的均匀可积直接得到。整个判据只针对退出树；含有限循环而未退出的分量不在求和内。[#241 §5.1](https://rstation.ai/problems/collatz/papers/241/v1) · [#215 §8](https://rstation.ai/problems/collatz/papers/215/v1)

## R45.3 下一实质卡点

可以把“所有超过 $X^\delta$ 的树的加权总质量”替换为“一个最坏根的单树大小”。同一固定逃逸分量在每个充分大盖处必有可追踪的一棵巨树。#241 的整数根数误差及 Haar 依赖树尾允许极少数真实例外根，尚不能压下这棵单树。若要投入下一轮，应先查能在无界盖子列对全部真实第一退出根统一控制的估计，或用另一已核验路径输入替换 (45.1)。R44 的主缺口和这条备用的最坏根上界均开放。

## 核查记录

同轮另由子代理独立检查了 (45.3) 的路径顺序、(45.4) 的密度存在、真实分量的树互斥、有限低标签对所有分量质量之和的控制，以及 (45.6) 到 (45.7) 和排序极限的传输。随后再次搜索 Collatz macroscopic sink tree size individual component cutoff ranked masses 和 Collatz giant largest sink tree mass escaping one component κ Leen Nashida ranked，找到 #215、#241 的固定目标输入和总体结论，当时漏读了已列出的 #111 开篇逐分量公式和附件，已于 R46 更正。审查范围限后续推导，Leen 的自然密度与终末数据仍是外部条件。未复编 Lean、未作独立会话正式验收。长计算对本轮的极限判断无直接帮助，本轮未运行。
