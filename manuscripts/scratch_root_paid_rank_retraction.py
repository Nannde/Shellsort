"""Exact same-modulus retained-rank retraction and paid credit transport.

No writes. Uses430's safe geometry and cycle certifier. Old modulus q is
retained even when a new gap is smaller; target is an induced subgraph.
Limits return UNKNOWN without claiming a price. Not a global budget.
"""
from fractions import Fraction
from scratch_root_anchored_rank_transfer import (
    build_anchored_rank_transfer, certify_cycle_price)


def _low(a):
    q=len(a)
    return {r+q*k for r in range(q) for k in range(a[r])}


def _binary(B,g):
    counts={}
    for i in B: counts[i%g]=counts.get(i%g,0)+1
    return {r+g*k for r,c in counts.items() for k in range(c)}


def _fee(a,r,word):
    q=len(a);B=_low(a);z=r+q*a[r];W=0
    for g in word:
        W+=z//g-sum(i<z and (z-i)%g==0 for i in B)
        zz=z%g+g*sum((z-i)%g==0 for i in B)
        B=_binary(B,g);z=zz
    return W


def build_paid_rank_retraction(generators,gap,word,*,max_states=1000,
                              max_window=4096,max_work=5000000):
    if type(gap) is not int or gap<=0:
        raise ValueError('Acquisition gap must be a positive integer')
    if type(max_work) is not int or max_work<0:
        raise ValueError('Work limit must be a nonnegative integer')
    word=tuple(word)
    if any(type(g) is not int or g<=0 for g in word):
        raise ValueError('Suffix gaps must be positive integers')
    unknown=lambda why:dict(status='UNKNOWN',reason=why)
    base=build_anchored_rank_transfer(generators,(),max_states=max_states,
                                     max_window=max_window)
    if base['status']!='exact':return unknown(base['reason'])
    q=base['q'];states=base['states'];index={a:i for i,a in enumerate(states)}
    if len(base['edges'])*base['frontierWindow']*(len(word)+3)>max_work:
        return unknown('retraction edge work limit')
    target_old=[u for u,a in enumerate(states)
                if all(a[(r+gap)%q]<=a[r]+(r+gap)//q for r in range(q))]
    target_index={u:v for v,u in enumerate(target_old)}
    target_states=[states[u] for u in target_old]
    vertex=[];offset=[];processed=[]
    for a in states:
        B=_binary(_low(a),gap);b=tuple(sum(i%q==r for i in B) for r in range(q))
        assert B==_low(b)
        c=min(b);bn=tuple(t-c for t in b)
        v=target_index[index[bn]]
        vertex.append(v);offset.append(c);processed.append(B)
    target_edges=[];lookup={}
    for u,v,r,_ in base['edges']:
        if u in target_index and v in target_index:
            uu=target_index[u];vv=target_index[v]
            lookup[(uu,r)]=len(target_edges)
            target_edges.append((uu,vv,r,_fee(states[u],r,word)))
    mapped=[];acquisition=[];full_edges=[]
    for u,v,r,_ in base['edges']:
        a=states[u];B=_low(a);z=r+q*a[r]
        znew=z%gap+gap*sum((z-i)%gap==0 for i in B)
        uu=vertex[u];s=znew%q
        target_a=target_states[uu]
        assert znew==s+q*(target_a[s]+offset[u])
        ei=lookup[(uu,s)];edge=target_edges[ei]
        assert edge[1]==vertex[v]
        w=z//gap-sum(i<z and (z-i)%gap==0 for i in B)
        assert w>=0
        full=w+edge[3]
        assert full==_fee(a,r,(gap,)+word)
        mapped.append(ei);acquisition.append(w);full_edges.append((u,v,r,full))
    for v,u in enumerate(target_old):assert vertex[u]==v and offset[u]==0
    target=dict(status='exact',q=q,generators=tuple(sorted(set(base['generators']+(gap,)))),
                word=word,states=target_states,edges=target_edges,
                start=target_index[base['start']],
                terminalByLengthResidue=[target_index[u] for u in base['terminalByLengthResidue']],
                scope='Induced stronger retained graph in the SAME old modulus')
    full=dict(base);full['edges']=full_edges;full['word']=(gap,)+word
    return dict(status='exact',gap=gap,word=word,source=base,target=target,
                full=full,vertexMap=vertex,commonPrefixOffset=offset,
                edgeMap=mapped,acquisitionMoveFees=acquisition,
                scope='Actual rank-path retraction with paid acquisition, not independent stage maxima')


def certify_paid_credit_transport(retraction,*,max_cycle_work=5000000):
    if retraction.get('status')!='exact':
        return dict(status='UNKNOWN',reason='retraction unavailable')
    target=retraction['target'];source=retraction['source']
    tc=certify_cycle_price(target,max_cycle_work=max_cycle_work)
    if tc['status']!='exact':return dict(status='UNKNOWN',reason='target price limit')
    p=tc['numerator'];d=tc['denominator'];H=tc['potentialScaled']
    deficit=[]
    for u,v,r,w in target['edges']:
        D=p+H[v]-H[u]-d*w
        assert D>=0;deficit.append(D)
    reduced=[]
    for ei,(u,v,r,_) in enumerate(source['edges']):
        R=d*retraction['acquisitionMoveFees'][ei]-deficit[retraction['edgeMap'][ei]]
        reduced.append((u,v,r,R))
    graph=dict(source);graph['edges']=reduced
    rc=certify_cycle_price(graph,max_cycle_work=max_cycle_work)
    if rc['status']!='exact':return dict(status='UNKNOWN',reason='signed credit price limit')
    increment=Fraction(rc['mean'])/d
    full_price=Fraction(tc['mean'])+increment
    # Explicitly verify the combined potential on every paid full edge.
    dd=rc['denominator'];nn=rc['numerator'];P=rc['potentialScaled']
    vm=retraction['vertexMap']
    combined=[dd*H[vm[u]]+P[u] for u in range(len(source['states']))]
    den=d*dd;num=p*dd+nn
    assert full_price==Fraction(num,den)
    for u,v,r,w in retraction['full']['edges']:
        assert den*w<=num+combined[v]-combined[u]
    return dict(status='exact',targetPrice=str(Fraction(tc['mean'])),
                paidIncrement=str(increment),fullPrice=str(full_price),
                targetCertificate=tc,signedCreditCertificate=rc,
                targetDeficitsScaled=deficit,signedCreditEdges=reduced,
                combinedPotentialScaled=combined,combinedDenominator=den,
                combinedNumerator=num,
                scope='Exact shared-history acquisition-minus-inherited-slack cycle price')
