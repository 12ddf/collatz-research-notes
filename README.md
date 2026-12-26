# Collatz Research Notes · 考拉兹猜想研究手记

**奇径手记 · Odd Paths**　｜　R01–R70　｜　v0.1.1

Research notes on the **Collatz conjecture (3x+1)**, also known as the Syracuse or hailstone problem. Topics include inverse trees, first hitting times, coalescence and natural density of basins for **3x+b** with fixed positive odd b. The conjecture remains open here.

[English research guide](collatz-research-guide.md) · [Machine-readable index](catalog.json) · [57 failed approaches](obstacles/README.md) · [Open problems](open/README.md) · [Python checks](checks/README.md)

## 从一次合流读起

从 7 和 29 出发，把 $3x+1$ 中所有因子 2 除掉，第一步两者都到 11，第二步都到 17。我们见到了几次合流？

第一次有两条路汇成一条。第二次只剩一条。如果每一步都拿最初的两个起点来数，同一件事就被算了两次。[第 70 轮](results/collatz-r70-first-hits-and-coalescence.md)从这个区别出发，研究还有多少未到 1 的轨道真正遇到了一起。

**这里没有解决 Collatz 猜想。** 这是由人参与选题、判断和整理，使用 AI 辅助推导、编程与复核的研究笔记。数学主张仍需独立复核。欢迎指出最先出错的一行。

## 从一个问题读起

| 想知道什么 | 从这里开始 |
|---|---|
| 哪几项可能有新的数学内容？ | [八项成果，每项附英文摘要和证明入口](results/README.md) |
| 以前试过哪些路，失败在哪一步？ | [57 条失败记录](obstacles/README.md) · [F-57 的假供给](obstacles/f57.md) |
| 结论已有先例，证明还有哪些读法？ | [同题异证与先例](related/README.md) · [A002 与所有固定正奇数参数](related/collatz-a002-3x-plus-b-basin-density.md) |
| 下一步可以试什么？ | [开放问题](open/README.md) · [R70 之后的续写办法](continuation/README.md) |
| 怎样找到某一行推导？ | [记号](GUIDE.md) · [七十轮目录](archive/archive/ROUNDS.md) · [命题](archive/03_CLAIMS.md) · [文献](archive/04_SOURCES.md) |

想先读一份短证明，可以看 [R47 的前驱扩张界](results/collatz-r47-predecessor-growth.md)。想用反例检查自己的证明，可以从 [N001](related/n001.md) 开始。研究临界行为的读者可以直接读 [R69](results/collatz-r69-ternary-fractional-moments.md)。

## 按研究主题查找

| Topic | 入口 |
|---|---|
| Inverse trees and predecessors | [R62 · 无限逆路径](results/collatz-r62-inverse-path-coupling.md) · [R47 · 前驱扩张](results/collatz-r47-predecessor-growth.md) |
| Arithmetic of Collatz orbits | [R34 · 下降步有界](results/collatz-r34-bounded-descents.md) · [R24、R38 · 路径编辑距离](results/collatz-r24-r38-path-edit-distance.md) |
| Ternary digits and fractional moments | [R55 · 单个三进位](results/collatz-r55-ternary-digit-transition.md) · [R69 · 临界指数](results/collatz-r69-ternary-fractional-moments.md) |
| Local mass, first hits and coalescence | [R66 · 最低点相位](results/collatz-r66-minimum-phase-mass.md) · [R70 · 首达与合流](results/collatz-r70-first-hits-and-coalescence.md) |
| Generalized Collatz maps and basin density | [A002 · 正奇数参数的吸引域自然密度](related/collatz-a002-3x-plus-b-basin-density.md) · [先例与证明路线](related/README.md) |

## 自己动手核对

在 GitHub 上直接点链接阅读公式。下载后，双击根目录的 `index.html` 可离线检索和阅读 Markdown 源文。

在仓库根目录运行下列命令，只需 Python 3.10 或更新版本的标准库。

```sh
python check.py r70
python check.py
```

第一行复算 R70。第二行核对文件、目录、链接和全部精选实验。有限核对不能代替一般证明。[复算范围](checks/README.md) · [更正记录](CORRECTIONS.md) · [版本记录](CHANGELOG.md) · [反馈方式](CONTRIBUTING.md)

## 使用与署名

欢迎把这里的结果、反例和程序用于自己的研究、课程或产品。引用时写上《奇径手记》、相关编号和版本，就能帮下一位读者找回证据。复用文字、图表与代码请按 [许可说明](LICENSE.md) 保留相应信息。另有 [引用示例](CITATION.md)。

*Odd Paths is a collection of working proofs, failed approaches and reproducible finite checks for the Collatz problem. The conjecture remains open here.*
