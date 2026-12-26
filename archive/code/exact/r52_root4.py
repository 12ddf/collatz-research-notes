"""Certified intervals for shortcut inverse levels of 4. No floating point."""
import sys

Q = 10**24
def constant():
    # 1/2 log(4/3) = sum 1/(2 j 4^j)
    m = 55
    lo = sum(Q // (2*j*4**j) for j in range(1, m+1))
    return lo, lo + m + 1 + Q // (6*(m+1)*4**m)

def run(depth):
    lo, hi = constant()
    print("denominator", Q, "kappa bounds", lo, hi)
    print("n  count  min  lower_A  upper_A  sign(A-kappa)  #central  lower_central")
    layer = [(4, 0)]
    for n in range(depth + 1):
        a = sum(Q//x for x,k in layer)
        c = [x for x,k in layer if 2*k == n]
        b = a + len(layer)
        sign = '+' if a>hi else '-' if b<lo else '?'
        print(n, len(layer), min(x for x,k in layer), a, b, sign, len(c), sum(Q//x for x in c))
        if n == depth:
            break
        layer = [(2*x,k) for x,k in layer] + [((2*x-1)//3,k+1) for x,k in layer if x%3==2]

if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv)>1 else 40)

