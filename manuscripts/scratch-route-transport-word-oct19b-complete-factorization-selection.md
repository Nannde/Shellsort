# Complete-factorization random colors have linear ordinary exchange cost

2026-10-19. A constructive ordinary-key theorem, separate from the false
generic properly colored graph linear-mean claim. This note does NOT yet
implement the complete graph by legal full gap sorts. The triangular
physical bank boundary and any extra insertion-chain moves remain payable.

## CF1. Literal model and theorem

There are q fixed-role left sites and q fixed-role right sites, containing
the distinct ranks 1,...,2q. The host is the COMPLETE bipartite graph.
Fix ANY one-factorization into q colors: every color is a perfect matching,
and every left/right pair occurs in exactly one color. Each color phase
compares its whole matching, putting the smaller value at the left site.
Choose one UNIFORM permutation of the q colors, independent of the input.

For every fixed ordinary entry, the expected number W of successful
comparators satisfies

    E W <= C q                                             (CF1)

for an absolute C. No independent edge priorities or independent partners
inside a matching are assumed. One may take the explicit constant below.

## CF2. Median mistakes and the competition potential

Call ranks 1,...,q low and q+1,...,2q high. Let m be the number of high
keys on the left, equal to the number of low keys on the right. If m=0,
all future comparisons are no-ops. For a high key A currently on the left,
let a(A) be the number of HIGH keys currently on the right that are less
than A. For a low key B on the right, let a(B) be the number of LOW keys
on the left that are greater than B. Define, for m>0,

    Phi = sum_high-left A log(1+a(A)/m)
        + sum_low-right B log(1+a(B)/m).

Set Phi=0 at m=0. This retains every actual numeric key and its actual
side. In particular it does not replace the input by a uniform partition.
Since there are q-m correctly placed keys of each kind,

    0 <= Phi <= 2m log(q/m) <= 2q/e.                       (CF2)

## CF3. Exact whole-matching decrement for same-half successes

At one phase entry split actual successes into high/high, low/low, and
high-left/low-right (median fixes). The phase is a matching, so its swaps
may be serialized with ALL same-half swaps first and median fixes last;
the actual output and success set are unchanged.

During all high/high swaps, m is fixed, high keys on the right only
increase, and high keys on the left only decrease. Therefore every
unselected high-left competition count is nonincreasing. If the phase
selects A>B both high, write a=a_entry(A), and let

    b = #{entry high-right keys less than B}.

The selected left site receives B. Since no right high key decreases in
this subphase, its FINAL competition count is at most b. Thus, jointly
for the WHOLE matching's high/high successes, the high potential drops by
at least

    sum_selected high/high log((m+a)/(m+b)).                (CF3)

Every left site is selected at most once, so there is no double counting
of a site's potential decrease. The identical argument with inequalities
reversed applies to low/low successes. The two subphases change disjoint
rank halves and do not affect each other's competition counts.

This whole-matching argument is why within-color correlations cause no
independent-edge or conditional-partner gap in the proof.

## CF4. A median fix raises Phi by at most two

Serialize one median fix A(high,left)>B(low,right). It removes those two
mistakes and changes m to m-1. For another high-left key C, its competition
count changes from a to a+epsilon, where epsilon=1 if A<C, else zero.
For m>=2, its potential increase is

    log(1+(a+epsilon)/(m-1))-log(1+a/m)
      <= log(m/(m-1)),

because m-1+a+epsilon <= m+a. Summing over the m-1 surviving high-left
keys gives at most (m-1)log(m/(m-1))<=1. The removed A contributes a
nonnegative loss. The low-right half is identical and adds at most one.
If m=1, both sums become empty and Phi decreases to zero. Hence each
actual median fix raises Phi by at most two, without any entry-state
distribution assumption.

## CF5. Uniform-color first marginals close the drift

It is useful first to run iid uniform colors, with replacement. At EVERY
current state, each particular left/right pair is selected with probability
1/q. This follows only from the fixed one-factorization.

For a high-left key with a competition partners, their values have lower
high-right ranks b=0,...,a-1. If a>=m, at least half these ranks satisfy
b<=a/2, and therefore

    (1/a) sum_(b=0)^(a-1) log((m+a)/(m+b))
       >= c0 := (1/2)log(4/3) > 0.                        (CF4)

The same statement holds for low-right keys. Let U_large count same-half
successes at sites whose ENTRY competition count a>=m, and U_small count
the remaining same-half successes. Let F count median fixes. CF3--4 and
the median-fix estimate imply the conditional drift

    E[Phi_before-Phi_after | state]
       >= c0 E[U_large | state] - 2 E[F | state].         (CF5)

There are m mistakes of each kind. At a site with a<m the same-half
success probability is a/q<=m/q. Thus

    E[U_small | state] <= 2m^2/q,
    E[F | state] = m^2/q.                                 (CF6)

The equality uses ALL m^2 high-left/low-right pairs of the complete host.
Combining W_phase=U_large+U_small+F gives

    E[W_phase | state]
      <= (1/c0) E[Phi_before-Phi_after | state]
          +(3+2/c0) E[F | state].                        (CF7)

Since F=m_before-m_after, the single actual-state potential

    Psi = Phi/c0 + (3+2/c0)m

has expected decrease at least the actual phase cost. It is nonnegative
and initially at most

    C q,   C = 3+2/c0+2/(e*c0) < 23.

Summation over finitely many iid phases and monotone convergence give
E W<=Cq, even if all phases are continued forever.

## CF6. Exactly the uniform permutation law, not just replacement

A completed left/right comparison stays ordered forever: its left value
can only decrease, and its right value can only increase. Consequently
repeating ANY previously executed color is an exact no-op. The order of
first discoveries of q iid uniform colors is a uniform permutation of
all q colors. Removing all repeat phases therefore preserves the literal
ordinary trajectory and cost and proves CF1 for the asserted finite law.

## CF7. The precise missing physical boundary payment

For the triangular physical bank with edges i<=j, the CF6 no-op reduction
still holds and iid color marginals remain exact. However CF6's median
fix equality becomes only the number of PHYSICALLY ELIGIBLE high-left /
low-right pairs divided by q. A high-left key can have many lower
high-right competitors while its low-right median partners all lie at
forbidden columns j<i. CF6 cannot then pay the small-a same-half events.
Moreover different source suffixes have different accessible median
mistake counts, so replacing m by a fresh per-site value needs a real
joint denominator-variation ledger. None is supplied by CF1.

Likewise cyclic matchings can be written as nonwrap and wrap edges on
two q-site rows, but executing the smaller gap for wrap edges performs
additional genuine insertion-chain work. That work and changed states
cannot be declared free or equated to the ideal one-factorization.

The theorem is a completed ordinary selection mechanism that avoids
generic harmonic sensitivity. Its task for the legal-word construction
is to pay the actual truncated boundary or realize a balanced complete
partner mechanism with all extra full-pass moves included.

## CF8. Robustness under real external monotone endpoint changes

The same Psi uses the CURRENT multiset's median: lower q ranks of the
current 2q keys are low, and upper q are high. It is invariant under all
strictly increasing changes of numeric coordinates and under permutations
within the left or right side. It depends only on the numeric-order word
of left/right letters.

Psi is nonincreasing under EVERY inverted left/right exchange. A same-half
exchange decreases Phi with m fixed. A median fix decreases m by one and
raises Phi by at most two, so its Psi change is at most -3. This is a
pointwise statement, distinct from the expected unit-cost drift CF7.

Now externally decrease any one actual left key to an arbitrary new
distinct value. As it crosses the current other keys in numeric order,
passing a left key changes no side-letter word. Passing a right key has
EXACTLY the side-letter-word effect of the corresponding adjacent-rank
inverted left/right exchange. Thus each crossing cannot raise Psi.
Increasing a right key is symmetric. Hence arbitrary actual external
left decreases/right increases cannot raise the CURRENT-median Psi.
No fixed local rank set, unchanged median threshold, independent foreign
history, or newly reset local distribution is assumed.

For a complete rectangle of p left and r right sites, the same proof uses
the current rank-p threshold and m mistakes on each side. The population
upper becomes

    Phi <= m log(p/m)+m log(r/m),

and is O(p+r). A uniform proper global coloring of an available complete
rectangle selects each internal pair with the same probability 1/c.
The whole-matching CF7 calculation uses this common factor 1/c, so it
remains a valid robust O(p+r) service budget despite actual external
monotone updates interleaved in the SAME global color phases. Previously
processed colors are no-ops, allowing the iid/first-discovery reduction.

Scope warning from the frozen baseline: registered409 already proves
linear robust complete-block service by another local potential and shows
that ANY fixed nonnegative fractional complete-block cover of the
half-rotation triangular source costs Theta(q log q), although its true
whole-color mean is below2q. CF8 is a second robust service mechanism,
not a way around that static-cover barrier. Any adaptive median/rectangle
reorganization still needs its ONE shared actual transition reserve.

Fresh check scratch_route_transport_oct19b_complete_factorization_check.py:
81,626 ordinary states, 813,666 successful whole-color gates; cyclic
factorizations for all states q<=4, the V4 factorization also at q4,
and random independent row/column relabelings for q8,16,32,64. It checks
the exact median-fix expectation m^2 and conditional Psi drift against
actual cost. Terminal0. No frozen verifier or registered file is used.
