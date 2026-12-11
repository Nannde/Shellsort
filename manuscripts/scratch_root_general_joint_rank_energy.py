"""General retained-image joint whole-word moves and local-rank energy.

No frame LCM is needed: ordered LOW padding translates both chain-row and
within-chain numeric rank by the SAME amount. The ORIGINAL rank graph is
reweighted by one actual LOW+marker trajectory. No file writes.
"""
from fractions import Fraction as F
from math import lcm
from collections import deque
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import certify_cycle_price,finite_length_maximum


def _exact(v):
    if type(v) is not int and not isinstance(v,F):
        raise ValueError('exact rational coefficient required')
    return F(v)


def _terms(terms,T):
    out=[]
    for t,d,a in terms:
        if type(t) is not int or not 0<=t<=T or type(d) is not int or d<1:
            raise ValueError('valid checkpoint and positive physical frame required')
        out.append((t,d,_exact(a)))
    return tuple(out)


def marked_joint_trace(state,residue,word,energy_terms=(),*,move_coefficient=1,
                        comparison_coefficient=0,shift=0,max_window=10000,
                        max_work=3000000):
    state=tuple(state);word=tuple(word);q=len(state)
    if (not q or any(type(a) is not int or a<0 for a in state)
            or type(residue) is not int or not 0<=residue<q
            or any(type(g) is not int or g<1 for g in word)
            or type(shift) is not int or shift<0):
        raise ValueError('nonnegative count state, valid residue, word and LOW-row shift required')
    terms=_terms(energy_terms,len(word));alpha=_exact(move_coefficient);beta=_exact(comparison_coefficient)
    window=q*(max(state)+shift+1)
    work=window*(len(word)+len(terms)+1)
    if window>max_window or (max_work is not None and work>max_work):
        return dict(status='UNKNOWN',value=None,reason='finite LOW marker trajectory budget')
    B={r+q*j for r,a in enumerate(state) for j in range(a+shift)}
    z=residue+q*(state[residue]+shift)
    by_time=[[] for _ in range(len(word)+1)]
    for t,d,a in terms:by_time[t].append((d,a))
    energies=[];positions=[];stageW=[];stageC=[];value=F(0)
    for t in range(len(word)+1):
        positions.append(z);current=[]
        for d,a in by_time[t]:
            rank=sum((u-z)%d==0 for u in B)
            disp=z//d-rank;E=F(d*disp*disp,2)
            value+=a*E;current.append((d,disp,E))
        energies.append(tuple(current))
        if t==len(word):break
        g=word[t]
        before=sum(u<z and (z-u)%g==0 for u in B)
        w=z//g-before;c=w+int(before>0)
        assert w>=0
        value+=alpha*w+beta*c;stageW.append(w);stageC.append(c)
        counts={}
        for u in B:counts[u%g]=counts.get(u%g,0)+1
        znew=z%g+g*counts.get(z%g,0)
        B={r+g*j for r,count in counts.items() for j in range(count)}
        assert znew not in B
        z=znew
    return dict(status='EXACT_MARKED_JOINT_RANK_TRAJECTORY',value=value,
                moves=sum(stageW),comparisons=sum(stageC),stage_moves=tuple(stageW),
                stage_comparisons=tuple(stageC),positions=tuple(positions),
                checkpoint_key_energies=tuple(energies),work=work,
                scope='ONE named numeric rank on the SAME full actual word; '
                      'local rank energy, not a binary-mask moment or global-rank substitute')


def joint_rank_graph(generators,word=(),energy_terms=(),*,move_coefficient=1,
                      comparison_coefficient=0,modulus=None,max_modulus=16,
                      max_states=1500,max_window=4096,max_work=5000000):
    word=tuple(word);terms=_terms(energy_terms,len(word));alpha=_exact(move_coefficient)
    beta=_exact(comparison_coefficient)
    if any(type(g) is not int or g<1 for g in word):raise ValueError('positive gap word required')
    unknown=lambda reason:dict(status='UNKNOWN',value=None,reason=reason)
    base=graph_at_modulus(generators,(),modulus=modulus,objective='moves',
             max_modulus=max_modulus,max_states=max_states,max_window=max_window,max_work=max_work)
    if base['status']!='exact':return unknown(base['reason'])
    q=base['q'];V=len(base['states'])
    # Energy/move objectives need NO absolute phase and NO frame-LCM enlargement.
    cap=0 if beta==0 else (max(word,default=0)+q-1)//q
    if V*(cap+1)>max_states:return unknown('comparison absolute-prefix state budget')
    if q*(base['heightBound']+cap+1)>max_window:return unknown('comparison LOW padding window budget')
    denominator=lcm(alpha.denominator,beta.denominator,
                     *(2*a.denominator for t,d,a in terms))
    work=base['work'];weighted=[];cache={}
    try:
        for u,v,r,_ in base['edges']:
            a=base['states'][u]
            trace=marked_joint_trace(a,r,word,terms,move_coefficient=alpha,
                    comparison_coefficient=0,max_window=max_window,max_work=max_work)
            if trace['status']=='UNKNOWN':return unknown(trace['reason'])
            work+=trace['work'];cache[(u,r)]=trace
            for c in range(cap+1):
                raw=tuple(z+int(s==r) for s,z in enumerate(a))
                delta=min(raw);dest=min(cap,c+delta)
                if beta==0:
                    value=trace['value']
                elif c==cap:
                    value=trace['value']+beta*(trace['moves']+len(word))
                else:
                    shifted=marked_joint_trace(a,r,word,terms,move_coefficient=alpha,
                             comparison_coefficient=beta,shift=c,max_window=max_window,max_work=max_work)
                    if shifted['status']=='UNKNOWN':return unknown(shifted['reason'])
                    work+=shifted['work'];value=shifted['value']
                if max_work is not None and work>max_work:return unknown('joint rank graph work budget')
                scaled=denominator*value
                assert scaled.denominator==1
                weighted.append((c*V+u,dest*V+v,r,int(scaled)))
    except MemoryError:
        return unknown('joint rank graph allocation budget')
    states=base['states'] if cap==0 else [(u,c) for c in range(cap+1) for u in range(V)]
    result=dict(status='exact',q=q,generators=base['generators'],word=word,energy_terms=terms,
                move_coefficient=alpha,comparison_coefficient=beta,objective='joint_signed',
                objective_denominator=denominator,states=states,edges=weighted,start=base['start'],
                normalized_states=base['states'],normalized_state_count=V,comparison_prefix_cap=cap,
                terminalByLengthResidue=base['terminalByLengthResidue'],
                work=work,
                scope='EXACT joint objective on the ORIGINAL retained rank graph; '
                      'arbitrary positive local frames, no frame LCM')
    if beta!=0:
        result['offsetCap']=cap
        result['terminalByCappedMinimumAndResidue']=[
            [c*V+u for u in base['terminalByLengthResidue']] for c in range(cap+1)]
    return result


def finite_joint_maximum(graph,n,*,max_work=5000000,include_witness=True,max_size=1000000):
    if type(n) is not int or n<1:raise ValueError('positive finite original length required')
    if graph.get('status')!='exact':return dict(status='UNKNOWN',maximum=None,input=None,reason='graph unavailable')
    V=len(graph['states']);edges=graph['edges'];D=graph['objective_denominator']
    if n>max_size or (max_work is not None and n*(len(edges)+V)>max_work):
        return dict(status='UNKNOWN',maximum=None,input=None,reason='finite original-rank path budget')
    prev=[None]*V;prev[graph['start']]=0;parents=[]
    for t in range(n):
        nxt=[None]*V;back=[None]*V if include_witness else None
        for u,v,r,w in edges:
            if prev[u] is None:continue
            z=prev[u]+w
            if nxt[v] is None or z>nxt[v]:
                nxt[v]=z
                if include_witness:back[v]=(u,r)
        prev=nxt
        if include_witness:parents.append(back)
    q=graph['q']
    if 'offsetCap' in graph:
        c=min(graph['offsetCap'],n//q)
        terminal=graph['terminalByCappedMinimumAndResidue'][c][n%q]
    else:terminal=graph['terminalByLengthResidue'][n%q]
    assert prev[terminal] is not None
    x=None
    if include_witness:
        colors=[];v=terminal
        for t in range(n-1,-1,-1):
            u,r=parents[t][v];colors.append(r);v=u
        assert v==graph['start'];colors.reverse()
        counts=[0]*q;x=[None]*n
        for rank,r in enumerate(colors):
            pos=r+q*counts[r];counts[r]+=1
            assert pos<n and x[pos] is None
            x[pos]=rank
        assert all(a is not None for a in x);x=tuple(x)
    return dict(status='EXACT_FINITE_GENERAL_JOINT_MAXIMUM',n=n,maximum=F(prev[terminal],D),
                input=x,terminal=terminal,
                scope='ONE ordinary retained input maximizes the entire signed objective; '
                      'not a sum of independently attained stage costs')


def powered_joint_maximum(graph,n,*,max_operations=5000000):
    if type(n) is not int or n<1:raise ValueError('positive finite original length required')
    if graph.get('status')!='exact':return dict(status='UNKNOWN',maximum=None,reason='graph unavailable')
    data=finite_length_maximum(graph,n,max_operations=max_operations)
    if data['status']!='exact':return dict(status='UNKNOWN',maximum=None,reason=data['reason'])
    return dict(status='EXACT_POWERED_GENERAL_JOINT_MAXIMUM',n=n,
                maximum=F(data['value'],graph['objective_denominator']),
                scope='exact all-input finite maximum by the same terminal path; no expanded witness')


def intrinsic_joint_certificate(graph,*,max_cycle_work=5000000,max_cells=1500000):
    if graph.get('status')!='exact':return dict(status='UNKNOWN',density=None,reason='graph unavailable')
    if graph['comparison_coefficient']!=0:
        return dict(status='NOT_APPLICABLE',density=None,reason='homogeneous signed support excludes raw comparison boundary')
    cert=certify_cycle_price(graph,max_cycle_work=max_cycle_work,max_cells=max_cells)
    if cert['status']!='exact':return dict(status='UNKNOWN',density=None,reason=cert['reason'])
    D=graph['objective_denominator'];rho=F(cert['mean'])/D
    assert rho>=0
    den=F(cert['mean']).denominator
    potential=tuple(F(h,D*den) for h in cert['potentialScaled'])
    assert all(F(w,D)<=rho+potential[v]-potential[u] for u,v,r,w in graph['edges'])
    return dict(status='EXACT_GENERAL_INTRINSIC_JOINT_SUPPORT',density=rho,
                potential=potential,critical_cycle=tuple(cert['cycleEdges']),
                cycle_length=cert['cycleLength'],cycle_fee=F(cert['cycleFee'],D),
                scope='sup over ALL finite retained ordinary inputs of joint objective/N; '
                      'ALL-N endpoint-free upper, common-cycle attainers and no frame LCM')


def check_joint_dual(graph,n,price,potential):
    if graph.get('status')!='exact':return dict(status='UNKNOWN',upper=None,reason='graph unavailable')
    if type(n) is not int or n<1:raise ValueError('positive finite length required')
    if graph['comparison_coefficient']!=0:
        return dict(status='NOT_APPLICABLE',upper=None,reason='comparison root records prevent block-additive homogeneous bound')
    price=_exact(price);potential=tuple(map(_exact,potential))
    if price<0 or len(potential)!=len(graph['states']):
        return dict(status='REJECTED',upper=None,reason='invalid joint price or potential shape')
    D=graph['objective_denominator']
    if not all(F(w,D)<=price+potential[v]-potential[u] for u,v,r,w in graph['edges']):
        return dict(status='REJECTED',upper=None,reason='a joint edge violates the claimed dual')
    return dict(status='PROVED_ALL_N_JOINT_UPPER',upper=n*price,n=n,price=price,
                scope='ALL retained ordinary inputs, SAME whole-word objective; no endpoint oscillation term')


def critical_joint_input(graph,certificate,repeats,*,max_size=1000000):
    """Real ordinary source: fixed entry bridge, repeated joint cycle, exit bridge.

    Both bridges are paid in the returned objective and length. No claim that
    the finite source already attains the limiting homogeneous density.
    """
    if graph.get('status')!='exact' or certificate.get('status')!='EXACT_GENERAL_INTRINSIC_JOINT_SUPPORT':
        return dict(status='UNKNOWN',input=None,reason='joint graph/certificate unavailable')
    if type(repeats) is not int or repeats<1:raise ValueError('positive cycle repetitions required')
    if graph['comparison_coefficient']!=0:raise ValueError('homogeneous comparison boundary is excluded')
    edges=graph['edges'];cycle=certificate['critical_cycle'];start=graph['start']
    root=edges[cycle[0]][0];V=len(graph['states']);adj=[[] for _ in range(V)]
    for j,(u,v,r,w) in enumerate(edges):adj[u].append((v,j))
    def bridge(source,target):
        todo=deque([source]);parent={source:None}
        while todo and target not in parent:
            u=todo.popleft()
            for v,j in adj[u]:
                if v not in parent:parent[v]=(u,j);todo.append(v)
        assert target in parent
        path=[];v=target
        while v!=source:u,j=parent[v];path.append(j);v=u
        return tuple(reversed(path))
    enter=bridge(start,root);leave=bridge(root,start)
    length=len(enter)+repeats*len(cycle)+len(leave)
    if length>max_size:return dict(status='UNKNOWN',input=None,reason='ordinary cycle-source size budget')
    path=enter+cycle*repeats+leave;q=graph['q'];counts=[0]*q;x=[None]*length;u=start;value=0
    for rank,j in enumerate(path):
        a,v,r,w=edges[j];assert a==u
        pos=r+q*counts[r];counts[r]+=1
        assert pos<length and x[pos] is None
        x[pos]=rank;value+=w;u=v
    assert u==start and all(a is not None for a in x) and len(set(counts))==1
    value=F(value,graph['objective_denominator'])
    bridge_length=len(enter)+len(leave)
    bridge_value=F(sum(edges[j][3] for j in enter+leave),graph['objective_denominator'])
    loss=certificate['density']*bridge_length-bridge_value
    assert value==repeats*certificate['cycle_fee']+bridge_value and loss>=0
    return dict(status='ACTUAL_JOINT_CRITICAL_CYCLE_SOURCE',input=tuple(x),n=length,value=value,
                path=path,bridge_length=bridge_length,bridge_value=bridge_value,
                density=certificate['density'],density_loss=loss,
                scope='ONE ordinary retained source attains rho*n minus the fixed PAID bridge loss')


def lifted_joint_maximum(n,scale,generators,word=(),energy_terms=(),*,move_coefficient=1,
                          comparison_coefficient=0,include_witness=True,max_size=1000000,
                          max_states=1500,max_work=5000000):
    """Exact unequal divisor-chain lift, with ONE global ordinary attainer.

    Physical retained gaps/word/frames are scale times their supplied values.
    Physical local energies are scale times normalized chain energies;
    moves and comparisons have no such multiplier. Additional cross-chain
    retained constraints are outside this exact maximizing class.
    """
    if type(n) is not int or n<1 or type(scale) is not int or scale<1:
        raise ValueError('positive physical length and divisor scale required')
    word=tuple(word)
    terms=_terms(energy_terms,len(word));scaled=tuple((t,d,scale*a) for t,d,a in terms)
    if include_witness and n>max_size:
        return dict(status='UNKNOWN',maximum=None,input=None,reason='physical ordinary input size budget')
    graph=joint_rank_graph(generators,word,scaled,move_coefficient=move_coefficient,
              comparison_coefficient=comparison_coefficient,max_states=max_states,max_work=max_work)
    if graph['status']!='exact':
        return dict(status='UNKNOWN',maximum=None,input=None,reason=graph['reason'])
    L,t=divmod(n,scale);records={};total=F(0)
    for length,count in ((L+1,t),(L,scale-t)):
        if not length or not count:continue
        result=finite_joint_maximum(graph,length,max_work=max_work,include_witness=include_witness,max_size=max_size)
        if result['status']=='UNKNOWN':
            return dict(status='UNKNOWN',maximum=None,input=None,reason=result['reason'])
        records[length]=result;total+=count*result['maximum']
    x=None
    if include_witness:
        x=[None]*n;offset=0
        for r in range(min(n,scale)):
            length=L+int(r<t);source=records[length]['input']
            for j,v in enumerate(source):x[r+scale*j]=offset+v
            offset+=length
        assert offset==n and all(v is not None for v in x);x=tuple(x)
    return dict(status='EXACT_GENERAL_DIVISOR_JOINT_MAXIMUM',maximum=total,input=x,n=n,
                scale=scale,chain_maxima={k:v['maximum'] for k,v in records.items()},
                long_chains=t,short_chains=scale-t,
                scope='ALL ordinary entries holding scale*S and physical scale*word/frames; '
                      'one global input simultaneously attains ALL unequal-chain objectives')
