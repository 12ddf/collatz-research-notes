"""R48. Exact numerators and rational enclosures for the first-period energy."""
import argparse

SCALE = 10**15

def next_layer(old, envelope, divisor):
    width = 3 * len(old)
    order = 2 * len(old)
    factor = (1 << order) - 1
    source = [0] * width
    for i, value in enumerate(old):
        source[3*i + 1] = 3 * value
    # R(y) = (source(2y) + R(2y))/2 with old divisor understood.
    y = 1
    initial = 0
    for _ in range(order):
        y = (2*y) % width
        initial = 2 * initial + source[y]
    assert y == 1
    updated = [0] * width
    value = initial
    for _ in range(order):
        updated[y] = value
        y = (2*y) % width
        value = 2*value - source[y]*factor
    assert y == 1 and value == initial and min(updated) >= 0
    new_divisor = divisor * factor
    assert sum(updated) == width * new_divisor
    previous = [v*factor for v in envelope] * 3
    best, at, active, energy = 0, 1, 0, 0
    for a in range(1, 2*width, 2):
        diff = updated[a%width] - previous[a%width]
        if diff <= 0:
            continue
        active += 1
        if diff*at > best*a:
            best, at = diff, a
        energy += (diff**2 * SCALE) // ((a*new_divisor)**2)
    return (updated, list(map(max, updated, previous)), new_divisor,
            (at, best*SCALE//(at*new_divisor), active, energy, energy+active))

def main(limit):
    layer, envelope, divisor = [1], [1], 1
    prior = None
    print("n argmax floor_peak* active floor_sum* upper_sum*   (* units 1e-15)")
    for n in range(1, limit+1):
        layer, envelope, divisor, row = next_layer(layer, envelope, divisor)
        print(n, *row)
        if prior:
            if row[3] > prior[4]:
                print("  energy increased")
            if row[1] > prior[1]+1:
                print("  peak increased")
        prior = row

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("depth", type=int, choices=range(1,11), nargs="?", default=8)
    main(parser.parse_args().depth)
