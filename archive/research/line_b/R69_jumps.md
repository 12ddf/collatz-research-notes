# R69 附录 B　指定时差的联合降幅

## 文献开工检查

2026-12-24 上海。已核对 [本轮三路检索](R69_competition.md)、[R68 §68.5–10](R68_sparse_growth.md)、[附录 C](R68_column.md)、[L289–294](../../03_CLAIMS.md)、[F-55](../FAILURE_ARCHIVE.md)。对正奇整数 $x$ 的真实 $S^d x$，$Sx=(3x+1)/2^{v_2(3x+1)}$，看 (68.14) 降幅在固定相隔 $k$ 的两日是否同时出现，可否得到 (68.16) 需要的趋零界。先求固定步长 $q$ 的长窗律，再查 $q\log_2 3$ 从上方趋近整数时是否均匀。

补查 Collatz escaping orbits Benford harmonic phases、tilted Syracuse weighted correlations 与 BV translation autocorrelation jumps irrational rotations。对照 [Kontorovich–Miller](https://arxiv.org/abs/math/0412003)、[#203 v1](https://rstation.ai/problems/collatz/papers/203) 的高位字、[#176 v1 §5](https://rstation.ai/problems/collatz/papers/176) 的倒平方矩。邻域的 [纯点衍射与几乎周期性](https://roam.macewan.ca/server/api/core/bitstreams/01021ade-be4d-41c6-ac85-da88fde38d2c/content) 提示研究相关系数，下面直接用圆周区间相交，不借助额外谱定理。原有先例均不足以直接覆盖指定时差的两个降幅及其源标签，未判断首创。准备就绪。

### 补查一，连续窗口内的大降幅

查 Collatz contiguous logarithmic windows、Sturmian abelian periods、perturbed mechanical itineraries，核对 [#326](https://rstation.ai/problems/collatz/papers/326)、[#388](https://rstation.ai/problems/collatz/papers/388/v1) 与 [Sturmian 重复](https://www.sciencedirect.com/science/article/pii/S0304397516301128)。真轨的一段整数高度增量含正修正，不能直接套无修正的机械字回归定理。拟用两个整数窗的和交换次序，寻找相邻日期中的必然下降及其在一日的推论。准备就绪。

## B.1 让观察日期连续

沿用 (68.13)–(68.14) 的 $J_d,J_d^\circ$、$\gamma=\log_2 3$、$p_h=\lfloor h\gamma\rfloor,\ \delta_h=h\gamma-p_h$。写 $b(y)=\lfloor\log_2 y\rfloor,\ x_d=S^d x,\ E_d=\sum_{j<d}v_2(3x_j+1),\ F_d=E_d+b(x_d)$，此处 $F$ 不表示 R68 附录 C 的多项式测试。则
$$
\ell_{d,h}=F_{d+h}-F_d-p_h\ge0,\qquad
 Z_{d,h}=J_d-4^{-\delta_h}J_{d+h}
       =\sum_x J_d(x)(1-4^{-\ell_{d,h}(x)}).
$$
对每个真实来源和任意正整数 $q,r$ 有
$$
\boxed{\quad\sum_{j<r}\ell_{a+j,q}
    = q p_r-r p_q+\sum_{j<q}\ell_{a+j,r}.\quad}                 \tag{69.B1}
$$
事实上两边去掉整数线性项后的同一双重和为
$\sum_{j<q}\sum_{v<r}(F_{a+j+v+1}-F_{a+j+v})$。

取 $\gamma$ 的简单连分数从下逼近的收敛分数 $p/q$，紧跟着的从上逼近者 $P/Q$，即 $Pq-pQ=1$。因 $Q\gamma-P<0$，绝对值小于 $q\gamma-p$，故取
$$
r=q+Q,\qquad p_r=p+P,\qquad
 q p_r-rp_q=1,\qquad r<2/\delta_q .
$$
末式使用 $q\le Q,\ Q\delta_q+q(P-Q\gamma)=1$。于是每个起点、每段 $r$ 个连续观察日，至少有一个 $\ell_{a+j,q}>0$。对 $x$ 逃逸，记 $D_d(x)=\prod_{i<d}(1+1/(3x_i)),\ w_x=(xD_\infty(x))^{-2}>0$，由 R39.1 与 (68.13) 得 $J_d(x)\ge w_x$。从而所有 $a\ge0$ 均有
$$
\max_{0\le j<r} Z_{a+j,q}\ge 3 w_x/4.        \tag{69.B2}
$$
反向在无逃逸时 $J_d\to0$，上式左端沿 $a\to\infty$ 一致于 $q$ 趋零。任取 $a\to\infty$ 及上述 $q\to\infty$，将 (68.16) 改为
$$
E_{\rm esc}=\varnothing\quad\Longleftrightarrow\quad
   \liminf\max_{0\le j<r}
       (J_{a+j}^\circ-J_{a+j+q}^\circ)=0 .                       \tag{69.B3}
$$
两种最大值相差 $O(\delta_q+3^{-a})$。所需最晚日期从 $a+q\lceil1/\delta_q\rceil$ 降到 $a+q+r-1<a+3/\delta_q$。减少的是深度，仍要检查一整窗。

还可取 $h=tq,\ t\delta_q<1$，此时 $hp_r-rp_h=t$。对于固定逃逸 $x$，若 $t\delta_q\le1/2$ 且 $a$ 足够晚，(68.14) 中 $\log_2(D_{d+h}/D_d)<1/2$ 一致于 $d\ge a,h$，故 $\ell_{d,h}\le1$。于是任意上述连续窗都有至少 $t$ 天满足 $Z_{d,h}\ge3w_x/4$。这里可令 $t\to\infty$ 且 $t\delta_q\to0$，频率至少 $t/r>\delta_h/2$，而十足的正比例没有从此推出。

## B.2 只查一天时的量级

把 $j$ 天的时差转给来源。若 (69.B2) 的那个 $j$ 由 $x$ 实现，改以 $x_j$ 为来源，便有
$$
\ell_{a,q}(x_j)=\ell_{a+j,q}(x)>0,\qquad
 Z_{a,q}\ge\tfrac34 w_{x_j}
    =\tfrac34 w_x\, 4^{E_j(x)}9^{-j}.                            \tag{69.B4}
$$
因此 $(9/4)^r Z_{a,q}\gg_x 1$ 一致于起日。还能拔高任意固定幂。对于每个固定 $A>0$，沿上述 $q\to\infty$，
$$
E_{\rm esc}\ne\varnothing\ \Longrightarrow\
     \inf_{a\ge r}(9/4)^r r^{-A}
        (J_a^\circ-4^{-\delta_q}J_{a+q}^\circ)\to+\infty.       \tag{69.B5}
$$
确实，$j<r/2$ 用 $E_j\ge j$ 即可。$r/2\le j<r$ 时，R67 (67.20) 及 [相关先例](R68_sparse_growth.md) 给 $(E_j-j)/\log j\to\infty$，此处含义为最终超过任意固定倍数的 $\log j$。截尾乘上归一化后误差为 $O((3/4)^r)$。此式中 **不能** 略去 $4^{-\delta_q}$。反向在无逃逸时每个固定 $q$ 令 $a\to\infty$ 可取到任意小的绝对值，因此若允许自行选起日，存在单日统计量沿某列有界等价于无逃逸。未得到指定起日 $a=r$ 时的反向速度。

另一个无条件比较不需取收敛分数。由 $J_{d+1}(u)=9\cdot4^{-v_2(3u+1)}J_d(Su)$ 逐源合并，
$$
\tfrac{3}{85} Z_{d,q}\ \le\ Z_{d+1,q}\ \le\ \tfrac{12}5 Z_{d,q}
              \qquad(d\ge1).                                    \tag{69.B6}
$$
对目标 $y$ 的合并系数按模 3 的 $0,1,2$ 分别为 $0,3/5,12/5$，由合法间距求几何级数得到。若 $3\mid y$，用 $4y+1$ 替代，二者下一步同点，且 $Z_{d,q}(4y+1)=Z_{d,q}(y)/16$，此处带来源括号指单源项。替代为单射，非三倍数者占 $Z_{d,q}$ 至少 $1/17$。这说明在相邻日期上求大降幅的不相交性不可能直接靠三进互斥。

## B.3 固定时差的双日统计

这节允许任意 $q$，不必是收敛分母。置
$$
c_x=\log_2(x D_\infty(x))\bmod 1,\qquad
 m(c)=\sum_{x\in E_{\rm esc}:\ c_x=c}w_x,\qquad W=\sum_c m(c).
$$
只对可数个有质量相位求和。取 $k\ge0$ 固定，定义
$$
C(k)=\sum_c m(c)m(c+k\gamma).
$$
则有精确的迭代极限
$$
\boxed{\quad
 \lim_{\delta_q\downarrow0}\ \frac1{\delta_q}
   \lim_{N\to\infty}\frac1N\sum_{d=a}^{a+N-1}
           Z_{d,q}Z_{d+k,q}=9 C(k).\quad}                        \tag{69.B7}
$$
内极限一致于 $a\ge0$，两处均可用有限表 $Z^\circ$ 替换。这里两个观测日相隔同一个 $k$，与 (68.C9) 两次独立均匀抽日不同。

**证明。** (68.13) 给 $J_d(x)=4^{\{\log_2 x_d\}}/(xD_d(x))^2$。逃逸时 $\log_2 x_d\equiv d\gamma+c_x+o(1)\pmod1$。每个固定 $q$，与 (68.C4) 同理，用
$$
f_\delta(u)=\tfrac34\,4^{\{u\}}1_{\{\{u\}\ge1-\delta\}},\qquad
  H_\delta(u)=\sum_c m(c) f_\delta(u+c)
$$
可把 $Z_{d,q}$ 换成 $H_{\delta_q}(d\gamma)$，在任意平移长窗的平均绝对值中误差趋零。确实，逐个固定来源用 (68.14)，逃逸时对离开 $0,1-\delta_q$ 邻域的相位，$\ell$ 终与指示函数一致。无理旋转在所有平移长窗对这些邻域的访问比例上极限不超过邻域总长度，可任意缩小。入圈来源趋零，全部来源用 $4/x^2$ 控尾。各项总和有界，故乘积替换也成立。有限表误差的均值为 $O(1/N)$。

内极限为 $\int_0^1 H_\delta(u)H_\delta(u+k\gamma)\,du$。展开两源相位 $c,c'$，两弧中心错开时对充分小的 $\delta$ 不相交，重合时归一积分为
$\delta^{-1}\int_{1-\delta}^1 (9/16)16^u\,du\to9$。
每项的核均不超过 9，可由 $9W^2$ 支配求和。重合条件 $c=c'+k\gamma$ 正给 (69.B7)。

**量级与障碍。** 若有逃逸，则每个固定 $k$ 都满足 $C(k)>0$，因为 $c_{x_k}=c_x+k\gamma$，并且
$$
C(k)\ge w_x w_{x_k}
          =w_x^2 (4/9)^k 4^{E_k(x)-k} .                           \tag{69.B8}
$$
另一方面，令 $h_0=H_2(1/\gamma)$，有
$$
\sum_{k\ge0} C(k)^s <\infty
                  \qquad\left(s>\frac{h_0}{1+h_0}\right).        \tag{69.B9}
$$
只需证 $s<1$。取 $h_0<\theta<1$ 使 $\theta(1-s)<s$。按 (68.C8)，$X<x\le2X$ 中的相位数至多 $O_\theta(X^\theta)$，总权 $O(1/X)$。故该段合并后的相位权取 $s$ 次幂，总和为 $O_\theta(X^{\theta(1-s)-s})$，按二倍区间及次可加性得 $\sum_c m(c)^s<\infty$。每对相位至多对应一个整数 $k$，故左边不超过 $(\sum_c m(c)^s)^2$。

这给出一个不能交换极限的实例。固定 $q$ 后沿 $k\to\infty,\ \|k\gamma\|\to0$，由平移在 $L^2$ 中连续，内极限回到时差零的值。再令 $\delta_q\downarrow0$ 并除以 $\delta_q$，得到 $9C(0)$。若先取 (69.B7) 再令同一列 $k\to\infty$，(69.B9) 给零。两者相等当且仅当无逃逸。若能在相位小回转时证明归一相关量的平移连续性一致于所取的任意小 $\delta_q$，便可排逃逸。普通平移连续性逐个 $q$ 成立，不能承担这一致性。直接展开所得核宽只有 $\delta_q$，因此该办法也还没给出所需上界。

## B.4 一个直接反例与定量边界

令 $A_q(k)$ 表示 (69.B7) 只完成内极限并除以 $\delta_q$ 的量。若 $k=k(q)\ge0$，用 $\|v\|$ 表示到最近整数的距离，则
$$
\delta_q\to0,\quad \|k\gamma\|\to0,\quad
 \|k\gamma\|/\delta_q\to t\in[0,\infty]
 \quad\Longrightarrow\quad
 A_q(k)\to9 C(0)(1-t)_+ .                                      \tag{69.B10}
$$
当 $t=\infty$ 右端取零。沿用两弧相交的证明，不同固定相位最终不相交。同一相位的交长为 $(\delta_q-\|k\gamma\|)_+$，其上两个因子都一致趋于 3，仍用 $9W^2$ 控尾。

特别取 $k=q$，则 $A_q(q)\to0$ **无条件**，这不提供无逃逸证据。若单靠相位趋近便把 $A_q(q)$ 换成 $A_q(0)$，一个单独的非零相位原子就能推翻这一步。精确恒等式
$$
\frac{1}{\delta_q}\lim_{N\to\infty}\frac1N
     \sum_{d=a}^{a+N-1}(Z_{d,q}-Z_{d+q,q})^2
           =2 A_q(0)-2 A_q(q)\to18 C(0)
$$
则说明只需沿某列 $\delta_q\to0$ 把这个二阶差的长窗均方压到 $o(\delta_q)$。现有逐相位计算恰好还允许一次方，缺少消除所有原子的输入。

## 接续卡

先读 (69.B1)–(69.B3)。以连续观察周期替代稀日期时，只需达到 $O(1/\delta_q)$ 深度增量。若能给出单日足够快的趋零，可用 (69.B5)。固定错开 $k$ 日的长窗相关见 (69.B7)–(69.B10)。所有结论只检验逃逸，未处理额外周期，未获与逃逸矛盾的上界。工作证明，未独立审查或形式化。
