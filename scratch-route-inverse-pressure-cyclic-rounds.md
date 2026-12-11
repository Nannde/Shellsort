# Complete Gray biclique as cyclic perfect-matching rounds

2026-10-18. Exact simplification for the full balanced numeric biclique;
partial windows still have their actual boundary restrictions. No fee
bound beyond the explicit complete-inversion case is asserted.

Let m be a power of two. The usual complete ordinary diagonal schedule
uses d=0,...,2m-1 in reflected bit-reversed Gray order and contains

    (L_i,R_j) when j-i=d-(m-1),  0<=i,j<m.

In this Gray order d and d+m are adjacent for each residue d modulo m.
Their two ordinary diagonals have disjoint endpoints and together are
exactly ONE perfect cyclic matching

    L_i <-> R_(i+c mod m),  c=d-(m-1) mod m.

The possible empty extreme diagonal contributes nothing. Merging each
such adjacent pair therefore preserves the entire true numeric output
and the successful exchange count, because all its gates commute.
The order of these m cyclic shifts is the reflected bit-reversed Gray
order modulo a fixed translation of the shift labels. Reversal and
another centered offset retain the same identity with their exact
translated/reversed shift sequence.

Thus full K_Gray is an ordinary min/max process on the cyclic Latin
one-factorization of K_(m,m), with m complete matching rounds. This
is a stronger exact schedule description than arbitrary partial
diagonal priorities. It is not licensed for an arbitrary incomplete
primary window without retaining the omitted physical gates.

If initially EVERY source key is above EVERY sink key, the FIRST
cyclic perfect matching exchanges every pair. All sources then carry
original sink keys and all sinks original source keys. Every remaining
comparator is ordered. Hence the total is exactly m successes for
every within-side numerical ordering. A quadratic initial Ferrers area
therefore need not be an expensive input; gross initial edge count is
not the right complexity measure.

## Exact binary surplus coupling across the parity recursion

For one binary threshold, write s_0,s_1 for HIGH sources in the two
physical parity components and t_0,t_1 for LOW sinks in those components,
after translating sink indices to make the first shift even. The first
half of the Gray rounds contains all even shifts. It completes an
entire child biclique in each parity component, matching precisely

    min(s_0,t_0), min(s_1,t_1).

Each component has only one residual polarity, with signed surplus
s_i-t_i. The odd-shift half can consequently match only the two
opposite residual components, in at most one orientation. Its true
available populations are bounded by these actual surpluses, rather
than arbitrary new child inputs.

For an adjacent ordinary rank cover, the two coupled binary histories
change one initial population by one. After the first half, their
markers and residual sets come from those SAME completed child
histories. A marker can pay in an earlier child and again in the final
cross child, but the latter receives the genuine surplus populations.
This exposes a concrete count/interleaving tradeoff for the continued
tree-Hook access argument. Choosing worst backgrounds independently
for all three recursive children erases it and yields only 3T.

The missing positive step is an actual shared rank/tree capacity bound
on these surviving population arrangements across the whole recursion.
Counts alone do not specify the physical residual sets or marker
trajectory. They are not used here as a replacement for the original
ordinary input, nor as an already paid uniform access bound.
