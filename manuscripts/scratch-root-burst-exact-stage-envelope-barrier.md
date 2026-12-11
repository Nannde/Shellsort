# Even exact old-prefix stage maxima overprice the burst candidate

2026-10-14. Root analytic continuation after§343. Reuses the sawtooth
source and periodic inversion calculation of§333, but now checks every
actual earlier burst, every retained anchor, arbitraryN and finite boundaries
to obtain a uniform exact conditional-stage envelope obstruction. No Lean
verification, priority claim, full-word cost lower or candidate rejection.

## One genuine finite source at every selected stage

Use the unchanged architectureH=ceil(log2N), K=ceil(log2(H+2)),
R=ceil(H/K), dyadic/m-minus-one anchors, samples only everyKth band;
sample choices may be any fixed integers in those bands, with at mostR
per band. Atj=tK,1<=t<=floor(H/(2K)), put

    m=2^(H-j), q=m-1, d=2^(K-3), A=2m-d.

ForH>=64, d>=16, d dividesm, m>=d andN>=4d. Define one finite raw array

    X_i=i+v_(i mod d),
    v_a=A*(a-(d-1)/2), 0<=i<N.

A is even, so everyv_a is integer. Moreover allv_a have one common
residue modulod, and the numerical keys have distinct residues as physical
i runs across one period. Within each residue the keys rise byd, hence
the entire finite array has distinct keys. Rank-compress it to an ordinary
permutation; all sortedness and all standard insertion costs are preserved.

The ACTUAL old gap word consists ofg>q. Its backbone positive gaps are
multiples ofm, hence ofd, and are already sorted. Its backbone negative
gaps have residue-1 modulod and length at least2m-1. Fora>=1 their key
increment isg-A>=d-1>0; the seam increment isg+A(d-1)>0. Every other
old gap is from an earlier burst and has lengthg>=2^(K-1)m. Meanwhile

    range(v)=A(d-1)<2md=2^(K-2)m<g.

Thus every nonbackbone old gap is sorted as well, regardless of its
residue. The full earlier word executes with ZERO moves on this one input;
no sample or constraint is omitted. Its comparison fees may be nonzero
and are not used as a free-entry complexity claim.

## Exact finite current-pass fee

Becauseq=m-1=-1modd, the physical q-chain inversion partners of a root
with residuea are exactly indexlagsk=1,...,a. For suchk there is no wrap,
and the positive raw rank span is

    X_i-X_(i+kq)=k(A-q)=k(m-d+1)>0.

For any largerk, writek=td+r. If r<=a, its span is
r(m-d+1)-td(m-1), negative fort>=1 because r<=d-1 andm>=d.
If r>a the additional wrap subtractsAd, so it is negative too. For
k<d andk>a the same wrap makes it negative. Thus the entire inversion
list is exact, not just a lower subset. Complete insertion moves equal
these actual q-chain inversion pairs.

LetT=floor(N/d), r=Nmodd. Every permitted partner is within the finite
array except a counted right-edge truncation, giving the exact formula

    W_q(X)=sum_(a=0)^(d-1) sum_(k=1)^a
                 max(0,1+floor((N-1-kq-a)/d))
           = T*d(d-1)/2 -(m/d)*d(d²-1)/6
                 +r(d-1)-r(r-1)/2.

The second identity is valid here because all untruncated algebraic
counts are nonnegative. It follows fromq=(m/d)d-1 and counting the
conditiona-k<r. This includes nonpowerN and unequal finite q-chains.

For a simple uniform lower, md<=2^(H-3)<N/4, so
N-(d-1)q>=3N/4. At leastfloor((N-(d-1)q)/d)>=N/(2d) roots of EACH
residue can include ALL its inversion partners. Hence

    W_q(X) >=N(d-1)/4 >=Nd/8 >=NH/64.

No protected-margin limit or periodic upper is used for this finite lower.
The older periodic source/cost identity is explicitly reused; the new
point is exact old-burst admission and finite allN arithmetic.

## Exact independent-stage oracle cannot reach scan order

For each genuine candidate checkpoint let

    M_q=max_(x inFix(allactualoldgaps)) W_q(x),
    E_N=sum_(q inword) M_q.

An upper-bound proof that pays each pass by any uniform conditional
stage bound must pay at leastE_N; E_N itself is the strongest such
independent-stage move budget. The sources above yield

    E_N >=floor(H/(2K))*NH/64
         >=NH²/(256K), H>=64.

The actual word's scansB_N<=6NH²/K², therefore

    E_N/B_N >=K/1536.

Thus even exact stage maxima, retaining ALL older gaps rather than an
approximate spectrum or a single anchor, lose at leastOmega(loglogN)
relative to the target-order scan budget. The old burstcount/currentcount
comparability condition of§330 is not used. Choosing all static stage
bounds optimally cannot remove this loss.

This does not show that the actual candidate is slow: the witnesses
depend onm and hence are DIFFERENT INPUTS at different stages. We do not
add their actual fees into one history. It does not exclude arbitrary
other schedules, or hybrids/joint temporal potentials that charge several
stages together and retain the paid entry trajectory. Comparisons obey
W_q<=C_q, so the exact independent comparison-stage envelope has the same
obstruction, but the whole-word comparison worst-case lower is unchanged.

The spectral-price note is a separate corollary for one certificate family;
this exact-stage statement needs no assumption on spectral weights.
The seven finite half-hole tables are independent upper diagnostics;
their growth is not the proof of this uniform envelope lower.

## Verification

The standalone verifier reconstructs actual candidate words independently,
checks everyoldgap and source-admission inequality symbolically at22
astronomical/nonpower sizes, computes exact closed finite fees with integer
counts, and separately literally executes moderate arrays and their full
old words. It imports no candidate/source driver/old verifier. The proof
of the uniform quantifiers is the arithmetic above, not finite sampling.
Final all-fixed-word matching complexity and actual paid prefix remain open.

Completed independent audit:22 independently constructed actual schedules,
338 selected checkpoints,372667 all-old-gap admission coordinates,4009760
finite root counts,19937 allH arithmetic checks;45 literal complete old
prefix histories/990 literal passes,5804658 shifts,9668845 key comparisons,
3434341 physical old-order coordinates,419743 independent finite inversion
pairs and87360 complete wrapping lag checks. Every process finished exit0.
