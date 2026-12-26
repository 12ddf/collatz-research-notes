# R26｜有限整数核查

2026-12-01（Asia/Shanghai）。在工作区根目录使用 Node。校验真实剖面的倍增公式和第 6 层扰动后按真实算子推进到第 8 层的有限例子。只核查有限深度。

~~~powershell
$body = Get-Content -LiteralPath 'code/exact/r25_ternary_trace_check.js' -Raw -Encoding UTF8
$library = ($body -split '(?m)^let trueLaw = ', 2)[0]
$check=@'

let law = { values: [1n], denominator: 1n };
const layers = [law];
let dyadicChecks = 0;
for (let depth = 1; depth <= 8; depth++) {
  const next = multiplyByThree(law);
  const size = next.values.length;
  for (let u = 1; u <= size; u++) {
    const direct = next.values[(2 * u) % size] * law.denominator;
    let shift = 2n * next.values[u % size] * law.denominator;
    if ((2 * u - 1) % 3 === 0) {
      shift -= 3n * law.values[((2 * u - 1) / 3) % law.values.length] * next.denominator;
    }
    if (direct !== shift) throw Error('dyadic identity');
    dyadicChecks++;
  }
  layers.push(next);
  law = next;
}
console.log('Exact dyadic identity checks:', dyadicChecks);

const original = layers[6];
const positive = { values: Array(3 ** 6).fill(0n), denominator: 10000n };
positive.values[7] = 560n;
const balanced = { values: [...positive.values], denominator: positive.denominator };
for (let u = 16; u < 3 ** 6; u += 9) {
  balanced.values[u] = -7n;
  if (448n * original.denominator > original.values[u] * balanced.denominator) {
    throw Error('The negative part exceeds rho_6/64');
  }
}
const finalBalanced = multiplyByThree(multiplyByThree(balanced));
const finalPositive = multiplyByThree(multiplyByThree(positive));
const finalTrue = layers[8];
for (let u = 0; u < 3 ** 4; u++) {
  let total = 0n;
  for (let j = u; j < 3 ** 8; j += 3 ** 4) total += finalBalanced.values[j];
  if (total !== 0n) throw Error('A projected perturbation is nonzero');
}
if (4n * finalPositive.values[17] * positive.denominator <
    9n * positive.values[7] * finalPositive.denominator) {
  throw Error('The exact 7 -> 11 -> 17 contribution did not survive');
}
for (let u = 0; u < 3 ** 8; u++) {
  if (finalBalanced.values[u] * finalTrue.denominator +
      finalTrue.values[u] * finalBalanced.denominator < 0n) {
    throw Error('The resulting density has a negative entry');
  }
}
console.log('Depth 6 -> 8: exact coarse projection modulo 81, nonnegativity, and r=1 contribution checked.');
'@
($library + [Environment]::NewLine + $check) | node -
if ($LASTEXITCODE -ne 0) { throw 'Integer verification failed' }
~~~

实际输出

~~~text
Exact dyadic identity checks: 9840
Depth 6 -> 8: exact coarse projection modulo 81, nonnegativity, and r=1 contribution checked.
~~~
