# The actual strong-entry clipping dynamics and its rank-path cost

2026-10-19. Independent continuation of the long-gap TG construction.
This records the exact dynamics being used to seek a common-history
fee. It is not an asymptotic upper bound. No frozen registration or
previous verifier is changed.

Let one ordinary input hold q and q+1. For a numerical threshold tau,
write z_r(tau) for the number of low keys in the physical residue chain
r modulo q, 0<=r<q. These low keys occupy exactly the first z_r sites.
All thresholds here belong to the SAME ordinary input. Consecutive
thresholds increase exactly one coordinate by one. After every actual
complete pass these statements continue to hold.

Put a_r=z_r+r/q. The q+1 order gives, with the cyclic lifted convention,

    z_(r+1)<=z_r+1 (r<q-1),   z_0<=z_(q-1)+2.

Thus every cyclic forward increment of a is at most 1+1/q, and
TV_cyclic(a)<=2(q+1). This is a constraint on each state of one common
rank path, rather than separately selectable threshold profiles.

## Literal complete-pass update

Suppose the current ordinary array holds BOTH 2g and 3g. Consequently
its complete g-pass consists of the disjoint inverted g-pairs already
present at entry. Write g=qt+s, 0<=s<q, u=(r+s) mod q,
v=(r-s) mod q, and c_w=1_(w+s>=q). Define

    A_r=z_u-t-c_r,       B_r=z_v+t+c_v.

The 2g order implies A_r<=B_r. An incoming low key occurs at chain
height k precisely when z_r<=k<A_r; an outgoing low key occurs precisely
when B_r<=k<z_r. The intervals are disjoint. Hence the actual complete
pass has the simultaneous update

    z'_r = min(B_r,max(A_r,z_r)),
    a'_r = min(a_v+g/q,max(a_u-g/q,a_r)).             (SC1)

No finite-boundary correction is needed: an incoming index k>=0 has
its endpoint k+t+c_r<z_u inside the finite u-chain. Outgoing indices
are checked in the same way. Values of A or B outside the finite
chain-height range do not change the clamped result.

The 3g hypothesis must not be dropped when SC1 represents a COMPLETE
pass. With only 2g held, a binary g-chain 1010 is permitted; its first
disjoint swaps create a further inversion. SC1 then represents just
that initial parallel round. The compiled TG word supplies both true
parents at every executed pass.

## The correct ordinary move price

The binary exact-g inversion count is

    J_g(tau)=sum_r (z_u(tau)-z_r(tau)-t-c_r)_+.       (SC2)

For one actual ordinary matching pass, every inverted physical pair
with key values B<A contributes the threshold interval [B,A) to J_g.
Distinct pairs have distinct endpoints, because the physical success
graph is a matching. Therefore there can be no cancellation of interval
endpoints in the discrete derivative, and

    TV_tau J_g = 2 W_g.                             (SC3)

Equivalently, write e(tau) for the unique coordinate increased by the
rank path from tau to tau+1. SC1 changes that label for exactly the two
keys in each actual exchange. Thus

    #{tau:e_before(tau)!=e_after(tau)}=2 W_g.        (SC4)

This counts actual ordinary exchanges without numerical-span
multiplicity. In contrast, sum_tau J_g(tau) is the rank-span sum of
the same exchanges and cannot be substituted for W_g.

For each fixed g and tau, the exact-lag hinge theorem makes J_g(tau)
nonincreasing over all other complete passes. That does not make its
threshold total variation nonincreasing. The latter can increase by
fragmentation. The half-excess result in
`scratch-route-global-construction-oct19-half-excess-regeneration.md`
is an actual same-lag bound on that regeneration, but its unweighted
initial span inventory is not yet a sufficiently small common budget.

The outstanding positive obligation is to pay the total label changes
in SC4 along the SINGLE q+1-stable rank path under the entire long-gap
TG clipping word. A bound O(N log q) for the partial target conductor
q^a, a<sqrt(2), would already improve the paid-compression exponent.
Neither the cyclic BV estimate nor pointwise J monotonicity proves
this bound. Research continues on the common clipping history.

## Conserved queues on the same ordinary rank path

Define the integer slacks

    d_r=z_r+1-z_(r+1)                 (r<q-1),
    d_(q-1)=z_(q-1)+2-z_0.

They are nonnegative and sum to q+1. Adding the next rank in physical
residue r subtracts one from d_(r-1) and adds one to d_r, cyclically.
Thus the SAME ordinary rank path is exactly a path of N legal one-chip
clockwise hops of q+1 chips on q sites. For the s-site cyclic arc
starting at r, let D(r,s) be its chip mass. The wrap term cancels:

    J_g(tau)=sum_r (s-t-D(r,s))_+.                  (SC5)

In particular a long g>=qL only responds to a mass deficit exceeding
L relative to unit density. Mass is not replenished independently at
different thresholds or bands.

The chips can also retain their actual identity. Chip c, 0<=c<=q,
represents the physical (q+1)-chain c,c+q+1,... . Its next unfilled
physical site i has queue position (i-1) mod q. Within a queue the q
order permits only the least unfilled physical i to be served. Serving
it moves that chip to the next queue, with its next physical site
increased by q+1. At entry these q+1 next sites are 0,...,q; hence
there are two chips at queue q-1 and one at each other queue. This
explains both the exceptional constant 2 and the invariant total q+1.

An actual exchange at i and i+g consequently changes BOTH the queue
site label modulo q and the chip-chain label modulo q+1 of its two
numeric rank events. Keeping only an independent scalar z-profile
for each threshold discards precisely these event identities.

One tempting bounded path functional is

    E(path)=sum_rank log(d_departure),
    0<=E(path)<=N log(q+1).

It is NOT a direct monotone fee. The fresh diagnostic
`scratch-route-global-construction-oct19-chip-path-entropy.py` uses
literal strong-entry ordinary inputs and actual compiled matching
passes; E can increase or decrease, and a nonzero move pass can have
zero change. The available capacity alone is therefore insufficient.
The current task is to retain the ordered chip service history or
another genuine production/refund, rather than assume this logarithm
pays exchanges.
