# Collatz Research Notes (3x+1) · English Guide

[中文首页](README.md) · [Notation and evidence](GUIDE.md) · [Results](results/README.md) · [Corrections](CORRECTIONS.md)

*Odd Paths* is a collection of AI-assisted research notes on the Collatz problem, organized over 70 rounds. **The conjecture remains open here.** The mathematical arguments are working proofs awaiting independent review. The selection below identifies specific claims worth checking. It establishes no priority claim.

Most of the text is in Chinese. Each selected note opens with an English abstract and keywords, then gives definitions, a proof or proof outline, links to the original derivations, and limitations. The round and equation numbers are shared across the collection.

## Finding a specific argument

The [catalog](catalog.json) identifies the eight selected notes by round, English title, abstract, keywords and relative path. For the **generalized Collatz map (3x+b)**, start with [A002 on natural density of attraction basins](related/collatz-a002-3x-plus-b-basin-density.md) and the [comparison with earlier proofs](related/density.md). Overlapping results are tracked separately from the eight selected notes.

For a potential proof of the classical conjecture, check the [R70 gap](open/collatz-r70-open-problems.md), [failure records F-01 to F-57](obstacles/README.md), and [corrections](CORRECTIONS.md) before using any of the criteria. A finite computation tests only the listed range.

## Eight starting points

| Note | Claim to check | Important limit |
|---|---|---|
| 1 · [R69](results/collatz-r69-ternary-fractional-moments.md) | A critical exponent for fractional moments of weights merged at actual odd endpoints, and the effect of a single intermediate filter. | The filtered limit is finite in the stated range. Whether it vanishes is open. |
| 2 · [R62](results/collatz-r62-inverse-path-coupling.md) | Coupling an infinite inverse path to a single fair bit sequence with bounded discrepancy in cumulative odd counts. | The root is fixed, nonperiodic and has positive predecessor density. Eventual exact agreement concerns selected readings on a sufficiently coarse grid. |
| 3 · [R34](results/collatz-r34-bounded-descents.md) | Finitely many terminal values for segments with boundedly many descents and shifted endpoints in finitely many cosets of a finite-rank multiplicative group. | The shifts matter. Arbitrary shifts admit explicit counterexamples. |
| 4 · [R55](results/collatz-r55-ternary-digit-transition.md) | A Gaussian transition in the distinguishability of one ternary digit, retaining the odd count of a finite parity word. | This is a law for a specified observation of random finite words. It cannot determine an individual orbit’s fate. |
| 5 · [R47](results/collatz-r47-predecessor-growth.md) | The sharp exponential base $3/2$ for growth of maximal prefix proportions under a bounded number of odd departures. | Even departures are unrestricted. A separate numerical test from the same round concerns a different statement. |
| 6 · [R66](results/collatz-r66-minimum-phase-mass.md) | A scaled chi law with three degrees of freedom for the mass of a sampled minimum-phase cell, with an entropy correction. | Sampling is by mass. A lower bound on the number of heavy cells is still missing. |
| 7 · [R70](results/collatz-r70-first-hits-and-coalescence.md) | Uniform fractional-moment bounds for first hits and merger losses on disjoint time intervals. | The normalized criterion uses consecutive intervals. Its required divergence is unproved. |
| 8 · [R24 and R38](results/collatz-r24-r38-path-edit-distance.md) | Edit-distance bounds for reversed first-hit words at two fixed roots and for forward paths up to their first common vertex. | The inverse result removes small harmonic exceptional sets. The forward bound is deterministic. |

## Conventions and evidence

For the classical map, $C$ sends odd $x$ to $3x+1$, and $T$ sends it to $(3x+1)/2$. Both halve even inputs. The odd-only map $S$ divides $3x+1$ by its full power of two. A “day” in a draft is one step of the map used there. For example, reaching 13 from 7 takes seven steps of $C$, four of $T$, or three of $S$.

The label **V005** denotes an external input on positive lower natural density of predecessors for fixed targets coprime to 3. The project checked the source identity and inspected the statement and its use. It did not rebuild the full Lean proof locally. See [the audit](archive/reports/T003_audit_v2.md) and [the conversion between maps](GUIDE.md).

- [Earlier and overlapping work](related/README.md) includes [basin densities for fixed odd parameters](related/collatz-a002-3x-plus-b-basin-density.md), [an oscillating density example](related/n001.md) and [ternary atoms](related/atoms.md).
- [57 obstacles](obstacles/README.md) distinguish integer counterexamples to intermediate claims, modified models, and missing estimates. [Open questions](open/README.md) and [continuation notes](continuation/README.md) point to the remaining work.
- Search the downloaded Markdown sources offline by opening [index.html](index.html) in a browser. The [round index](archive/archive/ROUNDS.md), [claims](archive/03_CLAIMS.md) and [source register](archive/04_SOURCES.md) link back to the working notes.

## Finite checks and reuse

From the repository root, run `python check.py` with Python 3.10 or later. The checks use the standard library. For a single example, run `python check.py r70`. See [what is tested](checks/README.md) before interpreting the output. Finite tests can expose errors in a universal claim, while a passing run covers only the inputs tested.

For corrections, include the note, equation number and first step in doubt. See [feedback](CONTRIBUTING.md), [citation](CITATION.md) and [licensing](LICENSE.md).

