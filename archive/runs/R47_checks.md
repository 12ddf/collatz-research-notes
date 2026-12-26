# R47 精确复算记录

2026-12-13（上海），项目根目录，Python 标准库。两段输出按实际执行顺序记录。第一段验证分数界，第二段按单快捷步复核截断、边界和部分有限词。无轨道终止假定。

## code/exact/r47_syracuse_atom.py

SHA-256 1CB5FCCD7E2BF5AFC420A57747BABFC9CEAD27C7A15511B6A977E5B47A1D5E31

```text
python -X utf8 code/exact/r47_syracuse_atom.py
D,H 36 50
counts [1, 0, 1, 0, 1, 1, 2, 2, 5, 7, 10, 14, 22, 36, 54, 70, 105, 158, 251, 376, 560, 828, 1253, 1856, 2822, 4188, 6329, 9573, 14302, 21390, 32056, 48114, 72090, 108423, 162538, 243818, 365589]
edge [365773, 365589]
S,R 100482573737/68719476736 1097135/206158430208
S [1462213894948,1462213894949]/10^12
75R [399135387,399135388]/10^12
T1 [141580414,141580415]/10^12
T2 [10760111,10760112]/10^12
T3 [0,1]/10^12
U [1462765370862,1462765370863]/10^12
PASS
```

## code/exact/r47_crosscheck.py

SHA-256 DF5350E1C5BEC2F2B55FA90A16826CAEC3E51F625DA2B7ED87E2C8848699E835

```text
python -X utf8 code/exact/r47_crosscheck.py
shortcut S, 3*2^D R, layer size 100482573737 1097135 1096845
odd endpoints by even cost [1, 0, 1, 0, 1, 1, 2, 2, 5, 7, 10, 14, 22, 36, 54, 70, 105, 158, 251, 376, 560, 828, 1253, 1856, 2822, 4188, 6329, 9573, 14302, 21390, 32056, 48114, 72090, 108423, 162538, 243818, 365589]
n, maximizing residue, floor(10^10*f_n(-1)) 1 2 13333333333
n, maximizing residue, floor(10^10*f_n(-1)) 2 8 13968253968
n, maximizing residue, floor(10^10*f_n(-1)) 3 26 14212090347
n, maximizing residue, floor(10^10*f_n(-1)) 4 80 14357607283
n, maximizing residue, floor(10^10*f_n(-1)) 5 242 14456332422
n, maximizing residue, floor(10^10*f_n(-1)) 6 728 14509285428
L, number of native words with -1 0 0
L, number of native words with -1 1 0
L, number of native words with -1 2 0
L, number of native words with -1 3 0
L, number of native words with -1 4 0
U, D_Q 0011 {'0000': -25, '0001': -11, '0011': -5, '0100': -9, '1001': -4, '1011': -2}
L, number of native words with -1 5 1
U, D_Q 00000 {'00000': -5, '00001': -7, '00011': -5, '00100': -3, '00111': -3, '01001': -3, '10000': -2, '10011': -2}
L, number of native words with -1 6 4
L, number of native words with -1 7 13
L, number of native words with -1 8 36
U, D_Q 10010001 {'00000000': 26, '00000001': -34, '00000100': -2, '00000101': -22, '00001100': -6, '00010000': 6, '00010001': -14, '00010101': -10, '00100100': -2, '00110001': -6, '01000000': 8, '01000001': -12, '01000101': -8, '01010101': -4, '10000100': -1, '10010001': -5, '10100100': -1, '11000101': -3}
direct paths for U=10010001 16
PASS
```
