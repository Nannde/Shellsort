# Scan barrier for rough-core power priorities, even with universal no-op pruning

2026-10-28. This resolves the TOTAL accounting of the existing full
priority family PC, not the unrestricted Shellsort optimum. The
fixed-gamma<1 upper is reused from
scratch-root-oct26-priority-core-reduction.md. This note supplies an
explicit indispensable-pass witness and includes gamma>=1.

## PP1. Model and genuinely universal pruning

For 1<=g<N write g=s*r, where s=2^a3^b and gcd(r,6)=1.
For gamma>=0 order ALL these gaps by decreasing priority

    pi_gamma(g)=s*r^gamma,

with any fixed tie rule. Gamma may depend on N, but never on the input.
Permitted pruning deletes only passes proved to be the identity on
EVERY original after their retained actual prefix. This includes the
exact semigroup no-op test. It does not include arbitrary paid
replacement or deletion of an active pass.

For every h, priority(2h)=2 priority(h) and similarly for 3h.
Consequently the full word is parent-ready. Universal identity deletion
preserves every actual checkpoint for every original, so the pruned word
is still parent-ready by held orders even if a parent was itself skipped.

## PP2. Every strict minimum gap encountered so far is indispensable

Suppose every request before g is numerically >g.
Use the distinct ordinary input x obtained from identity by exchanging
positions 0 and g. All its inversions have physical length at most g.
Every earlier pass is therefore inert, even before any pruning.
The actual g-pass swaps that one inverted g-runner pair and has W_g=1.

Thus this request is not universally redundant. The same original
witness also works after any allowed pruning of the preceding prefix.
Different g can use different inputs: this proves that each pass must
remain in the fixed word, not a sum of move lower bounds.

## PP3. Below exponent one, every smooth gap remains

For 0<=gamma<=1, pi_gamma(h)<=h for every h.
For a smooth g, pi_gamma(g)=g. Any earlier h must have
pi_gamma(h)>=g, hence h>=g; distinct gaps force h>g.
PP2 therefore applies to every smooth gap.

After ANY universal no-op pruning, the input-independent scan bill is
at least the complete Pratt scan bill

    B >= sum_(2^a3^b<N) (N-2^a3^b)
      = N(log N)^2/(2 log 2 log 3)+O(N log N).       (PP1)

The asymptotic expression is a lower bound with an O-error of either
sign, not a leading constant for comparisons or total cost.

The lattice count is (log N)^2/(2 log2 log3)+O(log N);
summing geometric dyadic towers bounds the sum of all smooth gaps
by O(N log N). This establishes PP1 directly.

More generally PP1 holds for priority s*f_N(r) whenever
f_N(1)=1 and 0<f_N(r)<=r. No regularity of f_N is needed.

## PP4. At or above exponent one, the scan bill is quadratic

For gamma>=1, pi_gamma(h)<=h^gamma.
If gcd(g,6)=1, then pi_gamma(g)=g^gamma. Every earlier h therefore
satisfies h>=g, and PP2 forces EVERY gcd(g,6)=1 request to remain.

Their exact scan lower is

    B >= sum_(1<=g<N, gcd(g,6)=1)(N-g)
      = N^2/6+O(N).                              (PP2)

This follows by counting the two residue classes 1,5 modulo 6.

For every actual remaining pass, held 2g and 3g orders imply its
g-runner inversions are disjoint adjacent pairs. Thus W_g<=N/2.
At most N-1 passes remain, giving W=O(N^2), B=O(N^2) and
C<=W+B=O(N^2). Combined with PP2,

    C(x), TOTAL(x)=Theta(N^2) for EVERY original x,  (PP3)

with absolute constants for the whole gamma>=1 family, including
N-dependent gamma. Here C(x)>=B because every outer insertion makes
at least one key comparison. No quadratic MOVE lower is asserted.

For each fixed gamma<1, PC proves that only finitely many rough cores
can be nonheld, and gives a fully paid reduced word with O_gamma(log^2 N)
passes. Combining that existing upper with PP1 shows

    C(x), TOTAL(x)=Theta_gamma(N log^2 N)

for its pruned implementation on every original. If gamma varies with N,
PC's fixed-gamma constant cannot be treated as uniform; PP1 still holds.

## PP5. Consequence for positive construction

No power-priority rule gamma=gamma(N)>=0, followed only by universal
identity deletion, can improve the N log^2 N TOTAL scale. This includes
much stronger pruning than deleting repeated gaps alone.

This says nothing adverse about arbitrary rough-gap schedules or paid
substitutions of active passes. To improve TOTAL, a design must avoid
this mandatory scan structure; merely showing that a rough helper
makes a particular Apéry input cheap is insufficient.

The independent audit verify_root_oct28_priority_scan_barrier.py tests
exact integer priorities for rational exponents, exact positive closure
pruning, essential-pass witnesses, literal comparisons/scans, and the
two scan lower sums. These are finite calibration of the algebra above.

