# R58–60　附近的很多起点能否在同一天到达

[对读目录](README.md) · [R58](../archive/research/line_b/R58_interval_energy.md) · [R59](../archive/research/line_b/R59_joint_misses.md) · [R60](../archive/research/line_b/R60_empty_blocks.md)

## R58 从两点到整段

L179 先问两个相差固定整数的输入在公平二进位模型中何时能相遇，并要求走过相同数目的奇步。失败率可由平移大小的对数量级除以时间平方根控制，比较 [Petojević–Tamura](https://arxiv.org/abs/2611.39424)。R58 §§58.4–7 还在所需范围重建 [#355 的双点输入](https://rstation.ai/problems/collatz/papers/355)。双点极限和后面的长块命中并不共享全部依赖。

## R59 如何把例外点也删掉

[R59 §§59.1–3](../archive/research/line_b/R59_joint_misses.md) 先用同钟同奇次的平衡合流。奇次已相同而整数仍不同，就暂时中断偏置，完成合并后重新选两端。式 (59.5) 给出很早就合流的下界，再用首达输入把整块送到同一目标。合流容量和真正命中某个目标要分开核查。后一步采用 V005。

### 为什么撤下整块结论的独有性判断

外部稿 [L14213 式 (2)、(3)、(7) 及其求和](https://github.com/plasma-ai/collatz/blob/356812b5f350b4c518d42897b2b8d17495ff7754/wiki/theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index.md#L124-L193) 改变了对 [R59 §§59.1–3](../archive/research/line_b/R59_joint_misses.md) 的判断。这里先记录外部表述如何覆盖整块命中结论，保留项目自己的合流证明供比较。

设层号为 $K$、对齐块长为 $2^u$，取 $c=1,\ X=2^K,\ d=e=0,\ L=1$。在式 (2) 中只用 $i=0$，可同时覆盖每个中心所在的整块。式 (7) 求和给出至少常数倍 $X\exp(-Cu^2/K)$ 个中心，常数可依赖固定目标。每块最多含 $2^u$ 个中心，故得到相应的块比例。式 (3) 给出的首达时间至多 $(2/(2-\log_2 3))K+O(1)<5K$，其中目标固定。长度为 1 的块可用 $u=1$ 的估计。

对任意前驱密度为正的固定目标 $a$，必有 $3\nmid a$，因为三的倍数只有加倍前驱。可取固定且足够大的 $j$，使 $z=(2^j a-1)/3>a$ 为奇数且 $3\nmid z$，这是因为 2 的幂遍历模 9 的单位。先对 $z$ 用上述结果，所有起点在首次到达 $z$ 前都在 $z$ 以上，之后再走固定 $j$ 步首次到达 $a$。这保留了同日首达和 $5K$ 的界。以上是从他人工作稿推导的覆盖关系，未独立核验其全部引理。

## R60 只在最后一次去掉条件

L203 同时研究普通抽样块和对齐块的最慢收缩及奇次极差。[式 (60.8)](../archive/research/line_b/R60_empty_blocks.md) 先在慢事件上停一次，让选中的真实源与固定参照合流，再沿真正合并的路径倒推，得到末端满足低成本逆词条件的事件。只在上界这一边撤掉条件，用参照分布做积分。顺序很重要，慢事件本身会偏置所选的源。

[#383 定理 3](https://rstation.ai/problems/collatz/papers/383) 列有两个可选前提。结合 [Plasma AI 的目标逆词论证](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/p04_backward_tree/prescribed_histories.tex)，另一前提可能已够用。这部分是跨文献推断，尚需逐项对齐。先保留一次停止和对齐块证法，不断言极限首创。

运行 `python check.py r59 r60` 可核对 [联合未命中例子](../archive/runs/R59_joint.md) 和 [空块例子](../archive/runs/R60_empty.md)。
