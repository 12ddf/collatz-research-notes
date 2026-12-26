# R05有限对应核对

只运行一次以下数学工具；结果是budget_check.json。它核对离散分块的有限实例，证明本身在报告中，不来自样本拟合。

工作目录按公开版结构调整。

实际命令：

```text
python outputs\collatz_round5\descent_budget.py --limit 511 --max-budget 2 --out outputs\collatz_round5\budget_check.json
```

源脚本与输出随后原样复制到原项目code/exact/和本目录，SHA-256在review/round05/run_manifest.json中。核对了500个逆段、255个正向源以及30个低预算源的反向覆盖；未知为空。反向r上限7只用于此有限对应核对，不是无限估计的截断。

以下是**尚未执行的重跑示例**。在原项目根目录运行，另取一个不存在的输出名：

```text
python code/exact/descent_budget.py --limit 511 --max-budget 2 --out runs/2026-11-28_r05/budget_check_replay.json
```

独立审查者可自行选取其他有限参数帮助寻找错误；即使通过，也不能据此将无限和命题标为独立数学审查通过。
