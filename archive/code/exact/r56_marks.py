"""Reproducible integer checks for R56. No trajectory verdicts are inferred."""
from collections import Counter,defaultdict
from itertools import product

def T(x):
    return (3*x+1)//2 if x&1 else x//2

def travel(z, t):
    for _ in range(t):
        z = T(z)
    return z

def affine(w):
    B = p = 0
    for i,bit in enumerate(w):
        if bit:
            B = 3*B+2**i
            p += 1
    return p,B

def local_multiplicity(i):
    U=2**i
    real=Counter()
    for x in range(U//2+1,U+1):
        y=x
        for t in range(i+1):
            if y<=U//2: break
            real[y]+=1
            y=T(y)
    by_words=Counter()
    for t in range(i+1):
        for w in product((0,1),repeat=t):
            p,B=affine(w)
            # Invert the true binary word at each possible source depth.
            r=-B*pow(3**p,-1,2**t)%(2**t)
            for x in range(U//2+1+(r-U//2-1)%(2**t),U+1,2**t):
                n=x
                for bit in w:
                    assert (n&1)==bit
                    n=T(n)
                    if n<=U//2:break
                else:
                    assert 2**t*n==3**p*x+B
                    by_words[n]+=1
    assert real==by_words
    print("visits",i,"pairs",sum(real.values()),"targets",len(real),
          "max",max(real.values()),"fourth",sum(x**4 for x in real.values()))

def hit(x,R,b):
    y=x
    P=1
    for t in range(1,b+1):
        if y&1:P*=3
        y=T(y)
        if P<2**t:return
        if P>=R*2**t:return y

def trial(k,R,b):
    U=2**k
    origins=defaultdict(list)
    for x in range(U//2+1,U+1):
        y=hit(x,R,b)
        if y is not None:
            origins[y].append(x)
    # Finite arrival times only. Evaluate both protected tests twice.
    ys=set(origins)
    zmin={}
    zunit={}
    for z in range(1,U+1):
        w=z
        for _ in range(b+1):
            if w in ys:
                zmin.setdefault(w,z)
                if z%3:zunit.setdefault(w,z)
            w=T(w)
    def inverse_min(y):
        best=bestunit=U+1
        layer={y}
        for _ in range(b+1):
            prev=set()
            for z in layer:
                best=min(best,z)
                if z%3:bestunit=min(bestunit,z)
                prev.add(2*z)
                if z%3==2:prev.add((2*z-1)//3)
            layer=prev
        return best,bestunit
    for y in ys:
        assert inverse_min(y)==(zmin[y],zunit.get(y,U+1))
    counts=[sum(zmin[y]<=U//d for y in ys) for d in (2,4,8,16)]
    print("short",k,R,b,"successes",sum(map(len,origins.values())),"targets",len(ys),
          "min",sum(zmin[y] in origins[y] for y in ys),
          "unit-min",sum(zunit.get(y) in origins[y] for y in ys),"small",counts)

def fork():
    valid=0
    for x in range(1,2**17):
        n=x
        code=[]
        for _ in range(6):
            code.append(n&1)
            n=T(n)
        works=(code==[1,1,1,1,0,0])
        assert works==(x%64==15)
        if not works: continue
        u=(27*x+11)//32
        assert (27*x+11)%32==0 and u%3==1 and u%2==1
        assert n==T(u)==(81*x+65)//64
        assert all(travel(x,i) not in (u,n) for i in range(6))
        valid+=1
    print("111100 checked",valid,"instances")
    # Explicit separate arms at finite size, including a smaller initial z.
    for z in range(1,2**21):
        xp=hit(z,4,18)
        if xp is None or xp%64!=15:continue
        u=(27*xp+11)//32
        k=(u-1).bit_length()
        U=2**k
        if not 61*U < 400*z < 64*U:continue
        y=hit(u,8,25)
        if y is None:continue
        arm=[z]
        while arm[-1]!=xp:arm.append(T(arm[-1]))
        for _ in range(6):arm.append(T(arm[-1]))
        if u in arm:continue
        assert arm[-1]==T(u) and T(u) not in arm[:-1] and z*2<=u
        print("fork k",k,"z",z,"xp",xp,"u",u,"meet",T(u),"target",y)
        print("z-arm",*arm)
        return
    raise AssertionError("no small example")

if __name__=="__main__":
    for i in (6,9,12):local_multiplicity(i)
    for R in (2,4,8):trial(14,R,14)
    fork()
