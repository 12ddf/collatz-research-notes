# 数学工具代码

exact/用于整数、分支字、同余和有限证书；exploratory/用于机制实验和近似模型。旧experiments/路径保留不动。

当前工具：exact/word_cylinders.py，提供精确赋值字的仿射系数、2进柱及逆纤维。只用Python标准库和任意精度整数。

从原项目根目录运行：

python code/exact/word_cylinders.py --out runs/2026-11-28_r03/cylinder_check_v2.json

输出路径必须是尚不存在的新文件。本轮实际结果是runs/2026-11-28_r03/cylinder_check.json；当前示例命令为未来重跑另取文件名，未声称已执行v2。

小范围核对用于发现代数错误；一般数学结论以报告证明为依据。不要为了检查而反复扩大范围。

## 第四轮工具

exact/height_flux.py核对有限高度通量与逆树模型守恒；terminal_odd_tail.py核对真实末次奇数分解；terminal_amplification.py给显式收敛族的有限证书。实际结果在runs/2026-11-28_r04/。这些工具不估计渐近密度，不声称证明统一终末矩界。

## 第五轮工具

exact/descent_budget.py核对连续逆r=1段、终末标签以及按r≥2分块的正反向对应。实际运行参数为奇数源上限511、下降预算2；结果在runs/2026-11-28_r05/budget_check.json。反向r只在该有限核对中截到7；无限r的求和由R05的解析证明处理。原命令、工作目录、内容哈希和重跑示例见该运行目录及review/round05/run_manifest.json。
