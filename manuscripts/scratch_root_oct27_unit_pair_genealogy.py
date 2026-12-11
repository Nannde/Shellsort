"""Literal adjacent-numeric-pair inversion births and later consumptions.

Tracks key identities, not fixed-site inversion tokens. Every event uses
the compiled complete word and exact real microexchange order.
"""
import json
from verify_root_oct27_gray_wholeword_witnesses import gray


def analyze(row):
    n,B=row['n'],row['B'];a=row['input'][:]
    pos=[0]*n
    for i,v in enumerate(a):pos[v]=i
    # Pair index k denotes (k+1,k). Inverted iff pos[k+1]<pos[k].
    inverted=[pos[k+1]<pos[k] for k in range(n-1)]
    origin=[-1 if x else None for x in inverted]
    seen=set();events=[];births=[];deaths=[];consumed=[]
    c=1
    while c<n:c*=B
    while c>1:
        H=c//B
        for g in gray(c):
            if not H<=g<min(c,n):continue
            bad=g==3*(g&-g) and 3*g<c
            gaps=[g]
            if bad:
                gaps=[];h=g
                while h<c:gaps.append(h);h*=3
                gaps.reverse()
            for h in gaps:
                if h>=n:continue
                for i in range(h,n):
                    j=i
                    while j>=h and a[j-h]>a[j]:
                        left,right=j-h,j;A,b=a[left],a[right];delta=A-b
                        eid=len(events)
                        touched={v for key in (A,b) for v in (key-1,key) if 0<=v<n-1}
                        before={k:pos[k+1]<pos[k] for k in touched}
                        if delta==1:
                            k=b;assert before[k] and origin[k] is not None
                            consumed.append(dict(event=eid,pair=k,repeat=k in seen,
                                                 birth_event=origin[k],gap=h,H=H))
                            seen.add(k)
                        a[left],a[right]=b,A;pos[b]=left;pos[A]=right
                        born=[];dead=[]
                        for k in touched:
                            after=pos[k+1]<pos[k]
                            if after and not before[k]:
                                # Only neighbors numerically outside [b,A] can be born.
                                assert k in (b-1,A)
                                lag=pos[k]-pos[k+1]
                                assert 0<lag<h
                                origin[k]=eid
                                born.append(k)
                                births.append(dict(event=eid,pair=k,lag=lag,parent_gap=h,parent_span=delta))
                            elif before[k] and not after:
                                dead.append(k)
                                deaths.append(dict(event=eid,pair=k,own=delta==1 and k==b,
                                                   birth_event=origin[k]))
                                origin[k]=None
                            inverted[k]=after
                        assert len(born)<=2
                        assert all(inverted[k]==(pos[k+1]<pos[k]) for k in range(n-1))
                        events.append(dict(gap=h,span=delta,born=born,dead=dead))
                        j-=h
        c=H
    assert a==list(range(n)) and not any(inverted)
    initial=sum(row['input'].index(k+1)<row['input'].index(k) for k in range(n-1))
    assert initial+len(births)==len(deaths)
    repeats=[r for r in consumed if r['repeat']]
    assert all(r['birth_event']>=0 for r in repeats)
    for r in repeats:
        parent=events[r['birth_event']]
        assert r['pair'] in parent['born']
    return dict(n=n,B=B,moves=len(events),unit_exchanges=len(consumed),
                repeated_unit_exchanges=len(repeats),initial_unit_inversions=initial,
                births=len(births),deaths=len(deaths),
                repeats_born_by_unit=sum(events[r['birth_event']]['span']==1 for r in repeats),
                repeats_born_by_nonunit=sum(events[r['birth_event']]['span']>1 for r in repeats),
                repeat_gap_not_less_than_parent=sum(r['gap']>=events[r['birth_event']]['gap'] for r in repeats),
                longest_birth_to_consumption=max((r['event']-r['birth_event'] for r in repeats),default=0))


if __name__=='__main__':
    rows=[json.loads(s) for s in open('scratch-root-oct27-gray-wholeword-witnesses.jsonl',encoding='utf-8-sig')]
    results=[analyze(r) for r in rows]
    out=dict(histories=len(results),results=results,
             scope='exact genealogy on finite actual histories, no general congestion bound')
    with open('scratch-root-oct27-unit-pair-genealogy-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(histories=len(results),largest=[r for r in results if r['n']==256])))
