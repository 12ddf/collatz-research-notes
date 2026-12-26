def valuation(a):
    a = abs(a)
    assert a > 0
    return (a & -a).bit_length() - 1


def check_segment(x, y, vals):
    n = len(vals)
    full = sum(vals)
    count = 0
    rising_end = vals[-1] == 1
    for eps in (0, 1, 2, 3, 4, 6):
        if eps % 2 and eps != 1 and (rising_end or valuation(x+1) <= valuation(eps-1)):
            continue
        for tau in (0, 1, 2, 3, 5):
            if rising_end and tau == 1:
                continue
            main = [3**n*(x+eps)]
            if eps != 1:
                main.append((1-eps)*3**n)
            total = 0
            for i, r in enumerate(vals):
                if r >= 2:
                    scale = 3**(n-i-1)
                    main.append(-scale*(1 << (total+1)))
                    coefficient = tau if i == n-1 else 1
                    if coefficient:
                        main.append(coefficient*scale*(1 << (total+r)))
                total += r
            if rising_end:
                main.append((tau-1)*(1 << full))
            assert sum(main) == (1 << full)*(y+tau)
            partial = [0]
            for term in main:
                added = [v+term for v in partial]
                assert all(added)
                partial += added
            if rising_end:
                assert ((1 << full)*(y+tau))*(tau-1)//main[-1]-tau == y
            elif tau:
                assert ((1 << full)*(y+tau))*tau//main[-1]-tau == y
            else:
                denominator = ((1 << full)*y)//(-main[-1])
                assert denominator >> valuation(denominator) == y
            count += 1
    return count


segments = equations = seen_largest = rising_ends = 0
for x in list(range(1, 126, 2)) + list(range(10001, 10228, 2)):
    y = x
    path = []
    descents = 0
    for _ in range(24):
        z = 3*y+1
        r = valuation(z)
        y = z >> r
        path.append(r)
        segments += 1
        equations += check_segment(x, y, path)
        seen_largest = max(seen_largest, len(path))
        if r == 1:
            rising_ends += 1
        else:
            descents += 1
            if descents == 3:
                break


for m in range(4, 25):
    x = (1 << m)-3
    z = 3*x+1
    assert valuation(z) == 3
    y = z//8
    assert x+3 == 1 << m
    assert y+1 == 3*(1 << (m-3))
    assert 3*(x+3)-6+8-2 == 8*(y+1)
    assert -6+8-2 == 0

print('segments:', segments, 'shifted equations:', equations,
      'rising ends:', rising_ends, 'longest segment:', seen_largest)
print('exact excluded-shift counterexamples:', 21)
