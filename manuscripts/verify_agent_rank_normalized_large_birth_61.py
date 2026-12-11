"""Exact all-input large births for inverse-rank and inverse-LCA kernels."""
import json
import math
from pathlib import Path
from fractions import Fraction


def source(n):
    assert n>=4 and n&(n-1)==0
    k=n//2
    output=list(range(k-1,-1,-1))+list(range(n-1,k-1,-1))
    a=output[:]
    for i in range(1,k,2): a[i],a[i+k]=a[i+k],a[i]
    return a,output


def score(a,weight):
    return sum(weight(x,y) for i,x in enumerate(a) for y in a[i+1:] if x>y)


def sort_and_moves(a,q):
    b=a[:]
    moves=0
    for i in range(q,len(b)):
        key=b[i];j=i
        while j>=q and b[j-q]>key:
            b[j]=b[j-q];j-=q;moves+=1
        b[j]=key
    return b,moves


def main():
    rows=[]
    for m in range(2,9):
        n=1<<m;k=n//2
        a,b=source(n)
        actual,moves=sort_and_moves(a,k)
        assert actual==b and moves==n//4
        inv_scale=math.lcm(*range(1,n))
        inv=lambda x,y:inv_scale//(x-y)
        lca=lambda x,y:n//(1<<(x^y).bit_length())
        old_inv,new_inv=score(a,inv),score(b,inv)
        old_lca,new_lca=score(a,lca),score(b,lca)
        assert new_lca-old_lca==n*n*(m-2)//16
        assert new_lca==n*n*(m-1)//4
        assert old_lca==n*n*(3*m-2)//16
        inside=sum((k-t)*(inv_scale//t) for t in range(1,k,2))
        cross=sum(inv(x,y) for i,x in enumerate(a) for y in a[i+1:] if x>=k and y<k)
        assert new_inv-old_inv==inside-cross
        assert cross<=n*inv_scale
        rows.append(dict(n=n,q=k,moves=moves,
            inverse_gap_birth=float(Fraction(new_inv-old_inv,inv_scale)),
            inverse_gap_birth_numerator_bits=Fraction(new_inv-old_inv,inv_scale).numerator.bit_length(),
            inverse_gap_birth_denominator_bits=Fraction(new_inv-old_inv,inv_scale).denominator.bit_length(),
            inverse_LCA_old=str(Fraction(old_lca,n)),
            inverse_LCA_new=str(Fraction(new_lca,n)),
            inverse_LCA_birth=str(Fraction(new_lca-old_lca,n)),
            inverse_LCA_birth_per_move=str(Fraction(new_lca-old_lca,n*moves))))
    minimum_cases=[('inverse_gap_fixed_lag',[1,2,0],2,1,Fraction(1,2),Fraction(1)),
        ('inverse_LCA_fixed_lag',[2,0,1],2,1,Fraction(1,4),Fraction(1,2)),
        ('inverse_gap_global',[1,2,3,0],2,None,Fraction(11,6),Fraction(2)),
        ('inverse_LCA_global',[2,0,3,1],3,None,Fraction(3,4),Fraction(1))]
    minimum=[]
    for name,a,q,lag,old_expected,new_expected in minimum_cases:
        b,moves=sort_and_moves(a,q)
        weight=(lambda x,y:Fraction(1,x-y)) if 'gap' in name else (lambda x,y:Fraction(1,1<<(x^y).bit_length()))
        eval_score=(lambda arr:score(arr,weight)) if lag is None else (lambda arr:sum(weight(x,y) for x,y in zip(arr,arr[lag:]) if x>y))
        old,new=eval_score(a),eval_score(b)
        assert (old,new)==(old_expected,new_expected)
        minimum.append(dict(name=name,input=a,output=b,q=q,lag=lag,old=str(old),new=str(new)))
    audit=dict(all_checks_passed=True,scope='All-input only; alternating two-half source is not asserted retained-fine or full-prefix sorted.',
        exact_family='N=2^m,q=N/2,W=N/4; inverse-LCA birth=N(m-2)/16; inverse-gap birth=sum_odd_t(k-t)/t-cross, cross<=N',
        rows=rows,minimal_length_cases=minimum)
    Path('scratch-agent-rank-normalized-large-birth-audit-61.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit,indent=2))


if __name__=='__main__':main()
