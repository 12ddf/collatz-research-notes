"""Finite checks for R55. Run from the project root with Python 3. No data files."""
from collections import Counter
from fractions import Fraction as F
from math import comb

def T(x):
    return (3*x+1)//2 if x & 1 else x//2

def affine(s):
    for w in range(1 << s):
        B, q = 0, 0
        for i in range(s):
            if w >> i & 1:
                B = 3*B + (1 << i)
                q += 1
        yield q, B

def tv(c, d, total):
    return F(sum((c-d).values()), total)

def eta(p, s):
    c = Counter((q, B % 3**(p+q+1)) for q, B in affine(s))
    d = Counter({(q, (b+3**(q+p)) % 3**(q+p+1)): v
                 for (q, b), v in c.items()})
    return tv(c, d, 2**s)

def direct_eta(p, s):
    # One integer on each compatible binary cylinder for each of two inputs.
    both = []
    for x0 in (0, 3**p):
        counts = Counter()
        for m in range(1, 2**s+1):
            x, q = 3**(p+1)*m+x0, 0
            for _ in range(s):
                q += x & 1
                x = T(x)
            counts[q, x % 3**(q+p+1)] += 1
        both.append(counts)
    return tv(*both, 2**s)

def test_pairs():
    print("s eta(0,s) eta(1,s) eta(2,s)")
    for s in range(13):
        words = list(affine(s))
        assert len(set(words)) == 2**s
        assert 4*sum(B for q, B in words) == s*(1 << (2*s))
        assert Counter(q for q, B in words) == {q: comb(s,q) for q in range(s+1)}
        row = [eta(p,s) for p in range(3)]
        assert row == [direct_eta(p,s) for p in range(3)]
        print(s, *row)

def test_constants():
    # ln(2)<7/10 and log_2(17)<41/10, by Taylor and integer powers.
    assert 1 + F(7,10) + F(7,10)**2/2 + F(7,10)**3/6 > 2
    assert 17**10 < 2**41 and (1 << 200) > 10**60
    # exp(-t/200) <= 2^-200 at t >= 32768 since 200*0.7 < 32768/200.
    assert 200*F(7,10) < F(32768,200)
    eps = F(2,3)
    for j, b in enumerate((19,64,256,1024,4096,16384,289)):
        m = 32768*17**j
        square = F(21,10)*(40+F(82,10)*j)/m
        assert square <= (F(1,b)-F(2,10**60))**2
        if j < 6:
            eps /= b
    assert eps == F(2,19*3*2**50)
    assert m == 790939860992
    # geometric tail 16/(1-17/289)=17. ln(4/3)/2 >= 1/7 by atanh.
    R = F(14,10)*17*m*eps + F(24,2**100)
    print("m",m,"epsilon_at_m <=",eps)
    print("strict upper bounds in millionths for R and R/kappa:",
          1+int(R*10**6), 1+int(7*R*10**6))
    assert R < F(59,100000) and R*7 < F(42,10000)

def trial(y, R, b):
    M = F(1)
    for s in range(1,b+1):
        M *= F(3 if y & 1 else 1,2)
        y = T(y)
        if M < 1:
            return None
        if M >= R:
            return y
    return None

def success_words(R, b):
    stack = [(0,0,0)]
    while stack:
        s, q, B = stack.pop()
        if 3**q < 2**s:
            continue
        if 3**q >= R*2**s:
            yield s,q,B
        elif s < b:
            stack.extend(((s+1,q,B),(s+1,q+1,3*B+2**s)))

def test_marks():
    k, b = 16, 14
    U = 2**k
    print("k b R word_count fair_prob ternary_sum actual_successes distinct_endpoints")
    for R in (2,4,8,16):
        words = list(success_words(R,b))
        prob = sum(F(1,2**s) for s,q,B in words)
        cost = sum(F(1,3**q) for s,q,B in words)
        assert cost <= prob/R <= F(1,R*R)
        residues = {(3**q, B*pow(2**s,-1,3**q) % 3**q) for s,q,B in words}
        outputs = [z for y in range(U//2+1,U+1) if (z:=trial(y,R,b)) is not None]
        assert len(outputs) == prob*(U//2)
        for z in set(outputs):
            assert R*U//2 < z <= 2*R*U
            assert any(z % m == r for m,r in residues)
        print(k,b,R,len(words),prob,cost,len(outputs),len(set(outputs)))

if __name__ == "__main__":
    test_pairs()
    test_constants()
    test_marks()
