# A fixed odd window version of the real residue sweep

2026-10-17. New pure constructor and checked arithmetic postcondition.
No ordinary fee theorem is asserted; the objective remains many passes
with shared sub-log-squared MOVES, while comparisons and scans stay paid.

For d=2^J and odd R=bd+1, recursively run the child constructor on
(d/2,R), and double every child gap. Let C be the child output conductor,
and put K=max(C,R). Then visit all ODD representatives in [K,K+d), in
the reflected-residue Gray order modulo d. Skip a representative already
held. This is a different fixed input-independent word from choosing the
least current fundamental gap at each residue.

All these odd candidates have actual parents held BEFORE the odd phase:
the real child has established all even gaps >=2C, and its combination
with retained odd R establishes all odd gaps >=2C+R. For g>=K,

    2g>=2C,       3g>=2C+R.

Subsequent acquisitions preserve these orders. Thus every executed pass
is a genuine ordinary matching pass, not an abstract clipping shortcut.
At completion every odd residue has a held representative <=K+d-1.
Adding R covers the even residues, giving exactly the parent's old
recursion

    c_parent <= R+max(C,R).                              (WS1)

At d=2 the only odd representative in [R,R+2) is R itself, so it is
skipped; c(2,R)=R-1. Induction gives c(d,R)<=J R for d>=2. The
constructor's base d=1 has no word and conductor0. Its optional phase
metadata records actual contiguous intervals of the full lifted word;
the indices remain unchanged when the child is doubled.

This version has a geometric simplification: within every true odd phase,
all gaps lie in ONE physical interval of width d and have step two.
There are no least-candidate jumps or downward unlocks inside that phase.
It has at most d-1 passes, so it deliberately does NOT seek a sub-log-
squared pass count. A low successful-move budget would not automatically
give a comparison improvement because every pass scan remains payable.

The new window-sweep.py recomputes the Apéry vector at every acquisition,
checks both real parents, and checks WS1. Its first draft's d=1 assertion
incorrectly required R mod1=1; the base-case assertion was corrected
before replay. Tests are not counted as a proof of WS1; the displayed
semigroup induction is the all-parameter argument.

On ONE SAME genuine hard_source(q), without first running the older
half-conductor word, the full fixed-window Gray sweep has actual period
densities .4375,.5625,.765625,1.0625,1.41015625,1.734375 for q=16,...,512.
At q512 its reverse-Gray version gives1.78125, while ascending and
descending odd-window orders give14.2265625 and12.9921875 on that same
input. These finite results show a real order effect but do not prove
an upper or identify its asymptotic exponent. All terminal conductors
and actual held orders were checked on that continuing input.

The useful forward obligation is now a SAME-history fee bound for the
contiguous odd window, with local-node chip normalization or an explicit
rank recording potential that can be shared across node depths. Generic
single-pass global-frame banks, independent maximum markers, and fresh
per-node initial budgets do not discharge this obligation.
