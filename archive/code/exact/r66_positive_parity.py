"""R66 finite layer check. Integer bin decisions, interval reciprocal weights."""
from bisect import bisect_right
from math import log, sqrt, erf, exp, pi
from collections import Counter

def T(x):
    return (3*x+1)//2 if x % 2 else x//2

def next_layer(old):
    new=[]
    for a in old:
        new.append(2*a)
        if a%3==2:
            x=(2*a-1)//3
            assert x>0 and x%2 and T(x)==a
            new.append(x)
    return new

def table(n,h):
    # b=2^h, Q=2^(n+2). floor(b log_3(Q/x)) equals
    # the largest k with x^b * 3^k <= Q^b.
    b=1<<h
    q=1<<(n+2)
    lim=q**b
    power=1
    neg=[]
    high=q
    while power<=lim:
        left,right=1,high
        cap=lim//power
        while left<right:
            mid=(left+right+1)//2
            if mid**b<=cap:
                left=mid
            else:
                right=mid-1
        high=left
        assert left**b<=cap<(left+1)**b
        neg.append(-left)
        power*=3
    return neg

def test_layer(xs,n):
    h=n//8
    b=1<<h
    q=1<<(n+2)
    neg=table(n,h)
    unit=1<<96
    cnt=Counter()
    w=[0]*b
    counts=[0]*b
    for i,x in enumerate(xs):
        k=bisect_right(neg,-x)-1
        assert k>=0
        if i%137==0:
            assert x**b*3**k<=q**b<x**b*3**(k+1)
            y=x
            for _ in range(n+2):
                assert y!=1
                y=T(y)
            assert y==1
        j=k%b
        w[j]+=unit//x
        counts[j]+=1
        cnt[k//b]+=1
    total=sum(w)
    assert sum(counts)==len(xs) and sum(cnt.values())==len(xs)
    assert len(set(xs))==len(xs)
    # Rigorously enclose the median under error <1 unit per point.
    idx=sorted((j for j in range(b) if counts[j]),key=w.__getitem__)
    for i,j in zip(idx,idx[1:]):
        assert w[i]+counts[i] < w[j]
    before=0
    for j in idx:
        if 2*(before+w[j])>total+len(xs):
            assert 2*(before+len(xs))<total
            break
        before+=w[j]
    else:
        raise ValueError("unresolved median")
    print(n,h,len(xs),len(idx),f"{total/unit:.8f}",j,
          f"{b*w[j]/(total*sqrt(h)*log(3,2)):.7f}")

def check_shift():
    # For any same-bin ordered pair, angular shift modulo log_2(3)
    # differs from its integer date shift by less than the bin length.
    # Compute bin labels by integer powers as in table(), at varying dates.
    b=16
    book={}
    pairs=0
    for x in range(1,901):
        dates=[]
        y=x
        while y!=1:
            dates.append(y)
            y=T(y)
        t=len(dates)
        q=1<<t
        z=1
        p=0
        while x**b*z*3<=q**b:
            z*=3
            p+=1
        assert z*x**b<=q**b
        for a,s,r in book.setdefault(p%b,[]):
            # cube of the log-period base cancels by the full turns
            left=(a*q)**b*3**(r-r%b)
            right=(x*(1<<s))**b*3**(p-p%b)
            assert left<3*right and right<3*left
            pairs+=1
        book[p%b].append((x,t,p))
    print("same-bin ordered-by-source pairs",pairs)

if __name__=="__main__":
    check_shift()
    print("N H sources occupied A_N median_bin scaled_median")
    layer=[4]
    for n in range(1,49):
        layer=next_layer(layer)
        if n in [16,24,32,40,48]:
            test_layer(layer,n)
    lo,hi=0.,5.
    for _ in range(60):
        v=(lo+hi)/2
        if erf(v/sqrt(2))-sqrt(2/pi)*v*exp(-v*v/2)<0.5: lo=v
        else: hi=v
    print("asymptotic reference (d1=1)",f"{(lo+hi)/(2-log(3,2))**1.5:.7f}")
