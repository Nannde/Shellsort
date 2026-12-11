"""Exact first-collision refunds for coherent reverse deletion.

Applies existing first-collision identities; does not infer worst-case
cancellation from finite inputs or from unsigned distance alone.
"""
import json
from random import Random
from collections import Counter
from scratch_root_oct27_gray_prefix_module import execute
from scratch_root_oct27_reverse_cleanup_deletion import certificates,column_word
from scratch_root_oct27_gray_residue_record_compiler import word as gray_word
from scratch_root_oct27_deferred_matching_cleanup import cmp_distance
from scratch_root_oct27_cleanup_interval_price import check as interval_check


def normalize(x):
    ranks={v:i for i,v in enumerate(sorted(x))}
    return [ranks[v] for v in x]


def first_collision(z,t,Q):
    a=z[:]
    for clock,g in enumerate(Q):
        i,j=a.index(t),a.index(t+1)
        if i%g==j%g:
            sign=1 if i<j else -1
            end=max(i,j)
            chi=int(any(a[s]<t for s in range(end%g,end,g)))
            return sign,chi,clock
        execute(a,[g])
    raise AssertionError('the certified parent sorter must coalesce the ranks')


def refunds(x,y,Q,reverse=False):
    # Traverse a shortest numeric-label path FROM repaired y TO original x.
    target=normalize(x);z=normalize(y);D=cmp_distance(target,z)
    counts=Counter();steps=0
    while z!=target:
        position=[0]*len(z)
        for i,v in enumerate(z):position[v]=i
        rho=[target[position[t]] for t in range(len(z))]
        candidates=[t for t in range(len(z)-1) if rho[t]>rho[t+1]]
        t=candidates[-1] if reverse else candidates[0]
        sign,chi,clock=first_collision(z,t,Q)
        counts[(sign,chi)]+=1
        i,j=position[t],position[t+1]
        z[i],z[j]=z[j],z[i];steps+=1
    assert steps==D
    minus=counts[(-1,0)]+counts[(-1,1)]
    zero=counts[(-1,0)]+counts[(1,0)]
    BW=2*minus;BC=zero+2*counts[(-1,1)]
    a=x[:];b=y[:]
    cx=execute(a,Q);cy=execute(b,Q);assert a==b
    assert cx['moves']-cy['moves']==D-BW
    assert cx['comparisons']-cy['comparisons']==D-BC
    return dict(distance=D,move_refund=BW,comparison_refund=BC,
                negative_collisions=minus,zero_comparison_collisions=zero,
                edges=steps)


def check(source,baseline):
    n=len(source);reduced,certs=certificates(baseline)
    z=source[:];states=[];fees=[]
    for g in baseline:
        states.append(z[:]);fees.append(execute(z,[g]))
    original={m:sum(f[m] for f in fees) for m in ('moves','comparisons','scans')}
    totals=Counter();rows=[]
    for cert in certs:
        i,a,d=cert['index'],cert['a'],cert['d']
        x=states[i];y=x[:];repair=execute(y,[a])
        Q=[baseline[j]//d for j in cert['module']]
        D=BW=BC=edges=0
        for r in range(d):
            if not x[r::d]:continue
            out=refunds(x[r::d],y[r::d],Q)
            interval=interval_check(x[r::d],y[r::d],a//d)
            assert interval['distance']==out['distance']
            other=refunds(x[r::d],y[r::d],Q,True)
            assert (out['move_refund'],out['comparison_refund'])==(other['move_refund'],other['comparison_refund'])
            D+=out['distance'];BW+=out['move_refund'];BC+=out['comparison_refund'];edges+=out['edges']
        X=D-repair['moves'];s=repair['scans'];R=repair['moves']+s-repair['comparisons']
        totals.update(dict(cross_price=X,move_refund=BW,comparison_refund=BC,
                           scans_removed=s,records=R,geodesic_edges=edges))
        rows.append(dict(gap=a,parent=d,X=X,BW=BW,BC=BC))
    trial=source[:];actual=execute(trial,reduced);assert trial==sorted(source)
    assert actual['moves']==original['moves']+totals['cross_price']-totals['move_refund']
    assert actual['comparisons']==original['comparisons']+totals['cross_price']-totals['scans_removed']+totals['records']-totals['comparison_refund']
    assert actual['scans']==original['scans']-totals['scans_removed']
    return dict(n=n,baseline_passes=len(baseline),retained_passes=len(reduced),
                original=original,actual=actual,totals=dict(totals),deletions=rows)


if __name__=='__main__':
    rng=Random(271039);results=[]
    for n in (8,16,24,32,48,64):
        for family in ('column','rough_gray'):
            baseline=column_word(n) if family=='column' else gray_word(n,3,True)[0]
            for trial in range(6):
                x=list(range(n));rng.shuffle(x)
                results.append(dict(family=family,**check(x,baseline)))
    with open('scratch-root-oct27-signed-deletion-rebates-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(results=results,scope='exact same-input signed refunds, no uniform asymptotic cancellation bound'),f,indent=2)
    print(json.dumps(dict(histories=len(results),deletions=sum(len(r['deletions']) for r in results),
        geodesic_edges=sum(r['totals'].get('geodesic_edges',0) for r in results),
        examples=[r for r in results if r['n']==64][:1]+[r for r in results if r['n']==64 and r['family']=='rough_gray'][:1])))
