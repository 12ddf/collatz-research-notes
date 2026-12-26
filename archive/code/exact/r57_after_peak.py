"""Finite identity checks and examples only, not asymptotic evidence."""
from fractions import Fraction as F
from itertools import product

def T(x):
    return (3*x+1)//2 if x%2 else x//2

def path(x, n):
    a = [x]
    for _ in range(n):
        a.append(T(a[-1]))
    return a

def word(a):
    b, p = 0, 0
    for i, x in enumerate(a[:-1]):
        if x % 2:
            b, p = 3*b+(1<<i), p+1
    assert a[-1]*(1<<(len(a)-1)) == 3**p*a[0]+b
    return b, p

def coupling():
    identities = jumps = 0
    for h in (1, 2, 8, 11, 24):
        for x in range(1, 513):
            n = 18
            u, v = path(x, n), path(x+h, n)
            q, c = 0, F(h)
            for i, (a,b) in enumerate(zip(u,v)):
                assert b == F(3)**q*a+c and c.denominator%2
                if i==n: break
                e, f = a%2, b%2
                assert (e^f)==c.numerator%2
                if q==0 and c and c.numerator%2:
                    for j in range(i+1, n):
                        if u[j]%2!=v[j]%2: continue
                        s,p = word(u[i:j+1])
                        t,m = word(v[i:j+1])
                        if p!=m: continue
                        g = 0
                        while j+g<n and u[j+g]%2==v[j+g]%2:
                            g += 1
                        assert s!=t and (3**p*(b-a)+t-s)%(2**(j-i+g))==0
                        jumps += 1
                q += f-e
                c = (3**f*c+f-F(3)**q*e)/2
                identities += 1
    print("affine recurrences", identities, "return congruences", jumps)

def examples():
    U = 1<<80
    # Force a genuine first-step Q witness, then find an upcrossing in a narrow band.
    m = 3**8
    # 32*(32*u-11)/27 = 211 mod 243
    a = (211*27+11*32)*pow(32*32,-1,m)%m
    u = U//2 + (a-U//2)%m
    if not u%2: u += m
    for i in range(256):
        r = u+2*m*i
        w = (32*r-11)//27
        z = (32*w-211)//243
        p = path(z,11)
        assert p[5]==w and p[-1]==T(r) and r not in p and z<r//2
        assert ''.join(str(x%2) for x in p[:-1])=='11111111100'
    print("early Q branches",256,"first (u,z)",u,(32*((32*u-11)//27)-211)//243)
    R = 1<<15
    t0 = (3**53).bit_length()-1-15
    assert (R<<t0)*100 <= 3**53*100 <= (R<<t0)*101
    bits, count = [], 0
    for i in range(1,t0+1):
        c = max(count,53*i//t0)
        while 3**c<2**i: c+=1
        bits.append(c-count)
        count = c
        if i<t0: assert 3**c<R<<i
    assert count==53 and set(bits)=={0,1}
    M = F(3**53,2**t0)
    while M>14:
        M /= 2
        bits.append(0)
    bits += [1]*(4 if M*F(3,2)**4<=48 else 3) + [0]*7
    # Construct the required odd start in the fixed ternary class.
    b = 0
    for i,e in enumerate(bits):
        if path(b,i)[-1]%2!=e: b += 2**i
    step = 1<<len(bits)
    U = 1<<256
    r = U//2+b+step*((a-U//2-b)*pow(step,-1,m)%m)
    p = path(r,len(bits))
    assert 100*2*r<101*U and r%m==a and [x%2 for x in p[:-1]]==bits
    d = next(i for i,h in enumerate(p) if 2*h<=r)
    assert d==len(bits) and 2*p[d-1]>r and 4*p[d-1]<3*r and p[d-2]==2*p[d-1]
    z = (2*p[d-1]-1)//3
    assert 2*z<r and z not in p[:d] and T(z)==p[d-1]
    early = (32*((32*r-11)//27)-211)//243
    assert path(early,11)[-1]==T(r) and r not in path(early,11)
    print("R",R,"a",t0,"t",d)
    for key,value in zip(("u","early z","y","v","late z","meeting"),(r,early,p[t0],p[d],z,p[d-1])):
        print(key, value)

def inverse():
    n = 10
    excluded = set()
    for t in range(1,n+1):
        for w in product((0,1),repeat=t):
            p = sum(w)
            if 10*3**p<9*2**t: continue
            b = 0
            for i,e in enumerate(w):
                if e: b = 3*b+2**i
            a = b*pow(2**t,-1,3**p)%3**p
            excluded.update(range(a,3**n,3**p))
    assert all(x%3 for x in excluded)
    assert F(len(excluded),3**n)<=F(1,3)+F(25,81)
    print("unit residues outside forbidden cylinders through length",n,2*3**(n-1)-len(excluded),"of",2*3**(n-1))

if __name__ == "__main__":
    coupling()
    inverse()
    examples()
