"""Exact candidate budget and executable XR16 single-batch compression."""
from math import isqrt


def smooth_below_ratio(n,d):
    values=set();a=1
    while a*d<n:
        b=a
        while b*d<n:values.add(b);b*=3
        a*=2
    return sorted(values,reverse=True)


def budget(n,G,q):
    G=list(G)
    if not G or not 2<=q<min(G) or max(G)>=n:raise ValueError('nonempty legal G and 2<=q<minG required')
    H={}
    for g in G:
        if g%q:H[g%q]=min(H.get(g%q,g),g)
    B=sum(n-g for g in G);m=min(G);J=len(H)
    upper=n*(len(smooth_below_ratio(n,q))+J*len(smooth_below_ratio(n,m)))
    return dict(q=q,m=m,original_scans=B,residue_count=J,representatives=sorted(H.values()),
                certified_scan_upper=upper)


def compile_batch(n,G,q,entry=(0,)):
    info=budget(n,G,q);S=set(entry);word=[]
    def add(g):
        for i in range(g,n):
            if i-g in S:S.add(i)
    for target in[q]+info['representatives']:
        for s in smooth_below_ratio(n,target):
            g=s*target
            if g in S:continue
            assert all(p>=n or p in S for p in(2*g,3*g))
            word.append(g);add(g)
    info.update(word=word,actual_scans=sum(n-g for g in word),closure=sorted(S))
    assert info['actual_scans']<=info['certified_scan_upper'] and all(g in S for g in G)
    return info


def family(L,q,residues):
    residues=sorted(set(residues));J=len(residues)
    if L<1 or not residues or not all(1<=r<q for r in residues):raise ValueError('invalid family')
    n=8*L*q;m=4*L*q
    G=[m+i*q+r for i in range(L) for r in residues]
    result=compile_batch(n,G,q)
    P=smooth_below_ratio(8*L,1)
    exact_new=q*(8*L*len(P)-sum(P)+4*L*J)-sum(residues)
    exact_old=q*J*L*(7*L+1)//2-L*sum(residues)
    assert result['actual_scans']==exact_new and result['original_scans']==exact_old
    result.update(n=n,L=L,residues=residues,G=G,
                  exact_worst_comparison_decrease=max(0,exact_old-2*exact_new),
                  simple_sufficient_half_budget=16*(len(P)+J)<=3*J*L)
    return result


def admissible(n,G,Knum=1,Kden=1):
    """Exact XR18 sufficient-budget choices; no claim about true optimum."""
    return [r for q in range(2,min(G)) if Kden*(r:=budget(n,G,q))['certified_scan_upper']<=Knum*r['original_scans']]
