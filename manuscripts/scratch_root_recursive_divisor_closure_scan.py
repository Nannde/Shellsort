"""Paid recursive divisor acquisition + dyadic universal band closure.

No writes. Explicit schedule class ONLY, not ALL Shellsort schedules.
Every radix is a power of2; terminal local cleanup is dense1..q-1.
Exact scan optimum does not constrain other retained-image suffixes.
"""
from fractions import Fraction as F


def _radices(exponents,max_bits):
    k=tuple(exponents)
    if not k or any(type(v) is not int or v<1 for v in k):raise ValueError('Nonempty positive integer radix exponents required')
    if type(max_bits) is not int or max_bits<0:raise ValueError('Nonnegative arithmetic bit limit required')
    K=sum(k)
    if K>max_bits:return k,K,dict(status='UNKNOWN',reason='explicit integer bit-size limit')
    return k,K,None


def recursive_closure_scan(exponents,*,max_bits=4096):
    k,K,limit=_radices(exponents,max_bits)
    if limit is not None:return limit
    N=1<<K;remaining=K;scale=1;count=0;scan=F(0);stages=[]
    for power in k:
        q=1<<power;R=remaining-power
        passes=(q-1)*(R+1)
        per_N=F((q-1)*(R*(1<<(R+1))+1-R),1<<(R+1))
        stage_scan=N*per_N
        assert stage_scan.denominator==1
        stages.append(dict(localBits=remaining,radixBits=power,localLength=1<<remaining,
                           physicalScale=scale,radix=q,remainingBits=R,
                           cleanupPasses=passes,cleanupMandatoryScans=stage_scan))
        count+=passes;scan+=stage_scan;remaining=R;scale*=q
    assert remaining==0 and scan.denominator==1
    minimum=F(N*K*(K-1),2)+K
    assert scan>=minimum and count>=K*(K+1)//2
    return dict(status='exact_schedule_class_scan',N=N,log2N=K,radixExponents=k,
                passCount=count,mandatoryScans=int(scan),minimumOverClass=int(minimum),
                scanExcessOverBinary=int(scan-minimum),stages=tuple(stages),
                scope='Power-of2 recursive radix acquisition, H=dyadic>=q universal representatives, DENSE local terminal1..q-1. Original prefix paid. Not all suffix architectures or ALL schedules')


def recursive_closure_word(exponents,*,max_passes=100000,max_bits=4096):
    if type(max_passes) is not int or max_passes<0:raise ValueError('Nonnegative pass limit required')
    formula=recursive_closure_scan(exponents,max_bits=max_bits)
    if formula['status']=='UNKNOWN':return formula
    if formula['passCount']>max_passes:return dict(status='UNKNOWN',reason='explicit actual schedule length limit')
    word=[];groups=[]
    for stage in reversed(formula['stages']):
        D=stage['physicalScale'];q=stage['radix'];n=stage['localLength'];start=len(word)
        bands=[]
        for j in range(stage['localBits']-1,stage['radixBits']-1,-1):
            H=1<<j;offset=len(word)
            word.extend(D*(H+r) for r in range(q-1,0,-1))
            bands.append(dict(localH=H,wordStart=offset,wordEnd=len(word)))
        word.extend(D*r for r in range(q-1,0,-1))
        groups.append(dict(physicalScale=D,radix=q,localLength=n,wordStart=start,wordEnd=len(word),bands=tuple(bands)))
    N=formula['N'];word=tuple(word)
    assert len(word)==len(set(word))==formula['passCount']
    assert all(1<=g<N for g in word) and word[-1]==1
    assert sum(N-g for g in word)==formula['mandatoryScans']
    return dict(status='exact_sorting_word',N=N,gaps=word,groups=tuple(groups),
                passCount=len(word),mandatoryScans=formula['mandatoryScans'],
                scope='One explicit representative order of the stated class. Sorting proof uses actual recursive q-chain completion/preservation, no free acquisition')


def binary_recursive_closure_bounds(K,*,max_bits=4096):
    if type(K) is not int or K<1:raise ValueError('Positive log2N required')
    if type(max_bits) is not int or max_bits<0:raise ValueError('Nonnegative arithmetic bit limit required')
    if K>max_bits:return dict(status='UNKNOWN',reason='explicit integer bit-size limit')
    N=1<<K;passes=K*(K+1)//2;scan=N*K*(K-1)//2+K
    moves=N*passes//2
    return dict(status='proved_binary_class_bounds',N=N,passCount=passes,mandatoryScans=scan,
                actualWorstMovesUpper=moves,actualWorstComparisonsUpper=scan+moves,
                scope='All radix2 schedule in this specific class, each real pass at most N/2 shifts; Theta(Nlog²N) comparisons forced on EVERY input by scans. Not a new Pratt-order record or matching move lower')


def radix_scan_replacement_gap(k,R):
    if any(type(v) is not int for v in (k,R)) or k<1 or R<0:raise ValueError('k>=1,R>=0 required')
    def f(t):return F(t*(t-1),2)+F(t,1<<t)
    stage=F(((1<<k)-1)*(R*(1<<(R+1))+1-R),1<<(R+1))
    gap=stage+f(R)-f(R+k)
    assert gap>=0
    return dict(status='exact_one_radix_replacement_gap',normalizedScanGap=gap,
                zeroGap=(gap==0),
                scope='Class scan Bellman: replace one2^k radix by k radix2 stages, same remaining recursive subproblem R. Equality iff k1 or(k2,R0)')


def recursive_closure_for_length(N,exponents=None,*,max_passes=100000,max_bits=4096):
    """Actual ANY-N truncation of the least-power-of2 paid class word.

    Large padding is analytical only; gaps>=N are deleted and the
    actual scan count uses N. Under half restriction the final radix
    exponent drops by1, so every layout retains a full class word
    at L=2^floor(log2N), giving a uniform original-N scan lower.
    """
    if type(N) is not int or N<2:raise ValueError('Integer N>=2 required')
    K=(N-1).bit_length();bits=(1,)*K if exponents is None else tuple(exponents)
    if sum(bits)!=K:raise ValueError('Radix exponents must sum to ceil(log2N)')
    base=recursive_closure_word(bits,max_passes=max_passes,max_bits=max_bits)
    if base['status']=='UNKNOWN':return base
    M=1<<K;L=1<<(N.bit_length()-1);k=L.bit_length()-1
    word=tuple(g for g in base['gaps'] if g<N);scan=sum(N-g for g in word)
    lower=L*k*(k-1)//2+k
    assert scan>=lower
    result=dict(status='exact_ANYN_paid_class_word',N=N,paddedPower=M,gaps=word,
                mandatoryScans=scan,uniformClassScanLower=lower,lowerPower=L,
                scope='Least-power-of2 padded recursive class, actual gaps>=N omitted/scans use ORIGINAL N; every layout Omega(Nlog²N) comparisons on EVERY input. Not unrestricted Shellsort lower')
    if all(b==1 for b in bits):
        moves=(M//2)*len(word)
        result.update(actualWorstMovesUpper=moves,actualWorstComparisonsUpper=scan+moves)
    return result
