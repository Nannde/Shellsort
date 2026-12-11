"""Pure research oracle: coprime Apéry holes on one actual whole word.

Not an unrestricted schedule optimum. Resource limits return UNKNOWN.
No file writes; frozen after registration.
"""
from fractions import Fraction as F
from math import gcd


def coprime_hole_data(p,r,g,*,max_holes=1000000):
    if any(type(v)is not int for v in(p,r,g,max_holes))or not 2<=p<r or gcd(p,r)!=1 or g<1 or max_holes<0:
        raise ValueError('2<=p<r coprime, positive target and nonnegative limit required')
    genus=(p-1)*(r-1)//2
    if genus>max_holes:return dict(status='UNKNOWN',reason='explicit semigroup-hole limit')
    holes=tuple(sorted(r*d-p*m for d in range(1,p)for m in range(1,r*d//p+1)))
    assert len(holes)==genus and len(set(holes))==genus
    inv=pow(r,-1,p)
    target_holes=tuple(h for h in holes if h%g==0)
    density=sum((F(p-(h*inv)%p,p)for h in target_holes),F(0))
    d0=gcd(p,g);P=p//d0;G=g//d0
    floor_lower=F(r*(P*P-1),6*P*G)-F(P-1,2)
    assert density>=floor_lower
    c=(p-1)*(r-1)
    if g==1:assert density>=F(c,12)
    if 2*g<=p and 8*g<=r:assert density>=F(p*r,16*g)
    return dict(status='exact_coprime_hole_density',p=p,r=r,target=g,conductor=c,
                genus=genus,holes=holes,targetHoles=target_holes,
                quotientGenus=len(target_holes),affineDensity=density,
                congruenceCountLower=floor_lower,
                scope='ONE explicit p-periodic p/r-sorted source. Not all target-hole weights are uniformly positive.')


def semigroup_member(h,p,r):
    return h>=r*((h*pow(r,-1,p))%p)


def _phase_fee(H,p,r,phase,target_holes):
    inv=pow(r,-1,p);fee=0
    for h in target_holes:
        end=H-h
        if end<=0:continue
        d=(h*inv)%p
        for k in range(p-d):
            residue=(r*k-phase)%p
            if residue<end:fee+=1+(end-1-residue)//p
    return fee


def coprime_actual_atom_source(N,H,p,r,g,*,other_small_gaps=(),
                              max_sites=100000,max_holes=1000000,max_work=3000000):
    if any(type(v)is not int for v in(N,H,p,r,g,max_sites,max_holes,max_work))or N<2*H or H<2 or not 1<=g<H or min(max_sites,max_holes,max_work)<0:
        raise ValueError('N>=2H>=4, target in[1,H), nonnegative limits required')
    if not 2<=p<r or gcd(p,r)!=1:raise ValueError('2<=p<r coprime required')
    A=tuple(sorted(set(other_small_gaps)))
    if any(type(a)is not int or not 1<=a<H or a==g for a in A):raise ValueError('Other small gaps must be legal, distinct from target')
    if any(not semigroup_member(a,p,r)for a in A):
        return dict(status='NO_SEMIGROUP_CERTIFICATE',reason='An actual other small gap is not in the proposed retained semigroup')
    if semigroup_member(g,p,r):return dict(status='NO_SEMIGROUP_CERTIFICATE',reason='Target already lies in retained semigroup')
    if H<2*p*r:return dict(status='UNKNOWN',reason='H>=2pr finite block margin is not available')
    if N>max_sites:return dict(status='UNKNOWN',reason='explicit source-site limit')
    data=coprime_hole_data(p,r,g,max_holes=max_holes)
    if data['status']!='exact_coprime_hole_density':return data
    work=p*sum(p-(h*pow(r,-1,p))%p for h in data['targetHoles'])
    if work>max_work:return dict(status='UNKNOWN',reason='explicit phase-pair counting limit')
    fees=tuple(_phase_fee(H,p,r,s,data['targetHoles'])for s in range(p))
    average=sum((F((H-h)*(p-(h*pow(r,-1,p))%p),p)for h in data['targetHoles']),F(0))
    assert F(sum(fees),p)==average
    phase=max(range(p),key=fees.__getitem__)
    inv=pow(r,-1,p)
    raw=tuple((i+phase)-(r-1)*(((i+phase)*inv)%p)for i in range(H))
    ranks={v:j for j,v in enumerate(sorted(raw))};assert len(ranks)==H
    block=tuple(ranks[v]for v in raw)
    t,tail=divmod(N,H)
    x=tuple(b*H+v for b in range(t)for v in block)+tuple(range(t*H,N))
    W=t*fees[phase]
    assert W>=F(N,4)*data['affineDensity']
    if g==1:assert W>=F(N*data['genus'],24)
    if 2*g<=p and 8*g<=r:assert W>=F(N*p*r,64*g)
    return dict(status='exact_coprime_actual_atom_source',N=N,H=H,p=p,r=r,target=g,
                otherSmallGaps=A,input=x,phase=phase,phaseFees=fees,
                exactTargetMoves=W,phaseAverageFee=average,holeData=data,
                actualMoveLower=F(N,4)*data['affineDensity'],
                safeConditionalMoveUpper=F(N*data['quotientGenus'],2),
                scope='Every other small gap must lie in<p,r>; ALL gaps>=H held. ONE initial source, only first target pass moves, arbitrary order/repeats. Gap-set dependent, not a random-gap-set minimax bound.')


def coprime_prefix_escape_source(N,p,r,word,**limits):
    """A real first escape prefix; arbitrary later gaps pay nonnegative fees."""
    if type(N)is not int or not 2<=p<r or gcd(p,r)!=1:raise ValueError('Positive length and2<=p<r coprime required')
    word=tuple(word)
    if any(type(g)is not int or not 1<=g<N for g in word):raise ValueError('All whole-word gaps must be legal')
    escape=next((j for j,g in enumerate(word)if not semigroup_member(g,p,r)),None)
    if escape is None:return dict(status='NO_ESCAPE_CERTIFICATE',reason='This word never leaves the proposed retained semigroup')
    if N<4*p*r:return dict(status='UNKNOWN',reason='N>=4pr finite block margin is not available')
    g=word[escape];H=2*p*r
    out=coprime_actual_atom_source(N,H,p,r,g,
                                  other_small_gaps=tuple(a for a in word[:escape]if a<H),**limits)
    if out['status']!='exact_coprime_actual_atom_source':return out
    # Remove the exact-whole-word assertion: arbitrary suffix need not be inert.
    out.update(status='actual_first_escape_whole_word_lower',word=word,escapeIndex=escape,
               wholeWordMoveLower=out['exactTargetMoves'],
               wholeWordComparisonLower=out['exactTargetMoves']+sum(N-a for j,a in enumerate(word)if j!=escape),
               scope='ONE initial ordinary input fixes the entire prefix. First semigroup-external pass pays exactTargetMoves. Arbitrary suffix allowed; only nonnegative fees used after escape. No sum of independently chosen sources.')
    return out
