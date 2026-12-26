# R47 · L105　为什么最重的余数唯一

[对读目录](README.md) · [原稿 §§1–6](../archive/reports/MATH_R47_syracuse_largest_atom_v1.md) · [同轮 L104](../results/collatz-r47-predecessor-growth.md)

独立抽取 $a_i$，其取正整数 $j$ 的概率为 $2^{-j}$。写 $s_i=a_1+\cdots+a_i$。在模 $3^n$ 意义下定义

$$
X_n=\sum_{i=1}^n 3^{i-1}2^{-s_i},\qquad f_n(x)=2^n\Pr(X_n=x),\qquad F_n=f_n(-1).
$$

原稿证明每层的最大值唯一在 $-1$ 取得，其余值不超过 $0.963F_n$，且 $F_n$ 严格递增，其极限在 $(1.462213894948,1.462765370863)$。这条概率律没有直接给出某个正整数的前驱密度。

## 按什么顺序查证明

1. 对第一项条件化。$x\equiv0\bmod3$ 的概率为零，$x\equiv1\bmod3$ 时有 $f_n(x)=f_n(2x)/2$。剩下只需比较 $x\equiv -1\bmod3$ 的类。
2. 用 $\nu_3(x+1)$ 读出与 $-1$ 共用的前缀长度。把全为 1 的路径单列。这样，控制负一自圈之外的贡献就能在强归纳中比较全部竞争者。
3. 在负整数逆树上删去自圈，分短路径和长尾。先看 §4 的解析上界，确定截断后还有哪些量要付，再看 §5 的有限证书。只重放短路径不足以控制所有层。

```sh
python check.py r47a r47b
```

[有理数证书](../archive/code/exact/r47_syracuse_atom.py) 与 [按快捷步逆推](../archive/code/exact/r47_crosscheck.py) 采用不同枚举方式。[两段原始输出](../archive/runs/R47_checks.md) 可逐项比对。单独的 `python check.py r47` 用于 L104。

## 文献边界

[Pratiher v9](https://arxiv.org/html/1608.03600v9) 记录了 Winkler 关于收敛与逆树的工作。[Plasma AI 专章](https://raw.githubusercontent.com/plasma-ai/collatz/main/paper/parts/p04_backward_tree/two_largest_classes.tex) 也给出唯一峰，定位了第二名，并给出小于 0.754 的更强比值界。这里保留项目自己的证明与可执行证书，不据两份稿件的时间推定优先权。
