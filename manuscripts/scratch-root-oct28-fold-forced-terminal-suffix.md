# A forced terminal suffix for near-optimal merger candidates

2026-10-28. Exact application of the old unit-fee and terminal-cost
congruence theorems to the corrected finite frontier. This does not
claim new all-height capacity, general merger asymptotics, or completion
of the unrestricted Shellsort goal.

## FT1. A general conditional suffix replacement

Let w be a decreasing odd complete merger word, and suppose A_w(q)=1
for an odd q. The already proved unit-fee characterization forces q to
occur in w, and EVERY earlier gap to be>=2q+1. Write w=P u, where u
starts with q and ends1. All gaps of P are inert on starts0,...,q, so

    A_w(e)=A_u(e), 0<=e<=q.                           (FT1)

Let v be another valid terminal word with leading gap q. If

    A_w(e)=A_v(e), 0<=e<=floor(q/2),                  (FT2)

the canonical centered representation proves A_u(e)=A_v(e) for EVERY
integer e. The same P then has exactly the same paid action before
entering those equal suffix functions, so

    A_w(e)=A_(P v)(e) for every integer e.            (FT3)

The replacement preserves the complete moves of EVERY two-sorted
ordinary input at EVERY length, by the rank-path action identity.
It does not claim that u and v produce the same intermediate arrays,
comparison counts, scan bills, or behavior on non-two-sorted inputs.
Both complete outputs are sorted on this class; it is the terminal
unweighted move functional that has been identified exactly.

## FT2. Apply the existing critical-prefix rigidity without free assumptions

The proof in `scratch-root-oct28-fold-authoritative-frontier.md` deduced
from the old completed certificates: if m>=122 and a GLOBALLY normalized
candidate satisfies

    V_m(w)<=6m-321+E, 0<=E<=2,

then its action on0,...,121 is exactly the balanced-ternary profile T.
In particular its unit-fee locations1,3,9,27,81 force those literal gaps.
For each such g, gaps in(g,2g+1) are forbidden before it; in a decreasing
word all larger gaps would be before it. These are necessary support
constraints, not a preference for a ternary construction.

Take q=81 and v=(81,27,9,3,1). The required equality on0,...,40 is
already part of the critical profile. FT1--3 therefore yield an equally
expensive candidate of the explicit form

    w'=P followed by(81,27,9,3,1),
    every gap of P is odd and>=163.                  (FT4)

All optional gaps below81 may be removed/replaced together, even if
individually deleting them would not preserve the current action. This
is equality of whole-terminal moves, not a sequence of unjustified local
deletions. It applies to ALL starts, not only the critical0..121 window.

An arbitrary raw candidate may first be normalized by the old pointwise
move-domination theorem. If it improved the current upper, its normalized
word would also improve it and satisfy the displayed near-bound premise.
FT4 then applies. Thus searching FT4 loses no possible move improvement
at m770 and m771. At larger m the premise must be checked against the
specific target bound; it is not automatically a universal normal form.

## FT3. Actual search and remaining limits

The conditional C++ frontier search now starts directly from the exact
global action of(81,27,9,3,1), rather than enumerating its many equivalent
lower-gap realizations. It retains critical-prefix equality where future
gaps can no longer alter a start, the old spacing>=4 terminal normal form,
and the actual sum-plus-occupation cost bound. Required gaps cannot be
skipped while constructing a suffix backwards; forbidden gaps from the
unit-fee theorem are rejected before a transition.

These reductions are sound, but they do not prove that an improving P
does not exist. Search exhaustion of a resource budget remains UNKNOWN;
the saved frontier JSON must have complete:true before it can be used as
an exhaustive finite optimality proof. The main asymptotic objective
would remain unresolved even if this one-step finite gap were closed.

## FT4. Independent checks

`verify_root_oct28_fold_forced_suffix.py` imports no frontier solver. It
enumerates264 applicable suffix replacements in small words, checks53064
signed-integer terminal actions under their actual outer prefixes, and
executes3696 ordinary two-sorted input histories with differing original
and replacement suffixes. Every total move count agrees. These tests
audit FT1--3; the general proof is the explicit centered-representation
argument. They are not a proof of the uncompleted m770 search.

Current mathematical frontier remains the old all-word bound and the
explicit pure-three upper:

    4299<=beta_(2,W)(1540)=beta_(2,W)(1541)<=4300.

The new contribution is the exact constrained candidate family FT4 and
its faithful search implementation. No matching all-schedule asymptotic
result is asserted.
