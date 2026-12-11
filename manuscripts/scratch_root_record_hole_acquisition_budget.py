"""Semigroup-paid comparison boundary for whole acquisition words, no writes.

All costs concern standard insertion Shellsort on distinct keys.  The
record budget requires every surviving gap to be outside the semigroup
retained before that pass.  It is NOT a budget for arbitrary raw repeats.
"""
from fractions import Fraction
from scratch_root_cut_rank_block_transfer import semigroup_cut_budget


def _held(info, h):
    return h >= info['apery'][h % info['q']]


def record_hole_acquisition_budget(generators, word, *, max_modulus=100000):
    """Exact arithmetic certificate; UNKNOWN/NOT_REDUCED has no price.

    Every step retains the actual accumulated semigroup.  The sum of
    first-return multiples is an upper bound on ALL prefix-MIN records
    (including chain roots) of the SAME whole history at EVERY length.
    """
    gens=tuple(sorted(set(generators)));word=tuple(word)
    if any(type(g) is not int or g <= 0 for g in word):
        raise ValueError('Positive integer gaps required')
    initial=semigroup_cut_budget(gens,max_modulus=max_modulus)
    if initial['status'] != 'exact':return initial
    current=initial;steps=[];total=0
    for index,g in enumerate(word):
        if _held(current,g):
            return dict(status='NOT_REDUCED',index=index,gap=g,
                        reason='A retained pass may add records without acquiring holes; delete it pointwise first')
        multiplier=2
        while not _held(current,multiplier*g):multiplier+=1
        p=multiplier*g
        next_gens=tuple(sorted(set(gens+(g,))))
        nxt=semigroup_cut_budget(next_gens,max_modulus=max_modulus)
        if nxt['status'] != 'exact':return nxt
        released=current['firstHoleMoment']-nxt['firstHoleMoment']
        multiples_mass=g*multiplier*(multiplier-1)//2
        assert p <= 2*multiples_mass <= 2*released
        steps.append(dict(gap=g,firstReturnMultiplier=multiplier,
                          firstReturnMultiple=p,newlyHeldMultiplesMass=multiples_mass,
                          acquiredHoleMoment=released,
                          beforeMoment=current['firstHoleMoment'],afterMoment=nxt['firstHoleMoment']))
        total+=p;gens=next_gens;current=nxt
    A=initial['firstHoleMoment'];delta=A-current['firstHoleMoment']
    assert total <= 2*delta
    return dict(status='exact',passes=len(word),steps=steps,
                initialFirstHoleMoment=A,finalFirstHoleMoment=current['firstHoleMoment'],
                acquiredHoleMoment=delta,allLengthRecordBudget=total,
                coarseRecordBudget=2*delta,
                comparisonSpectralWindowError=A+total,
                coarseComparisonSpectralWindowError=A+2*delta,
                scope='ALL initially retained-sorted inputs; actual whole reduced acquisition word; prefix acquisition is not included')


def whole_word_joint_window(length, finite_all_input_joint, initial_hole_moment,
                            acquired_hole_moment, *, move_weight=1, comparison_weight=1):
    """Conditional uniform certificate for a SAME-input joint maximum.

    B must be the actual max of alpha*W+beta*C, not alpha*maxW+beta*maxC.
    Upper only needs a proved all-input bound B.  Price is
    (alpha+beta)*rho+beta*t for the same algebraically reduced word.
    """
    if type(length) is not int or length<=0:raise ValueError('Positive length required')
    A=initial_hole_moment;delta=acquired_hole_moment
    if any(type(v) is not int or v<0 for v in (A,delta)) or delta>A:
        raise ValueError('Valid initial/acquired nonnegative hole moments required')
    alpha=Fraction(move_weight);beta=Fraction(comparison_weight);B=Fraction(finite_all_input_joint)
    if min(alpha,beta,B)<0:raise ValueError('Nonnegative costs and weights required')
    error=(alpha+beta)*A+2*beta*delta
    return dict(status='conditional_certificate',priceLower=B/length,
                priceUpper=(B+error)/length,uniformError=error,
                premise='B is the SAME-input joint maximum for ALL retained entries of the SAME reduced word; upper needs a proved all-input bound only',
                scope='Fixed whole word; arbitrary order, every length; no INPUT-law reset or unpaid prefix')
