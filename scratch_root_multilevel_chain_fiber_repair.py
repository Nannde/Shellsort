"""Independent real-insertion progress on each g-chain, jointly constrained.

Exact optimum of the selected-prefix WEIGHT certificate, not the exact
retained fiber objective. Contains 511 global event prefixes and 512 full-
chain choices. Forest interaction graphs admit exact tree DP. Other graphs
use explicitly bounded enumeration or return UNKNOWN, never a fake value.
"""
from itertools import product
from math import prod,gcd
from scratch_root_chain_fiber_grammar_envelope import validate,canonical_lift,complete_pass
from scratch_root_coherent_word_grammar_potential import distance


def build(x,z,g,held=(),alpha=1,beta=0,distance_price=None,trace_limit=300000):
    x=validate(x);z=validate(z);n=len(x);held=tuple(sorted(set(held)))
    if len(z)!=n or not isinstance(g,int) or g<1:raise ValueError('same size and positive gap required')
    if any(not isinstance(s,int) or s<1 for s in held):raise ValueError('positive integer old generators required')
    if any(not isinstance(v,int) or v<0 for v in (alpha,beta)) or alpha+beta==0:
        raise ValueError('nonnegative integer fee weights with positive sum required')
    lam=alpha+beta if distance_price is None else distance_price
    if not isinstance(lam,int) or lam<alpha+beta:raise ValueError('distance price >= alpha+beta required')
    if not isinstance(trace_limit,int) or trace_limit<1:raise ValueError('positive trace limit required')
    if any(z[i]>z[i+s] for s in held+(g,) for i in range(n-s)):
        raise ValueError('target must hold ALL old generators and g')
    canonical=canonical_lift(x,z,g);q=min(g,n);chains=[];work=0
    for r in range(q):
        X=list(x[r::g]);Y=list(canonical[r::g]);E=R=0
        work+=2*len(X)
        if work>trace_limit:
            return dict(status='UNKNOWN',value=None,reference=None,
                        reason='initial chain trace storage budget exceeded',trace_limit=trace_limit)
        # Source states are retained for independent literal fee certificates.
        states=[dict(source=tuple(X),reference=tuple(Y),W=0,H=0,R=0,cost=0)]
        for i in range(1,len(X)):
            j=i
            while j and X[j-1]>X[j]:
                if work+2*len(X)>trace_limit:
                    return dict(status='UNKNOWN',value=None,reference=None,
                                reason='full chain trace storage budget exceeded',trace_limit=trace_limit)
                assert Y[j-1]>Y[j]
                E+=X[j-1]-X[j]-1;R+=j==1
                X[j-1],X[j]=X[j],X[j-1];Y[j-1],Y[j]=Y[j],Y[j-1]
                k=len(states)
                states.append(dict(source=tuple(X),reference=tuple(Y),W=k,H=E,R=R,
                                   cost=2*lam*E+(lam-alpha-beta)*k+beta*R))
                work+=2*len(X);j-=1
        assert tuple(Y)==z[r::g]
        chains.append(tuple(states))
    unary=[[] for _ in range(q)];directed={};total_old=0;d=g
    for s in held:
        d=gcd(d,s)
        for i in range(n-s):
            j=i+s;r=i%g;t=j%g;ii=i//g;jj=j//g;total_old+=1
            if r==t:unary[r].append((ii,jj))
            else:
                e=tuple(sorted((r,t)))
                directed.setdefault(e,[]).append((ii,jj,r==e[0]))
    domains=[]
    for r,states in enumerate(chains):
        domains.append(tuple(k for k,state in enumerate(states)
                             if all(state['reference'][i]<state['reference'][j] for i,j in unary[r])))
        assert len(states)-1 in domains[-1]
    return dict(status='MULTILEVEL_CHAIN_INSTANCE',x=x,z=z,g=g,held=held,canonical=canonical,
                alpha=alpha,beta=beta,lam=lam,chains=tuple(chains),unary=tuple(map(tuple,unary)),
                edges={e:tuple(v) for e,v in directed.items()},domains=tuple(domains),
                trace_entries=work,old_edges=total_old,residue_divisor=d)


def compatible(p,r,a,t,b):
    if r>t:r,t,a,b=t,r,b,a
    A=p['chains'][r][a]['reference'];B=p['chains'][t][b]['reference']
    for i,j,forward in p['edges'].get((r,t),()):
        if forward:
            if A[i]>B[j]:return False
        elif B[i]>A[j]:return False
    return True


def feasible_levels(p,levels):
    if len(levels)!=len(p['chains']):return False
    if any(k not in p['domains'][r] for r,k in enumerate(levels)):return False
    return all(compatible(p,r,levels[r],t,levels[t]) for r,t in p['edges'])


def evaluate(p,levels):
    levels=tuple(levels)
    if not feasible_levels(p,levels):raise ValueError('levels violate joint retained-order conditions')
    x=p['x'];z=p['z'];g=p['g'];X=list(x);Y=list(p['canonical']);W=H=R=cost=0
    for r,k in enumerate(levels):
        state=p['chains'][r][k]
        X[r::g]=state['source'];Y[r::g]=state['reference']
        W+=state['W'];H+=state['H'];R+=state['R'];cost+=state['cost']
    X=tuple(X);Y=tuple(Y);u,w,c,B=complete_pass(x,g);target,wy,cy,_=complete_pass(Y,g)
    assert target==z and all(Y[i]<Y[i+s] for s in p['held'] for i in range(len(x)-s))
    assert distance(X,Y)==distance(u,z)
    assert wy==w-W and cy==c-W+R
    a=p['alpha'];b=p['beta'];lam=p['lam']
    baseline=a*w+b*c+lam*distance(u,z)
    candidate=a*wy+b*cy+lam*distance(x,Y)
    coarse=sum(chain[-1]['cost'] for chain in p['chains'])
    assert 0<=candidate-baseline<=cost<=coarse
    return dict(status='PROVED_MULTILEVEL_REPAIR_UPPER',levels=levels,reference=Y,
                source_partial=X,candidate_value=candidate,baseline=baseline,
                candidate_correction=candidate-baseline,selected_weight=cost,
                selected_moves=W,selected_rank_excess=H,selected_record_drop=R,
                unused_weight=coarse-cost,coarse_weight=coarse,
                reference_moves=wy,reference_comparisons=cy)


def graph_components(p):
    q=len(p['chains']);adj=[set() for _ in range(q)]
    for r,t in p['edges']:adj[r].add(t);adj[t].add(r)
    visited=set();components=[];forest=True
    for r in range(q):
        if r in visited:continue
        stack=[r];visited.add(r);component=[]
        while stack:
            v=stack.pop();component.append(v)
            for u in adj[v]:
                if u not in visited:visited.add(u);stack.append(u)
        ec=sum(len(adj[v]) for v in component)//2
        assert ec>=len(component)-1
        forest&=ec==len(component)-1
        assert len({v%p['residue_divisor'] for v in component})==1
        components.append(tuple(component))
    return adj,tuple(components),forest


def exact(p,work_limit=3000000,enumeration_limit=1000000):
    if p.get('status')!='MULTILEVEL_CHAIN_INSTANCE':return p
    if any(not isinstance(v,int) or v<1 for v in (work_limit,enumeration_limit)):
        raise ValueError('positive solver work/enumeration limits required')
    adj,components,forest=graph_components(p);levels=[0]*len(adj);used=0
    if not forest and max(map(len,adj),default=0)<=2:
        # Every component is a path or a simple cycle. On a cycle, condition
        # its smallest domain once; no product across independent cycles.
        for component in components:
            cycle=all(len(adj[r])==2 for r in component)
            root=(min(component,key=lambda r:len(p['domains'][r])) if cycle else
                  next(r for r in component if len(adj[r])<=1))
            order=[root];previous=None;current=root
            while len(order)<len(component):
                nxt=next(t for t in adj[current] if t!=previous and t!=root)
                order.append(nxt);previous,current=current,nxt
            best=None;bestlevels=None
            initial_choices=p['domains'][root] if cycle else (None,)
            for initial in initial_choices:
                starts=(initial,) if cycle else p['domains'][root]
                msg={k:p['chains'][root][k]['cost'] for k in starts};back={}
                for r,t in zip(order,order[1:]):
                    new={}
                    for l in p['domains'][t]:
                        val=None;arg=None
                        for k,old in msg.items():
                            used+=1+len(p['edges'][tuple(sorted((r,t)))])
                            if used>work_limit:
                                return dict(status='UNKNOWN',value=None,reference=None,
                                            reason='path/cycle compatibility work limit exceeded',work=used)
                            if compatible(p,r,k,t,l) and (val is None or old<val):val=old;arg=k
                        if val is not None:new[l]=val+p['chains'][t][l]['cost'];back[t,l]=arg
                    msg=new
                for final,value in msg.items():
                    if cycle:
                        used+=1+len(p['edges'][tuple(sorted((order[-1],root)))])
                        if used>work_limit:
                            return dict(status='UNKNOWN',value=None,reference=None,
                                        reason='cycle closure work limit exceeded',work=used)
                        if not compatible(p,order[-1],final,root,initial):continue
                    if best is None or value<best:
                        chosen={order[-1]:final}
                        for r,t in reversed(tuple(zip(order,order[1:]))):chosen[r]=back[t,chosen[t]]
                        best=value;bestlevels=chosen
            assert bestlevels is not None
            for r,k in bestlevels.items():levels[r]=k
        result=evaluate(p,levels)
        result.update(status='EXACT_MULTILEVEL_WEIGHT_OPTIMUM',value=result['selected_weight'],
                      method='exact independent path/cycle DP',work=used,components=components,
                      scope='exact progress-weight optimum, not exact retained fiber objective')
        return result
    if not forest:
        count=prod(len(d) for d in p['domains'])
        if count>enumeration_limit:
            return dict(status='UNKNOWN',value=None,reference=None,reason='cyclic interaction enumeration limit exceeded',
                        combinations=count,components=components)
        best=None;bestlevels=None
        for candidate in product(*p['domains']):
            used+=1
            if used>work_limit:
                return dict(status='UNKNOWN',value=None,reference=None,reason='cyclic interaction work limit exceeded')
            if feasible_levels(p,candidate):
                cost=sum(p['chains'][r][k]['cost'] for r,k in enumerate(candidate))
                if best is None or cost<best:best=cost;bestlevels=candidate
        assert bestlevels is not None
        result=evaluate(p,bestlevels)
        result.update(status='EXACT_MULTILEVEL_WEIGHT_OPTIMUM',value=best,method='bounded full joint enumeration',
                      work=used,components=components,scope='exact progress-weight optimum, not exact retained fiber objective')
        return result
    messages={};parents={};children={};root_order=[];picks={}
    for component in components:
        root=component[0];stack=[root];parents[root]=None;order=[]
        while stack:
            r=stack.pop();order.append(r);children[r]=[]
            for t in adj[r]:
                if t==parents[r]:continue
                parents[t]=r;children[r].append(t);stack.append(t)
        for r in reversed(order):
            msg={}
            for k in p['domains'][r]:
                cost=p['chains'][r][k]['cost'];ok=True
                for t in children[r]:
                    best=None;arg=None
                    for l,val in messages[t].items():
                        used+=1
                        # Count the actual hard-pair comparison workload too.
                        used+=len(p['edges'][tuple(sorted((r,t)))])
                        if used>work_limit:
                            return dict(status='UNKNOWN',value=None,reference=None,
                                        reason='forest pair-compatibility work limit exceeded',work=used)
                        if compatible(p,r,k,t,l) and (best is None or val<best):best=val;arg=l
                    if best is None:ok=False;break
                    cost+=best;picks[r,k,t]=arg
                if ok:msg[k]=cost
            messages[r]=msg
        assert messages[root]
        levels[root]=min(messages[root],key=messages[root].get);root_order.append(root)
        stack=[root]
        while stack:
            r=stack.pop()
            for t in children[r]:levels[t]=picks[r,levels[r],t];stack.append(t)
    result=evaluate(p,levels)
    result.update(status='EXACT_MULTILEVEL_WEIGHT_OPTIMUM',value=result['selected_weight'],
                  method='exact forest message DP',work=used,components=components,
                  scope='exact progress-weight optimum, not exact retained fiber objective')
    return result


def sandwich_family(m):
    """Earlier payload on other chains, later payload on the required chain."""
    if not isinstance(m,int) or m<2 or m%2:raise ValueError('positive even payload row count required')
    L=6*m+4
    payload=tuple(r*m+u for u in range(m) for r in range(3))
    a=payload+tuple(range(3*m,L))
    b=tuple(range(3*m))+tuple(3*m+r for r in (0,3,2,1))+tuple(3*m+4+r for r in payload)
    az=complete_pass(a,2)[0]
    bz=tuple(range(3*m))+tuple(3*m+r for r in (1,0,2,3))+tuple(3*m+4+r for r in complete_pass(payload,2)[0])
    x=tuple(v for i in range(L) for v in (a[i],L+b[i]))
    z=tuple(v for i in range(L) for v in (az[i],L+bz[i]))
    return x,z
