# R28｜普通倒数权迟到质量的整数核查

2026-12-01（Asia/Shanghai）。在工作区根目录用 PowerShell 和 Node 运行。以整数计算深度 8、10、12、14、16、18 的 $W_k$ 和目标名单外最大值。用 $M=k^2\lceil\log_2(k+2)\rceil$ 枚举低种子后继。小数仅用于显示，比较最大值和检查名单外路径始终避低均用整数。

~~~powershell
$ErrorActionPreference='Stop'
$check=@'
'use strict';

function oddStep(x) {
  let y = 3n * x + 1n;
  let exponent = 0n;
  while ((y & 1n) === 0n) {
    y >>= 1n;
    exponent++;
  }
  return [y, exponent];
}

function candidateSet(cap, gate, horizon) {
  const candidates = new Set();
  for (let q = 1n; q <= gate; q += 2n) {
    let x = q;
    const visited = new Set();
    for (let j = 0; j <= horizon && !visited.has(x); j++) {
      visited.add(x);
      if (x <= cap) candidates.add(x);
      [x] = oddStep(x);
    }
  }
  return candidates;
}

function summarize(weights, included, commonDenominator) {
  let root = 1n;
  let largest = 0n;
  for (const [b, numerator] of weights) {
    if (included(b) && numerator * root > largest * b) {
      root = b;
      largest = numerator;
    }
  }
  const scaled = largest * 10n ** 10n / (commonDenominator * root);
  const digits = scaled.toString().padStart(11, '0');
  return { root, display: digits.slice(0, -10) + '.' + digits.slice(-10) };
}

console.log('k  |candidates|  W_k (truncated)   max outside list  late terms');
for (const k of [8, 10, 12, 14, 16, 18]) {
  const depth = BigInt(k);
  const cap = 1n << depth;
  const denom = 5n ** depth;
  const lower = (9n ** depth + denom - 1n) / denom;
  const gate = depth ** 2n * BigInt((k + 1).toString(2).length);
  const candidates = candidateSet(cap, gate, 4 * k);
  const weights = new Map();
  const powers = [1n];
  for (let s = 1; s <= 4 * k; s++) powers.push(3n * powers[s - 1]);

  let lateTerms = 0;
  let offListTerms = 0;
  for (let u = lower | 1n; u <= cap; u += 2n) {
    let x = u;
    let R = 0n;
    let hasLowVisit = u <= gate;
    const visited = new Set([u]);
    for (let s = 1; s <= 4 * k; s++) {
      const [next, exponent] = oddStep(x);
      x = next;
      R += exponent;
      if (visited.has(x)) break;
      visited.add(x);
      hasLowVisit ||= x <= gate;
      if (s <= 3 * k || x > cap) continue;

      const offList = !candidates.has(x);
      if (offList && hasLowVisit) throw Error('A low-head path was left outside the list');
      if (R > 9n * depth) throw Error('Insufficient common dyadic denominator');
      const term = powers[s] << (9n * depth - R);
      if (offList) {
        // Directly check 1 - 4k/(3M) <= w_s(u) <= 1.
        const ratioNumerator = powers[s] * u;
        const ratioDenominator = x << R;
        if (ratioNumerator > ratioDenominator ||
            ratioNumerator * (3n * gate) <
            ratioDenominator * (3n * gate - 4n * depth)) {
          throw Error('The no-low product estimate failed');
        }
        offListTerms++;
      }
      weights.set(x, (weights.get(x) ?? 0n) + term);
      lateTerms++;
    }
  }

  const commonDenominator = depth << (9n * depth);
  const full = summarize(weights, () => true, commonDenominator);
  const off = summarize(weights, (b) => !candidates.has(b), commonDenominator);
  console.log(String(k).padStart(2), String(candidates.size).padStart(13),
    full.display.padStart(17), off.display.padStart(17),
    String(lateTerms).padStart(11), '(off-list:', String(offListTerms) + ')');
}
'@
$check | node -
if ($LASTEXITCODE -ne 0) { throw 'R28 exact verification failed' }
~~~

实际输出

~~~text
k  |candidates|  W_k (truncated)   max outside list  late terms
 8           128      0.0065897670      0.0000000000          46 (off-list: 0)
10           271      0.0095596122      0.0000000000         617 (off-list: 0)
12           432      0.0099023974      0.0004123703        4952 (off-list: 79)
14           633      0.0100194163      0.0002722959       20680 (off-list: 381)
16          1032      0.0093693980      0.0001017612       86488 (off-list: 1945)
18          1274      0.0090042938      0.0000748934      365457 (off-list: 13736)
~~~
