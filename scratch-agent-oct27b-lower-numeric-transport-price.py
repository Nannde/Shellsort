"""Fresh literal checks of NT1 and its sharp finite one-exchange family."""
from itertools import permutations
from collections import Counter, defaultdict
from random import Random
from pathlib import Path
import json


def inversions(a):
    return sum(a[i] > a[j] for i in range(len(a)) for j in range(i+1,len(a)))


def actual_pass(a, g, lo, hi):
    a=list(a); outside=one=inside=W=C=0
    for root in range(g,len(a)):
        at=root
        while at>=g:
            C+=1
            if a[at-g]<a[at]: break
            first=lo<=a[at-g]<hi; second=lo<=a[at]<hi
            one+=first!=second; inside+=first and second
            outside+=not first and not second
            a[at-g],a[at]=a[at],a[at-g]
            at-=g; W+=1
    assert W==one+inside+outside
    return a,dict(moves=W,comparisons=C,scans=max(0,len(a)-g),one=one,inside=inside,outside=outside)


def transport(a,g,lo,hi):
    sites=[i for i,v in enumerate(a) if lo<=v<hi]
    canonical=list(a)
    for i,v in zip(sites,range(lo,hi)): canonical[i]=v
    out,bill=actual_pass(canonical,g,lo,hi)
    assert bill['inside']==0
    target=[i for i,v in enumerate(out) if lo<=v<hi]
    inputgroups=defaultdict(list); outputgroups=defaultdict(list)
    for rank,i in enumerate(sites): inputgroups[i%g].append(rank)
    for rank,i in enumerate(target): outputgroups[i%g].append(rank)
    permutation=[None]*len(sites)
    for residue,group in inputgroups.items():
        assert len(group)==len(outputgroups[residue])
        for source,dest in zip(group,outputgroups[residue]): permutation[dest]=source
    assert permutation==[v-lo for v in out if lo<=v<hi]
    assert inversions(permutation)<=min(g-1,len(sites)-1)*bill['one']
    return permutation,bill,tuple((i,v) for i,v in enumerate(out) if not lo<=v<hi)


def main():
    totals=Counter(); rows=[]; rng=Random(27102703)
    for n in range(2,8):
        samples=permutations(range(n)) if n<=6 else (rng.sample(range(n),n) for _ in range(250))
        for a in samples:
            for lo in range(n-1):
                for hi in range(lo+2,n+1):
                    for g in range(1,n+2):
                        tau,canonical,endpoints=transport(a,g,lo,hi)
                        out,bill=actual_pass(a,g,lo,hi)
                        assert bill['one']==canonical['one']
                        assert tuple((i,v) for i,v in enumerate(out) if not lo<=v<hi)==endpoints
                        sites=[i for i,v in enumerate(a) if lo<=v<hi]
                        groups=defaultdict(list)
                        for slot,i in enumerate(sites): groups[i%g].append(slot)
                        abstract=[a[i] for i in sites]
                        for group in groups.values():
                            for slot,v in zip(group,sorted(abstract[slot] for slot in group)): abstract[slot]=v
                        predicted=[abstract[i] for i in tau]
                        assert predicted==[v for v in out if lo<=v<hi]
                        totals.update(pass_templates=1,moves=bill['moves'],comparisons=bill['comparisons'],scans=bill['scans'],transport_inversions=inversions(tau))
    for m in [2,3,4,7,16,31,64]:
        sharp=[]
        for name,child in [('erase',[m]+list(range(1,m))),('create',list(range(1,m+1)))]:
            a=child+[0]; before=inversions(child)
            out,bill=actual_pass(a,m,1,m+1); after=inversions([v for v in out if v])
            assert bill['moves']==bill['one']==1 and bill['inside']==0
            assert after-before== (m-1 if name=='create' else 1-m)
            final,tail=actual_pass(out,1,1,m+1)
            assert final==list(range(m+1)) and tail['moves']==after
            sharp.append(dict(direction=name,child_inversions_before=before,child_inversions_after=after,first_pass=bill,real_gap_one_tail=tail))
        rows.append(dict(m=m,gap=m,sharp=sharp))
    for m in range(2,17):
        for g in range(2,17):
            if g<=m:
                a=list(range(1,m+1)); a.insert(g,0)
            else:
                a=list(range(1,g+1))+[0]
            tau,bill,_=transport(a,g,1,m+1)
            assert bill['moves']==bill['one']==1 and bill['inside']==0
            assert inversions(tau)==min(g-1,m-1)
            totals['sharp_parameter_pairs']+=1
    result=dict(scope='NT1 is proved for every finite coarse template; these are independent literal one-pass and completed-word checks.',totals=dict(totals),sharp_families=rows)
    Path('scratch-agent-oct27b-lower-numeric-transport-price-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),sharp_families=len(rows))))


if __name__=='__main__': main()
