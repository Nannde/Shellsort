"""Coherent complementary-residue sources for actual multiple acquisition.

Two-small-gap comparison barrier is an ARCHITECTURE result. The general
gcd-essential atom gives only a scoped full-word move lower, not all words.
"""
from fractions import Fraction as F
from math import gcd,lcm
from scratch_root_paid_single_connector_band import reversed_block_q_inversions as I
from scratch_root_weighted_apery_window_budget import weighted_basis_data


def _priority_block(length,p,reverse):
    raw=[((p-1-i%p)if reverse else i%p)*(length+1)+i//p for i in range(length)]
    rank={v:j for j,v in enumerate(sorted(raw))}
    return tuple(rank[v]for v in raw)


def complementary_residue_sources(N,H,p,q,*,max_sites=100000,max_pair_tests=2000000):
    if any(type(v)is not int for v in(N,H,p,q,max_sites,max_pair_tests))or N<2*H or H<2 or not 1<=p<=H or not 1<=q<H or min(max_sites,max_pair_tests)<0:
        raise ValueError('N>=2H>=4,1<=p<=H,1<=q<H and nonnegative limits required')
    if q%p==0:return dict(status='NO_GCD_CERTIFICATE',reason='p divides target q; this fixed-point atom gives no charge')
    if N>max_sites:return dict(status='UNKNOWN',reason='explicit source-site limit')
    t,r=divmod(N,H)
    if 2*(I(H,q)+I(r,q))>max_pair_tests:return dict(status='UNKNOWN',reason='explicit local numeric-pair limit')
    inputs=[];moves=[]
    for reverse in(False,True):
        full=_priority_block(H,p,reverse);partial=_priority_block(r,p,reverse)
        fullW=sum(full[i]>full[j]for i in range(H)for j in range(i+q,H,q))
        partialW=sum(partial[i]>partial[j]for i in range(r)for j in range(i+q,r,q))
        x=tuple(b*H+v for b in range(t)for v in full)+tuple(t*H+v for v in partial)
        assert sorted(x)==list(range(N))
        inputs.append(x);moves.append(t*fullW+partialW)
    common=lcm(p,q)
    pairSum=t*(I(H,q)-I(H,common))+I(r,q)-I(r,common)
    assert sum(moves)==pairSum
    choice=int(moves[1]>moves[0])
    if 2*q<=H:assert F(pairSum,2)>=F(N*H,32*q)
    return dict(status='exact_complementary_residue_sources',N=N,H=H,p=p,q=q,inputs=tuple(inputs),
                sourceTargetMoves=tuple(moves),pairMoveSum=pairSum,chosenInput=inputs[choice],chosenSign=choice,
                exactExistentialMoveLower=F(pairSum,2),comparisonChargeLower=F(N*H,32*q),
                scope='Both inputs hold p and ALL gaps>=H. ONE chosen input before word starts; any word using only q and p-multiple small gaps has target q as its only moving pass. No rank reset.')


def two_small_gap_budget(N,H,q,p,*,max_span=100000):
    if any(type(v)is not int for v in(N,H,p,q))or N<2*H or H<2 or not 1<=q<p<=H:
        raise ValueError('N>=2H>=4 and1<=q<p<=H required (p=H permits one small gap)')
    data=weighted_basis_data(N,H,(q,p,H),max_span=max_span)
    if data['status']!='exact_weighted_primitive_data':return data
    qHeld=q-data['primitiveCount'];K=(H+q-1)//p
    assert qHeld<=K+2
    t,r=divmod(N,H);common=lcm(p,q)
    pairSum=t*(I(H,q)-I(H,common))+I(r,q)-I(r,common)
    acquire=max(F(N*H,32*q),F(N-q),F(pairSum,2))
    lower=F(data['mandatoryBasisScan'])+acquire
    if q*q>16*H:
        assert 2*data['primitiveCount']>=q
        assert data['mandatoryBasisScan']>=F(N*q,16)
    assert lower**2>=F(N*N*H,128**2)
    return dict(status='joint_two_small_gap_comparison_lower',N=N,H=H,q=q,p=p,
                closureData=data,windowHeldResidues=qHeld,representationCountUpper=K+2,
                acquisitionCharge=acquire,minimumAcquisitionCharge=F(N*H,32*q),
                jointRequiredScan=data['mandatoryBasisScan'],complementaryMoveSum=pairSum,
                coherentSourceComparisonLower=lower,classLowerSquared=F(N*N*H,128**2),
                scope='At most TWO distinct gaps below H, arbitrary legal larger gaps/order/repeats, universal macro closure. Source may depend on gap SET, not history; no arbitrary randomized-gap-set lower claimed.')


def essential_small_gap_source(N,H,small_gaps,target,*,max_sites=100000,max_pair_tests=2000000):
    A=tuple(sorted(set(small_gaps)))
    if type(H)is not int or H<2 or any(type(g)is not int or not 1<=g<H for g in A)or target not in A:
        raise ValueError('Distinct small positive gaps belowH and a selected member required')
    others=tuple(g for g in A if g!=target);d=0
    for g in others:d=gcd(d,g)
    if not d:d=H
    if target%d==0:return dict(status='NO_GCD_CERTIFICATE',reason='Other-small-gap gcd divides target; atom cannot charge it')
    out=complementary_residue_sources(N,H,d,target,max_sites=max_sites,max_pair_tests=max_pair_tests)
    if out['status']!='exact_complementary_residue_sources':return out
    out.update(otherSmallGapGcd=d,smallGaps=A,target=target,
               scope='Actual whole word: all OTHER small gaps are fixed by this source, all large>=H fixed, first target is only moving pass. Source chosen once from full gap set; gcd condition essential.')
    return out
