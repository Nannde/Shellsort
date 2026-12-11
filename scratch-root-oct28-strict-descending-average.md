# Active upgrade: classical strictly decreasing gaps, optimal original-input mean

2026-10-28, explicit user correction. The secondary research target is now
the classical restriction g1>g2>...>gp=1, fixed before the original input,
with expected actual W+C+scans=Theta(N log N) on uniform permutations.
The existing518--519 nonmonotone/repeated-word result is a baseline to
upgrade, not a reason to close this research lane. The unrestricted
worst-case main goal remains active in parallel. Do not confuse the new
average target with a claim of worst-case N log N comparisons.

Subsequent same-day result: `scratch-root-oct28-strict-narrow-average-theorem.md`
proves the requested strictly decreasing average-execution existence bound
by a DIFFERENT construction with very narrow disjoint bands. The dyadic
constant-k candidate SA2 and its SA1 energy criterion below remain unproved;
they are not the construction used by that theorem. Efficient deterministic
synthesis and the unrestricted worst-case main goal remain open.

## SA1. Why the existing word cannot simply be sorted

The original519 temperatures decrease slowly but the sampled gap lies
in[h,2h), so later gaps can exceed earlier ones. Deduplication is harmless
after the first execution of each gap, but sorting the distinct gaps into
descending order changes the actual history and is not licensed by518.

There is an exact counter on ORIGINAL UNIFORM INPUTS, not merely an
exceptional permutation. On N=8 compare the complete words(6,7,1) and
(7,6,1). Over all40320 inputs the exact aggregate bills are:

| Word | Sum moves | Sum key comparisons | Sum scans | Sum TOTAL |
|---|---:|---:|---:|---:|
|6,7,1|419328|729744|403200|1552272|
|7,6,1|416640|737136|403200|1556976|

The mean TOTAL increases from32339/840 to32437/840, a difference7/60.
The mean energy Q=sum_i(x_i-i)^2 just before the final1 also increases,
from219/5 to45. This does not refute any asymptotic descending construction;
it refutes pointwise-in-word monotonicity of the uniform-input mean under
descending reordering, even when the swapped gaps lie in one factor2 band.

The two prefixes have exactly the SAME8400 common fixed outputs, but their
fiber sizes differ. For(6,7) they range4..8; for(7,6) they range2..8.
The uniform law on those8400 fixed outputs has mean Q=1092/25, different
from BOTH actual original-uniform pushforwards. Thus equality of images
does not justify resetting the current distribution to uniform on the
retained image, nor does it preserve average energy under reordering.

N=7 gives an additional distinction: reordering(5,6,1) to(6,5,1) raises
the pre-final energy but slightly lowers TOTAL. Energy and actual cost
changes must be accounted for separately, rather than treating either
as a proxy equality.

## SA2. A descending family whose legality is built in

Fix an absolute integer k>=1. For e=floor(log2(N-1)),...,1, set h=2^e
and take the available odd gaps in[h,min(2h,N)). If nonempty, select
min(k,number available) distinct gaps uniformly without replacement,
and execute them in decreasing numeric order. Process bands from large
to small, then execute gap1. N=1 uses the empty word; empty bands are
skipped. All selections take place BEFORE the original input.

Different bands are disjoint, so every supported word is strictly
decreasing, with no repeated gaps, and sorts every input. Its number of
passes is<=k*ceil(log2 N)+1. For fixed k>=1 its scans areTheta(N log N):
there is at least one pass in every full band below N/2, each paying at
least N/2, and at mostO(k log N) passes in total.

This is a candidate family, NOT a proved optimal-average construction.
In particular the sorted selections inside a band do not retain the
conditional uniform-current-gap hypothesis of518. The proof obligation
below is deliberately over the actual joint word/input law instead.

## SA3. A sufficient cumulative energy condition, allowing bad scales

Let Q_e be the energy at ENTRY to band e of the actual complete history.
Define Q_final at entry to the final gap1. Expectations below are over
the original uniform permutation AND the independently presampled word,
with no new input draws after a prefix. Set

    A_N = sum_(nonempty bands e) E Q_e/(N*2^(2e))
             + E Q_final/N.                            (SA1)

If a FIXED absolute k in SA2 satisfies A_N=O(log(N+1)) for ALL N,
then the original uniform-input mean TOTAL of the random descending
word isO(N log N). Proof: complete sorting at any gap cannot increase Q;
the already proved ordinary-pass inequality is

    W_g(x)<=2sqrt(N Q(x))/g.

Every pass in band e has g>=2^e, and there are at most k of them. Thus
its whole band costs, in expectation, at most

    E W_band <=2kN sqrt(E Q_e/(N*2^(2e))).

The final pass has the analogous bound with k=1,h=1. If L is the number
of bands plus1, Cauchy--Schwarz gives

    E W_total <=2kN sqrt(L*A_N).

Since L=O(log(N+1)), SA1 at the stated order implies the claimed mean
move upper. Actual C<=W+B and B=O(kN log N) give TOTAL<=2W+2B and pay
every comparison and scan. In particular a separate uniformO(1) bound
on EACH scaled energy is sufficient but NOT necessary; the sum allows
occasional larger scales. The last energy need only fit the same total
budget, not an unproved independent uniform tail model.

For fixed N the descending word support is finite. If SA1 is proved,
choose the lexicographically first word minimizing the EXACT original
N! mean TOTAL within that support. Finite averaging gives one fixed
strictly descending word with the sameO(N log N) bound. The scan lower
givesTheta(N log N). This selection is input-independent and computable,
but efficient synthesis would be a separate obligation. The selection
step is conditional ONLY on the still-unproved SA1; it does not certify
any sampled word by itself.

The crucial unfinished analytic task is therefore the growth of A_N
under the ORIGINAL uniform-input pushforward and the descending block
law. A uniform-all-input version would be a materially stronger target
and must not be substituted for this distribution-specific problem.

## SA4. Reproducible finite diagnostics and their limits

`scratch_root_oct28_strict_average_probe.py` exactly enumerates the two
small counterexamples in SA1, including the final1 pass and actual key
comparisons. Its optional--probe branch generates every complete word
before sampling its input, tests strict decrease and final sorting, and
records actual costs and block-end energies. Those block-END diagnostic
energies are not mislabeled as the band-entry SA1 sum.

The recorded probe covers N=256,...,8192 (six dyadic sizes), k=1,2,4,8,
and12 joint word/input trials each,288 histories total. For example, at
k=2 the sampled mean TOTAL/(N log2 N) rises from3.62 at256 to4.25 at8192.
This is neither a proof of boundedness nor a proof of divergence. The
samples average over BOTH word and input; they are not exact means of
one selected fixed schedule. No deterministic candidate has been
certified to have the desired asymptotic mean, and SA1 remains open.

No earlier registered result is changed. The current user-directed
upgrade is the strictly decreasing average-case construction; the
broader worst-case goal is still unfinished.
