"""Exact, finite teaching computations; not a proof of Collatz."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def odd_step(n: int) -> tuple[int, int]:
    if n < 1 or n % 2 == 0:
        raise ValueError("S requires a positive odd integer")
    value = 3 * n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def odd_step_by_classic_iteration(n: int) -> int:
    """Cross-check using repeated divisions, not the bit formula."""
    value = 3 * n + 1
    while value % 2 == 0:
        value //= 2
    return value


def first_drop_within(n: int, bound: int) -> int | None:
    value = n
    for j in range(1, bound + 1):
        value, _ = odd_step(value)
        if value < n:
            return j
    # None means only that no drop was found within this finite bound.
    return None


def run() -> dict:
    cross_checks = 0
    for n in range(1, 1002, 2):
        value, _ = odd_step(n)
        if value != odd_step_by_classic_iteration(n):
            raise AssertionError(("independent implementation mismatch", n))
        cross_checks += 1

    formula_checks = 0
    for k in range(1, 201):
        n = (1 << (k + 1)) - 1
        value = n
        for j in range(1, k + 1):
            previous = value
            value, exponent = odd_step(value)
            expected = pow(3, j) * (1 << (k + 1 - j)) - 1
            if not (value == expected and exponent == 1 and value > previous):
                raise AssertionError(("formula check failed", k, j))
            formula_checks += 1

    examples = []
    for k in (1, 2, 3, 5, 10, 20):
        n = (1 << (k + 1)) - 1
        values = [n]
        exponents = []
        value = n
        for _ in range(k):
            value, exponent = odd_step(value)
            values.append(value)
            exponents.append(exponent)
        examples.append({"K": k, "start": n, "orbit": values, "v2": exponents})

    upper = 10001
    starts = range(3, upper + 1, 2)
    finite_counts = []
    for k in (1, 2, 5, 10):
        not_dropped = [n for n in starts if first_drop_within(n, k) is None]
        finite_counts.append({
            "K": k,
            "domain": {"odd_n_min": 3, "odd_n_max": upper, "count": len(starts)},
            "not_dropped_within_K": len(not_dropped),
            "first_ten_not_dropped": not_dropped[:10],
            "meaning": "Finite count only; no claim of divergence or infinite-set density.",
        })

    return {
        "purpose": "Teaching demonstration, not a new research result.",
        "mapping": "S(n)=(3*n+1)/2**v2(3*n+1), positive odd inputs",
        "arithmetic": "Python arbitrary-precision integers",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "implementation_cross_checks": cross_checks,
        "counterexample_family_finite_checks": {
            "K_min": 1, "K_max": 200, "steps_checked": formula_checks,
        },
        "examples": examples,
        "finite_counts": finite_counts,
        "limits": [
            "Finite checks are not the proof for arbitrary K; see the written induction.",
            "No drop within K is not an infinite non-descending orbit.",
            "These computations do not prove or disprove the Collatz conjecture.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = run()
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(serialized, encoding="utf-8")
    print(serialized, end="")


if __name__ == "__main__":
    main()
