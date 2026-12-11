"""Exact periodic q-pass output and inversion length in O(d log^2 d).

Classical affine pair-length formula, implemented directly. No float phases.
Works for arbitrary gcd(q,d), with possibly nonzero cycle sums.
"""
import math


def inversions(values):
    def count(a):
        if len(a)<2:return a,0
        mid=len(a)//2
        left,L=count(a[:mid]);right,R=count(a[mid:])
        out=[];i=j=0;total=L+R
        while i<len(left) and j<len(right):
            if left[i]<right[j]:out.append(left[i]);i+=1
            else:out.append(right[j]);j+=1;total+=len(left)-i
        return out+left[i:]+right[j:],total
    return count(list(values))[1]


def ordered_dominance(lifts,residues):
    """#{i<j: lifts[i]<lifts[j], residues[i]>residues[j]} exactly."""
    n=len(lifts)
    ranks={r:j+1 for j,r in enumerate(sorted(residues))}
    r=[ranks[v] for v in residues]
    def count(lo,hi):
        if hi-lo<2:return 0
        mid=(lo+hi)//2
        total=count(lo,mid)+count(mid,hi)
        left=sorted(range(lo,mid),key=lifts.__getitem__)
        right=sorted(range(mid,hi),key=lifts.__getitem__)
        local={value:j+1 for j,value in enumerate(sorted(r[lo:hi]))}
        size=hi-lo
        bit=[0]*(size+1);i=0;inserted=0
        for j in right:
            while i<len(left) and lifts[left[i]]<lifts[j]:
                a=local[r[left[i]]]
                while a<=size:bit[a]+=1;a+=a&-a
                i+=1;inserted+=1
            prefix=0;a=local[r[j]]
            while a:prefix+=bit[a];a-=a&-a
            total+=inserted-prefix
        return total
    return count(0,n)


def cycle_length(y,P):
    pairs=[divmod(a,P) for a in y]
    lifts=[k for k,r in pairs];residues=[r for k,r in pairs]
    assert len(set(residues))==len(y)
    ordered=sorted(lifts);base=sum((2*j-len(y)+1)*a for j,a in enumerate(ordered))
    return base+inversions(residues)-2*ordered_dominance(lifts,residues)


def step(v,q):
    d=len(v)
    if max(v)-min(v)<=q:return v[:],0,0
    if all(q+v[(a+q)%d]-v[a]>0 for a in range(d)):
        return v[:],0,0
    g=math.gcd(q,d);T=d//g;P=T*q
    out=[None]*d;L=0
    for a0 in range(g):
        residues=[(a0+j*q)%d for j in range(T)]
        y=[v[a]+q*j for j,a in enumerate(residues)]
        L+=cycle_length(y,P)
        R=sorted(a%P for a in y)
        total=sum(y)-sum(R)
        assert total%P==0
        c,h=divmod(total//P,T)
        z=R[h:]+[a+P for a in R[:h]]
        z=[a+c*P for a in z]
        for j,a in enumerate(residues):out[a]=z[j]-q*j
        assert sum(out[a] for a in residues)==sum(v[a] for a in residues)
    assert None not in out and sum(out)==sum(v)
    assert len({(a+out[a])%d for a in range(d)})==d
    assert max(map(abs,out))<=max(map(abs,v))
    assert all(q+out[(a+q)%d]-out[a]>0 for a in range(d))
    drop=sum(a*a for a in v)-sum(a*a for a in out)
    assert drop>=0 and drop%(2*q)==0
    return out,L,drop//(2*q)
