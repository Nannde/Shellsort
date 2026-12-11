"""Boundary-free intrinsic cycle envelopes by real rank-separated blocks.

No file writes. Existing registered graph code is imported read-only.
Any retained modulus q in S may be used, not just min(generators).
Returns UNKNOWN without a bound at resource limits. A provided all-edge
dual is checked before its finite-N homogeneous upper is exposed.
"""
from collections import deque
from fractions import Fraction
from heapq import heappop,heappush
from math import gcd
from scratch_root_anchored_rank_transfer import _ideal,_edge_fee,certify_cycle_price
from scratch_root_deterministic_rank_state_cooling import moment


def graph_at_modulus(generators,word=(),*,modulus=None,objective='moves',
                     max_modulus=16,max_states=2000,max_window=4096,
                     max_work=10000000):
    gens=tuple(sorted(set(generators)));word=tuple(word)
    if not gens or any(type(g) is not int or g<1 for g in gens+word):
        raise ValueError('positive retained generators and gaps required')
    d=0
    for g in gens:d=gcd(d,g)
    if d!=1:raise ValueError('cofinite retained entry required')
    if objective not in ('moves','energy'):raise ValueError('moves or energy objective required')
    q=min(gens) if modulus is None else modulus
    if type(q) is not int or q<1:raise ValueError('positive modulus required')
    unknown=lambda reason:dict(status='UNKNOWN',reason=reason,value=None)
    if q>max_modulus:return unknown('modulus budget')
    ws=[None]*q;ws[0]=0;heap=[(0,0)];work=0
    while heap:
        value,r=heappop(heap)
        if ws[r]!=value:continue
        for g in gens:
            work+=1
            if max_work is not None and work>max_work:return unknown('Apéry work budget')
            s=(r+g)%q;z=value+g
            if ws[s] is None or z<ws[s]:ws[s]=z;heappush(heap,(z,s))
    # Verify the claimed modulus really belongs to S by ordinary coin DP.
    flags=[True]+[False]*q
    for value in range(1,q+1):flags[value]=any(g<=value and flags[value-g] for g in gens)
    if not flags[q]:raise ValueError('modulus is not held by the retained semigroup')
    H=(max(ws)+q-1)//q;window=q*(H+1)
    if window>max_window:return unknown('frontier window budget')
    states=[(0,)*q];index={states[0]:0};todo=deque([states[0]]);edges=[]
    if max_states<1:return unknown('state budget')
    while todo:
        a=todo.popleft();u=index[a]
        for r in range(q):
            raw=tuple(v+int(s==r) for s,v in enumerate(a))
            if not _ideal(raw,gens):continue
            common=min(raw);b=tuple(v-common for v in raw)
            assert max(b)<=H
            if b not in index:
                if len(states)>=max_states:return unknown('state budget')
                index[b]=len(states);states.append(b);todo.append(b)
            work+=max(1,len(word))*window
            if max_work is not None and work>max_work:return unknown('edge work budget')
            fee=_edge_fee(a,r,word)[0] if objective=='moves' else moment(b)
            edges.append((u,index[b],r,fee))
    terminals=[index[tuple(int(i<r) for i in range(q))] for r in range(q)]
    return dict(status='exact',q=q,generators=gens,word=word,objective=objective,
                apery=tuple(ws),states=states,edges=edges,start=0,
                terminalByLengthResidue=terminals,heightBound=H,frontierWindow=window,work=work)


def check_homogeneous_dual(graph,cert,n):
    """Any all-edge dual gives a finite-N upper WITHOUT endpoint oscillation.

    The mathematical justification uses q real copies of the entire input.
    This check does not require that the price be the optimal cycle mean.
    """
    if graph.get('status')!='exact' or cert.get('status')!='exact':
        return dict(status='UNKNOWN',bound=None,reason='graph/certificate unavailable')
    if type(n) is not int or n<1:raise ValueError('positive length required')
    V=len(graph['states']);H=cert.get('potentialScaled')
    try:rho=Fraction(cert['mean'])
    except (KeyError,ValueError,ZeroDivisionError):
        return dict(status='REJECTED',bound=None,reason='invalid price')
    if not isinstance(H,(list,tuple)) or len(H)!=V or any(type(v) is not int for v in H) or rho<0:
        return dict(status='REJECTED',bound=None,reason='invalid dual shape/price')
    den=rho.denominator;num=rho.numerator
    if not all(den*w<=num+H[v]-H[u] for u,v,r,w in graph['edges']):
        return dict(status='REJECTED',bound=None,reason='all-edge inequality failed')
    multiplier=2 if graph['objective']=='energy' else 1
    upper=multiplier*rho*n
    result=dict(status='PROVED_HOMOGENEOUS_ALL_LENGTH',n=n,rho=rho,bound=upper,
                objective='Q' if multiplier==2 else 'moves',
                scope='ALL actual retained inputs, no endpoint/dual-oscillation constant')
    if multiplier==1:
        scans=sum(max(0,n-g) for g in graph['word'])
        result.update(scans=scans,comparison_upper=upper+scans,total_upper=2*upper+2*scans)
    return result


def intrinsic_cycle_certificate(graph,*,max_cycle_work=5000000,max_cells=1500000):
    if graph.get('status')!='exact':return dict(status='UNKNOWN',reason='graph unavailable')
    cert=certify_cycle_price(graph,max_cycle_work=max_cycle_work,max_cells=max_cells)
    if cert['status']!='exact':return cert
    assert check_homogeneous_dual(graph,cert,1)['status']=='PROVED_HOMOGENEOUS_ALL_LENGTH'
    return dict(cert,scope='intrinsic sup over ALL finite retained inputs of objective per key; '
                'independent of the retained modulus')


def rank_separated_sum(blocks):
    blocks=tuple(tuple(x) for x in blocks);out=[];offset=0
    for x in blocks:
        if tuple(sorted(x))!=tuple(range(len(x))):raise ValueError('ordinary rank blocks required')
        out.extend(v+offset for v in x);offset+=len(x)
    return tuple(out)


def closed_replica_walk(graph,x):
    """q real copies of x; exact normalized closed path with actual edge fees."""
    if graph.get('status')!='exact':return dict(status='UNKNOWN',path=None)
    x=tuple(x);n=len(x);q=graph['q']
    if not n or tuple(sorted(x))!=tuple(range(n)):raise ValueError('nonempty rank input required')
    if not all(x[i]<x[i+g] for g in graph['generators'] for i in range(n-g)):
        raise ValueError('input does not hold retained orders')
    big=rank_separated_sum((x,)*q);positions=[0]*len(big)
    for i,v in enumerate(big):positions[v]=i
    index={a:u for u,a in enumerate(graph['states'])}
    edge_index={(u,r):(j,v,w) for j,(u,v,r,w) in enumerate(graph['edges'])}
    counts=[0]*q;u=graph['start'];path=[];fee=0
    for p in positions:
        r=p%q
        assert p==r+q*counts[r]
        j,v,w=edge_index[u,r];counts[r]+=1;least=min(counts)
        state=tuple(c-least for c in counts)
        assert v==index[state]
        path.append(j);fee+=w;u=v
    assert u==graph['start'] and len(path)==q*n
    return dict(status='EXACT_CLOSED_REPLICA_WALK',path=tuple(path),fee=fee,
                copies=q,length=q*n,replicated_input=big)


def intrinsic_energy_history(generators,word,*,moduli=None,max_modulus=16,
                             max_states=2000,max_work=10000000,
                             max_cycle_work=5000000,max_cells=1500000):
    """Exact intrinsic kappa=2*rho for every TRUE retained-prefix class.

    Each stage may use a different held modulus.  Prices are invariant
    under that representation choice; no fixed-q potential is teleported.
    UNKNOWN returns no partial sequence of prices.
    """
    gens=tuple(sorted(set(generators)));word=tuple(word)
    if moduli is not None and len(moduli)!=len(word)+1:
        raise ValueError('one optional modulus for every stage required')
    prices=[];records=[]
    for t in range(len(word)+1):
        q=None if moduli is None else moduli[t]
        graph=graph_at_modulus(gens,(),modulus=q,objective='energy',
            max_modulus=max_modulus,max_states=max_states,max_work=max_work)
        if graph['status']!='exact':
            return dict(status='UNKNOWN',prices=None,reason=graph['reason'])
        cert=intrinsic_cycle_certificate(graph,max_cycle_work=max_cycle_work,max_cells=max_cells)
        if cert['status']!='exact':
            return dict(status='UNKNOWN',prices=None,reason=cert['reason'])
        kappa=2*Fraction(cert['mean'])
        if prices:assert kappa<=prices[-1]
        prices.append(kappa)
        records.append(dict(generators=gens,modulus=graph['q'],states=len(graph['states']),
                            price=kappa,cycle=cert))
        if t<len(word):gens=tuple(sorted(set(gens+(word[t],))))
    return dict(status='EXACT_INTRINSIC_ENERGY_HISTORY',prices=tuple(prices),stages=tuple(records))


def actual_intrinsic_abel(x,generators,word,*,moduli=None,**limits):
    """Actual full-word ledger with representation-independent energy prices."""
    from scratch_root_uniform_annealed_word_constructor import ordinary_word
    x=tuple(x);n=len(x);word=tuple(word)
    if not n or tuple(sorted(x))!=tuple(range(n)):
        raise ValueError('nonempty ordinary input required')
    if any(type(g) is not int or not 1<=g<n for g in word):
        raise ValueError('legal positive gaps required')
    if not all(x[i]<x[i+g] for g in generators for i in range(n-g)):
        raise ValueError('entry does not hold retained orders')
    hist=intrinsic_energy_history(generators,word,moduli=moduli,**limits)
    if hist['status']!='EXACT_INTRINSIC_ENERGY_HISTORY':return hist
    k=hist['prices'];Q=[sum((i-v)**2 for i,v in enumerate(x))]
    Z=[n*k[0]-Q[0]];cur=x;costs=[];excess=[]
    assert Z[0]>=0
    for j,g in enumerate(word):
        out,W,C,B=ordinary_word(cur,(g,));costs.append((W,C,B))
        Q.append(sum((i-v)**2 for i,v in enumerate(out)));Z.append(n*k[j+1]-Q[-1])
        assert Z[-1]>=0
        X=Fraction(Q[j]-Q[j+1],2*g)-W
        assert X>=0;excess.append(X);cur=out
    if not word:
        return dict(status='EXACT_INTRINSIC_ACTUAL_ABEL',moves=0,prices=k,slacks=tuple(Z),
                    output=cur,comparisons=0,scans=0,structural_purchase=Fraction(0),
                    initial_refund=Fraction(0),release_refund=Fraction(0),
                    terminal_slack=Fraction(0),reorder_refund=Fraction(0),excess_refund=Fraction(0))
    a=[];top=Fraction(0)
    for g in word:top=max(top,Fraction(1,g));a.append(top)
    gross=Fraction(n,2)*sum(a[t]*(k[t]-k[t+1]) for t in range(len(word)))
    initial=a[0]*Z[0]/2;terminal=a[-1]*Z[-1]/2
    release=sum((a[t]-a[t-1])*Z[t]/2 for t in range(1,len(word)))
    reorder=sum((a[t]-Fraction(1,g))*(Q[t]-Q[t+1])/2 for t,g in enumerate(word))
    W=sum(c[0] for c in costs)
    assert W==gross+terminal-initial-release-reorder-sum(excess)
    return dict(status='EXACT_INTRINSIC_ACTUAL_ABEL',moves=W,prices=k,slacks=tuple(Z),
                output=cur,comparisons=sum(c[1] for c in costs),scans=sum(c[2] for c in costs),
                structural_purchase=gross,initial_refund=initial,release_refund=release,
                terminal_slack=terminal,reorder_refund=reorder,excess_refund=sum(excess))
