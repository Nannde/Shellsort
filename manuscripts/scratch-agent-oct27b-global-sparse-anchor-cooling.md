# A complete sparse-anchor cooling word and its precise shared-fee gate

2026-10-27. This is an explicit all-N complete fixed word with an
all-size output analysis. The original sufficient per-block move theorem
SC7 below is now DISPROVED by an actual common tensor source on genuine
production stages; see SC6. The full word remains a global amortization
candidate because that costly block also produces a much smaller actual
output. No smaller worst-case global rate is claimed.

## SC0. The generic additive-band shortcut is false

The tempting estimate W_block<=C[nm+F_entry/H] for ANY distinct m gaps
in [H,2H) is FALSE, even if the entry holds H. This follows directly
from the already proved §531 common-source CRT construction: choose
k pairwise-coprime m_i>=2, q=product m_i, g_i=q+q/m_i. All gaps lie
in (q,3q/2]. The single q-sorted lex CRT input y gives

    W_block(y)>=N^2/(4q)sum_i[(m_i-1)/(m_i+1)]-N E_m
                >=kN^2/(12q)-N E_m,
    E_m=sum_i(2m_i+1)+(1/2)sum_i(m_i-1).

Since F(y)<=N^2, taking N sufficiently large gives
W_block/[Nk+F(y)/q]>=k/48. This is one real original input and actual
chronological passes, not a sum of independent maxima. See the fresh
scope corollary BB6 in `scratch-agent-oct27b-global-band-backtracking.md`
and the existing proof `scratch-root-crt-paid-acquisition.md` §531.3--6.

Thus the positive gate below MUST retain the specific previous
sparse-anchor class, or stronger information from the actual history.
Soft L1 size and one held modulus are not enough. The CRT example does
not automatically satisfy that previous cofinite sparse-anchor class.

This obstruction persists even under the extra generic condition
sigma_entry/H<=m. Fix arbitrarily many ell profitable small radices;
add other distinct primes until the total actual gap count m is large,
and set N=q m. The same source has sigma_entry<=N, hence A<=m. Keeping
only the first ell actual pass fees in §531's finite bound gives
W>=ell N m/12-N E_ell. Taking m>=24E_ell/ell yields
W/[N(m+A)]>=ell/48. This uses one actual history and only nonnegativity
for all other actual passes, with no estimate for prime sizes. The full
finite proof and a new small ordinary literal reproduction are in
`scratch-agent-oct27b-global-bounded-stock-crt-band.md/.py/-audit.json`.
Thus the chronological cofinite prior orders, not just A=O(m), are
essential to SC7's intended stronger premise.

## SC1. A dyadic stage and its genuinely acquired output

Fix theta with 0<theta<1/2, for example theta=1/4. For a sufficiently
large integer h set

    H=2^h, t=floor(theta log_2 h), B=2^t,
    m=ceil(h/t),
    d_j=2^(jt),       0<=j<m.

The ACTUAL physical block is

    Q_H=(H, H+d_(m-1), H+d_(m-2), ..., H+d_0).         (SC1)

Every request is a complete ordinary insertion pass on the same original
array. The first H-pass is really executed and priced. No H-order is
assumed at that stage entrance. All requested gaps are in [H,2H), and
there are exactly m+1 before globally vacuous omissions.

At its actual exit, H and all H+d_j are genuinely held. Complete passes
preserve them thereafter. Use the existing mixed-radix/SAC positive
multiple basis: between anchors d_j and d_(j+1), every binary valuation
is supplied by a positive multiple of H+d_j. The final digit width may
be smaller than t. The exact ordinary Gaussian proxy is

    V_H=(1/12)sum_j (H^2+2H d_j)(4^(r_j)-1),
    r_j=min(t,h-jt).                                 (SC2)

This is an all-theta result for EVERY finite ordinary input holding
the acquired orders. Since r_j<=t and sum_j d_j<=H,

    V_H<=H^2 B^2(m+2)/12.                            (SC3)

It is an output theorem about the real state, not a free analytical
execution. No cost estimate for Q_H has been inferred from this stock.

## SC2. The next physical scale keeps the entrance soft stock O(m)

Choose the deterministic integer scale decrement

    r(h)=floor(log_2(sqrt(m)/(8B))),
    R(h)=2^r(h),        h_next=h-r(h).

For all sufficiently large h, r(h)>=1 and

    r(h)=(1/2-theta)log_2 h-(1/2)log_2log_2h+O(1),
    m=Theta(h/log h),       m_next/m->1.               (SC4)

The next physical anchor is H_next=H/R. At its actual entrance the
same ordinary displacement histogram still has the preceding stage's
Gaussian proxy V_H, because all intervening passes are absent here and
later inverted exchanges contract its convex moments. Thus

    sigma_entry/H_next <=R B sqrt((m+2)/12)=O(m_next). (SC5)

This is the real prior acquired class. Denote it by

    S_prev=<H_prev,H_prev+d_j(prev)>.

At every stage entrance the actual array belongs to Fix(S_prev). An
upper uniform over that last-block class would therefore be sufficient.
It is generally a STRONGER requirement than an upper on the exact image:
the actual image of the entire preceding prefix is
Fix(<ALL previously executed gaps>), which also retains the earlier
blocks' orders. No containment of those earlier orders in S_prev has been
proved. A weaker useful gate may exploit that full accumulated class.
No independently selected per-stage worst input is added.

The first H_next-pass by itself is already paid from SC5 using the old
ordinary runner transport bound:

    W_Hnext<=2n sigma_entry/H_next=O(n m_next),
    scans< n,       comparisons<=W+scans.             (SC6)

The unresolved fee is the JOINT continuation through all its remaining
sparse anchors, not a free acquisition of the new modulus.

## SC3. Full original-input chronology and terminal sorting

For a target original length N, take h_0=ceil(log_2(max(2,N))) and
H_0=2^h0. Its formal block is globally vacuous, because every gap>=N.
Its held output orders and SC3 are nevertheless legitimate. Equivalently
the starting actual displacement is bounded by N, which is no larger
than that generous initial stock. Then recursively use SC2 and execute
each real Q_H block in order, deleting only gaps>=N.

Stop when h is below a fixed sufficiently large constant h_* chosen so
that SC2 is positive above it. The preceding h is then bounded by a
fixed constant as well, because its decrement is O(log h), so the
preceding block's SC3 gives a constant Gaussian proxy independent of N.
Alternatively execute the last Q_H as well and use its SC3. Execute the
REAL final gap1.
The old ordinary transport bound gives its W=O(n), and its comparisons
and scans are O(n). For the finitely many N below the threshold use
ordinary insertion. Thus this is a computable finite complete sorter
for every N, with every boundary and final cleanup included.

## SC4. The conditional whole-block theorem that would close TOTAL

The original proposed sufficient assertion was the following SPECIFIC one:

For every consecutive pair of scales prescribed above, on EVERY ordinary
Fix(S_prev) input of EVERY finite length n, the entire ACTUAL block Q_H
satisfies

    W_(Q_H)<=C n m(H),                               (SC7)

with one constant C. This last-block-class assertion is sufficient but
stronger than necessary. It is enough to prove the same bound on the
exact full previous image Fix(<ALL prior executed gaps>), whose earlier
orders need not be implied by S_prev alone. A proof may use all those
actually acquired generators and the current chronological orders. It
must not replace them by only soft sigma, one modulus or a generic band
lemma contradicted in SC0.

SC7 is now disproved; SC6 records its actual counterfamily. Its implication
is retained only to explain the original resource target. The scan count
is already at most n(m+1), so a true SC7 would give full
TOTAL<=C' n m per block. The sum of all actual m's obeys

    sum_stages m(h)=O(h_0^2/(log(h_0+2))^2).          (SC8)

Indeed r(h)>=c log h and m(h)<=C h/log h for large h. A dyadic
range h in [L/2,L] contains O(L/log L) stages, each costing O(L/log L),
so its sum is O(L^2/log^2 L). Summing these geometric ranges gives SC8.

Therefore a TRUE proof of SC7 would give the complete fixed-word bound

    worst TOTAL(N)=O(N(log N/loglog N)^2).             (SC9)

This would match the existing unrestricted comparison/TOTAL lower.
It would still leave the separate successful-move optimum to compare
against its own lower. SC9 is NOT established: the stated SC7 sufficient
premise is false. A new whole-history amortization is required.

## SC5. The actual backtracking quantity and current safe bound

The exact BB1--4 identities apply to the real stage because its physical
gaps are in [H,2H). Its entrance L1 stock from SC5 is O(n H m). Thus
SC7 would follow from the specific acquired-class bound

    sum_namedkeys min(total right length,total left length)
                                         <=C n H m. (SC10)

This must count all literal insertion events, including the H-pass,
and keep the same named keys throughout the block. It is not the number
of direction changes; one reverse excursion can be long. A uniform SC10
would imply the now-false SC7, so it cannot hold as stated either.
The source in `scratch-agent-oct27b-global-short-span-fold-source.md`
already rules out paying each individual pass by Cn+DeltaQ/H^2 on merely
Fix(H,H+1), so a genuine collective prior-order argument is needed.

Without SC7/SC10, transport bounds each of m+1 passes independently by
O(nm), yielding only O(nm^2) per stage. The resulting whole-word safe
bound is worse than Pratt's baseline; one can always use the baseline
sorter instead, but cannot report SC9 from that fallback. The purpose of
this construction is a precise all-N word. Its remaining positive route
must pay the entire actual history rather than a false uniform stage bill.

## SC6. Actual tensor stage lower and its paid output release

The exact R=2 digit-reflection family in
`scratch-agent-oct27b-global-r2-digit-reflection.md` holds every old
aligned K H+d_j with K>=2, not only K=2. It therefore belongs to the
production last-block class when the real scale ratio is larger. The
root's independent exact history-compression theorem shows that on the
interior of a same-t plateau that class also equals the FULL previous
prefix image. Its finite ordinary transfer proves on one actual input
that each descending new anchor costs at least N(B-1)/4, including
partial highest-digit handling. Thus W_block=Omega(NmB), contradicting
SC7 for growing B.

This is a true whole-block counterexample on an admissible input, not a
sum of independently attained node costs. It still does not refute SC9
for the WHOLE word. The same exact computation gives a final ordinary
displacement field H-1-2r: individually reversed H-blocks. Every future
H'=H/R pass then pays exactly N(R-1)/2 and produces reversed H'-blocks;
all its other sparse anchors are inert. The all-stage tensor cannot be
reset to its expensive entrance for free. That large paid actual stock
release is the active positive mechanism for a new global estimate.
