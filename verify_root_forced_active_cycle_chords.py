"""Independent supplemental actual omitted-chord obligation audit, no old drivers.

Writes only444chordaudit; base444 driver separately checks full histories.
"""
from collections import Counter
from itertools import combinations,permutations
from fractions import Fraction
from pathlib import Path
import json
from scratch_root_full_band_nested_elimination import (
    forced_active_cycle_chord,sparse_record_induced_six_cycle,full_band_nested_elimination)

ROOT=Path(__file__).resolve().parent


def connected(edges,L,R):
    seen={next(iter(L))};todo=list(seen)
    while todo:
        v=todo.pop();neighbors={q for p,q in edges if p==v}|{p for p,q in edges if q==v}
        for u in neighbors-seen:seen.add(u);todo.append(u)
    return seen==L|R


def main():
    counts=Counter();examples=[]
    for H in range(5,9):
        x=tuple(range(H,2*H))+tuple(range(H))
        full={(p,H+j) for p in range(H) for j in range(p,H)}
        for mask in range(1<<H):
            support={H+d for d in range(H) if mask>>d&1}
            selected={e for e in full if e[1]-e[0] in support}
            for k in ((3,4) if H<=7 else (3,)):
                for ll in combinations(range(H),k):
                    for rr in combinations(range(H,2*H),k):
                        L=set(ll);R=set(rr)
                        E={(p,q) for p in L for q in R if (p,q) in selected}
                        counts['completeSelectedSupportBalancedInducedSubsetScans']+=1
                        if len(E)!=2*k:continue
                        if not all(sum(p==l for p,q in E)==2 for l in L):continue
                        if not all(sum(q==r for p,q in E)==2 for r in R):continue
                        if not connected(E,L,R):continue
                        cc=forced_active_cycle_chord(x,H,E);assert cc['status']=='exact'
                        e=tuple(cc['chord']);assert e in full and e not in selected
                        assert cc['gap'] not in support
                        counts[f'completeInducedC{2*k}RealOmittedChordChecks']+=1
                        if len(examples)<4:examples.append(dict(H=H,support=sorted(support),cycle=sorted(E),chord=e))
    for p in range(3,9):
        for scale in (2,3,5):
            n=scale*4**(p-1);w=sparse_record_induced_six_cycle(p,n)
            cc=forced_active_cycle_chord(w['input'],n,w['selectedEdges'])
            assert cc['status']=='exact' and tuple(cc['chord']) in set(w['chords'])
            counts['growing412SourceForcedRealChordChecks']+=1
    # FULL band without the ACTUAL span barrier can contain C6. The
    # proposed completion chord lies at forbidden distance2m exactly.
    x=(4,2,5,6,0,3,1);invalid_barrier_input=x;m=3;L={0,1,2};R={4,5,6}
    E={(p,q) for p in L for q in R if m<=q-p<2*m and x[p]>x[q]}
    expected={(0,4),(0,5),(1,4),(1,6),(2,5),(2,6)}
    assert E==expected and connected(E,L,R)
    assert all(sum(p==l for p,q in E)==2 for l in L)
    assert all(sum(q==r for p,q in E)==2 for r in R)
    cc=forced_active_cycle_chord(x,m,E)
    assert cc['status']=='NOT_APPLICABLE' and tuple(cc['pair'])==(0,6)
    assert full_band_nested_elimination(x,m)['status']=='NOT_APPLICABLE'
    counts['explicitFullBandWithoutBarrierInducedC6Counterchecks']+=1
    # Duplicate/invalid cycles must not be accepted as arbitrary debt units.
    try:forced_active_cycle_chord(tuple(range(10)),5,{(0,5),(1,6)})
    except ValueError:counts['invalidCycleRejections']+=1
    else:raise AssertionError('Invalid cycle accepted')
    recoloring=[]
    for H in (2,3):
        x=tuple(range(H,2*H))+tuple(range(H))
        edges=tuple((p,H+j) for p in range(H) for j in range(p,H))
        totalE=totalD=wordsE=wordsD=0
        for word in permutations(edges):
            a=list(x);w=0
            for p,q in word:
                if a[p]>a[q]:a[p],a[q]=a[q],a[p];w+=1
            totalE+=w;wordsE+=1
        for word in permutations(range(H)):
            a=list(x);w=0
            for d in word:
                for p in range(H-d):
                    q=H+p+d
                    if a[p]>a[q]:a[p],a[q]=a[q],a[p];w+=1
            totalD+=w;wordsD+=1
        counts['completeExactRecoloringWordChecks']+=wordsE+wordsD
        recoloring.append(dict(H=H,randomEdgeMean=str(Fraction(totalE,wordsE)),
                               randomDiagonalColorMean=str(Fraction(totalD,wordsD))))
    assert any(row['randomEdgeMean']!=row['randomDiagonalColorMean'] for row in recoloring)
    audit=dict(section=444,leanVerified=False,
               scope='Constructive REAL omitted chord in selected inducedC6/C8; all-source412 separation; explicit failure without actual span barrier; no summed-cycle budget',
               counts=dict(counts),examples=examples,exactRecoloringMeans=recoloring,
               invalidBarrierWitness=dict(input=invalid_barrier_input,bandMinimum=m,inducedCycle=sorted(E),blockedChord=(0,6)))
    (ROOT/'scratch-root-forced-active-cycle-chord-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
