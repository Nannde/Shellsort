# Canonical interval selection has linear signed Mobius variation

SCOPE CORRECTION: the displayed N/2 equality below is verified only for
N=4,8,16,32,64. This note does not contain an all-size proof of linear
variation. It does not establish a lower bound for arbitrary signed Haar
bases. In particular the different LCA assignment in registered §334
UT6 has an exact four-kernel expression with coefficient norm <=4.

2026-10-27. Solo, unregistered, not Lean verified. This is a finite exact
boundary for the signed repair proposed after the positive-kernel no-go.

Let intervals [b,a] of a rank universe {0,...,N-1} be ordered by inclusion.
Use the corrected canonical dyadic atom D([b,a]) from the rank×residue note:
the largest scale guaranteed by alignment (one-half loss), with deterministic
leftmost placement. For a fixed dyadic atom D define

    F_D(I)=1{D(I)=D}.

Every function on the finite interval poset has a unique zeta expansion

    F_D(I)=sum_{E subseteq I} mu_D(E),

obtained by ascending interval length. This is the exact signed interval
kernel decomposition that could in principle feed §480.

The new independent script
`scratch_root_oct27_canonical_mobius_variation.py` performs the exact
integer recurrence and reconstructs every interval from the coefficients.
It checks 4, 8, 16, 32 and 64 ranks. The maximum total variations are:

    N=4,8,16,32,64:  2,4,8,16,32.

Independent exact integer Mobius calculations give the following maximum
coefficient total variation over D AT THESE FIVE TESTED SIZES:

    max_D sum_E |mu_D(E)| = N/2.

The coefficients are integral; no floating approximation is involved. The
maximizers are interior dyadic atoms. A typical N=8 maximizer has four
nonzero coefficients with signs +,+,-,-; at N=16 the interior pattern
already has total variation8. The same calculation also checks that the
canonical assignment itself is exact on every interval.

Thus the signed repair cannot be treated as an automatic O(log N) loss.
These finite data do not by themselves settle the asymptotic norm, and
do not transfer to a different assignment or signed basis. Regardless of
norm, actual signed flux still needs a joint history bound. This is not
a lower bound for all Shellsort schedules or a general Haar impossibility.

The audit performs 264,160 exact reconstruction checks at N=64. The
remaining valid routes are a schedule-specific nonmonotone occupation
proof, a different atom assignment with a genuinely small signed norm, or
a positive-overlap estimate whose cost is paid by actual endpoint flux.
Goal remains active.
