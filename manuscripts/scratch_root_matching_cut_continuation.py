"""Bounded strict-Pratt-improvement search, warm-started by saved valid cuts.

Lift a separator at M<=N by declaring every distance>=M held. Solver statuses
are diagnostic only. Exact certificates are checked separately. A feasible
candidate never replaces a better incumbent. Input files are read before
writing the output, so a completed cut set can be resumed without restarts.
"""
import argparse
import json
from pathlib import Path
import time
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scratch_root_oct28_matching_cut_search import oracle,pratt,minimize_cut


def search(n,sources,seconds=60,max_rounds=500):
    start=time.monotonic();cuts=[];known=set();history=[]
    best=pratt(n);price=sum(n-g for g in best)
    for row in sources:
        m=row['n']
        if m>n:continue
        for item in row['cuts']:
            gapset=item['gaps'];state=item['state']
            if state is None:
                state,_,gapset=oracle(n,[h for h in range(1,n) if h not in gapset])
            else:
                state|=((1<<n)-1)^((1<<m)-1)
            if tuple(gapset) in known:continue
            assert state&1 and not state&2
            held=lambda h:h>=n or state>>h&1
            assert gapset==[h for h in range(1,n) if not held(h) and held(2*h) and held(3*h)]
            cuts.append((gapset,state));known.add(tuple(gapset))
    if not cuts:raise ValueError('provide a saved seed cut set')
    weights=np.arange(n-1,0,-1,dtype=float)
    stop='ROUND_LIMIT';candidate=None
    for turn in range(max_rounds):
        remaining=seconds-(time.monotonic()-start)
        if remaining<=0:stop='TIME_LIMIT';break
        mat=np.zeros((len(cuts)+1,n-1));lo=np.ones(len(cuts)+1);hi=np.full(len(cuts)+1,np.inf)
        for i,(gapset,_) in enumerate(cuts):mat[i,np.array(gapset)-1]=1
        mat[-1]=weights;lo[-1]=0;hi[-1]=price-1
        result=milp(weights,integrality=np.ones(n-1),bounds=Bounds(0,1),
                    constraints=LinearConstraint(mat,lo,hi),
                    options=dict(time_limit=min(3,remaining),mip_rel_gap=0))
        if result.x is None:
            stop='NUMERICAL_INFEASIBLE' if result.status==2 else 'NO_CANDIDATE_WITHIN_LIMIT'
            break
        A=[g for g in range(1,n) if result.x[g-1]>.5]
        selected_price=sum(n-g for g in A)
        assert selected_price<price and all(set(A)&set(F) for F,_ in cuts)
        state,word,F=oracle(n,A)
        history.append(dict(round=turn,selected_price=selected_price,cuts=len(cuts),
                            feasible=bool(state&2),solver_status=int(result.status)))
        if state&2:
            actual=sum(n-g for g in word)
            assert actual<price
            candidate=dict(word=word,scans=actual);best=word;price=actual
            stop='VERIFIED_IMPROVEMENT';break
        F,state=minimize_cut(n,F,state)
        assert tuple(F) not in known and not set(F)&set(A)
        cuts.append((F,state));known.add(tuple(F))
    return dict(n=n,status='VERIFIED_UPPER_ONLY',search_stop=stop,
                best_word=best,best_scans=price,pratt_scans=sum(n-g for g in pratt(n)),
                discovered_candidate=candidate,seconds=time.monotonic()-start,history=history,
                cuts=[dict(gaps=F,state=state) for F,state in cuts],
                scope='Numerical infeasibility is not an exact lower certificate.')


def exact_continue(seed,seconds=45,max_rounds=500):
    """Exact strict-improvement cover search; validate saved cuts independently."""
    n=seed['n'];cuts=[(c['gaps'],c['state']) for c in seed['cuts']]
    known={tuple(F) for F,_ in cuts};weights=[n-g for g in range(1,n)]
    best=pratt(n);price=sum(n-g for g in best);deadline=time.monotonic()+seconds
    started=time.monotonic();history=[];nodes=0;stop='ROUND_LIMIT';candidate=None
    def bits(mask):
        while mask:
            bit=mask&-mask;yield bit;mask^=bit
    def weight(bit):return weights[bit.bit_length()-1]
    def cover(cs,allowed,budget,chosen):
        nonlocal nodes
        nodes+=1
        if time.monotonic()>deadline:raise TimeoutError
        while True:
            cs=tuple(set(c&allowed for c in cs))
            if 0 in cs or budget<0:return None
            if not cs:return chosen
            one=next((c for c in cs if not c&(c-1)),None)
            if one is None:break
            budget-=weight(one);chosen|=one;allowed^=one
            cs=tuple(c for c in cs if not c&one)
        residual=weights.copy();lower=0
        for c in sorted(cs,key=lambda c:(c.bit_count(),min(weight(b) for b in bits(c)))):
            delta=min(residual[b.bit_length()-1] for b in bits(c));lower+=delta
            for b in bits(c):residual[b.bit_length()-1]-=delta
        if lower>budget:return None
        branch=min(cs,key=lambda c:c.bit_count());remaining=allowed
        for bit in sorted(bits(branch),key=weight):
            if weight(bit)<=budget:
                result=cover(tuple(c for c in cs if not c&bit),remaining^bit,
                             budget-weight(bit),chosen|bit)
                if result is not None:return result
            remaining^=bit
        return None
    try:
        for turn in range(max_rounds):
            masks=tuple(sum(1<<(g-1) for g in F) for F,_ in cuts)
            selected=cover(masks,(1<<(n-1))-1,price-1,0)
            if selected is None:stop='EXACT_COVER_EXHAUSTED';break
            A=[g for g in range(1,n) if selected>>(g-1)&1]
            assert sum(n-g for g in A)<price and all(set(A)&set(F) for F,_ in cuts)
            state,word,F=oracle(n,A)
            history.append(dict(round=turn,selected_price=sum(n-g for g in A),
                                cuts=len(cuts),feasible=bool(state&2),total_branch_nodes=nodes))
            if state&2:
                candidate=dict(word=word,scans=sum(n-g for g in word));best=word;price=candidate['scans']
                stop='VERIFIED_IMPROVEMENT';break
            F,state=minimize_cut(n,F,state)
            assert tuple(F) not in known and not set(F)&set(A)
            cuts.append((F,state));known.add(tuple(F))
    except TimeoutError:stop='TIME_LIMIT'
    return dict(n=n,status='PENDING_INDEPENDENT_AUDIT',search_stop=stop,best_word=best,best_scans=price,
                pratt_scans=sum(n-g for g in pratt(n)),discovered_candidate=candidate,
                seconds=time.monotonic()-started,branch_nodes=nodes,history=history,
                cuts=[dict(gaps=F,state=s) for F,s in cuts],
                scope='Exact candidate search; separately verify cut validity and optimum.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('n',type=int)
    p.add_argument('--seed',type=Path,action='append',required=True)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--seconds',type=float,default=60)
    p.add_argument('--exact',action='store_true',help='integer first-feasible-cover continuation at the same N')
    args=p.parse_args();sources=[]
    for path in args.seed:sources.extend(json.loads(path.read_text(encoding='utf-8')))
    if args.n<2 or args.seconds<0:raise ValueError('n>=2 and seconds>=0 required')
    if args.exact:
        candidates=[row for row in sources if row['n']==args.n]
        if not candidates:raise ValueError('exact continuation requires a saved same-size row')
        result=exact_continue(max(candidates,key=lambda row:len(row['cuts'])),args.seconds)
    else:result=search(args.n,sources,args.seconds)
    args.output.write_text(json.dumps([result],indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in ('cuts','history')}))
