"""Actual arbitrary-N retained-q band budget under a paid long-span barrier.

No writes. Adjacent H-cells use sorted-residue reflection, distance-two
cells use covered complete Phi. Real long insertion chains retained.
Uniform GLOBAL band WORD only; q-order acquisition/scans separate.
"""
from fractions import Fraction as F
from scratch_root_retained_residue_reflection_budget import (
    retained_residue_reflection_energy,sorted_half_reflection_energy)


def _pair_phi(values,U,V):
    L=sorted((values[i] for i in U),reverse=True);R=sorted(values[j] for j in V)
    return sum((F(1,max(a,b)) for a,x in enumerate(L,1) for b,y in enumerate(R,1) if x>y),F(0))


def make_full_history_residue_window_model(values,H,q,*,max_sites=256,max_blocks=8192):
    x=tuple(values);N=len(x)
    if any(type(v) is not int for v in (H,q)) or not 1<=q<=H or N<2*H or any(type(v) is not int for v in x) or len(set(x))!=N:
        raise ValueError('Distinct ordinary input N>=2H with1<=q<=H required')
    if any(type(v) is not int or v<0 for v in (max_sites,max_blocks)):raise ValueError('Nonnegative resource limits required')
    M=H*((N+H-1)//H)
    if M>max_sites or ((M//H)-1)*q*q>max_blocks:return dict(status='UNKNOWN',reason='explicit padded-site/window-block limit')
    if any(x[i]>x[i+q] for i in range(N-q)):
        return dict(status='NOT_APPLICABLE',reason='Actual entrance does not hold q-order')
    if any(x[i]>x[j] for i in range(N) for j in range(i+2*H,N)):
        return dict(status='NOT_APPLICABLE',reason='Genuine inversion span barrier <2H absent')
    rank={v:i for i,v in enumerate(sorted(x))};a=tuple(rank[v] for v in x)+tuple(range(N,M))
    inverse=tuple((i,j,j-i) for i in range(M) for j in range(i+H,min(M,i+2*H)) if a[i]>a[j])
    L=frozenset(i for i,j,g in inverse);R=frozenset(j for i,j,g in inverse)
    assert not(L&R)
    far=[]
    for b in range(M//H-2):
        U=tuple(i for i in range(b*H,(b+1)*H) if i in L)
        V=tuple(j for j in range((b+2)*H,(b+3)*H) if j in R)
        if U and V:
            assert all(a[i]<a[j] for i in U for j in V if j-i>=2*H)
            far.append((U,V))
    model=dict(status='exact_actual_band_model',N=N,paddedN=M,H=H,q=q,initialValues=a,
               sourceSites=L,sinkSites=R,initialInverseEdges=inverse,farBlocks=tuple(far))
    entry=full_history_window_energy(model,a)
    endpoint_count=sum(len(U)+len(V) for U,V in far)
    assert endpoint_count<=N
    model.update(entryEnergy=entry['energy'],adjacentEntryEnergy=entry['adjacentEnergy'],farEntryEnergy=entry['farEnergy'],
                 farEndpointCount=endpoint_count,
                 uniformMeanMovesUpper=entry['energy'],coarseUpper=(2*q-1)*N,
                 combinedStaticAndInnovationUpper=2*entry['energy'],
                 scope='ANY-N actual q-sorted and span<2H entrance; uniform GLOBAL full band H..2H-1. Prefix acquisition/scans separately paid; no generic no-barrier transfer')
    assert entry['energy']<=2*(M-H)*(q-1)+endpoint_count<=(2*q-1)*N
    return model


def full_history_window_energy(model,values):
    if model.get('status')!='exact_actual_band_model':raise ValueError('Exact initialized fixed-role model required')
    a=tuple(values);H=model['H'];q=model['q'];M=model['paddedN']
    if len(a)!=M or len(set(a))!=M:raise ValueError('Full padded actual numeric state required')
    if any(a[i]>a[i+q] for i in range(M-q)):
        return dict(status='NOT_APPLICABLE',reason='Current state lost the required actual q-order')
    adjacent=[]
    for b in range(M//H-1):
        cert=retained_residue_reflection_energy(a[b*H:(b+2)*H],q,max_sites=2*H,max_blocks=q*q)
        assert cert['status']=='proved_joint_residue_potential'
        adjacent.append(cert)
    far=tuple(_pair_phi(a,U,V) for U,V in model['farBlocks'])
    A=sum((row['energy'] for row in adjacent),F(0));B=sum(far,F(0))
    return dict(status='exact_actual_window_potential',energy=A+B,adjacentEnergy=A,farEnergy=B,
                adjacentWindows=tuple(adjacent),farBlockEnergies=far)


def actual_full_history_window_event(model,values,g):
    if model.get('status')!='exact_actual_band_model':raise ValueError('Exact initialized model required')
    H=model['H'];a=tuple(values);M=model['paddedN']
    if type(g) is not int or not H<=g<2*H:raise ValueError('Actual gap must be inside band')
    if len(a)!=M or len(set(a))!=M:raise ValueError('Full padded distinct actual state required')
    if any(a[i]>a[j] for i in range(M) for j in range(i+2*H,M)):
        return dict(status='NOT_APPLICABLE',reason='Current state lost the genuine long-span barrier')
    initial_edges={(i,j) for i,j,gap in model['initialInverseEdges']}
    if any(a[i]>a[j] and (i,j) not in initial_edges
           for i in range(M) for j in range(i+H,min(M,i+2*H))):
        return dict(status='NOT_APPLICABLE',reason='Current band inversion absent from initialized actual graph')
    old=full_history_window_energy(model,a)
    if old['status']!='exact_actual_window_potential':return old
    swaps=tuple((i,i+g) for i in range(M-g) if a[i]>a[i+g])
    sites=[v for e in swaps for v in e]
    if len(sites)!=len(set(sites)) or any(i not in model['sourceSites'] or j not in model['sinkSites'] for i,j in swaps):
        return dict(status='NOT_APPLICABLE',reason='Current state outside the proved fixed-role matching history')
    nxt=list(a)
    for i,j in swaps:nxt[i],nxt[j]=a[j],a[i]
    nxt=tuple(nxt);post=full_history_window_energy(model,nxt)
    if post['status']!='exact_actual_window_potential':return post
    D_adj=F(0);B_far=F(0);X_far=F(0);adjfee=farfee=0
    for i,j in swaps:
        if j//H-i//H==1:adjfee+=1
        else:assert j//H-i//H==2;farfee+=1
    for b,(before,after) in enumerate(zip(old['adjacentWindows'],post['adjacentWindows'])):
        offset=b*H
        for one,two in zip(before['blocks'],after['blocks']):
            U=tuple(offset+i for i in one['leftSites']);V=tuple(offset+j for j in one['rightSites'])
            us=set(U);vs=set(V);mid=list(a)
            for i,j in swaps:
                if i in us and j in vs:mid[i],mid[j]=a[j],a[i]
            middle=sorted_half_reflection_energy(tuple(mid[i] for i in U),tuple(mid[j] for j in V),max_entries=2*H)['energy']
            loss=middle-two['energy'];assert loss>=0;D_adj+=loss
    for (U,V),before,after in zip(model['farBlocks'],old['farBlockEnergies'],post['farBlockEnergies']):
        us=set(U);vs=set(V);internal=tuple((i,j) for i,j in swaps if i in us and j in vs)
        middle=list(a)
        drops=F(0)
        for i,j in internal:
            single=list(a);single[i],single[j]=a[j],a[i]
            drops+=before-_pair_phi(single,U,V)
            middle[i],middle[j]=a[j],a[i]
        midphi=_pair_phi(middle,U,V)
        rebate=before-midphi-drops;external=midphi-after
        assert rebate>=0 and external>=0
        B_far+=rebate;X_far+=external
    totalD=D_adj+B_far+X_far
    return dict(status='exact_actual_window_event',valuesAfter=nxt,actualMoves=len(swaps),
                adjacentMoves=adjfee,farMoves=farfee,energyBefore=old['energy'],energyAfter=post['energy'],
                adjacentExternalLoss=D_adj,farBatchRebate=B_far,farExternalLoss=X_far,
                totalDissipation=totalD,martingaleIncrement=len(swaps)+post['energy']-old['energy']+totalD,
                scope='ONE REAL band matching event; sum increments over TRUE remaining GLOBAL colors is zero, individual increments may have either sign')


def actual_full_history_window_conditional_budget(model,values,remaining_gaps):
    gaps=tuple(remaining_gaps);H=model['H'];a=tuple(values)
    if len(set(gaps))!=len(gaps) or any(type(g) is not int or not H<=g<2*H for g in gaps):
        raise ValueError('Distinct actual remaining band gaps required')
    if any(a[i]>a[i+g] for g in set(range(H,2*H))-set(gaps) for i in range(len(a)-g)):
        return dict(status='NOT_APPLICABLE',reason='Omitted global gap is still active')
    rows=tuple(actual_full_history_window_event(model,a,g) for g in gaps)
    if any(row['status']!='exact_actual_window_event' for row in rows):
        return dict(status='NOT_APPLICABLE',reason='Event left actual fixed-role/retained-order domain')
    assert sum((row['martingaleIncrement'] for row in rows),F(0))==0
    return dict(status='exact_actual_global_conditional_window_budget',events=rows,conditionalMartingaleIncrement=F(0),
                scope='ONE actual arbitrary-N full insertion history, ONE GLOBAL remaining-color denominator. Not separate window sampling')
