"""R63 appendix B.  Finite certificate with integer arithmetic only."""

def verify():
    num, den = 71, 100
    steps, last_i, cost = 7, 49, 6
    weights = [num**i * den**(last_i-i) for i in range(last_i+1)]
    # Row y, column c. For zero steps only the unit rows with c=0
    # have a path meeting the required even-step cost.
    table = [[int(y % 3 != 0)] + [0]*cost for y in range(3)]
    for _ in range(steps):
        old_modulus = len(table)
        new = [[0]*(cost+1) for _ in range(3*old_modulus)]
        for y, row in enumerate(new):
            if y % 3 == 0:
                continue
            for i, weight in enumerate(weights):
                z, rem = divmod((y << (i+1))-1, 3)
                if rem or z % 3 == 0:
                    continue
                child = table[z % old_modulus]
                for c in range(cost+1):
                    row[c] += weight * child[max(0, c-i)]
        table = new
    lowest, residue = min((row[cost], y)
                          for y, row in enumerate(table) if y % 3)
    scale = den**(last_i*steps)
    assert len(table) == 3**8
    assert lowest > scale
    print("modulus =", len(table), "unit rows =", 2*len(table)//3)
    print("least minimizing residue =", residue)
    print("floor(1000000 * minimum) =", 10**6 * lowest // scale)
    print("minimum > 1, verified using integers")
    # 1.584 < log2(3) < 1.585, and log2(100/71) > 0.494.
    assert 2**1584 < 3**1000 < 2**1585
    assert 100**1000 > 2**494 * 71**1000
    print("rational exponent comparisons OK")

if __name__ == "__main__":
    verify()
