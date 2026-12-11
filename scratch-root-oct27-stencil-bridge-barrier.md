# The balanced stencil still has a first-small-gap bridge barrier

2026-10-27. Solo, unregistered, not Lean verified. This is a quantifier
boundary for the parent connector, not a lower bound for all schedules.

Let S be the positive additive semigroup of all already acquired gaps and
assume every positive element of S is at least H. Any stencil for a new
g<H requires a positive retained gap g-a with 0<g-a<g, impossible under
this assumption. The same applies to any positive stencil whose support
contains a strictly smaller gap.

For explicit 2g/3g support, g<H/2 puts 2g below H; both parents are below
H only if g<H/3. This says that a large jump cannot have its parents
certified in that unchanged semigroup. It does NOT forbid repeated
factor-two crossings by an actual matching DAG. For example DenseTail(H)
already supplies the parents of g=ceil(H/2), which is below H for H>=2.
The paid compiler in scratch-root-oct27-dense-tail-bridge-recovery.md
crosses an arbitrary ratio by executing parents rather than assuming them.

The exact conclusion needed for the present construction is the stencil
part: the balanced connector optimizes support after a bridge, but does not
make the first below-minimum gap free. A global O(N log N) proof therefore
needs a bridge pass with a uniform actual bound, a joint rank-residue
potential paying all bridges, or an architecture whose earlier support
already contains the smaller gap.
