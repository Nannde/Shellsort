# Corrected proof frontier and a near-optimality rigidity consequence

2026-10-28. This note corrects the novelty/frontier statements in the recent
Oct28 fold notes. Existing registered Oct11 sources remain immutable.
The unrestricted main Shellsort goal is still unresolved.

## AF1. The earlier completed results take precedence

The actual workspace already contains the complete proofs:

* `scratch-root-backward-cost-quotient-capacity-five.md`: canonical terminal
  profile, exact backward feasibility, universal R(5)=121, and the
  equivalence between capacity and the last-maximum inequality.
* `scratch-root-first-record-six-and-optimum-1539.md`: all59 normalized
  first-record-six deficits, maximum321, critical-prefix rigidity, and
  exact merger move optima for EVERY N<=1539.
* `scratch-root-pure-three-record-envelope.md`: first-record reduction
  and the exact pure-three envelope, including its second-order asymptotic.
* `scratch-root-max-plus-edge-capacity.md`: actual terminal-domination
  normal form, including deleting adjacent nonterminal odd gaps differing2.

These have a completed registered audit
`scratch-root-backward-quotient-capacity-five-audit.json`. All12 recorded
proof/source/dependency hashes checked in this continuation still match.
No frozen verifier was rerun and no old file was modified.

Consequently the recent Oct28 proof of R(5)=121 and finite move values
through N385 are INDEPENDENT RECHECKS, not new mathematical frontier
advances. Their algorithms/identities can remain useful, but their novelty
claims and descriptions of those sizes as previously unresolved are
superseded here. In particular the Oct28 m256 resource failure does NOT
make the mathematical optimum unknown: the old certificate proves1215.

The authoritative exact interval ends at m=floor(N/2)=769:

    beta_(2,W)(N)=6m-321 for230<=m<=769.

At m770 (N1540 or1541), the proved interval is[4299,4300]. This is the
first unresolved size in these existing merger certificates. Neither
this finite frontier nor the restricted merger problem replaces the
unrestricted all-schedule asymptotic objective.

## AF2. A new stability deduction from the old exact record data

Normalize a complete merger word for its actual length2m or2m+1, using
the PROVED terminal move-domination deletions. Assume m>=122. Its first
edge attaining action6 is an even index j<=122, by the completed fifth-
height capacity. Let

    D_6=6j-sum_(e=1)^j A(e).

The exact actual-input template at j gives

    V_m(w)>=6m-D_6.                                  (AF1)

The old59 completed cases show more than the coarse D_6<=321:

    j<122 implies D_6<=318,
    j=122 permits D_6<=321.                          (AF2)

Suppose this normalized word has V_m(w)<=6m-321+E, with0<=E<=2.
AF1 forces D_6>=321-E>=319, so AF2 forces j=122. Every earlier
action is<=5. Critical-prefix rigidity in the old proof therefore gives

    A(e)=balanced-ternary digit weight T(e), 0<=e<=121. (AF3)

Its area is405, and A(122)=6, so actually D_6=732-(405+6)=321 exactly.
This deduction uses the SAME globally normalized word; it does not
combine a first-record witness from one word with a critical profile
from another. For an arbitrary raw word, normalization only decreases
cost, so any putative raw improvement yields a normalized candidate
subject to AF3. No assertion that the raw profile itself equals T is made.

At m770, any word that improves on the pure-three upper4300 must cost
at most4299 and obey AF3. Even a word tying4300 obeys it. At m771 the
pure-three value4307 differs from6m-321=4305 by2, so AF3 applies to
every candidate no worse than that upper as well.

This is a necessary condition for a near-optimal candidate, not a proof
that a candidate with the required prefix cannot exist. Its action above
121 remains an actual whole-word obligation.

## AF3. Conditional search outcome, retained as UNKNOWN

The Oct28 move optimizer now admits an explicit fixed-prefix constraint.
When considering a prepend q=2r+1, all starts<=r are irrevocable; after
the transition, starts<=r+1 are irrevocable under any further larger gap.
If one of those starts disagrees with the required T profile it is safe
to reject that branch. This adds AF3 to the actual-cost pruning, without
requiring unfixed entries to match prematurely.

The Python search at m770 stopped at30 seconds and reported UNKNOWN.
A separately coded C++ search using AF3 reached its2000000-node budget
in16.14 seconds, also incomplete; it retained upper4300. Neither search
proved that4299 is impossible. The authoritative interval remains

    4299<=beta_(2,W)(1540)=beta_(2,W)(1541)<=4300.

The prior capacity and first-record certificates are reused as theorem
premises; their finite proofs were not replaced by new small tests.

## AF4. Read-only verification and revised next action

`verify_root_oct28_fold_frontier_stability.py` checks the12 old hashes,
the59 completed cases and their strict318/321 gap, the405-area ternary
prefix and the explicit m770/771 upper calculations. Seven small fixed-
prefix searches are compared with complete normalized-word enumeration.
The verifier writes ONLY its new audit and reports PASS.

The new necessary prefix reduces a real remaining search but does not
create an asymptotic result. Further work should use the existing full
record-deficit/critical-profile machinery rather than rebuild already
proved low-height facts. The main goal remains active; this correction
must be carried forward so rechecks are not again presented as progress
beyond the established frontier.
