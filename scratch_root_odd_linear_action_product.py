"""Genuine odd linear-times-binary-action candidate arithmetic, no writes.

Does NOT establish a growing-scale cost upper. Supplied action/fee
tables require independent actual-orbit validation. Lower bounds
concern the certificate CLASS, not ONE actual input's moves.
"""
from fractions import Fraction as F
from scratch_root_reflection_odd_binary_transport import reflect_complement_mask


def odd_linear_action_table(pair_weights,action,*,max_masks=262144):
    """R(B)=A(B)*sum_s v_s(b_s+b_(N-1-s)-1), N=2H.

    Returns exact odd table, algebraic directed/absolute derivative
    caps, not fee feasibility. Requires action to be even with zero
    endpoints, in[0,H], with EVERY one-bit derivative <=1 in magnitude.
    The actual FULL-macro binary action has those proved properties.
    """
    v=tuple(map(F,pair_weights));H=len(v);N=2*H
    if not H:raise ValueError('At least one physical mirror pair required')
    size=1<<N
    if size>max_masks:return dict(status='UNKNOWN',reason='complete action table limit')
    if len(action)!=size:return dict(status='UNKNOWN',reason='complete binary action table required')
    A=tuple(map(F,action));S=sum(map(abs,v),F(0))
    if A[0] or A[-1] or any(a<0 or a>H for a in A):
        raise ValueError('Macro action requires zero endpoints and values in[0,H]')
    L=[];R=[]
    for B in range(size):
        if A[reflect_complement_mask(N,B)]!=A[B]:raise ValueError('Even action required')
        linear=sum((v[s]*(int(B>>s&1)+int(B>>(N-1-s)&1)-1) for s in range(H)),F(0))
        assert abs(linear)<=S;L.append(linear);R.append(linear*A[B])
    K=[S+H*abs(v[min(z,N-1-z)]) for z in range(N)]
    assert sum(K,F(0))==4*H*S
    for B in range(size):
        assert R[reflect_complement_mask(N,B)]==-R[B]
        for z in range(N):
            if B>>z&1:continue
            nxt=B|1<<z;delta=A[nxt]-A[B]
            if abs(delta)>1:raise ValueError('Macro one-bit action derivative must have magnitude<=1')
            weight=v[min(z,N-1-z)]
            actual=R[nxt]-R[B]
            assert actual==L[B]*delta+weight*A[nxt]
            assert abs(actual)<=K[z]
    return dict(status='exact_algebraic_candidate',potential=R,oddLinear=L,
                totalAbsolutePairWeight=S,coordinateDerivativeCaps=K,
                sumDerivativeCaps=4*H*S,
                premise='Action table must separately be proved equal to actual FULL-macro binary mean; this checks parity and capacity only, not fee upper inequalities',
                scope='Genuine nonlinear reflection-odd repair, NOT an even correction; arbitrary signed spatial pair weights')


def required_spatial_weight_capacity(H,m,total_certificate_budget):
    if any(type(a) is not int for a in (H,m)) or m<1 or H<m*m+1:
        raise ValueError('Integers H>=m^2+1,m>=1 required')
    L=F(total_certificate_budget)
    if L<0:raise ValueError('Nonnegative fully paid total certificate budget required')
    harmonic=sum((F(1,j) for j in range(1,m+1)),F(0))
    base=F(H-m*m,2)*harmonic
    lower=(base-L)/(4*H)
    return dict(status='necessary_class_condition',harmonic=harmonic,
                harmonicQuadraticRelaxationFloor=base,
                totalAbsolutePairWeightLower=max(F(0),lower),unclippedLower=lower,
                premise='An ALL-mask centered actual FULL-word fee certificate with potential Q2+odd-linear-times-action and fully paid budget L is required',
                scope='Necessary coefficient/cancellation capacity only; not an actual cost lower or a sufficient all-input certificate')
