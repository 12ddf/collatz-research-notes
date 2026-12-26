# 第四轮：有限恒等式辅助核对

实际运行于当前聊天目录：

python outputs/collatz_round4/height_flux.py --limit 256 --out outputs/collatz_round4/flux_check.json
python outputs/collatz_round4/terminal_odd_tail.py --limit 256 --out outputs/collatz_round4/terminal_check.json
python outputs/collatz_round4/terminal_amplification.py --max-k 6 --out outputs/collatz_round4/amplification_check.json

前两项源范围为1至256，边界目标为公式所需的有限集合；实际轨道用重复检测分类，未知项0。17项高度恒等式在普通计数和精确有理调和权重下通过；6项末次奇数分解同样通过；显式收敛族核对k=1至6。

这不是密度拟合或无限尾部证书。逆树模型未声称可实现为真实源抽样极限；一般族和渐近式由报告中的符号证明支持。代码哈希记录在各JSON中。后续重跑必须取新输出文件名。
