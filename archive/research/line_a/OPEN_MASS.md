# 真实剩余质量：总入口

历史入口。真实剩余质量的当前路线见[逃逸分量质量](ESCAPE_COMPONENT_MASS.md)及[研究导览](../README.md)。R04 的精确返回通量和终末分解仍可引用，所对应的周期尾部已由 R08 解决。[R04](../../reports/MATH_R04_flux_and_inverse_tree_v1.md) · [R08](../../reports/MATH_R08_first_passage_tail_v1.md)

## 固定核心与增长门槛的区别

固定已证收敛的核心 $[1,M]$，令 $\tau_M$ 为实际 $T_1$ 首达时间，永不到达为 $\infty$。A006 要求任意 $r\ge1$ 有 $c_r<\infty$，使 $\limsup_X\delta_X(\{\tau_M>c_r\log X\})\le2^{-r}$。由 $T_1(n)\ge n/2$ 可知 $c_r\ge(1-2^{-r})/\log2$ 是必要条件。增长门槛的首次下降不能替代命中固定核心。R09 L024 将 A006 与 A004 联结，两者仍开放。[R09](../../reports/MATH_R09_return_and_clock_v1.md) · [T005](../../tasks/T005_effective_mass.md)
