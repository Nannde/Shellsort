"""One paid small connector then universal macro closure: comparison barrier.

Class theorem ONLY: initial actual H-order/span<2H, at most ONE distinct
gap below H and arbitrary legal larger gaps/order/repetitions, universally
closing the band. Upper uses q then ASC basis. Not all Shellsort schedules.
"""
from fractions import Fraction as F
from math import isqrt
from scratch_root_weighted_apery_window_budget import weighted_basis_data


def reverse_rank_blocks(N,H,*,max_sites=100000):
    if any(type(v)is not int for v in(N,H,max_sites))or H<2 or N<2*H or max_sites<0:raise ValueError('H>=2,N>=2H required')
    if N>max_sites:return dict(status='UNKNOWN',reason='explicit source-site limit')
    x=tuple(v for start in range(0,N,H)for v in range(min(start+H,N)-1,start-1,-1))
    return dict(status='same_input_all_connectors_source',N=N,H=H,input=x,
                scope='ONE source holds EVERY gap>=H; all above-only acquisition passes fixed and scans paid')


def reversed_block_q_inversions(length,q):
    if any(type(v)is not int for v in(length,q))or length<0 or q<1:raise ValueError('Nonnegative length,positive q required')
    k,r=divmod(length,q)
    return q*k*(k-1)//2+r*k


def paid_connector_package(N,H,q,*,max_span=100000):
    if any(type(v)is not int for v in(N,H,q))or H<2 or N<2*H or not 1<=q<=H:raise ValueError('N>=2H>=4,1<=q<=H required')
    data=weighted_basis_data(N,H,(q,H),max_span=max_span)
    if data['status']!='exact_weighted_primitive_data':return data
    multiple=((H+q-1)//q)*q
    removed={H,multiple}
    B=tuple(e for e in range(H,H+q)if e not in removed)
    U=q*(N-H)-q*(q-1)//2-(N-H)-(N-multiple if H%q else 0)
    assert B==data['basis']and U==data['mandatoryBasisScan']
    G=(2*H-1)//q-int(H%q==0)
    acquireMoves=N*G//2
    acquireComparison=acquireMoves+N-q
    t,r=divmod(N,H)
    witnessW=t*reversed_block_q_inversions(H,q)+reversed_block_q_inversions(r,q)
    witnessC=witnessW+N-H
    witnessPackage=witnessC+U
    lower=F(N,32)*(q+F(H,q))
    upper=acquireComparison+data['ascendingBasisComparisonUpper']
    assert witnessPackage>=lower and witnessPackage<=upper
    return dict(status='paid_single_connector_package',N=N,H=H,q=q,basis=B,word=(q,)+B,
                quotientGenus=G,connectorMoveUpper=acquireMoves,connectorComparisonUpper=acquireComparison,
                closureData=data,mandatoryBasisScan=U,
                allEntryComparisonUpper=upper,allEntryMoveUpper=acquireMoves+data['ascendingBasisMoveUpper'],
                sameSourceAcquisitionMoves=witnessW,sameSourceAcquisitionComparisons=witnessC,
                sameSourceExactAscendingPackageComparisons=witnessPackage,
                everyUniversalSuffixSameSourceComparisonLower=witnessPackage,
                uniformTradeoffLower=lower,
                scope='Actual H/span class. Lower allows q<H anywhere among arbitrary legal gaps>=H, with repeats; all acquisition scans paid. Upper uses q then ASC basis. Move-only matching NOT proved.')


def no_small_connector_scan_lower(N,H):
    if any(type(v)is not int for v in(N,H))or H<2 or N<2*H:raise ValueError('N>=2H>=4 required')
    U=(H-1)*(N-H)-H*(H-1)//2
    assert F(U)**2>=F(N*N*H,64)
    return dict(status='exact_large_only_required_scan',mandatoryScan=U,
                scope='No gap below H; every H+1,..,2H-1 must occur for universal band closure')


def square_root_connector_package(N,H,*,max_span=100000):
    if type(H)is not int or H<2:raise ValueError('H>=2 required')
    return paid_connector_package(N,H,isqrt(H),max_span=max_span)


def complete_stage_architecture_example(N,*,max_passes=100000,max_span=100000):
    """Actual fixed full sorter, illustrating ONLY this expensive architecture.

    First H, paid q+basis package, then ordinary Pratt word (all scans paid).
    Complexity O(N^(3/2)); not an improvement on Pratt or final goal.
    """
    if any(type(v)is not int for v in(N,max_passes))or N<4 or max_passes<0:raise ValueError('N>=4 and nonnegative pass limit required')
    H=N//2;pkg=square_root_connector_package(N,H,max_span=max_span)
    if pkg['status']!='paid_single_connector_package':return pkg
    P=set();a=1
    while a<N:
        g=a
        while g<N:
            P.add(g)
            if len(P)>max_passes:return dict(status='UNKNOWN',reason='explicit full-word pass limit')
            g*=3
        a*=2
    tail=tuple(sorted(P,reverse=True));word=(H,)+pkg['word']+tail
    if len(word)>max_passes:return dict(status='UNKNOWN',reason='explicit complete-word pass limit')
    initialMoves=reversed_block_q_inversions(N,H)
    initialComparison=initialMoves+N-H
    tailComparison=sum(N//2+N-g for g in tail)
    return dict(status='explicit_full_sorting_architecture_word',N=N,H=H,q=pkg['q'],word=word,package=pkg,
                allInputComparisonUpper=initialComparison+pkg['allEntryComparisonUpper']+tailComparison,
                scope='First H then one smaller connector, compulsory band closure, then Pratt full sorter. Paid O(N^(3/2)) class calibration, NOT claimed optimal among all schedules.')
