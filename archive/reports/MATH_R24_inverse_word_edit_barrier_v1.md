# Collatz R24｜不同旁支之间的逆向赋值序列需要多少修改

2026-12-01（Asia/Shanghai）。接续 R23 的逃逸旁支质量问题。本轮仍未排除逃逸。一项固定根的结果给出改写实际逆路径所需的编辑次数下界。另有一个改边模型检验保留全部赋值 1 真边和对应真实旁支之后，还缺哪部分算术。

记 $T(n)=n/2$（偶数）或 $(3n+1)/2$（奇数），$S(u)=(3u+1)/2^{v_2(3u+1)}$（正奇数）。令 $P(a)=\{n:\exists k\ge0,\ T^k(n)=a\}$，并记其对数密度为 $d(a)$。奇整数之间的前驱关系也可按 $S$ 读。选定项目在 R08、R09、R12 中共用的窗参数 $\alpha>1$，固定且足够接近 1。$W_X$ 是 $[X,X^\alpha)$ 内正奇数上的归一化调和概率。所有 $\log$ 都是自然对数。

## [P2401] 从真实首达路径得到逆向高度界

固定奇目标 $v>0$。对 $n\in P(v)$ 的奇数源，取到 $v$ 的第一次命中路径，再从 $v=b_0$ 沿这条路径反读，记奇数状态为 $b_j$。令 $H=\log X$。存在 $c,C>0$，使窗口中除 $o(1)$ 概率的源外，凡 $n\in P(v)$，前 $L=\lfloor cH\rfloor$ 个逆奇步都存在，且
$$
\log b_j\le C(j+\sqrt H),\qquad 0\le j\le L.
\tag{1}
$$
这里 $o(1)$ 是坏源与 $P(v)$ 相交后的无条件窗口质量。固定 $v$ 后才取 $X\to\infty$。

令 $l_0=\exp(\sqrt H)$，$l_i=l_0^{\alpha^i}$。取最大 $I$ 使 $l_I\le X^{1/(2\alpha)}$。源窗满足每层要求 $X\ge l_i^\alpha$，且 $\log l_{I-1}>H/(2\alpha^3)$。$Q_h$ 表示首次不超过 $h$ 的奇数落点。

对完整一层 $h=l_i,\ l=l_{i-1}$，R12 P1201 在近源窗上给 $Q_h$ 到 $Q_l$ 的奇步数
$$
J_i=(\log(4/3))^{-1}\log(h/l)+O(1+\eta\log l).
$$
这是 P1201 式 (5) 后的奇数步编号差。取固定的小 $\eta>0$，因为 $\log(h/l)=(\alpha-1)\log l$，所以 $J_i\ge c_1\log l$，其中 $c_1>0$ 与层无关。该段奇步数只取决于真实 $Q_h$ 落点。R08 P0802 的落点全变差传输将下界搬到 $W_X$，例外概率为 $O((\log l)^{-c_2})$。R09 L023 又给同段最高不超过 $h^2$，例外概率同型。沿完整层对例外求和，由 $\log l_i$ 的等比增长得到 $O(H^{-c_2/2})$。可将 $c_2$ 取为两处允许值的较小者。取整只改变层公式的有界误差。

最低层再固定一个足够大的 $M\ge v$。L023 的窗口版对移动 $l_0$ 仍一致，从 $Q_{l_0}$ 到 $Q_M$ 的全部高度至多 $l_0^2$，坏概率 $O((\log M)^{-c_3})$。属于 $P(v)$ 的源在 $Q_M$ 后到第一次 $v$ 的路段，其最高值由有限多个可达 $v$ 的奇数 $u\le M$ 共同限制。对固定 $M$，该有限上界最终小于 $l_0^2$。因此最低层以下的失败概率上极限至多 $O((\log M)^{-c_3})$，让 $M\to\infty$ 得所需 $o(1)$。

最高的完整层本身已有至少 $c_1 H/(2\alpha^3)$ 奇步，故可取固定 $c>0$，保证前 $L$ 个逆步都在第一次 $Q_{l_I}$ 以后。若状态在第 $i\ge2$ 层，它与 $v$ 的逆向距离 $j$ 至少包含完整的第 $i-1$ 层，即 $j\ge c_1\log l_{i-2}$。该状态的对数高度不超过 $2\log l_i=2\alpha^2\log l_{i-2}\le Cj$。第一层和最低层以下的高度至多 $l_1^2$。这些估计证明 (1)。这里复用的是确定性落点的跨层测试，没有把各层视为独立。 [GGM v2，命题 3.5](https://arxiv.org/html/2111.06170v2#S3.SS1)

## [P2402] L075：两个典型逆词的编辑距离下界

固定两个正奇数 $v,w$，满足 $P(v)\cap P(w)=\varnothing$。例如 $v,w$ 是同一非周期奇目标的两个不同奇前驱。用 (1) 分别从两个前驱集合中删去在 $W_X$ 上质量为 $o(1)$ 的坏源，保留的两个集合记为 $G_v(X),G_w(X)$。存在 $c'>0$，对任意 $n\in G_v(X)$、$m\in G_w(X)$，两者由目标向外反读的前 $L$ 个赋值组成的词，标准编辑距离至少为 $c'\log\log X$（$X$ 充分大）。一次编辑为插入、删除或替换一个赋值。

证明只使用这些实际词能逐步合法反演。若 $b_i,c_j$ 后面的 $q$ 个逆向赋值依次一致，其和为 $R$，则走完该段后的状态差为
$$
b_{i+q}-c_{j+q}=2^R 3^{-q}(b_i-c_j).
\tag{2}
$$
因此 $3^q\mid b_i-c_j$。由于前驱集合不交，$b_i-c_j\ne0$。两者都是正数，于是由 (1)
$$
q\le \log_3|b_i-c_j|
\le C_1(\max(i,j)+\sqrt H).
\tag{3}
$$
沿任意编辑对齐，设当前读到 $i,j$，并记 $s=\max(i,j)$。一段完全相同的字最多把 $s$ 增加 $C_1(s+\sqrt H)$，其后一个单字编辑至多再增加 1。因此“连续相同段加至多一个编辑”每次至多把 $s+\sqrt H$ 乘一个固定的 $A>1$。若总编辑数为 $e$，对齐可拆成最多 $e+1$ 个这样的部分。读完时 $s=L$，所以
$$
L+\sqrt H\le A^{e+1}\sqrt H,\qquad
e\ge\frac{\log H}{2\log A}-O(1).
$$
这也覆盖有插入和删除的未对齐位置。结论对保留下来的任意一对源成立。若 $v,w$ 都是 3 进单位，V005 与 L056 确保两个窗口中的起点集合都有正的极限质量，此时从每个集合删去的是内部趋零比例。L075 的下界本身无需 V005。

## [P2403] 只限制原词也能排除低赋值成本的改写

仍取固定不交的两个根，只要求 $v$ 一侧的源在 $G_v(X)$。另一侧可以是从 $w$ 出发的任意有限合法逆词。给插入或删除赋值 $r$ 的成本记为 $r$，替换 $r$ 为 $s$ 的成本记为 $|r-s|$。完全相同的字成本为零。将 $v$ 的前 $L$ 字改写成另一侧的词，最小总成本也是 $\gg\log\log X$。

确实，在总成本为 $E$ 的任意对齐中，每个位置 $(i,j)$ 都满足 $|i-j|\le E$ 和 $|R_i-R'_j|\le E$，其中 $R_i,R'_j$ 是已读赋值之和。乘起真实奇步的比率给
$$
\log b_i=\log v+R_i\log2-i\log3
-\sum_{a=1}^{i}\log(1+1/(3b_a)).
$$
首次命中路径上的 $b_a$ 互异。将其按正奇数从小到大排序，上式的非负误差不超过 $O(\log(i+2))$。另一词的对应误差也非负，所以
$$
\log c_j\le \log b_i+\log(w/v)+E(\log2+\log3)+O(\log(H+2)).
$$
若 $E>\sqrt H$ 已得所需结论。否则用 (1) 代入，仍可得到 (3)，常数允许依赖固定的 $v,w$。每次非零成本编辑至少花费 1，读完必须达到 $s\ge L$，因而 P2402 的计算给出下界。这个版本允许把输出集中到另一旁支的任意不典型源。它限制的是总赋值成本，单次将很小的赋值替换为很大的赋值可能已花完这个预算。

## [P2404] 沿逃逸轨道的累计质量估计仍待证明

假设有逃逸奇轨 $a_{j+1}=S(a_j)$。令 $\Delta_j=d(a_{j+1})-d(a_j)$。R23 的旁支守恒表明，在任意块 $m\le j<n$，新增源的总密度恰为
$$
\Delta_m+\cdots+\Delta_{n-1}
=d(a_n)-d(a_m)=\delta\bigl(P(a_n)\setminus P(a_m)\bigr).
\tag{4}
$$
各步新增源集合两两不交。在 $W_X$ 直接测试最后这个集合，只须比较两个端点。由 L056，窗口比例与式 (4) 的误差为
$O_\alpha(H^{-e}+[\log(2a_n)+\log(2a_m)]/H)$，其中 $e>0$ 来自 L056。对奇目标，去偶数源可由 $\mathbf 1_{P(a)}(2u)=\mathbf 1_{P(a)}(u)$ 做两项调和和之差，随后再取窗的两个端点。于是对 $n=o(H)$，即使 $m,n$ 移动也给一致的绝对误差，因为 $a_j\le2^ja_0$。现有误差和该恒等式仍不给新增源的不可求和下界。

若只用 $P(a_0)$ 内部的分布做耦合，所有这批源在此后每个主链节点的质量都等于 $d(a_0)$，在以后各旁支上的质量却恰为零。要估计新增质量，必须有信息涉及 $P(a_0)$ 以外的来源。P2402 和 P2403 显示，依靠有界次逐字编辑的比较无法做到这一点。它们固定根之后才让 $X$ 增大，也没有控制复杂改写如何在一整段移动目标上保留实际来源质量。

## [P2405] 保留赋值 1 真边与真实旁支之后仍可制造逃逸

以下是改边模型。它检验仅使用赋值 1 位置及旁支逆树这类证明的范围。

令 $B_0=2^{18}$。从 $b_0=250$ 开始，在 $4b<3B_0b_0$ 时附加 $b+54\lfloor b/162\rfloor$。所得 46 个系数均为 $34\bmod54$，最大为 $62\,645\,002$。系数严格增加，相邻比值至多 $4/3$，包括从最后一个到 $B_0b_0$ 的跨层比值。按快捷映射，所有系数的奇数部分均在最多 164 步内到达 1，这些轨道的最大值为 $406\,857\,248$；附录给出确切核对。

依递增顺序枚举 $c_j=bB_0^k$（$k\ge2$ 及上述各 $b$）。置
$$
y_j=(c_j-1)/3,\qquad x_j=(2y_j-1)/3.
$$
两者是正奇数，$y_j\equiv2\bmod9,\ x_j\equiv1\bmod3$。$T(x_j)=y_j$ 是真实的赋值 1 奇步。真实 $S(y_j)$ 等于系数 $b$ 的奇数部分，后续真实奇轨一直留在上面核对过的有限范围内。只改 $T(y_j)$ 为 $2x_{j+1}$，其余沿用 $T$，记为 $T'$。由于 $c_{j+1}\le4c_j/3$，有 $x_{j+1}\le y_j$，所以新边仍满足 $T'(u)\le2u$ 且奇步像仍为 $2\bmod3$。从 $y_0$ 出发得到逃逸链
$$
y_0\ \longrightarrow\ 2x_1\ \longrightarrow\ x_1\ \longrightarrow\ y_1\ \longrightarrow\ 2x_2\ \longrightarrow\ \cdots .
$$
不同奇顶点分别由模 3 和各自的严格递增性区分。改动点的真实赋值均大于 1，所以保留全部赋值 1 真边。改动点以前都能到 1，且全都远大于 1；旧循环上无改动点，任何新轨一旦使用改动边就进入上面的逃逸链。由此全部循环保持。

对 $j\ge1$，真实奇旁支 $s_h(x_j)=4^h x_j+(4^h-1)/3$（$h\ge1$）均大于 $y_j$，且 $S(s_h(x_j))=y_j$。旧轨一旦到过 $y_i$，之后所有奇数都不超过 $406\,857\,248$，故到达 $s_h(x_j)$ 的真实前驱路径不会先用改动边。新轨一旦使用改动边就停留在逃逸链。旁支 $s_h(x_j)$ 不在此链上：它不能等于 $y_i$，因为真实 $S(y_i)$ 很小；若等于某 $x_i$，真实后继 $y_i=y_j$ 迫使 $i=j$，也不可能。因此每个旁支的整个前驱集合及首次命中路径，在 $T'$ 下都与 $T$ 下逐点相同，末尾通到 $y_j$ 的边也相同。 对 $j\ge1$，整个增量集合 $P_{T'}(y_j)\setminus P_{T'}(x_j)$ 也逐点等于原图的 $P_T(y_j)\setminus P_T(x_j)$。若新路径在 $y_j$ 前已走过改动边，它只能在链上沿早期改动点到来，并且必经 $x_j$。若原路径能到 $y_j$，也不可能此前已见另一个改动点，因为从那个改动点出发的旧奇尾都很小。两向比较的首次路径因此相同。

改动集 $Y=\{y_j\}$ 到高度 $U$ 只有 $O(\log U)$ 个点。把 R22 使用的共同稀疏入口 $\mathcal B$ 扩大到 $\mathcal B\cup Y$，两图到此集合的首次路径逐点相同。可再并入任意固定目标，按 R22 N2203 的固定稀疏扩大方式取得 $T'$ 的固定目标密度与首达数据。对任意 3 进单位 $a>0$，可选任意大的 $z=(2^r a-1)/3\equiv1\bmod3$，用 $2^r a\equiv4\bmod9$ 即可。取 $z>406\,857\,248$，原来到 $z$ 的轨道不能先见某个 $y_i$，从 $z$ 到 $a$ 的首奇步和除二链在 $T'$ 中也保持。因此沿用 V005 有 $d'(a)>0$。

尤其 $d'(y_0)>0$，所以整条新逃逸链上 $d'(x_j)\ge d'(y_0)$。链上所有步的密度增量非负且总和至多 1。另一方面 $\log x_j\asymp j$。如果 R23 式 (6) 能由上述保留的条件推出，则它会在所有足够大的 $x_j$ 上给 $d'(y_j)-d'(x_j)\gg1/j$，与可求和性矛盾。这个模型保留了真旁支逆树，主支的高质量却来自别处的改边。需要利用的是由这些赋值 1 步连接到下一段的真实长期算术。模型本身不否定真实映射的式 (6)。

## 核查范围

定向搜索比较了逆词仿射式以及附近起点的同步结论。它们分别处理合法余数类和相邻来源是否相遇。P2402 直接比较固定且不交的真实前驱路径，允许起点相距任意远。这里只记录研究范围，未做全面的新颖性检索。 [Wirsching 路径计数的字典](https://rstation.ai/problems/collatz/papers/10) · [Growing Collatz blocks](https://rstation.ai/problems/collatz/papers/124)

用 $v=7,w=29$ 核对了式 (2) 的整除条件，两根的共同奇后继 11 已知到达 1。在 $r\le8$、深度 5 内，两侧分别有 136、224 条合法路径，对每一对路径分别改变开始位置，核对了 92,376 个非空匹配段，最长为 3。改边模型的 46 个有限轨道另作了逐条整数核对。两个计算只用于有限核对。证明经同一任务内的分段复核，未做独立会话验收或 Lean 形式化。L075 只登记 P2401–P2403 的固定根结论。无逃逸的累计下界未完成。

### 有限核对的 JavaScript

相同赋值段的整除检查。

~~~javascript
function paths(root, depth) {
  let result = [{states: [root], word: []}];
  for (let i = 0; i < depth; i++) {
    result = result.flatMap(({states, word}) => {
      const next = [];
      for (let r = 1; r <= 8; r++) {
        const numerator = (states.at(-1) << BigInt(r)) - 1n;
        if (numerator % 3n === 0n) {
          next.push({states: [...states, numerator / 3n], word: [...word, r]});
        }
      }
      return next;
    });
  }
  return result;
}
const left = paths(7n, 5);
const right = paths(29n, 5);
let matches = 0;
let longest = 0;
for (const a of left) {
  for (const b of right) {
    for (let i = 0; i < 5; i++) {
      for (let j = 0; j < 5; j++) {
        const gap = a.states[i] - b.states[j];
        if (gap === 0n) throw Error("shared predecessor");
        let m = 0;
        while (i + m < 5 && j + m < 5 && a.word[i + m] === b.word[j + m]) {
          m++;
        }
        if (m > 0) {
          if (gap % (3n ** BigInt(m)) !== 0n) throw Error("illegal matching block");
          matches++;
          longest = Math.max(longest, m);
        }
      }
    }
  }
}
console.log({left: left.length, right: right.length, checkedMatches: matches, longest});
~~~

改边模型系数与真实轨道的有限检查。

~~~javascript
const B = 1n << 18n;
const coeffs = [250n];
while (4n * coeffs.at(-1) < 3n * B * coeffs[0]) {
  const b = coeffs.at(-1);
  coeffs.push(b + 54n * (b / 162n));
}
let maxOddPart = 0n, maxState = 0n, maxSteps = 0;
for (let i = 0; i < coeffs.length; i++) {
  const b = coeffs[i];
  const next = coeffs[i+1] ?? B * coeffs[0];
  if (b % 54n !== 34n || next <= b || 3n * next > 4n * b) throw Error("coefficient check");
  let u = b;
  while (u % 2n === 0n) u /= 2n;
  if (u > maxOddPart) maxOddPart = u;
  let steps = 0;
  while (u !== 1n) {
    if (steps++ > 10000) throw Error("unchecked tail");
    if (u > maxState) maxState = u;
    u = u % 2n === 0n ? u / 2n : (3n*u + 1n) / 2n;
  }
  maxSteps = Math.max(steps, maxSteps);
}
console.log({count: coeffs.length, last: String(coeffs.at(-1)), maxOddPart: String(maxOddPart), maxState: String(maxState), maxSteps});
~~~
