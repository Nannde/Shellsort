# Universal comparison lower bound as a scans/moves Pareto tradeoff

This is a direct model transfer from the audited Poonen 1993 theorem. It
does not close the remaining logarithmic gap and does not turn a comparison
lower into a successful-move lower when scans are large.

## Scope: standalone scans versus a comparison-efficient scan budget

Under the goal's UNRESTRICTED fixed-schedule class, minimizing scans alone
is elementary and exact:

    inf_(sorting words w) B(w)=N-1 for N>=1.          (PT0)

For N>=2, a word without gap1 fixes the ordinary identity permutation
with positions0 and1 exchanged: every comparison at distance>=2 is already
ordered, and all passes are inert. Thus every universally sorting word
contains gap1 and pays its N-1 scans. The one-pass word(1) attains this
bound, although its worst successful moves and comparisons are quadratic.
For N1 the empty word has zero scans. This observation is a scope fact,
not a new research lower or a completion of the main goal.

The nontrivial F_N discussed below is the scan optimum in the UNIVERSALLY
MATCHING class. Similarly, optimizing scans subject to a worst-move or
comparison budget is a different, constrained problem. No matching-class
Omega(Nlog^2N) scan theorem may be stated as a lower on standalone scans
over all complete-insertion words. The unrestricted worst-move and actual
comparison minimax orders remain unresolved; C and TOTAL are within a
factor of three pointwise because C>=W and C>=B.

Let Q be ANY legal fixed complete-insertion schedule for length N, with any
order, repetitions and number of passes, and let

    B_Q=sum_g (N-g)_+

be its deterministic scan bill. Let C_Q^*=max_x C_Q(x) and
W_Q^*=max_x W_Q(x). Poonen's ordinary Shellsort-type theorem gives an
absolute c>0, for all sufficiently large N,

    C_Q^* >= L_N := c N (log N/loglog N)^2.            (PT4)

The source's model includes complete insertion Shellsort: each pass pays
N-g comparisons to inspect all entries, and the increment sequence is fixed
before the input. Its theorem permits arbitrary order, repetitions and
pass count. The project audit and source-page checks are recorded in
`scratch-agent-poonen-universal-lower-audit-61.md`.

There is a stronger separate short-schedule statement. If the schedule has
at most (m\le C\log N) nonvacuous increments, Poonen's Theorem3 branch
constructs an ordinary permutation requiring

    W_Q^* >= N exp( c_C sqrt(log N) )

successful exchanges (the large-gap passes are inert on that same input).
This direct move result must not be conflated with PT4: for unrestricted
pass counts, PT4's large-pass branch may spend its lower bound on failed
comparisons. The short-schedule result is useful when auditing candidate
O(log N)-pass positive constructions, while PT6 is the valid all-schedule
tradeoff.

For standard complete insertion, every successful move is one successful
key comparison and each insertion has at most one failed terminating key
comparison. Therefore, pointwise on every input,

    C_Q(x) <= W_Q(x)+B_Q.                             (PT5)

Taking the input that realizes C_Q^* gives the exact Pareto consequence

    W_Q^* + B_Q >= L_N,
    W_Q^* >= max(0,L_N-B_Q).                           (PT6)

Hence every fixed schedule lies in one of two regimes:

* if B_Q<=L_N/2, then W_Q^*>=L_N/2, a successful-move lower of
  Omega(N(log N/loglog N)^2);
* if B_Q>L_N/2, every input already pays that superlinear scan bill, and
  C_Q^* and TOTAL_Q^* are at least L_N/2.

This closes the worst-case O(N log N) **total/comparison** possibility for
all fixed schedules, and it is stronger than a statement restricted to
monotone or O(log N)-pass words. It does not prove a matching lower for
W_Q^* when B_Q is large: the large-pass branch of Poonen's proof can force
comparisons with no successful moves. It also does not determine the
integer universally-matching scan optimum F_N; known bounds remain

    Omega(N(log N/loglog N)^2) <= F_N <= O(N log^2 N),

where the upper is the explicit Pratt schedule and the lower follows from
matching C<=3B/2 together with PT4.

For any schedule, the exact standard accounting also gives

    C_Q^* <= W_Q^*+B_Q,
    TOTAL_Q^* <= 2W_Q^*+2B_Q,
    TOTAL_Q^* >= C_Q^* >= L_N.                        (PT7)

No assertion that the two maxima in unrelated terms are attained by one
common input is needed: PT5 is applied to the single input attaining
C_Q^*, and B_Q is schedule-deterministic. This is a genuine same-schedule
statement, but not a same-input lower for W and scans simultaneously.

The secondary fixed-word uniform-input average O(N log N) construction is
compatible with PT4 because PT4 is worst-case over inputs; it does not
contradict the random-WORD/Fubini result. The primary exact optimum remains
the missing matching upper/lower for successful moves and the residual
comparison bracket.

## Root correction can have leading order even in Pratt-order schedules

The exact identity C=B+W-R cannot be strengthened to C=B+W-o(Nlog^2N)
merely by assuming the schedule has O(Nlog^2N) worst comparisons. Here R
counts moving insertions ending at a GLOBAL runner root. This boundary
does not contradict guarded local extraction: a different, guarded
original can have R=0, as proved in budget-guarded-extraction BG5--6.

Take N=2H and the OLD ordinary closed atom

    A_H=(1,3,...,2H-1,0,2,...,2H-2).

For 1<=p<=H/2, execute the fixed prefix

    P=(H,H-1,...,H-p+1).

Before its zero-based j-th pass the actual array consists of j sorted
lowest keys, the shifted atom j+A_(H-j), and j sorted highest keys.
The gap g=H-j swaps exactly the g inverted paired sites of that atom,
leaving one sorted singleton at each end and the atom A_(g-1) inside.
All successful insertions have one shift. Their destination positions
are j+r, 0<=r<g, and they terminate at a global root exactly when
j+r<g. Therefore the actual pass fees are

    W_j=H-j, R_j=H-2j, B_j=H+j, C_j=H+2j.

Summing along this ONE original input gives the exact prefix identities

    W_P=pH-p(p-1)/2,
    R_P=pH-p(p-1),
    B_P=pH+p(p-1)/2,
    C_P=pH+p(p-1).                                  (PT8)

Append the standard descending Pratt word Q at length N. It sorts EVERY
original input, not merely A_H. For p<=H/2 every prefix gap exceeds H/2,
so every runner has length at most4 and each prefix pass has at most
3N successful shifts. Thus on ALL inputs the whole fixed word satisfies

    W*_(PQ), C*_(PQ), B_(PQ) = O(Np+Nlog^2N).         (PT9)

The prefix has no repeat or previously held requested gap: every next
request is smaller than every earlier generator. An identity-pass
deletion therefore does not remove the example's prefix root bill.
The tail may be harmlessly reduced if desired, retaining the same
actual successful moves and root counts.

Set p=ceil(K ln^2N) for any fixed K>0 and take sufficiently large even N.
Then PT9 is O_K(Nlog^2N), whereas on A_H

    R_(PQ)>=R_P=(K/2+o(1))N ln^2N.                  (PT10)

In particular a putative universal O(NlogN) root budget fails even in
this comparison-efficient regime. The example also distinguishes root
terminations from the OLD coalescing-component charge: the latter counts
a different class of successful edges and cannot be substituted for R.

For clarity this is an obstruction to an attempted transfer sharpening,
NOT a new unrestricted minimax lower or a counterexample to any proved
guarded-source lower. The generic factor-two relation
max(B,W)<=C<=B+W already suffices to compare asymptotic TOTAL and C.
Closing the Poonen--Pratt gap still needs stronger actual move or scan
structure; bounding R alone would not provide it.

Independent verifier verify_agent_unrestricted_root_correction.py checks
22 ordinary histories through N4096, 2303 actual complete passes, every
prefix checkpoint and all four PT8 counts, actual tail parent orders,
the matching tail cap, the final sorted output and C=B+W-R. It imports no
old source or insertion checker. The all-size conclusion is PT8--10;
these finite checks only verify its explicit execution and accounting.
