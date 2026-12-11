# Exact endpoint strand labels in a chip-neutral wholeword

2026-10-19. Independent mutable transport continuation. This is a structural
constraint on genuine coupled rank edges, not a fee bound or global result.

Use the established binary count model with chip vector z, sum z=q+1.
A genuine next-rank edge r has z_r>0 and adds one LOW key at residue r.
The upper binary state therefore has chip vector

    z^+ = z-e_r+e_(r+1 mod q).

Run ONE true matching word on both binary states, keeping its real marker
trajectory. If its output lower chip vector is y and the output marker is
at s, its upper output is y^+=y-e_s+e_(s+1). All four states are from
the same actual coupled execution.

Suppose the lower wholeword preserves its chip multiset AND the upper
wholeword preserves its own chip multiset. Write

    a=z_r, b=z_(r+1), c=y_s, d=y_(s+1).

Compare their histogram generating polynomials. The same histogram change
from lower to upper at input/output gives

    -X^a-X^b+X^(a-1)+X^(b+1)
      = -X^c-X^d+X^(c-1)+X^(d+1).                  (NS1)

Here a,c>=1 and b,d>=0. Factor the left side as

    (X-1)(X^b-X^(a-1)).

If a!=b+1, the signed pair of distinct monomials uniquely identifies
b and a-1. Thus NS1 forces

    (c,d)=(a,b).                                    (NS2)

If a=b+1, the histogram change is zero and NS1 forces c=d+1. Hence a
nonzero histogram-derivative rank edge preserves its ordered chip-pair
label through the WHOLE neutral word. Zero-derivative edges can instead
reconnect adjacent height strands. This conclusion uses no per-pass
optimizations, no floating entropy test, and no fresh input choices.

The same conclusion holds at every subword endpoint if both adjacent
binary trajectories are neutral there. For a strictly convex chip sum,
the real doubly-stochastic majorization theorem makes neutrality at the
wholeword endpoints equivalent to neutrality at every intermediate pass.
It is still not a fee estimate: the neutral action may preserve a
nonzero ordered pair while the marker moves physically.

## Actual calibration and the remaining fee obstruction

The established q32,g36 all-rank-neutral example has eight moving rank
markers. The ordered chip pairs of these actions are (1,0),(3,0),(1,2),
and NS2 preserves every nonzero pair exactly. Thus a proposed rule that
only zero-derivative edges can move neutrally is false; NS2 says that the
pair is carried, not that the physical marker is fixed.

The fresh independent driver enumerated all legal rank edges and all
first-band words for q4/6/8. Restricting to wholeword-neutral lower AND
upper trajectories gave160,11664,980800 coupled edges respectively.
Their successful-left fees summed0,0,128. At q8 the nonzero neutral fees
came from pair difference a-b=0. These are finite calibration only.
In particular neutrality of both adjacent trajectories does not imply
zero ordinary fee. No bound on growing-q neutral strand transport follows.

A productive continuation would charge the transport of these conserved
labels through one actual schedule, while allowing strict majorization
loss to alter labels. The old stable-background dissociation theorem pays
one extreme subcase, but NS1--NS2 do not currently control the dynamic
background washes or the nonneutral perturbation. No improved all-N
asymptotic order is claimed.
