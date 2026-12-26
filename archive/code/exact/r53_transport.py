"""Inverse layers of 4. All bounds use integers with outward rounding."""
from math import comb
from fractions import Fraction
Q = 10**25
D = 46
tables = []
for n in range(D + 1):
    if n == 0:
        tree = [(4, 0)]
    else:
        tree = [(2*x,k) for x,k in tree] + [((2*x-1)//3,k+1) for x,k in tree if x%3==2]
    lo, cnt = [0]*(n+1), [0]*(n+1)
    for x,k in tree:
        lo[k] += Q//x
        cnt[k] += 1
    tables.append((lo,[v+c for v,c in zip(lo,cnt)]))

def pay(n,k):
    # n - log2(3)*k >= (1-log2(3)/2)*n/2
    return 2**(2*n)*3**n >= 3**(4*k)

def extreme(n, H, side):
    return sum(Fraction(val*max(0,2**n - 2**H*3**k),2**n)
               for k,val in enumerate(tables[n][side]))

def display(a,b):
    scale = 10**12
    return "["+str((a*scale)//Q)+","+str(-((-b*scale)//Q))+"]"

print("Each interval is in units of 1e-12.")
print("n  A_n  B_n(1)  B_n(2)  B_n(3)")
for n in (6,12,16,18,20,22,24,28,32,36,40,44,46):
    print(n, display(*(sum(t) for t in tables[n])),
          *(display(*(extreme(n,H,i) for i in (0,1))) for H in (1,2,3)))
print("H  strict_drops_in_B  total_drop_in_B_through_layer_46")
for H in (1,2,3,4,5,6,8):
    def drop(n,side):
        return max(0,extreme(n,H,side)-extreme(n+1,H,1-side))
    print(H, sum(drop(n,0)>0 for n in range(D)),
          display(*(sum(drop(n,i) for n in range(D)) for i in (0,1))))
print("m  r  actual_central  short_prediction  relative_error_percent_interval")
for m in (8,12,16,20,22,23):
    for r in (m//2,m):
        a,b = (t[m] for t in tables[2*m])
        p,q = [Fraction(sum(val*comb(2*m-r,m-k)
                    for k,val in enumerate(t) if pay(r,k)),2**(2*m-r)) for t in tables[r]]
        print(m,r,display(a,b),display(p,q),[(100*p)//b-100, -((-100*q)//a)-100])


def c_bounds(n):
    lo,hi = 0,0
    for k,(a,b) in enumerate(zip(*tables[n])):
        if not b or 3**(16*k) >= 2**(15*n):
            continue
        # floor Q * (3^(16*k) / 2^(15*n))^(1/32)
        value = (Q**32 * 3**(16*k)) >> (15*n)
        left, right = 0, Q
        while right > left+1:
            mid = (right+left)//2
            if mid**32 <= value:
                left = mid
            else:
                right = mid
        lo += a*(Q-right)
        hi += b*(Q-left)
    return Fraction(lo,Q),Fraction(hi,Q)

coefs = [c_bounds(n) for n in range(D+1)]
print("n  C_n  sum_of_downward_changes_from_n_through_layer_46")
for n in (0,4,8,12,16,20,24,28,32,36,40,44,46):
    drop = [sum(max(0,coefs[i][side]-coefs[i+1][1-side]) for i in range(n,D))
            for side in (0,1)]
    print(n,display(*coefs[n]),display(*drop))

