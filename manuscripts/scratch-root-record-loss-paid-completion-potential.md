# A paid comparison completion potential with nonnegative actual crossing credit

2026-10-15. Root alone. Main-direction continuation of425/426's audit:
retain actual residual cost instead of generic closure price. Reuses
Report15's inversion/crossing and insertion-record identities; the
additional record-loss bound makes the comparison credit nonnegative.
No priority claim; not Lean-verified. This does not solve the final
matching complexity problem or give a sparse optimal word.

## Exact residual and actual comparisons

For a distinct-key array x of length N>=2, write I(x) for its ordinary
inversion count and R(x) for its strict left-to-right minimum records,
including the first key. Define the explicit residual

    F(x)=I(x)+N-R(x)=C_1(x).

For a legal complete insertion pass of gap g, put y=T_g x, let W_g,C_g
be its actual shifts/key comparisons, and let R_g(x) be the sum of
record counts in its physical g residue chains. Let B_g(x) be the
ACTUAL crossing bonus from Report15: sum over conceptual adjacent
g-chain swaps of the number M of physically intervening keys strictly
between the swapped values. Then, with no distributional premise,

    I(x)-I(y)=W_g(x)+2B_g(x),
    C_g(x)=W_g(x)+N-R_g(x).

These are old exact identities, not new complexity results.

## A record-loss bound that holds during actual insertion

The additional useful inequality is

    R(x)-R(y) <= B_g(x)+R_g(x)-g.                 (1)

To prove it, first consider ANY single inverted swap at i<j, with
a=x_i>b=x_j and M=#{k:i<k<j,b<x_k<a}. The record count can fall only
by losing an intermediate old record, or the old record at j. Every
lost intermediate record lies strictly between b and a, so there are
at most M. If the old value a at i was NOT a global record, losing a
record at j creates a new record at i and these changes cancel. If a
was a record, that extra loss is at most1. Thus for any inverted swap,

    R(before)-R(after) <= M + [a was a global record at i].   (2)

New records and negative record loss are allowed; (2) is one-sided.

During the actual insertion of a key along its g-chain, its already
processed predecessors form an increasing chain. For a swap with
i=j-g>=g, the predecessor at i-g has smaller value than a. Hence a
cannot be a GLOBAL prefix record at i. The indicator in(2) can be1
only on a swap into a chain root i<g. Such a root swap occurs exactly
once for each nonroot insertion key that is a new chain prefix minimum.
Their total number over the pass is R_g(x)-g. Sum(2) on the REAL swap
history: the M terms give B_g and record differences telescope, proving(1).

This uses insertion's processed-chain order, not a claimed inequality
for an arbitrary schedule of inverted swaps with uncharged root events.
The shifting implementation has the same output, number of shifts and
key comparisons as these conceptual adjacent chain swaps.

## Exact paid credit and a positive completion inequality

Define a pass's comparison credit, before revealing no future input,

    K_g(x)=2B_g(x)+R_g(x)-g+R(T_gx)-R(x).

By(1), K_g(x)>=B_g(x)>=0. Straight substitution gives the EXACT
completion identity

    C_g(x)+F(T_gx)=F(x)+(N-g)-K_g(x).             (3)

Consequently

    C_g(x)+C_1(T_gx)-C_1(x) <= (N-g)-B_g(x).     (4)

Equation(4) is an ALL-input comparison guarantee for inserting g
immediately before a specified gap1 completion. It pays the complete
acquisition cost C_g, the actual output's inversions and its records.
The increase never exceeds the mandatory scan N-g; a sufficiently
large actual bonus makes it a proven saving. This differs from423's
generic band-closure comparison and is compatible with both426 signs,
because those examples compare different multi-pass histories.

K is computed from the actual array and pass; no future worst-case
oracle or uniform-image reinitialization is hidden in it. The inequality
does not say that adding g before an arbitrary NONTRIVIAL suffix has
this effect; changing that suffix changes the residual to be controlled.

## Same-history telescope for arbitrary complete prefixes

Let P=(g_1,...,g_m) be any fixed legal word, any ordering/repetitions,
and x_j its actual successive outputs. Then

    C_(P,1)(x)=F(x)+sum_(j=1)^m(N-g_j)
                       -sum_(j=1)^m K_(g_j)(x_(j-1)),      (5)

    sum_j K_(g_j) >= sum_j B_(g_j) >=0.

This is a deterministic same-input identity. At any intermediate
checkpoint, the paid comparisons plus F(current) minus accumulated
scan allowance can only decrease; its drop is the ACTUAL nonnegative K.
All prefix acquisition and suffix completion fees remain in the equation.
For g=1 itself B=K=0, so repeated final1 passes add their scans exactly.

For two fixed prefixes P,Q compared on the same x, the F(x) baseline
cancels and the full-sort comparison difference is

    C_(P,1)(x)-C_(Q,1)(x)
      =scan(P)-scan(Q)-[K_P(x)-K_Q(x)].            (6)

Both signs remain possible because actual accumulated credits depend
on both the input and the entire ordered word. Selecting a different
gap word based on observed K would be input-adaptive and is not the
fixed-word model in the goal.

## Sharpness and role of records

On an already globally sorted input, B_g=K_g=0 and C_g=N-g; the
scan allowance in(4) is attained exactly. It cannot be removed for a
general comparison statement even when all movement is zero.

The coefficient1 on B in(1)/(4) is also sharp. For N>=3 take reverse
input and g=N-1. There is just one swap, B=N-2, R_g-g=1, R(x)=N,
R(y)=1, so K=B=N-2 and equality holds in(1),(4). Dropping all records
and transferring the move bonus2B directly to comparisons would give
a false stronger bound on this family.

Global record counts need not be monotone under complete passes:
x=(2,3,0,4,1),g=3 gives y=(2,1,0,4,3), R(x)=2,R(y)=3. The proof
explicitly allows this and does not substitute a monotone-record model.

## What remains for the actual final goal

The equality itself has a quadratic initial baseline F(x). It gives no
new asymptotic upper unless one proves enough accumulated credit on
ALL inputs of ONE fixed schedule, with scans also in the target budget.
Similarly a lower needs a common actual source with insufficient credit,
not separately chosen poor states at each pass. Equation(5) therefore
identifies a valid comparison accounting interface; it does not replace
the missing analytic rank/residue occupation bound or derandomize WORD
means. Report15 already framed move optimization by accumulated bonus;
this record bound supplies a safe comparison version of that interface.

For uniform-random original INPUT, linear expectation applies to(5)
with the actual prefix histories. E F(X)=N(N-1)/4+N-H_N, where H_N is
the harmonic number. No assumption of uniform intermediate images is
needed. An average O(NlogN) construction would need credits canceling
all but O(NlogN) of that baseline plus scans. This is an exact condition,
not a proved cancellation or a secondary solution. Both goals ACTIVE.
