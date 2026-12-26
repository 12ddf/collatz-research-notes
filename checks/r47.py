"""L104: exact finite inverse counts, independently of the atom certificates."""
from collections import Counter


def main():
    cases = 0
    peaks = [0] * 13
    for z in range(1, 513):
        layer = {z: 0}
        for length in range(13):
            counts = Counter(layer.values())
            for d in range(length + 1):
                value = counts[d]
                # N <= 4 * (2 * (2/3)**(1/4))**d
                assert value**4 * 3**d <= 4**4 * 32**d
                peaks[d] = max(peaks[d], value)
                cases += 1
            new = {}
            for y, d in layer.items():
                new[2 * y] = d + 1
                if y % 3 == 2:
                    x = (2 * y - 1) // 3
                    assert x > 0 and x % 2 and (3 * x + 1) // 2 == y
                    new[x] = d
            layer = new
    print("L104: z=1..512, h+d=0..12, cases", cases)
    print("max N by d", peaks)


if __name__ == "__main__":
    main()
