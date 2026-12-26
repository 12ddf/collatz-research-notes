# 考拉兹猜想研究手记 · Collatz Research Notes

从 7 和 29 出发，每次做 $`3x+1`$ 后除尽因子 2。两条路都先到 11，再到 17。**只合并了一次。** 如果两条路在不同时间相遇，或被第三条路接起来，该怎样数？

**[失败记录与反例](failures.md)**　按问题查阅 60 条数学记录和 1 条文献更正。

## 轨道怎样合并

| 问题 | 得到了什么 |
| --- | --- |
| [不同步的相遇怎样计数？](math/finite-components.md) | 比较两张有限图中消失的最小代表，得到与猜想等价的级数判据。还缺发散下界。 |
| [只看最后回落的一支够吗？](math/terminal-branches.md) | 构造在高处合并的无穷多对轨道。另一个例子中，全部来源是末支的 8 倍。 |
| [首次到 1 和中途合并能一起算吗？](math/first-hits.md) | 起点按倒平方加权时，可和性估计在临界指数也成立。 |

## 还有哪些限制

| 问题 | 得到了什么 |
| --- | --- |
| [广义 3x+b 的吸引域有自然密度吗？](math/basin-density.md) | 对每个固定正奇数 $`b`$ 和每条周期都存在。这里给出一种证明。 |
| [限制奇步次数，前驱能增加多少？](math/predecessor-growth.md) | 对任意目标集合，前缀比例的统一增长上界有最优底数 $`3/2`$。 |
| [限制下降次数，末端有多少种？](math/bounded-descents.md) | 两端满足指定乘法群条件时，末端只有有限种。 |
| [两条路径的编码能有多像？](math/path-edit-distance.md) | 用整除条件给出正向和逆向路径的编辑距离下界。 |
| [还能辨认出一个三进位吗？](math/ternary-digit.md) | 算出从难以分辨到可以分辨的正态过渡曲线。 |
| [逆路径能用公平随机位描述吗？](math/inverse-paths.md) | 固定满足条件的根，按前驱密度抽样时，足够长的等长分段上可同时匹配累计奇步数。 |
| [最低点相位落入的格子有多重？](math/minimum-phase.md) | 按质量抽格并缩放后，极限是三维标准正态向量长度的常数倍。 |
| [三进余数表的幂和为什么会突增？](math/fractional-moments.md) | 一个中途筛选就能把指数增长改为收敛，即使筛去的总权趋于零。 |

这些推导有 AI 参与，欢迎复核。**考拉兹猜想在这里仍未解决。**

奇径手记 · [署名与许可](LICENSE.md) · [其他同题证法](https://github.com/12ddf/collatz-research-notes/blob/0efd2c05192c0a2a7daed27a06bb6bf05a305e66/related/README.md) · [早期手稿与程序](https://github.com/12ddf/collatz-research-notes/tree/0efd2c05192c0a2a7daed27a06bb6bf05a305e66)
