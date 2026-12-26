# R69 有限检查

2026-12-24 上海。在工作区根执行 [整数与有理数脚本](../code/exact/r69_competition.py)。

```text
python code/exact/r69_competition.py
p: 60908976 < 10^8 * value < 60908977
t: 67754537 < 10^8 * value < 67754538
r: 48269222 < 10^8 * value < 48269223
alpha: 71241312 < 10^8 * value < 71241314
3alpha/2: 106861969 < 10^8 * value < 106861971
h < 949956/1000000. Both exponential tails have power > 2.
Checked exterior-to-interior edges: 26252
Checked exact words, residues and positive integer lifts: 19530
Checked first landings following high prefixes: 7499
Checked finite-source (n,j) tables: 104
```

对数区间来自 arctanh 级数及正项几何余项。检查 (69.19)–(69.21) 所需参数不等式、表外每柱每二倍层最多一次入表、固定总赋值分子单射与正整数提升、首次并入前的高路径首落点，以及 (69.24) 对奇源至 511、终日 1 至 13 时的每项有限来源分解。脚本没有算无限列的幂和极限，也没有核验逃逸。
