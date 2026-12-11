# A linear-arity dyadic two-anchor tail, with every connector paid

2026-10-14. Root analytic continuation after §342. Reuses retained
sortedness and §304's half-hole pass bound. No Lean verification or priority
claim. Conditional entry is unpaid; the final all-fixed-word optimum remains
unresolved. This is an all-length growing-arity statement, not a finite fit.

## Exact quotient holes at a halving pair

Let s=2h>=4. At entry Fix(2h-1,2h), consider the actual h-pass.
The quotient semigroup {ell>=0:ell*h belongs to<2h-1,2h>} is exactly
<2,2h-1>. Indeed, the coefficient of2h-1 must be divisible byh, by
reduction moduloh; dividing the resulting expression byh proves both
inclusions. Its holes are1,3,...,2h-3, exactlyh-1 of them. Therefore the
actual first pass has W_h<=floor(N(h-1)/2), including unequal finite chains.

After it, h and2h-1 remain sorted. Put q=h-1. The quotient of<h,2h-1>
alongq has exactly the holes1,...,h-1. For1<=ell<=h-1, representing
ell(h-1)=a*h+b*(2h-1) would force b congruent toell moduloh, hence
b>=ell and b*(2h-1)>ell(h-1), a contradiction. Conversely, choosing
a+b=h-1, b=0,...,h-1 gives all quotient lags h,...,2h-1; these generate
every integer>=h. Thus W_(h-1)<=floor(N(h-1)/2) on the actual new state.
All extra old constraints can only improve these uniform bounds.

## Entire dyadic backbone after a known pair

Let m=2^b, b>=1, N>=m. Define Q_m as the descending distinct gaps
m/2,m/2-1,m/4,m/4-1,...,2,1, with Q_2 empty. On every input in
Fix(m-1,m), execute one whole actual word Q_m. At each successive pair
apply the preceding two quotient calculations; previous sortedness survives.

    W_Qm <= 2 sum_(j=1)^(b-1) floor(N(2^j-1)/2)
           <= N(m-b-1).

The exact mandatory scans are

    B_Qm=2(b-1)N-(2m-b-3).

Therefore C_Qm<=W_Qm+B_Qm. This word sorts completely for b>=2; at b1
the entry already contains gap1. No boundary is ignored. The theorem also
scales inside physical residues: entry Fix((m-1)d,md), N>=md, word dQ_m
ends d-sorted and pays W<=N(m-b-1), with scans
2(b-1)N-d(2m-b-3). For d>1 it need not sort the whole array.

With §340 and N>=2(m-1)^2, the minimax conditional completion cost among
words whose gaps are <=m-2 or belong to<m-1,m> is Theta(Nm), for dyadic
m>=4. The lower is at leastN(m-1)/32, and this Q_m gives the upper,
for moves and comparisons separately. This restriction is essential:
larger nonsemigroup connectors are not covered by that lower.

## Actual descending connector words

Let T be a distinct descending gap word belowm-1 containing Q_m. It may
contain arbitrary extra gaps. Every extra q lies in a band[s/2,s), where
s is the next larger power of2 and the completed old pair s-1,s is retained.
The semigroup<s-1,s> has conductor c=(s-1)(s-2). Hence on every q-chain,
all quotient lags ell with ell*q>=c are ordered. The number of possible
hole lags is at most L_q=floor((c-1)/q). Each extra pass therefore pays

    W_q <= floor(N L_q/2).

The original backbone pair fees remain valid with all these extras actually
executed, since none destroys an old sortedness. Thus a uniform paid bound is

    U_N(T,m)=2 sum_(j=1)^(b-1) floor(N(2^j-1)/2)
             + sum_(q extra) floor(N L_q/2),
    W_T(x)<=U_N(T,m), C_T(x)<=U_N(T,m)+sum_(q in T)(N-q).

These are uniform upper bounds on one actual input; no equality of stage
maximizers is needed or claimed. Additional retained gaps and joint
potentials may improve U. This formula pays every extra pass explicitly.
It does not infer that adding a connector helps.

## Uniform burst-candidate tail specialization

For the unchanged candidate, H=ceil(log2N), K=ceil(log2(H+2)),
R=ceil(H/K). At a real checkpoint just after gapm-1, m=2^b<N, all
remaining backbone gaps are inQ_m. At mostR extra gaps occur in any burst
band, only at indices j congruent0 moduloK with scale2^(H-j).
Let delta be the least nonnegative integer with H-b+delta congruent0
moduloK, and s0=m/2^delta. Each extra in a band of scales satisfies
W_q<=Ns (the conductor calculation above); summing its entire actual
remaining suffix gives the allN conditional bound

    W_tail <= N[m-b-1 + R*s0/(1-2^(-K))].

If H-b is congruent1 moduloK, this becomes

    W_tail <= Nm[1 + 2R/(2^K-1)] <= Nm[1+2/K+2/(H+1)].

The second inequality follows from2^K>=H+2 andR<=H/K+1. It is a
uniform phase-dependent linear-arity tail upper, including all connectors;
actual tail comparisons add their exact scans. This does not pay the
earlier candidate prefix. Nor does it imply that every cutoff has this
favorable phase: a cutoff in a burst band can retain an extra factorR.

The formula can be intersected with the previously certified terminal
genus bound floor(NG/2) at a fixed checkpoint. The two bounds refer to
the same actual entry and the same full suffix, so their minimum is valid.
No separate deletion savings or incompatibly initialized stages are added.

Audit/candidate tables are in the separate verifier and saved evidence.
The uniform statements above follow from arithmetic quotient identities,
retained sortedness, the half-hole lemma and a geometric sum. Finite checks
verify implementations and boundaries, not the growing-arity quantifier.

Independent audit:66294 quotient membership identities,240 conductor/pass
caps,20770 genuine complete literal histories/83127 passes,18 scaled
histories,987 exact saved candidate checkpoints and99 nonpower-N checkpoints.
No candidate/discovery/affine/old-verifier module is imported. The initial
verifier incorrectly classified finalgap1 as a first halving pass; this
implementation issue was corrected before this audit and any registration.
Gap1 is the second pass of the h2 pair, with capfloor(N/2).

Among every dyadic cutoff of each saved candidate, the largest anchor
whose exact U_N budget is no more than that entire word's scan count is:

| H | m | Prefix passes | Tail passes | U_N/N |
|---|---:|---:|---:|---:|
|32|64|83|10|57|
|64|128|205|12|120|
|128|128|498|12|120|
|256|1024|1305|24|2135/2|
|512|2048|3655|20|2036|

These maxima optimize only this explicit budget over the saved dyadic
cutoffs, not the true suffix worst cost or every possible cutoff. ForH256,
the former half-genus tested affordable anchor was64; the new paid-tail
budget certifies1024. ForH64/128/512 the same selected anchors have smaller
budgets120/120/2036, versus former175.5/156/2868. Earlier prefix remains
unpaid throughout. Data SHA256
5f3085c6392eae8f71c523f05f5ba66d0c077c11e8c2c98650d8cb7c44b01f78.
