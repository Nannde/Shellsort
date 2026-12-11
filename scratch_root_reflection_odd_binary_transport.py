"""Reflection-odd binary-transport normal form, no writes.

Finite algebraic tables do NOT prove an actual Shellsort cost upper.
Endpoint fees must be actual whole-word fees and434's gauge retained.
"""
from fractions import Fraction as F
from scratch_root_quadratic_mask_budget_obstruction import translated_position_envelope_floor


def reflect_complement_mask(length,mask):
    if type(length) is not int or length<1 or type(mask) is not int or not 0<=mask<1<<length:
        raise ValueError('Positive length and valid finite LOW mask required')
    reverse=sum(1<<(length-1-i) for i in range(length) if mask>>i&1)
    return ((1<<length)-1)^reverse


def reflection_odd_normal_form(length,potential,action,*,max_masks=262144):
    """Exact algebraic symmetrization; caller supplies actual binary action.

    For a valid actual endpoint law fsmall-flarge=grad(action), each
    canonical defect is the average of the original defect and the
    reflected-complement EDGE defect. Merely supplying numbers does
    not certify that law or that original defects were nonnegative.
    """
    if type(length) is not int or length<1:raise ValueError('Positive length required')
    size=1<<length
    if size>max_masks:return dict(status='UNKNOWN',reason='mask table limit')
    if len(potential)!=size or len(action)!=size:
        return dict(status='UNKNOWN',reason='complete potential/action tables required')
    P=tuple(map(F,potential));A=tuple(map(F,action))
    if A[0] or A[-1]:raise ValueError('Actual binary action is zero on empty/full LOW sets')
    odd=[];canonical=[]
    for low in range(size):
        tau=reflect_complement_mask(length,low)
        if A[tau]!=A[low]:raise ValueError('Binary action must be reflection-complement even')
        h=(P[low]-P[tau])/2;odd.append(h);canonical.append(h-A[low]/2)
    assert odd[-1]-odd[0]==P[-1]-P[0]
    assert canonical[-1]-canonical[0]==P[-1]-P[0]
    assert all(odd[reflect_complement_mask(length,i)]==-odd[i] for i in range(size))
    return dict(status='exact_algebraic_normal_form',oddPotential=odd,
                canonicalLargerPotential=canonical,
                endpointDifference=P[-1]-P[0],
                premise='Actual whole-word fees must satisfy reflection and434 binary-action gauge; a feasible original certificate is required before this is a cost certificate',
                scope='ONE fixed arbitrary positive-gap word or input-independent word law; moves only; no changed INPUT law')


def residue_checkpoint_energy(length,mask,modulus):
    """Squared norm of residue-mean projection of centered LOW indicator.

    Unequal finite residue sizes are kept. This fixed projection commutes
    with physical reflection for ANY modulus, including nondivisors.
    Composition with actual binary checkpoint transport is nonlinear,
    but the scalar energy remains reflection-complement EVEN.
    """
    reflect_complement_mask(length,mask)
    if type(modulus) is not int or modulus<1:raise ValueError('Positive modulus required')
    k=mask.bit_count();total=F(0)
    for r in range(min(modulus,length)):
        sites=range(r,length,modulus);n=len(sites)
        centered=sum((F(int(mask>>i&1))-F(k,length) for i in sites),F(0))
        total+=centered*centered/n
    return total


def even_transport_quadratic_budget_floor(H,m):
    out=translated_position_envelope_floor(H,m)
    out['premise']='Certificate Phi=ONE fixed signed quadratic INITIAL LOW-mask Q + ANY reflection-complement-even E, valid on ALL actual FULL-macro marginal edges; endpoints fully paid'
    out['scope']='Certificate-class lower ONLY; includes arbitrary scalar binary action and even nonlinear actual-checkpoint energies, excludes nonlinear reflection-odd transport, rank/time-dependent switching and new state variables'
    return out


def normalized_remainder_derivative_caps(length,remainder,*,max_masks=262144):
    """Directed coordinate envelopes for a normalized nonlinear remainder.

    If a valid centered-fee certificate has potential Q2+remainder,
    these caps permit an algebraic quadratic relaxation. They are NOT
    actual costs or an upper on a fee field without that premise.
    """
    if type(length) is not int or length<1:raise ValueError('Positive length required')
    size=1<<length
    if size>max_masks:return dict(status='UNKNOWN',reason='remainder table limit')
    if len(remainder)!=size:return dict(status='UNKNOWN',reason='complete remainder table required')
    R=tuple(map(F,remainder))
    if R[-1]!=R[0]:raise ValueError('Remainder endpoint difference must be paid/normalized to zero')
    caps=[max(R[B|1<<z]-R[B] for B in range(size) if not B>>z&1) for z in range(length)]
    assert sum(caps,F(0))>=0 # any complete rank path has zero total remainder
    return dict(status='exact_algebraic_derivative_caps',coordinateCaps=caps,
                sumCoordinateCaps=sum(caps,F(0)),endpointDifference=F(0),
                premise='Valid actual centered-fee certificate with ONE fixed quadratic part plus this normalized remainder required',
                scope='Necessary cancellation capacity of a nonlinear remainder, not an actual same-input cost')
