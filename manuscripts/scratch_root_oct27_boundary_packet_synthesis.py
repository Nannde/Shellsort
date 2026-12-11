"""Exact ordinary-input synthesis at the Q=H boundary of PR5.

Unroll standard complete insertion as a compare-exchange network. A loop
continued after insertion's first failure adds only inert comparisons,
so the arrays and successes are unchanged. A SAT model is replayed by
the independent literal packet analyzer before being saved.
"""
import json
import z3
from scratch_root_oct27_unit_reservoir_transport import passes
from scratch_root_oct27_return_packet_core import analyze


def synthesize(n=16, same_side=False):
    B=4
    solver=z3.Solver()
    solver.set(timeout=20000)
    original=[z3.Int('initial_'+str(i)) for i in range(n)]
    solver.add(z3.Distinct(original))
    solver.add(*[z3.And(x>=0,x<n) for x in original])
    pair=z3.Int('pair')
    solver.add(pair>=1,pair<=n-3)
    a=original[:]
    stage=0
    protected=False
    intended={(11,2,13):(1,0),(7,2,9):(0,-1),
              (13,0,13):(2,1),(9,0,9):(1,0)}
    start=(11,2,13)
    stop=(9,0,9)
    if same_side:
        intended={(11,0,11):(1,0),(7,0,7):(0,-1),
                  (13,7,20):(0,-1),(9,11,20):(1,0)}
        start=(11,0,11)
        stop=(9,11,20)
    seen=set()
    for H,C,v,g in passes(n,B):
        if H<4:
            break
        for i in range(g,n):
            for j in range(i,g-1,-g):
                left,right=j-g,j
                A,b=a[left],a[right]
                tag=(g,left,right)
                if tag in intended:
                    hi,lo=intended[tag]
                    solver.add(A==pair+hi,b==pair+lo)
                    seen.add(tag)
                elif protected:
                    solver.add(z3.Implies(A>b,z3.And(A!=pair,A!=pair+1,b!=pair,b!=pair+1)))
                if tag==start:
                    protected=True
                if tag==stop:
                    protected=False
                x,y=z3.Int('value_'+str(stage)+'_l'),z3.Int('value_'+str(stage)+'_r')
                stage+=1
                solver.add(x==z3.If(A>b,b,A),y==z3.If(A>b,A,b))
                a[left],a[right]=x,y
    assert seen==set(intended)
    status=solver.check()
    if status!=z3.sat:
        return dict(status=str(status),reason=solver.reason_unknown() if status==z3.unknown else None)
    model=solver.model()
    row=dict(n=n,B=B,input=[model[x].as_long() for x in original])
    result,events,packets=analyze(row)
    hits=[]
    for p in packets:
        if p['touches'] or len(p['impulses'])!=2:
            continue
        ids=[p['old'],*p['impulses'],p['new']]
        if [events[e]['gap'] for e in ids]==[11,7,13,9]:
            hits.append(dict(pair=p['pair'],gaps=[11,7,13,9],H=p['block'][0]))
    assert hits and result['original_two_impulse_core']>=1
    return dict(status='sat',witness=row,packets=hits,result=result,
                scope='literal finite witness of Q=H; not a global worst-case upper')


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--n',type=int,default=16)
    parser.add_argument('--same-side',action='store_true')
    args=parser.parse_args()
    result=synthesize(args.n,args.same_side)
    result.update(n=args.n,same_side=args.same_side)
    with open('scratch-root-oct27-boundary-packet-synthesis.json','w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
    print(json.dumps(result))
