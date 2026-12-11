"""Exact bounded common-source finite inversion optimization (Z3).

Finite cap is proved in380; constraints are332's full-period cone.
An exact result is reported ONLY when objective lower/upper agree.
This optimizes a source class, not worst actual word cost or all inputs.
"""
from heapq import heappop,heappush
import z3


def finite_inventory(F,N):
    d=len(F);q,b=divmod(N,d);count=[q+int(r<b) for r in range(d)]
    total=0
    for r in range(d):
        for s in range(r+1,d):
            delta=F[r]-F[s]
            if delta>0:
                t=min(delta,count[s]);total+=count[s]*t-t*(t-1)//2
            elif delta<0:
                t=min(-delta,max(count[r]-1,0));total+=count[r]*t-t*(t+1)//2
    return total


def constraints(d,gaps):
    edges={}
    for g in gaps:
        assert g>=1
        s=g%d;c=(g-1)//d
        if s:edges[s]=min(edges.get(s,c),c)
    return sorted(edges.items())


def center_sources(d,edges):
    D=[None]*d;D[0]=0;heap=[(0,0)]
    while heap:
        value,r=heappop(heap)
        if value!=D[r]:continue
        for s,c in edges:
            nxt=(r-s)%d;v=value+c
            if D[nxt] is None or v<D[nxt]:
                D[nxt]=v;heappush(heap,(v,nxt))
    if any(v is None for v in D):return None
    return [[D[(r-center)%d] for r in range(d)] for center in range(d)]


def optimize_source(N,d,gaps,timeout_ms=15000):
    assert N>=1 and d>=2
    m=(N+d-1)//d;cap=(d-1)*m;edges=constraints(d,gaps)
    centers=center_sources(d,edges)
    if centers:
        cap=min(cap,max(centers[0]))
    F=[z3.Int(f'F_{r}') for r in range(d)]
    solver=z3.Optimize();solver.set(timeout=timeout_ms)
    solver.add(*[z3.And(v>=0,v<=cap) for v in F],z3.Or(*[v==0 for v in F]))
    for s,c in edges:
        solver.add(*[F[r]-F[(r+s)%d]<=c for r in range(d)])
    q,b=divmod(N,d);n=[q+int(r<b) for r in range(d)]
    terms=[]
    # Exact threshold expansion of finite pair inventory, with no nonlinear
    # products of variables and no approximation of boundary/truncation.
    for r in range(d):
        for s in range(r+1,d):
            delta=F[r]-F[s]
            terms.extend((n[s]-k)*z3.If(delta>=k+1,1,0) for k in range(min(n[s],cap)))
            terms.extend((n[r]-k)*z3.If(delta<=-k,1,0) for k in range(1,min(n[r]-1,cap)+1))
    objective=z3.Sum(terms) if terms else z3.IntVal(0)
    handle=solver.maximize(objective)
    status=solver.check()
    row=dict(N=N,d=d,gaps=sorted(set(gaps)),heightCap=cap,status=str(status),
             scope='Common integer-cone finite inversion ONLY; no all-input/word-cost optimum')
    if status!=z3.sat:
        row['reason']=solver.reason_unknown();return row
    lower=solver.lower(handle);upper=solver.upper(handle)
    row.update(lower=str(lower),upper=str(upper))
    if not (z3.is_int_value(lower) and z3.is_int_value(upper) and lower.as_long()==upper.as_long()):
        row['exact']=False;return row
    model=solver.model();witness=[model.eval(v).as_long() for v in F]
    value=lower.as_long()
    assert finite_inventory(witness,N)==value
    assert min(witness)==0 and max(witness)<=cap
    assert all(witness[r]-witness[(r+s)%d]<=c for s,c in edges for r in range(d))
    row.update(exact=True,optimum=value,witness=witness)
    if centers:
        fees=[finite_inventory(v,N) for v in centers]
        row.update(bestSingleCenter=max(fees),singleCenterWitness=centers[fees.index(max(fees))])
    else:row['bestSingleCenter']=None
    return row


if __name__=='__main__':
    import json
    from pathlib import Path
    rows=[]
    for d,steps in [(4,[1,3]),(5,[1,2]),(6,[1,5]),(6,[1,2,3,4,5]),
                    (8,[1,2,3,4,5,6,7]),(8,[1,3]),(8,[2,6]),(10,[1,4]),
                    (10,list(range(1,10))),(12,[1,5])]:
        row=optimize_source(4*d,d,[d+s for s in steps])
        rows.append(row)
        Path('scratch-root-joint-finite-cone-optimizer-lab.json').write_text(json.dumps(
            dict(scope='Bounded exact solver reports. Only exact=true is an optimum; '
                       'source class only, no actual-cost upper.',rows=rows),indent=2),encoding='utf-8')
        print(json.dumps(row),flush=True)
    # With diameter1 the objective needs only one threshold per pair,
    # even at huge N. The ordinary finite array is NOT materialized.
    row=optimize_source(10**12,8,list(range(9,16)))
    rows.append(row)
    Path('scratch-root-joint-finite-cone-optimizer-lab.json').write_text(json.dumps(
        dict(scope='Bounded exact solver reports. Only exact=true is an optimum; '
                   'source class only, no actual-cost upper.',rows=rows),indent=2),encoding='utf-8')
    print(json.dumps(row),flush=True)
