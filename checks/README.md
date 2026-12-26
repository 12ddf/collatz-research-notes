# 复算与证据范围

[首页](../README.md) · [脚本入口](../check.py) · [旧运行记录](../archive/runs/README.md)

在解压后的仓库根目录运行，使用 Python 3.10+ 标准库。无需联网、外部数据包或 API 密钥。Windows 也可用 `py -3` 代替 `python`。复算使用隔离子进程，保留断言。部分枚举会使用较多内存，可分项运行。

```sh
python check.py --docs
python check.py r24 r34 r47
python check.py r47a r47b
python check.py r55 r56 r59 r60 r62 r66 r69 r70
python check.py
```

第一行仅作结构、目录、相对链接、章节锚点、离线索引和文件摘要检查。中间三行运行指定项目。最后一行完成全部检查。输出含小数的脚本若在其他平台仅末位不同，会显示文本差异，请对照运行记录中的精度说明。

| 参数 | 实际检查 | 能复核的范围 |
|---|---|---|
| [r24](r24.py) | 公共奇步段的三进整除恒等式 | 新增例子，起点为 1 到 1023 的正奇数，前缀长 1 到 7。没有验证编辑距离一般下界 |
| [r34](r34.py) | 符号段的有限枚举 | 脚本提取自 [R34 记录](../archive/runs/R34_signed_blocks_check.md) |
| [r47](r47.py) | L104 固定奇偶出发数的逆树上界 | 新增 46,592 组参数，目标 1 到 512，总步数至多 12。四次方作整数比较 |
| [r47a](../archive/code/exact/r47_syracuse_atom.py)、[r47b](../archive/code/exact/r47_crosscheck.py) | L105 最大原子的两套算法 | [有理数截断与独立逆推](../archive/runs/R47_checks.md)，解析长尾另证 |
| [r55](../archive/code/exact/r55_boundary.py) | 仿射分子与真实整数路径 | [单个三进位等有限比较](../archive/runs/R55_boundary.md) |
| [r56](../archive/code/exact/r56_marks.py) | 按起点正向访问与按字反算 | [来源日期重数、标记](../archive/runs/R56_marks.md) |
| [r59](../archive/code/exact/r59_joint.py) | 同步合流与联合事件 | [有限字检查](../archive/runs/R59_joint.md) |
| [r60](../archive/code/exact/r60_empty.py) | 对齐块与空块 | [有限整数和有理数计算](../archive/runs/R60_empty.md) |
| [r62](../archive/code/exact/r62_losses.py) | 逆层、损失、首次返回 | [有理数界和有限整数](../archive/runs/R62_losses.md)，不验证无限耦合 |
| [r66](../archive/code/exact/r66_positive_parity.py) | 同格配对与真实逆层 | [至第 48 层的选定层次](../archive/runs/R66_positive_parity.md)，不外推收敛速度 |
| [r69](../archive/code/exact/r69_competition.py) | 原表与筛选后的对照 | [整数和有理数实例](../archive/runs/R69_competition.md) |
| [r70](../archive/code/exact/r70_fresh.py) | 首达、按段扣除与显式前驱 | [有限样本](../archive/runs/R70_fresh.md)，不判断归一化级数发散 |

## 预期输出从哪里来

`expected/` 收录 13 份可比对的标准输出。除 r24、r47 的两个新增演示，其余 11 项还会与原稿保存的连续输出行核对。没有用重新生成的期望值替换旧记录。目录下其余历史程序由 [代码说明](../archive/code/README.md) 索引，不属于这 13 项。

[公开版清单](../SHA256SUMS) 对文本按 LF 换行计算，对压缩实验数据按原字节计算。它不包含自身和可选的捐助文档。清单检查用于发现文件缺漏或变化，数学正确性仍依靠证明。取用原档的读者另查 [原件摘要](../archive/SOURCE.sha256)。
