'use strict';

const maxDepth = 8;
const firstModelLevel = 5;
const lastModelLevel = 38;
const displayScale = 10n ** 12n;

function multiplyByThree(previous) {
  const size = previous.values.length * 3;
  const period = 2 * previous.values.length;
  const cycle = [1];
  for (let j = 1; j < period; j++) {
    cycle.push((2 * cycle[j - 1]) % size);
  }

  const inputs = cycle.map((u) =>
    u % 3 === 1 ? previous.values[(u - 1) / 3] : 0n
  );

  const normalizer = (1n << BigInt(period)) - 1n;
  let first = 0n;
  for (let r = 1; r <= period; r++) {
    first = 2n * first + inputs[r % period];
  }
  let sum = first;
  const values = Array(size).fill(0n);
  for (let j = 0; j < period; j++) {
    values[cycle[j]] = 3n * sum;
    sum = 2n * sum - normalizer * inputs[(j + 1) % period];
  }
  if (sum !== first) throw new Error('The inverse weight recurrence did not close');
  return { values, denominator: normalizer * previous.denominator };
}

function truncatedMovingModel(depth) {
  const size = 3 ** depth;
  const scale = 3n ** BigInt(lastModelLevel);
  const denominator = 8n * scale;
  const values = Array.from({ length: size }, (_, u) => BigInt(u % 3) * denominator);

  for (let j = firstModelLevel; j <= lastModelLevel; j++) {
    const center = BigInt(1 + 6 * j);
    const adjustment = center * 3n ** BigInt(lastModelLevel + 1 - j);
    for (let u = 1; u < size; u += 3) values[u] -= adjustment;

    const projectedDepth = Math.min(depth, j);
    const projectedModulus = 3 ** projectedDepth;
    const first = Number(center) % projectedModulus;
    const positivePart = center * 3n ** BigInt(lastModelLevel + projectedDepth - j);
    for (let u = first; u < size; u += projectedModulus) values[u] += positivePart;
  }
  return { values, denominator };
}

function checkProbability(level) {
  if (level.values.some((u) => u < 0n)) throw new Error('Negative probability density');
  const weight = level.values.reduce((a, b) => a + b, 0n);
  if (weight !== BigInt(level.values.length) * level.denominator) {
    throw new Error('The density does not have Haar mean one');
  }
}

function checkProjection(previous, current) {
  const size = previous.values.length;
  for (let u = 0; u < size; u++) {
    const combined = current.values[u] + current.values[u + size] + current.values[u + 2 * size];
    if (combined * previous.denominator !== 3n * previous.values[u] * current.denominator) {
      throw new Error('Adjacent exact integer projections disagree');
    }
  }
}

function centeredHarmonicMoment(level) {
  const size = level.values.length;
  let sum = 0;
  for (let u = 1; u < 2 * size; u += 2) {
    const representative = level.values[u % size];
    const scaledDifference = (representative - level.denominator) * displayScale / level.denominator;
    sum += Number(scaledDifference) / Number(displayScale) / u;
  }
  return sum;
}

let trueLaw = { values: [1n], denominator: 1n };
let model;
console.log('depth  actual centered moment  moving model centered moment  modeled g_k(1)');
for (let depth = 1; depth <= maxDepth; depth++) {
  const nextTrueLaw = multiplyByThree(trueLaw);
  const nextModel = truncatedMovingModel(depth);
  checkProbability(nextTrueLaw);
  checkProbability(nextModel);
  checkProjection(trueLaw, nextTrueLaw);
  if (model) checkProjection(model, nextModel);
  if (depth === 1) {
    for (let u = 0; u < 3; u++) {
      if (nextModel.values[u] * nextTrueLaw.denominator !== nextTrueLaw.values[u] * nextModel.denominator) {
        throw new Error('First-level marginal changed');
      }
    }
  }
  const pointValue = Number(nextModel.values[1] * displayScale / nextModel.denominator) / Number(displayScale);
  console.log(
    String(depth).padStart(5),
    centeredHarmonicMoment(nextTrueLaw).toFixed(8).padStart(23),
    centeredHarmonicMoment(nextModel).toFixed(8).padStart(30),
    pointValue.toFixed(8).padStart(15)
  );
  trueLaw = nextTrueLaw;
  model = nextModel;
}
console.log('Exact checks passed for positivity, Haar normalization and ternary projections.');
