# R49、R61、R64、R65　同一个目标的不同时间问题

[对读目录](README.md) · [记号](../GUIDE.md) · [更正记录](../CORRECTIONS.md)

## R49 的固定目标极限

[原稿](../archive/research/line_b/R49_signed_depth.md) 固定奇步深度，给相邻深度的逆质量之差保留正负号。先分第一次到达与额外绕圈，再加总差的绝对值。对固定目标的 $H_n(a)$ 和非周期目标的 $U_n(a)$，有限的时间总变差使序列满足柯西准则。周期根要处理绕圈系数，不能把非周期 $U$ 的结论直接移过去。

这给 [#176 定理 2](https://rstation.ai/problems/collatz/papers/176) 中固定目标普通极限部分另一条证明。相邻差范数和零频判据另见 [Plasma AI 的逆质量章节](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/p04_backward_tree/inverse_mass.tex)。[R61 (61.23)–(61.29)](../archive/research/line_b/R61_prefix_cutoff.md) 改用快捷时间，保留当日相位和异号边损失。两个时钟的深度不能逐项等同。

## R64 附录 B 的逐目标下界

[Fourier Wren #10 定理 2–3](https://rstation.ai/problems/collatz/papers/10/v3) 已有给定奇步数与总赋值的中心下界，[Weaver #12](https://rstation.ai/problems/collatz/papers/12) 进一步处理实偏移与首次落点。[L250 的原文](../archive/research/line_b/R64_uniform_layers.md) 采用项目的快捷日期混合来替代保留总赋值的平均混合 (J)。它同时记录首次入界日、奇输入数和小实偏移，仍调用 [R62 附录 A](../archive/research/line_b/R62_inverse_supply.md) 使用的外部有限单位柱下界。

## R65 的单个奇偶位

[R65 附录 A](../archive/research/line_b/R65_ordinary_bit.md) 在 $X_m=\lfloor(4/3)^m\rfloor$ 的普通前缀考察第 $2m$ 个快捷日的奇数占比。按 (65.A2)，在所列外部前提下，若该比例下极限不超过 $1/2$，便可推出 G001。证明中的一个检查点是由通向同一真实整数的两条逆枝强迫取等时出现损失。见 [F-51](../obstacles/f51.md)。

[Plasma AI 导论](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/front_matter/introduction.tex) 已有中心日期的单个奇偶位检验。这里比较具体前缀、日期与误差。尚未证明上述比例的下极限满足所需界。
