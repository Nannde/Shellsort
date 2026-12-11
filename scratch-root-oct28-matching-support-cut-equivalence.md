# Exact support-cut formulation of universal-matching scan optimization

2026-10-28. All-size equivalence and constructive feasibility oracle for
the UNIVERSALLY MATCHING class, allowing every fixed order and repeated
requests. This is not an estimate of its optimal asymptotic cost and not
an equivalence for unrestricted actual moves or comparisons.

The arithmetic term fundamental gap is classical: g is missing but every
multiple kg, k>=2, is held, equivalently2g and3g are held. See Elizeche
and Tripathi2021, introduction and Lemma1, which also cites the original
Rosales et al. work: https://cs.uwaterloo.ca/journals/JIS/VOL24/Tripathi/trip47.pdf .
No novelty is claimed for that definition, its divisor closure, or general
monotone fixed-point saturation. This note connects them to exact fixed
Shellsort SUPPORT feasibility and the minimum paid scan objective, using
the existing HC exact universal-matching criterion.

## FC1. All relevant cuts

Fix N>=2. Let C_N be all additive submonoids S of the nonnegative integers
that contain every integer>=N and do NOT contain1. Define

    FG(S)={g:1<=g<N, g notin S, 2g and3g in S}.

Every FG(S) is nonempty: the largest missing positive integer is in it.
Each universally matching sorting word must execute a gap in FG(S).
Indeed, consider its first executed request outside S. It exists because
the word sorts and must eventually execute1. Every earlier requested
gap lies in S, so its additive closure lies in S. The actual universal
matching criterion gives both parents of the exiting request in that
prefix closure (or the vacuous tail), hence in S. The request is in FG(S).

This first-exit argument does not grant S as an unpaid actual prefix.
S is an arbitrary mathematical separator containing all actual requests
BEFORE the first exit. Its role is to constrain one genuine fixed word.

## FC2. Hitting every cut is sufficient, with a real chronological compiler

Given any allowed support A subset{1,...,N-1}, start at
S0={0} union[N,infinity). Repeatedly choose ANY g in A such that
g notin S and2g,3g in S, execute its ordinary complete pass, and replace

    S by S+<g>=S union(g+S).

Stop when no such g exists. At mostN-1 passes execute, all are universally
matching, and the gap choices depend only on A,N. Let the terminal state
be S_A. If it lacks1, then FG(S_A) has no member of A, furnishing a cut
that A failed to hit. If A hits every cut in FC1 this is impossible;
the actual word reaches1 and sorts every input.

Thus the following are equivalent:

    (i) some universally matching sorting word uses only gaps in A;
    (ii) A intersects FG(S) for every S in C_N;
    (iii) the saturation above reaches1.                 FC1

No descending-order normal-form assumption is used. The greedy oracle
is a FEASIBILITY algorithm; its chosen order need not minimize scans
among all permitted supports or even among subsets of a fixed A.

## FC3. Unique terminal state and an infeasibility certificate

Although the actual word can vary with the selection rule, S_A does not.
For any terminal saturation state T and any other admissible A-word,
inductively its closure stays inside T: its next gap either already lies
in T, or has parents in T and belongs to A, contradicting terminality.
Thus every reachable closure is contained in T. Comparing two terminal
states proves equality. It also shows T is the union of all reachable
closures, and is itself reachable, not a relaxation.

When1 is missing, the returned terminal T is a checkable impossibility
certificate: it contains0 and the vacuous tail, is closed under addition,
lacks1, and has FG(T) contained in the forbidden set. No exponential
enumeration of chronological schedules is required to VERIFY this
certificate or to obtain it by saturation.

Every gap of T divides some member of FG(T): starting from a missing
integer, choose its largest missing positive multiple. That multiple
is fundamental. Conversely any divisor of a missing element is missing,
by additive closure. Hence the entire residual-hole set is exactly the
union of divisors of the returned fundamental cut. This arithmetic fact
is classical; it provides a compact way to inspect the certificate.

## FC4. Exact integer optimization, with all scans paid

Let F_N be the minimum scan bill of a universally matching sorting word,
after deleting semigroup-held identity requests. Let z_g indicate a
selected allowed gap. Then FC1 yields the EXACT finite identity

    F_N = min sum_(g=1)^(N-1) (N-g)z_g
          subject to z_g in{0,1},
          sum_(g in FG(S)) z_g >=1 for EVERY S in C_N.   FC2

One inequality follows because each actual sorting support hits every
cut and its once-only scan bill is exactly this objective. For the
other, any feasible selected set has a real saturation word using a
subset of it; every price N-g is positive, so that actual word costs
no more than the selected set. This suffices for equality of minima.
At an optimal integer support there cannot be unused selected requests:
otherwise its saturation would provide a strictly cheaper feasible set.

This gives a possible exact cutting-plane procedure: propose an integer
support; run saturation; if it fails, add its returned FG(S_A) constraint;
if it succeeds, compile the actual word. An integer optimum of the
accumulated constraints which passes the oracle is a certified global
optimum within this class, because the restricted program is a lower
bound and the compiled word attains it. No claim of polynomial-time
optimization, small number of cuts, or a practical large-N solver is made.

Nor is integrality of the fractional relaxation assumed. A feasible
fractional hitting assignment is not a gap word. To obtain an all-size
scan lower from dual cut packing one would still need a genuine uniform
bound, with every gap's total charged weight at most N-g. That proof is
not supplied by the exact finite formulation.

The same equivalence holds for arbitrary nonnegative per-gap prices,
including unit pass prices. It does not optimize an input-dependent move
vector: executing extra allowed gaps can change actual later moves, even
when it preserves the support-feasibility and scan statements above.
The earlier comparisons/TOTAL constant-factor relation to F_N remains
class-restricted. No all-schedule optimum is inferred.

## FC5. Single and joint omissions explained

The companion UC note proves the exact compulsory single-gap core
{1,2,3,4,6} in range. FC1 rephrases that as the singleton cut cases.
For N>=10, the semigroup

    S={0,5,6,7} union[10,infinity)

has holes{1,2,3,4,8,9} and FG(S)={8,9}. This is the explicit obstruction
to omitting BOTH8 and9. Each singleton is individually avoidable by UC.
Thus support constraints are inherently joint; treating each gap as an
independent compulsory charge misses the actual alternatives.

For contrast, at N32 the forbidden pair{16,27} permits sorting, as the
oracle's real word demonstrates. One cannot scale the{8,9} obstruction
without checking the new additive closure and actual parents.

## FC6. Independent audit

verify_root_oct28_matching_forbidden_closure.py tests EVERY forbidden
subset for N2..10,1022 cases. For each it runs both ascending-choice and
descending-choice saturation and compares their terminal states with
the union of ALL7845 explicitly enumerated reachable states. It checks
success equivalence, parent legality, residual FG cuts, and the exact
divisor-union description on995 impossibility cases. There are27 success
cases. Additional samples show the N9/10 boundary for{8,9}, N32 success
for{16,27}, and failure when only the five compulsory gaps are allowed
at larger N. The JSON records PASS.

The earlier UC verifier separately checks91 singleton decisions and8
joint{8,9} decisions, plus82208 literal histories. These finite audits
do not estimate F_N asymptotically. FC1--2 are analytic equivalences;
the main research goal remains ACTIVE and unsolved.
