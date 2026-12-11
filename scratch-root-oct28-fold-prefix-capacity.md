# Exact bounded-action prefix capacity for the two-sorted merger route

2026-10-28. A finite exact search reduction, not a new asymptotic move
lower. It is intended to locate the missing quantitative statement in
the existing two-sorted merger route. The unrestricted main goal remains
active, and this does not replace it by a smaller optimization problem.

## FP1. Reused exact actual-orbit reduction

`scratch-root-two-sorted-fold-action.md` proves that for ANY fixed word
on a genuinely2-sorted input, even gaps and non-record odd gaps can be
deleted without changing moves. The useful word is strictly decreasing,
odd, and ends1. Its integer edge action satisfies

    d_q(e)=floor((e+(q-1)/2)/q),
    E_q(e)=(-1)^d_q(e)*(e-q*d_q(e)),
    A_w(e)=sum_actual_fold_steps |d_q(current e)|.

The action is even, starts at A_w(0)=0, and every remainder has magnitude
at most the preceding magnitude. For N=2m the ACTUAL worst merger moves
are exactly

    max_(1<=j<=m) [sum_(e=1)^j A_w(e)+(m-j)A_w(j)].       (FP1)

The attaining original is the2-sorted permutation whose increasing-rank
color word is B^j(AB)^(m-j)A^j. This exact original witness, rather than
an independently chosen cost per pass, is retained below.

## FP2. Build the word backwards and freeze its small starting points

To decide whether A_w(e)<=K for all0<=e<=M, begin with suffix(1), for
which A(e)=e on nonnegative e. Prepend increasing odd gaps q. If q is
prepended to an already built suffix u, evenness gives the exact formula

    A_(q,u)(e)=d+A_u(|e-q*d|),
    d=floor((e+(q-1)/2)/q)>=0.                         (FP2)

This formula counts multiple shifts through d; it does not replace
action by net endpoint displacement or by a0/1 event indicator.

Let b be the first point in1,...,M with A_u(b)>K. Any next gap
q>=2b+1 fixes b, and every gap prepended later is still larger and also
fixes b. Consequently no successful extension may choose such a q.
If p is the largest suffix gap already chosen, ALL possible next choices
that can still yield a solution lie in

    p<q<=2b-1, q odd.                               (FP3)

Gaps>=2M+1 fix all tested points and may be deleted. Thus if no b exists
the current word is a solution; if FP3 is empty the branch is impossible;
otherwise exploring every FP3 gap is complete. It is not a heuristic
that assumes each new gap improves the first bad point. Non-improving
choices are included whenever they remain below the immutable threshold.

Because every update adds a NONNEGATIVE integer d, replacing every
stored action by min(A,K+1) is exact for the feasibility question:

    min(K+1,d+A)=min(K+1,d+min(K+1,A)).                (FP4)

States with the same largest gap and the same saturated action vector
have identical possible continuations, so memoizing them is exact.
The search state retains all tested starts simultaneously; it does not
select a different suffix for each e.

Later same-day refinement: `scratch-root-oct28-fold-boundary-eligibility.md`
proves the additional necessary center condition A_u((q-1)/2)<=K-1.
The updated search applies it before making a new profile. The original
node counts below record the pre-refinement run; exact capacities are
unchanged. The new audit records the smaller counts1,3,17,582.

## FP3. Finite exact capacities and an honest resource limit

Define R(K) as the largest M for which SOME legal fixed odd merge word
has A_w(e)<=K on EVERY0<=e<=M. The search proves the following four
exact statements:

|K|R(K)|Attaining word|Nodes proving failure at R(K)+1|
|---:|---:|---|---:|
|1|1|1|2|
|2|4|3,1|5|
|3|13|9,3,1|28|
|4|40|27,9,3,1|967|

Failure at the indicated next M also excludes every larger M, since
feasibility restricts to smaller intervals. It includes arbitrary larger
gap choices because FP3 proves they cannot repair the first bad start.
The upper words are checked by the exact centered fold formula.

The next attempted case(K=5,M=122) reached a20-second work budget after
518425 nodes and returned UNKNOWN. No infeasibility or exact R(5) is
claimed in that run. The subsequent canonical-profile search and independent
full-profile rerun completed this case: R(5)=121, proved in
`scratch-root-oct28-fold-canonical-capacity.md`. The original UNKNOWN
record remains a historical resource observation. Pure ternary(81,27,9,3,1)
gives the familiar lower R(5)>=121,
but the exhausted partial search cannot supply a matching upper.

The observed formula R(K)=(3^K-1)/2 for K<=4 remains a CONJECTURE for
general K. If an exponential all-K upper R(K)<=c^K were proved, FP1
would force worst merger movesOmega(N log N), matching the known
pure-three merger upper. That would rule out the proposed linear-move
two-sorted merger route to globalNlogN moves. It still would not exclude
general Shellsort schedules that never finish such parity-child barriers.

Conversely, a faster-growing R(K) could guide an improved merger word,
but the real objective FP1 also contains the sum of A(e), so small
maximum action alone is not an exact optimizer of worst moves. The
known general first-active branching lower already gives
Omega(N log N/loglog N); it is not claimed anew by this finite search.

## FP4. Independent verification

`scratch_root_oct28_fold_prefix_search.py` implements FP2--4 with explicit
time/state budgets. Budget exhaustion returns UNKNOWN, never INFEASIBLE.
`verify_root_oct28_fold_prefix_search.py` compares it to exhaustive
enumeration of ALL subsets of legal odd gaps for50(M,K) tests withM<=10.
It separately checks the four exact capacities, the ternary upper words,
and186 literal ordinary two-sorted attaining histories against FP1.
All completed checks pass. The M122 partial result remains separate.

The initial attempt to replace local sorting-network operations by full
gap passes also failed its necessary prefix-order test: for one low key
on three sites, location1 precedes location2, but complete gap2 sends
the latter to0 and leaves the former at1. Thus arbitrary gap sorting
does not preserve physical-prefix dominance. No sorting-network upper
is imported under that invalid domination assumption.

No new general asymptotic complexity result is asserted in this note.
The useful outcome is an exact, aggressively pruned all-word decision
procedure and a precise remaining analytic capacity question, with
original-input attainment and resource boundaries kept explicit.
