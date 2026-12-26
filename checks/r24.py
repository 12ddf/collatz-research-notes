"""Finite illustration of the common-run obstruction, not a universal bound."""
from itertools import combinations


def v3(m):
    assert m
    n = 0
    while m % 3 == 0:
        m //= 3
        n += 1
    return n


def main():
    classes = {}
    for n in range(1, 1024, 2):
        x, word = n, []
        for length in range(1, 8):
            y = 3 * x + 1
            e = (y & -y).bit_length() - 1
            x = y >> e
            word.append(e)
            classes.setdefault(tuple(word), []).append((n, x))
    counts = [0] * 7
    for word, pairs in classes.items():
        for (a, x), (b, y) in combinations(pairs, 2):
            r = len(word)
            assert (y - x) * 2**sum(word) == (b - a) * 3**r
            assert v3(y - x) == r + v3(b - a)
            counts[r-1] += 1
    print("common prefixes at odd starts 1..1023")
    print("pairs by length", counts)


if __name__ == "__main__":
    main()
