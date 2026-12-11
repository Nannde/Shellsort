"""Unregistered exact diagnostic of rank-cone tail dissipation matrices."""
from itertools import permutations
from fractions import Fraction as F
from scratch_root_ordinary_divisor_energy_bridge import pass_literal


def vectors(x,d):
    n=len(x);L=n//d
    basis=[]
    for tau in range(1,n+1):
        v=[n*int(x[i]>=tau)-i for i in range(n)]
        sums=[sum(v[i] for i in range(a,n,d)) for a in range(d)]
        basis.append([L*v[i]-sums[i%d] for i in range(n)])
    return basis


def main():
    checked=0;negative=None;psd2fail=None
    for n in [2,3,4,5,6]:
        for x in permutations(range(n)):
            for g in range(1,n):
                y=pass_literal(x,g)[0]
                for d in range(1,n):
                    if n%d:continue
                    a=vectors(x,d);b=vectors(y,d)
                    K=[[sum(u*v-p*q for u,v,p,q in zip(a[i],a[j],b[i],b[j]))
                        for j in range(n)] for i in range(n)]
                    assert all(K[i][i]>=0 for i in range(n))
                    for i in range(n):
                        for j in range(i+1,n):
                            if K[i][j]<0 and negative is None:
                                negative=dict(n=n,x=x,g=g,d=d,i=i,j=j,K=K)
                            if K[i][i]*K[j][j]<K[i][j]**2 and psd2fail is None:
                                psd2fail=dict(n=n,x=x,g=g,d=d,i=i,j=j,K=K)
                    checked+=1
    print(dict(checked=checked,negative=negative,psd2fail=psd2fail))


if __name__=='__main__':main()
