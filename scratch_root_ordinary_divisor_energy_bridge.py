"""Exact arbitrary-N ordinary-input bridge for the full divisor energy ledger.

Ordered sentinels and rank-separated periodic blocks preserve EVERY actual
successful shift. Comparisons retain explicit ordinary roots/scans. This is
a deterministic all-input bridge, not probabilistic padding of INPUT laws.
"""
from fractions import Fraction as F
from scratch_root_multiperiod_energy_transport import atom_energies,energy,project
from scratch_root_divisor_atom_history_budget import actual_history


def validate_input(x):
    if sorted(x)!=list(range(len(x))):raise ValueError('rank permutation required')


def padded(x):
    validate_input(x);n=len(x)
    if n<1:raise ValueError('positive input size required')
    M=1<<max(1,(n-1).bit_length())
    return tuple(x)+tuple(range(n,M))


def pass_literal(x,g):
    if not isinstance(g,int) or g<1:raise ValueError('positive integer gap required')
    x=list(x);W=C=B=0
    for i in range(g,len(x)):
        value=x[i];j=i;B+=1
        while j>=g:
            C+=1
            if x[j-g]<value:break
            x[j]=x[j-g];j-=g;W+=1
        x[j]=value
    assert W<=C<=W+B
    return tuple(x),W,C,B


def cut_moments(x):
    validate_input(x);n=len(x);positions=[0]*n
    for i,r in enumerate(x):positions[r]=i
    out=[0];acc=0
    for t in range(1,n+1):
        acc+=positions[t-1]
        out.append(acc-t*(t-1)//2)
    assert all(m>=0 for m in out)
    assert 2*sum(out)==sum((r-i)**2 for i,r in enumerate(x))
    return tuple(out)


def rank_residue_charges(x,d):
    validate_input(x);M=len(x)
    if M%d:raise ValueError('physical divisor required')
    b=[]
    for t in range(1,M):
        b.append(tuple(sum(int(x[i]<t)-int(i<t) for i in range(a,M,d)) for a in range(d)))
    z=tuple(-sum(row[a] for row in b) for a in range(d))
    assert z==tuple(sum(x[i]-i for i in range(a,M,d)) for a in range(d))
    return dict(charges=z,binary_count_differences=tuple(b),projection_energy=F(d,M)*sum(a*a for a in z))


def full_history(x,word,alpha=1):
    validate_input(x);word=tuple(word);n=len(x);y=padded(x);M=len(y);v=tuple(r-i for i,r in enumerate(y))
    periodic=actual_history(v,word,alpha)
    actual=tuple(x);pad=y;rows=[];W=C=B=0
    for j,g in enumerate(word):
        actual,w,c,b=pass_literal(actual,g)
        pad,wp,cp,bp=pass_literal(pad,g)
        assert pad==actual+tuple(range(n,M)) and w==wp
        assert cp-c==bp-b
        assert w==periodic['rows'][j]['W']
        W+=w;C+=c;B+=b
        rows.append(dict(g=g,W=w,C=c,scans=b,padded_C=cp,padded_scans=bp))
    assert tuple(pad[i]-i for i in range(M))==periodic['output']
    assert W<=C<=W+B
    return dict(output=actual,W=W,C=C,scans=B,period=M,periodic=periodic,rows=rows)


def direct_sum(x,y):
    validate_input(x);validate_input(y)
    return tuple(x)+tuple(a+len(x) for a in y)


def direct_sum_history(x,y,word):
    word=tuple(word);left=tuple(x);right=tuple(y);joint=direct_sum(x,y);rows=[]
    for g in word:
        record_boundary=0
        for j,value in enumerate(right):
            if len(left)+(j%g)<g:continue
            if all(right[t]>value for t in range(j%g,j,g)):record_boundary+=1
        left,wl,cl,bl=pass_literal(left,g)
        right,wr,cr,br=pass_literal(right,g)
        joint,w,c,b=pass_literal(joint,g)
        scan_boundary=b-bl-br
        assert record_boundary>=scan_boundary>=0 and joint==direct_sum(left,right)
        assert w==wl+wr and c==cl+cr+record_boundary
        rows.append(dict(g=g,W=w,C=c,scans=b,comparison_boundary=record_boundary,
                         scan_boundary=scan_boundary))
    return dict(output=joint,rows=rows)
