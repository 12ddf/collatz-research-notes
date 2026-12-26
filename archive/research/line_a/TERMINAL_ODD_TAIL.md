# 已闭合的局部问题：真实末次奇数的尾部

## 准确目标

置 $w_j=(4^j-1)/3$，以 $\mu_N$ 表示 $[1,N]$ 上的归一化调和源。R08 L021 使用 V002 得到
$$
\lim_{J\to\infty}\limsup_{N\to\infty}
\sum_{j>J}\mu_N(P_1(w_j))=0.
$$
这消除了经典收敛逆树中纯加倍边界的真实极限原子。R08 的一般版本给最终周期大目标统一衰减，完整 B001 仍剩逃逸分量。[R08 P0803–P0804](../../reports/MATH_R08_first_passage_tail_v1.md)

## 已有约束

R04 给精确尾部恒等式，也给真实收敛族否定全起点的固定倍数高度界。R05–R07 的子类权重、合法逆块和同余可按需复用，见[分块历史接口](HIGH_DESCENT_REMAINDER.md)。后续研究从[逃逸分量质量](ESCAPE_COMPONENT_MASS.md)接续。[R04](../../reports/MATH_R04_flux_and_inverse_tree_v1.md)
