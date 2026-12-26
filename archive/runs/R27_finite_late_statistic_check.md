# R27｜有限迟到统计量核查

2026-12-01（Asia/Shanghai）。从工作区根目录运行。复用 R25 的精确三进剖面递推，核查 R27 式 (9) 在深度 1 至 8 的有理数值。极值比较和权重校验全用整数，表中十进制仅截断显示。

~~~powershell
$body = Get-Content -LiteralPath 'code/exact/r25_ternary_trace_check.js' -Raw -Encoding UTF8
$library = ($body -split '(?m)^let trueLaw = ', 2)[0]
$check=@'

if (3n ** 5n >= (2n ** 5n) * 8n ||
    4n ** 7n >= 8n * 3n ** 7n ||
    4n ** 3n <= 2n * 3n ** 3n) {
  throw Error('The rational inequalities for the time and height windows fail');
}
let law = { values: [1n], denominator: 1n };
let verifiedWeights = 0;
console.log('depth  maximizing odd target  V_k (truncated to 12 decimals)');
for (let k = 1; k <= 8; k++) {
  law = multiplyByThree(law);
  const cap = 1n << BigInt(k);
  const targets = new Map();
  for (let source = 1n; source <= cap; source += 2n) {
    const rhoNumerator = law.values[Number(source)];
    if (rhoNumerator === 0n) continue;
    let state = source;
    let R = 0n;
    let weightNumerator = 1n;
    let weightDenominator = 1n;
    const visited = new Set([state]);
    for (let s = 1; s <= 4 * k; s++) {
      const nextNumerator = 3n * state + 1n;
      weightNumerator *= nextNumerator - 1n;
      weightDenominator *= nextNumerator;
      state = nextNumerator;
      while ((state & 1n) === 0n) {
        state >>= 1n;
        R++;
      }
      if (visited.has(state)) break;
      visited.add(state);
      if (s <= 3 * k || state > cap) continue;
      const factor = 3n ** BigInt(s);
      if (weightNumerator * (state << R) !== weightDenominator * factor * source) {
        throw Error('The finite weight identity disagrees with the direct product');
      }
      verifiedWeights++;
      const term = factor * rhoNumerator;
      const previous = targets.get(state);
      if (!previous) {
        targets.set(state, { numerator: term, shift: R });
      } else {
        const commonShift = previous.shift > R ? previous.shift : R;
        targets.set(state, {
          numerator: (previous.numerator << (commonShift - previous.shift)) +
                     (term << (commonShift - R)),
          shift: commonShift,
        });
      }
    }
  }
  let bestTarget = 1n;
  let bestNumerator = 0n;
  let bestDyadicDenominator = 1n;
  for (const [target, value] of targets) {
    const denominator = target << value.shift;
    if (value.numerator * bestDyadicDenominator > bestNumerator * denominator) {
      bestTarget = target;
      bestNumerator = value.numerator;
      bestDyadicDenominator = denominator;
    }
  }
  const scaled = bestNumerator * 10n ** 12n /
    (bestDyadicDenominator * law.denominator * BigInt(k));
  const digits = scaled.toString().padStart(13, '0');
  console.log(String(k).padStart(5), String(bestTarget).padStart(22),
    (digits.slice(0, -12) + '.' + digits.slice(-12)).padStart(26));
}
console.log('Late first-hit weights checked exactly:', verifiedWeights);
'@
($library + [Environment]::NewLine + $check) | node -
if ($LASTEXITCODE -ne 0) { throw 'R27 finite verification failed' }
~~~

实际输出

~~~text
depth  maximizing odd target  V_k (truncated to 12 decimals)
    1                      1             0.000000000000
    2                      1             0.000000000000
    3                      1             0.000000000000
    4                      1             0.000000000000
    5                      1             0.000000000000
    6                      1             0.000000000000
    7                     61             0.014786888084
    8                     61             0.056071789086
Late first-hit weights checked exactly: 49
~~~
