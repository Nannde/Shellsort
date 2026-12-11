"""Period-independent finite-to-spectral certificate arithmetic.

No writes or finite-graph optimization. Certification requires a genuine
finite worst-cost bound supplied by the caller; this helper does NOT
discover/prove that input bound. Resource/failed premises return UNKNOWN.
"""
from fractions import Fraction


def finite_to_spectral_certificate(conductor,length,passes,finite_move_bound):
    if any(type(v) is not int or v<0 for v in (length,passes,finite_move_bound)):
        raise ValueError('Length, pass count, finite move budget must be nonnegative integers')
    if type(conductor) is not int or conductor<1:
        raise ValueError('Conductor must be positive')
    margin=4*conductor*(passes+1);core=length-2*margin
    if core<=0:
        return dict(status='UNKNOWN',reason='finite window has no certified protected core')
    return dict(status='conditional_certificate',conductor=conductor,length=length,
                passes=passes,margin=margin,coreLength=core,
                movePriceUpper=Fraction(finite_move_bound,core),
                comparisonPriceUpper=Fraction(finite_move_bound,core)+passes,
                premise='Caller must prove this fixed whole word has max moves <= the finite bound on ALL retained-sorted inputs of this length',
                scope='Period/state-count-independent sufficient whole-word spectral bound')


def restrict_word_to_cofinite_holes(generators,word):
    """Finite canonical deletion with genuine positive closure membership.

    Stops at first1, retains inherited order, deletes semigroup/repeats.
    No authorization to delete fees from an earlier acquisition prefix.
    """
    gens=tuple(sorted(set(generators)));word=tuple(word)
    if not gens or any(type(v) is not int or v<1 for v in gens+word):
        raise ValueError('Positive integer generators and gaps required')
    top=max(word,default=0);S=[False]*(top+1);S[0]=True
    for n in range(1,top+1):S[n]=any(n>=g and S[n-g] for g in gens)
    used=set();out=[];deleted=[];after=False
    for g in word:
        if after or S[g] or g in used:deleted.append(g);continue
        out.append(g);used.add(g)
        if g==1:after=True
    return dict(word=tuple(out),deleted=tuple(deleted),
                scope='Pointwise exact retained-input moves; inert comparison scans deleted')
