"""Exact high-fit retained-fine birth in both rank-normalized d potentials."""
import json
from fractions import Fraction
from pathlib import Path
from verify_agent_rank_normalized_large_birth_61 import sort_and_moves


def family(M,N=None):
    assert M>=8 and M%4==0
    d,q,p,h=4,M-3,M+1,M-1
    if N is None:N=3*q+1
    assert N>=M
    a=[None]*M
    for i,v in ((0,0),(1,1),(2,5),(4,4),(6,2),(M-5,6),(M-1,3)):
        assert a[i] is None
        a[i]=v
    remaining=iter(range(7,M))
    for i in range(M):
        if a[i] is None:a[i]=next(remaining)
    a.extend(range(M,N))
    assert sorted(a)==list(range(N))
    assert all(a[i]<=a[i+g] for g in (p,h) for i in range(N-g))
    b,moves=sort_and_moves(a,q)
    expected=a[:];expected[2],expected[M-1]=expected[M-1],expected[2]
    assert b==expected and moves==1
    assert p%d==q%d==1 and h%d==3
    assert 3*q-h>=2*(p-q)
    pairs=set()
    for x in (2,M-1):
        for y in range(x%d,N,d):
            if x!=y:pairs.add(tuple(sorted((x,y))))
    deltas=dict(inverse_gap=Fraction(0),inverse_LCA=Fraction(0),span=0,count=0)
    kernels=dict(inverse_gap=lambda x,y:Fraction(1,x-y),
        inverse_LCA=lambda x,y:Fraction(1,1<<(x^y).bit_length()),
        span=lambda x,y:x-y,count=lambda x,y:1)
    for i,j in pairs:
        for name,kernel in kernels.items():
            old=kernel(a[i],a[j]) if a[i]>a[j] else 0
            new=kernel(b[i],b[j]) if b[i]>b[j] else 0
            deltas[name]+=new-old
    assert deltas['inverse_gap']>=Fraction(4,3)
    assert deltas['inverse_LCA']==(Fraction(1,2) if M==8 else Fraction(5,8))
    assert deltas['count']==0 and deltas['span']==-M//2
    inv=deltas['inverse_gap']
    return dict(M=M,N=N,d=d,q=q,p=p,h=h,moves=moves,
        affected_d_pairs=len(pairs),inverse_gap_birth=float(inv),
        inverse_gap_numerator_bits=inv.numerator.bit_length(),
        inverse_gap_denominator_bits=inv.denominator.bit_length(),
        inverse_gap_birth_exact=str(inv) if M<=32 else 'exact rational verified; bit lengths recorded',
        inverse_LCA_birth=str(deltas['inverse_LCA']),unweighted_Id_birth=deltas['count'],
        linear_Sd_birth=deltas['span'])


def main():
    rows=[family(M) for M in (8,12,16,32,128,8192)]
    rows[-1]['r']=128
    assert rows[-1]['M']>=16*rows[-1]['r']*rows[-1]['d']
    rows[-1]['high_fit_M_ge_16rd']=True
    rows[-1]['fine_mesh_decrement_le_2M_over_r']=rows[-1]['p']-rows[-1]['q']<=2*rows[-1]['M']/128
    audit=dict(all_checks_passed=True,scope='Retained p/h-sorted fine inputs, arbitrary initially d-defective ranks; only one short q inversion. No full-prefix or large-birth lower.',rows=rows)
    Path('scratch-agent-rank-normalized-retained-fine-birth-audit-61.json').write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps(audit,indent=2))


if __name__=='__main__':main()
