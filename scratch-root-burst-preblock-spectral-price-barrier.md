# Burst spacing still defeats a geometrically weighted independent spectral price

2026-10-14. Root continuation after§343. This is an analytic certificate
price obstruction for the actual candidate architecture, including all old
gaps. It does not lower-bound actual Shellsort costs, reject the candidate,
or settle the final optimum. No Lean verification or priority claim.

## Architecture and the exact pre-burst checkpoint

For arbitraryN>=2 useH=ceil(log2N), K=ceil(log2(H+2)), R=ceil(H/K).
Retain the dyadic gaps2^a and2^a-1 belowN, plus at mostR sample gaps in
[2^(H-l-1),2^(H-l)) only whenl=0modK. Samples may be ANY input-independent
integers in those bands; the current PRNG constructor is a specialization.
Execute descending, deduplicated, final1.

Considerj=tK, t>=1, j<=H/2, m=2^(H-j), immediately before the actual
gapq=m-1. Gapm has just executed; no current-burst sample strictly below
m-1 has executed, and a sample equalm-1 is precisely this pass, not old.
Every old BACKBONE gap has residue0 or-1 modulo m. Every nonbackbone old
gap belongs to an earlier burstl<=j-K and hence has physical length

    g >= 2^(K-1)*m.

This assertion retains ALL earlier constraints and all actual earlier
passes. It does not treat a previous mixture as free or omit a connector.
The current state is m-sorted, as required by the residue-height interface.

## Certificate class and the one character that suffices

Group the actual old gaps by physical band

    G_k={g:2^k*m<=g<2^(k+1)*m}, k>=0.

Allow arbitrary probabilities within each nonempty group, and arbitrary
group weightsw_k>=0 withsumw=1. Impose a uniform geometric tail

    sum_(k>=D)w_k <= C0*2^(-D), D>=0, C0>=1.

This is a stated assumption on the certificate, not on the algorithm or
actual inputs. Empty groups havezero weight. Define

    lambda=2 min_(1<=u<m) sum_k w_k E_k(u),
    E_k(u)=group-weighted mean ofsin²(pi*u*g/m).

For the single actual characteru=1, all headgroupsk<K-1 consist of backbone
residues0,-1 and therefore E_k(1)<=sin²(pi/m). Old sampled gaps all lie
in the weighted tail; use E_k<=1 for them, without assuming their residues
equidistribute. It follows uniformly over every choice of weights and samples:

    lambda <= 2sin²(pi/m)+2C0*2^(-(K-1))
           <= 20/m²+4C0/2^K.

The safe rational constant20 usespi²<10. Sincej<=H/2, m²>=2^H>=2^K
for sufficiently largeH, so

    lambda <= (20+4C0)/2^K.

If the convention bounds sum_(k>D)w_k byC0*2^-D instead, replaceC0 by2C0;
the conclusion and itsorder are unchanged. No comparability assumption
between the current passcount and old burstcount is required. This is the
assumption excluded from§330 that is handled here by collapsed backbone
residues and physical separation, not by a new torus pigeonhole argument.

## Summed proof price loses a factorK

Suppose a proposed complete-word certificate separately pays EACH of these
pre-burst negative-anchor passes a price at leastc_*N/lambda, with fixed
c_*>0, and the same uniformC0 acrossN and stages. All other fees remain
nonnegative. If lambda=0, the inverse price is infinite and the obstruction
is immediate; it is not an actual cost statement. For positive lambda, put
A=20+4C0. There areJ=floor(H/(2K)) such distinct real passes, each requiring

    price >= c_*N*2^K/A.

ForH>=64, H>=K² andH/K>=4, henceJ>=H/(4K). The actual candidate's
mandatory scansB_N satisfy

    B_N <= N[2H+ceil(H/K)*R+1] <=6N*H²/K².

Therefore the total INDEPENDENT SPECTRAL CERTIFICATE price obeys

    Price >= c_*N*H*2^K/(4AK) =Omega(NH²/K),
    Price/B_N >= c_*K/(24A).

AsK grows like loglogN, this class cannot establish the target-order
O(B_N) upper even for the burst architecture. Unlike§330, old burst sizes
are allowed to beR while the currently charged anchor is only one pass.
Unlike the finite half-hole budget table, this is a uniform-allN analytic
obstruction and does not extrapolate growing finite ratios.

It is NOT an Omega(NH²/K) lower on actual moves/comparisons, does not
forbid a conditional stage bound from another method, and does not show
the candidate isbad. A hybrid which pays these anchors by a different
mechanism, weights with a growingC0 or nongeometric tail whose physical
allowance is itself paid, or genuine joint temporal amortization is outside
the class. The earlier prefix and final all-word optimum remain unproved.

## Independent audit and proof boundaries

The arithmetic conditionsH>=K² andH/K>=4 hold for allH>=64: K>=7 and
H>=2^(K-1)-1, while2^(K-1)-1>=K² forK>=7 (base63>=49 and doubling
induction). The remaining counts and lengths are integer inequalities.
Exact saved sample bands are independently reconstructed in the verifier;
all old gaps are classified at every selected checkpoint, including any
anchor/sample overlaps. Quantified weights are handled by the analytic
head/tail inequality; no sampling of weights supplies that quantifier.
No input is changed between the algorithm's real stages in this theorem,
but no actual expensive input is constructed by the price estimate either.

Completed independent audit:22 actual candidate schedules,338 pre-burst
checkpoints,372667 all-old-gap coordinates,284172 old-sample band coordinates
and80778 rational integer/price checks. No candidate/discovery/eigensolver
or old-verifier module imported; the all-weight statement follows from the
analytic head/tail bound. Final process exit0.
