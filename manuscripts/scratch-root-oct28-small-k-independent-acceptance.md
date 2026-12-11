# Root review of the delegated practical small-k result

2026-10-28. User explicitly authorized one subagent to continue the
secondary strict-dyadic constant optimization, while root retained the
main worst-case task. This is an independent acceptance review, not a
claim of formal verification or external peer review.

Reviewed source: scratch-agent-oct28-dyadic-practical-small-k-proof.md.
Root separately read the underlying binary monotonicity/Fourier/footrule
statements in claude-independent-average-nlogn-proof.md, and checked
Montgomery--Vaughan1973 Theorem1 in the authors' PDF:
https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf .
Its actual coefficient is interval length plus inverse circular spacing,
as used in the new shell decomposition. No secondary web summary is
used as the premise.

## Analytic checks

1. Adjacent odd reference gaps q,q+2 are coprime. Their conductor q²-1
   really orders every sufficiently long distance after TWO actual passes.
   Binary monotonicity brings both drops back to ONE same original entry.
   The overlap count is at most two, yielding delta=1/2-1/T and noise
   4delta*T^4. The later division by H² is retained; no O(T²) substitution.
2. The core length is2L+1, giving at most8Lm by the original large sieve.
   The two-sided shell norm is at most2sqrt(Ra_R), and each shell's
   weighted support mass is paid from M. The three shell ranges give the
   stated32log2(2L)M+16Lm with L>=2^42. Reduced Farey frequencies have
   the required circular separation, including across0/1.
3. GOOD is measurable from already revealed maxima, NOT from future
   goodness. The m=1 final conditional step is included. Failure implies
   at least m+1 selected elements in the fixed bottom segment; the
   without-replacement union bound has the correct exponent m+1.
4. The random good-count compensation in V is valid step by step; on the
   final all-good event, nonnegativity allows replacing E[V1_good] by
   E[V]. On its complement energy never exceeds entry energy. Bad-event
   probability is independent of the group entry, since the group's
   sample is independently chosen before input and its earlier groups.
5. Every low-scale tail pass is an inverted transposition inside the
   global1-runner. The entire tail therefore has at most its ORIGINAL
   entry inversion count in moves; it is not charged once per scale.
   Its additional scans and the final1 scan are explicitly counted.
6. The implemented generator takes a uniform subset by Floyd sampling,
   sorts it descending, and moves to a disjoint lower dyadic band.
   All gaps are strictly decreasing, positive, and below physical N.
   It uses the same small k down to the bottom rather than switching to
   quadratic insertion at the analytic threshold.

No gap was found in these new derivations under the stated original
binary monotonicity, exact Fourier identity and footrule premises. These
premises and the classical large sieve remain explicit analytical inputs;
finite audits cannot replace them.

## Separate exact acceptance audit

verify_root_oct28_small_k_acceptance.py imports no agent checker,
generator, or frozen verifier. It recomputes the low-denominator gate,
single-step coefficient/noise, bad-event bound, rounded-scale group
contraction, and full head/tail cost constants using fractions.Fraction.
It enumerates80730 k-subset histories of populations through25 and checks
the dynamic failure implication and exact group-event probability bound.

The exact group coefficients are

    k3:107929919/432000000,
    k4:27419/110592,

both below(1/2-2^-30)^2. It also checks conservative tail accounting
including an extra final1 scan. All assertions pass, independently of
the agent's broader finite checks. The agent separately supplied literal
histories, Fourier/residue and conditional-law tests; their JSON remains
its own artifact.

## Accepted scope and non-conclusions

Conditional on the listed analytical premises, the full every-scale
strict dyadic k3/k4 WORD laws have uniformly over original inputs
expected TOTAL O(NlogN), with explicit common D2^20,T2^26,H2^30.
The certified bounds are2^33*N*ceil(log2N)+2^62*N for k3 and
2^32*N*ceil(log2N)+2^60*N for k4 (N>=2). These constants are loose;
they are not useful numerical speed guarantees.

Finite averaging selects a fixed word with uniform original-INPUT
meanTheta(NlogN). The theoretical selection is still not efficiently
implemented. In particular an arbitrary reproducible PRNG seed is NOT
certified to be such a selected fixed family. Fresh word randomness and
INPUT randomness remain distinct. The benchmark establishes execution
feasibility and measured finite costs only, not that selection claim.

This is a substantive secondary improvement from700 to3/4 gaps per scale,
with a practical generator and no astronomical insertion fallback. It
does not solve the primary fixed-word worst-case objective, and does not
contradict the classical sparse-pass worst-case lower already recorded.
