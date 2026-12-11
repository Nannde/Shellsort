"""Joint retained-semigroup weighted actual band budgets; pure/no writes.

Reuses420 semantic basis and456 real Green/window identities. All-N
comparison bound is CONDITIONAL on a genuinely paid retained entrance.
"""
from fractions import Fraction as F
from scratch_root_full_history_residue_window_budget import (
    make_full_history_residue_window_model,full_history_window_energy)
from scratch_root_retained_residue_reflection_budget import halfrotation_reflection_mean


def weighted_basis_data(N,H,generators,*,max_span=100000):
    G=tuple(sorted(set(generators)))
    if any(type(v)is not int for v in(N,H,max_span))or H<1 or N<2*H or max_span<0:
        raise ValueError('N>=2H,H>=1, nonnegative closure limit required')
    if not G or any(type(g)is not int or g<1 for g in G):raise ValueError('Nonempty positive integer retained generators required')
    q=G[0]
    if q>H:return dict(status='NOT_APPLICABLE',reason='Smallest retained positive order exceeds H')
    if 2*H>max_span:return dict(status='UNKNOWN',reason='explicit truncated semigroup limit')
    held=[False]*(2*H);held[0]=True
    for d in range(1,2*H):held[d]=any(g<=d and held[d-g]for g in G)
    basis=tuple(g for g in range(H,H+q)if not held[g])
    T=sum(2*H-g for g in basis);D=max((2*H-g for g in basis),default=0)
    cells=(N+H-1)//H;U=sum(N-g for g in basis);tau=(2*cells-3)*T
    assert tau<=3*U
    return dict(status='exact_weighted_primitive_data',N=N,H=H,q=q,generators=G,heldBelow2H=tuple(held),basis=basis,
                primitiveCount=len(basis),primitiveWeight=T,maximumDeficit=D,cells=cells,
                mandatoryBasisScan=U,ascendingBasisMoveUpper=tau,
                ascendingBasisComparisonUpper=U if N==2*H else U+tau,
                universalClosureComparisonLower=U,
                fullBandMeanMoveUpper=2*tau,
                fullBandExpMomentScale=6*tau if tau else None,
                fullBandExpMomentUpper=2 if tau else 1,
                fullBandScan=H*N-H*(3*H-1)//2,
                scope='Actual S-sorted/span<2H entry. ASCENDING primitive basis only for deterministic move bound; uniform FULL WORD for mean/moment. Acquisition fees separate.')


def actual_weighted_window_model(values,H,generators,*,max_sites=256,max_blocks=8192):
    x=tuple(values);N=len(x)
    if any(type(v)is not int or v<0 for v in(max_sites,max_blocks)):raise ValueError('Nonnegative limits required')
    if N>max_sites:return dict(status='UNKNOWN',reason='explicit actual-site limit')
    data=weighted_basis_data(N,H,generators,max_span=2*max_sites)
    if data['status']!='exact_weighted_primitive_data':return data
    for g in data['generators']:
        if any(x[i]>x[i+g]for i in range(max(0,N-g))):
            return dict(status='NOT_APPLICABLE',reason='Actual entry fails a retained generator order')
    model=make_full_history_residue_window_model(x,H,data['q'],max_sites=max_sites,max_blocks=max_blocks)
    if model['status']!='exact_actual_band_model':return model
    model['weightedPrimitiveData']=data
    entry=full_history_window_energy(model,model['initialValues']);basis=set(data['basis'])
    envelope=None
    for window in entry['adjacentWindows']:
        value=F(0);widths={g:0 for g in basis}
        for block in window['blocks']:
            first=H+block['ownColors'][0]
            if first not in basis:assert block['energy']==0
            else:
                widths[first]+=block['width'];value+=halfrotation_reflection_mean(block['width'])
        assert all(widths[g]==2*H-g for g in basis)
        assert window['energy']<=value<=2*data['primitiveWeight']
        if envelope is None:envelope=value
        else:assert value==envelope
    D=data['maximumDeficit'];farReports=[]
    a=model['initialValues']
    for (U,V),phi in zip(model['farBlocks'],entry['farBlockEnergies']):
        inv=[(i,j)for i in U for j in V if a[i]>a[j]]
        activeL={i for i,j in inv};activeR={j for i,j in inv}
        assert all(H<=j-i<2*H and j-i>=2*H-D for i,j in inv)
        assert len(activeL)<=D and len(activeR)<=D and phi<=2*D
        farReports.append(dict(activeLeft=len(activeL),activeRight=len(activeR),energy=phi))
    c=data['cells'];weighted=2*(c-1)*data['primitiveWeight']+min(model['farEndpointCount'],2*(c-2)*D)
    assert entry['energy']<=weighted<=2*data['ascendingBasisMoveUpper']
    model.update(weightedGreenUpper=weighted,weightedReflectionEnvelope=envelope,weightedFarReports=farReports,
                 weightedMeanMoveUpper=min(weighted,model['coarseUpper']))
    return model


def thin_last_hole_profile(N,H,*,max_sites=100000):
    """Actual allsize source with S=<H,..,2H-2>, B={2H-1},T=D=1.

    All older gaps genuinely held. ONLY band inverses are the disjoint
    adjacent-rank pairs(kH+1,(k+2)H); every full band word has same moves.
    """
    if any(type(v)is not int for v in(N,H,max_sites))or H<2 or N<2*H or max_sites<0:raise ValueError('H>=2,N>=2H and nonnegative output limit required')
    if N>max_sites:return dict(status='UNKNOWN',reason='explicit source output limit')
    M=H+3;z=[0,2*M+1]+[M+2+r for r in range(2,H)]
    raw=[M*(i//H)+z[i%H]for i in range(N)]
    rank={v:r for r,v in enumerate(sorted(raw))};x=tuple(rank[v]for v in raw)
    assert len(set(x))==N
    cells=(N+H-1)//H
    return dict(status='explicit_thin_window_source',N=N,H=H,input=x,generators=tuple(range(H,2*H-1)),
                basis=(2*H-1,),primitiveWeight=1,everyFullBandMoves=cells-2,
                scope='ONE actual retained/old-long fixedpoint source, not an arbitrary-schedule lower; prefix scans paid')
