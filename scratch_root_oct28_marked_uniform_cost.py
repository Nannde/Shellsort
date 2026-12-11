"""Exact original-uniform W/C/scans by one-marker ternary histories.

No current-state uniformity assumptions. Integer numerator over N!.
"""
from math import factorial
from fractions import Fraction
import argparse
import json


def marked_mean(n,word):
    word=tuple(word)
    assert n>=1 and all(1<=g<n for g in word)
    weights=[factorial(a)*factorial(n-1-a) for a in range(n)]
    W=[0]*len(word);R=[0]*len(word)
    for v in range(n):
        rest=[i for i in range(n) if i!=v]
        for mask in range(1<<(n-1)):
            a=[2]*n;a[v]=1
            for j,i in enumerate(rest):
                if mask>>j&1:a[i]=0
            weight=weights[mask.bit_count()]
            pos=v
            for t,g in enumerate(word):
                # Attribute moves to their larger original key. Count
                # entry inversions, not only the marker's net displacement.
                W[t]+=weight*sum(a[i]==0 for i in range(pos+g,n,g))
                R[t]+=weight*int(pos>=g and all(a[i]!=0 for i in range(pos-g,-1,-g)))
                r=pos%g
                next_pos=r+g*sum(a[i]==0 for i in range(r,n,g))
                for residue in range(g):
                    indices=list(range(residue,n,g))
                    values=sorted(a[i] for i in indices)
                    for i,val in zip(indices,values):a[i]=val
                assert a[next_pos]==1 and a.count(1)==1
                pos=next_pos
    den=factorial(n)
    B=[n-g for g in word]
    C=[W[t]+den*B[t]-R[t] for t in range(len(word))]
    assert all(W[t]<=C[t] and den*B[t]<=C[t] for t in range(len(word)))
    return dict(n=n,word=list(word),denominator=den,
                move_numerators=W,comparison_numerators=C,
                nonroot_record_numerators=R,scans=B,
                mean_moves=str(Fraction(sum(W),den)),
                mean_comparisons=str(Fraction(sum(C),den)),
                mean_total=str(Fraction(sum(W)+sum(C),den)+sum(B)),
                marked_originals=n*(1<<(n-1)))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('n',type=int)
    parser.add_argument('gaps',nargs='*',type=int)
    args=parser.parse_args();print(json.dumps(marked_mean(args.n,args.gaps)))
