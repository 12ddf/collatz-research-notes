# R55–56　什么时候能在到低处前遇到稀疏标记

[对读目录](README.md) · [R55](../archive/research/line_b/R55_boundary_mass.md) · [R56](../archive/research/line_b/R56_marked_sources.md) · [F-42](../obstacles/f42.md)

把正整数分到二进层 $I_j=(2^{j-1},2^j]$。记标记集在各层的占比为 $q_j$。同一句“轨道会访问稀集”，可以指第一次进入无限集合，也可以问在跌破固定低界前是否曾访问。两句话中的终止时间影响结论。

- **上界方向 L161。** 按 R56 (56.1)–(56.4)，先控制真实来源和到达日期的重数矩，再按层合并。式 (56.5)–(56.7) 在低界层号 $h$ 上给出形如 $C\exp(-c\log^2(2+h))+C\sum_{j>h}\sqrt{q_j}$ 的控制，范围与未入事件见原式。若平方根和收敛，尾和趋零。这样可重新证明 R55 (55.14)，删去 J146 作为前提。它没有验证 J146 所属原稿的其余部分。
- **构造方向 L156。** 非增预算 $d_j$ 满足 $\sum_j\sqrt{d_j}=\infty$ 时，R55 (55.15)、(55.18)–(55.20) 构造同一个符合 $q_j\le d_j$ 的标记集，使每个固定低界之前访问它的起点有自然密度一。这里的量词为“可选一个集合”，没有声称随便选都行，更没有声称每个起点都访问。

[Plasma AI 导论](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/front_matter/introduction.tex) 对首次进入无限集合也出现平方根求和分界。应先对齐事件、预算、取极限次序和例外集合。项目采用的成功词计数可与 [#195](https://rstation.ai/problems/collatz/papers/195) 比较。

运行 `python check.py r55 r56`，检查 [有限奇偶字](../archive/runs/R55_boundary.md) 与 [标记和交汇](../archive/runs/R56_marks.md)。从命中标记继续走到 1 仍需标记点自身的收敛证书。
