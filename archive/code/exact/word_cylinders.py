"""Exact affine-word algebra for odd Collatz maps; no floating point."""
from itertools import product
from pathlib import Path
import argparse
import json
import hashlib


def coefficients(word):
    n = len(word)
    assert n and all(r >= 1 for r in word)
    total, numerator = 0, 0
    for j, r in enumerate(word):
        numerator += 3 ** (n-1-j) * 2 ** total
        total += r
    return n, total, numerator


def cylinder(b, word):
    assert b > 0 and b % 2 == 1
    n, total, numerator = coefficients(word)
    modulus = 2 ** (total+1)
    residue = pow(3 ** n, -1, modulus) * (2 ** total-b*numerator) % modulus
    return residue, modulus


def inverse_fiber(b, word, target):
    assert target > 0 and target % 2 == 1
    n, total, numerator = coefficients(word)
    source_numerator = 2 ** total * target-b*numerator
    divisor = 3 ** n
    if source_numerator <= 0 or source_numerator % divisor:
        return None
    return source_numerator // divisor


def trace(b, source, length):
    vals = []
    value = source
    for _ in range(length):
        x = 3*value+b
        r = (x & -x).bit_length()-1
        vals.append(r)
        value = x >> r
    return tuple(vals), value


def check():
    comparisons = 0
    inverse_checks = 0
    examples = []
    for b in (1,3,5,7,9):
        for length in range(1,5):
            for word in product(range(1,4), repeat=length):
                residue, modulus = cylinder(b, word)
                n, total, numerator = coefficients(word)
                assert residue % 2 == 1
                for source in range(1,258,2):
                    actual, target = trace(b,source,n)
                    assert (actual == word) == (source % modulus == residue)
                    if actual == word:
                        assert 2**total*target == 3**n*source+b*numerator
                    comparisons += 1
                for target in range(1,42,2):
                    source = inverse_fiber(b,word,target)
                    if source is not None:
                        assert trace(b,source,n) == (word,target)
                        inverse_checks += 1
                if b == 5 and word in ((1,), (3,), (1,1,3), (1,2,2)):
                    examples.append(dict(b=b,word=word,residue=residue,modulus=modulus))
    assert 3**5 < 2**8
    return dict(status='passed',tested_parameters=[1,3,5,7,9],
                lengths=[1,2,3,4],valuation_alphabet=[1,2,3],
                odd_sources_up_to=257,cylinder_comparisons=comparisons,
                inverse_fiber_certificates=inverse_checks,examples=examples,
                interpretation='Finite algebra check only; general statements are proved in MATH_R03_first_passage_b5_v1.md.',
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    assert not args.out.exists(), 'Choose a new output path.'
    result=check()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
