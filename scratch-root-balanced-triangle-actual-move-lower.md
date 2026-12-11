# The full balanced architecture has a super-N-log-N actual move lower

2026-10-14. Root working alone. Analytic consequence of the actual finite
prefix-fixed source proved in §368. No Lean verification. This advances
the MOVE question for the remaining architecture; it does not settle
unrestricted moves or exclude its comparison-target upper.

## A genuine full-word lower, not a potential price

For every integer K>=12 set B=2^K, H=KB and N=2^H. On these actual
balanced lengths the parameter law gives R=B. Keep ANY input-independent
legal choice in every sampling cell, the entire dyadic/minus-one backbone,
descending deduplication and the final1. In particular the fixed seed
§347 candidate is covered.

Reuse EXACTLY the finite ordinary input constructed in §368 for this
already-fixed word: m=2^(H/2), d=m-1, Q=2^floor(K/4), A=BQ/16, and a
single triangular character chosen by its proved finite pigeonhole rule.
The two established same-source facts are

    EVERY actual prefix gap g>=d fixes x,
    Inv(x)>=N d A/8192.                                   (1)

These are facts about the original finite array, with every earlier
sample and connector retained. They do not use periodic cost transfer
or a different witness at different stages.

After that inert prefix, ALL remaining gaps satisfy q<=d-1 because the
word is descending. Every successful insertion move is an inverted
exchange between physical sites distance q. Its exact ordinary inversion
drop is

    1+2 #{i<j<i+q: low<current_key_j<high} <=2q-1<=2d-3.  (2)

This includes the actual intermediate insertion states: no old-order
constraint is asserted there. The full word ends sorted, so summing the
true drops over the SAME original finite trajectory consumes Inv(x).
The earlier prefix consumed none. Therefore

    W_full(x)>=Inv(x)/(2d-3)>=N A/16384
             =N B Q/262144.                               (3)

This lower includes every remaining pass, its connectors and any later
cheap cancellation. Later cancellation must be performed by actual moves,
and (2) bounds the inversion decrease of each such move. Thus the large
reserve has now been converted into a TRUE full-word movement lower,
not merely a failed normalized potential certificate.

## Consequence for movement complexity of this architecture

Since log2N=H=KB, (3) gives

    max_x W_full(x)/(N log2N)>=Q/(262144 K) -> infinity.    (4)

Indeed 2^floor(K/4)/K tends to infinity. Along this explicit unbounded
subsequence of lengths,

    max_x W_full(x)
      =Omega(N B^(5/4))
      =Omega(N (logN/loglogN)^(5/4)).                      (5)

Thus NO uniform O(NlogN) actual-move bound is possible for the §347
balanced architecture, regardless of how its cells are chosen. An
infinite subsequence is sufficient to disprove that uniform upper;
an all-N lower with the displayed exponent is NOT claimed.

The claim is stronger than an asymptotic growth of a proof price. It is
weaker than rejecting the candidate's COMPARISON target. Its pass count
and scan target are Theta(B²) andTheta(NB²), while (3) is only order
NB^(5/4). The lower does not contradict a possible O(NB²) upper for
actual moves/comparisons, nor improve Poonen's universal comparison
lower. The fixed-seed word remains an unexcluded comparison candidate
without an all-input comparison upper; it is now excluded as a possible
uniform NlogN-move construction.

The unrestricted MOVE optimum still has only the existing universal
Omega(NlogN) lower and known upper window. Other gap placements,
additional useful old constraints, nonmonotone orderings and arbitrary
legal fixed words are outside this architecture-specific exclusion.
No inference of a universal super-NlogN move lower is valid here.

## Verification and provenance

The finite source existence and its full-prefix admission are proved and
independently audited in frozen §368; this note explicitly reuses them.
`verify_root_balanced_triangle_actual_move_lower.py` separately checks
the exact inversion-drop identity on arbitrary inverted exchanges,
same-input whole sorting histories with every move accounted, and all
integer parameter/lower-bound comparisons. It imports no previous
constructor, kernel or verifier and does not rerun frozen source audits.
The all-K lower follows from (1)–(4), not finite extrema or numerical
fitting. No priority claim or Lean verification is made.

The completed independent run checked59002 exact inverted-exchange
identities,504 whole finite sorting histories with4989 actual complete
passes/69296 moves/174376 inversion drops, and4085 exact integer parameter
checks. These arbitrary histories verify the general movement-payment
lemma, not an independently materialized realization of the astronomical
§368 adversarial input. Its all-K existence remains the explicitly reused
analytic finite-source theorem.
