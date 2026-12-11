# Collision certificate for a q-pass and the mandatory -1 anchor

A q=1 mod d periodic pass has the exact output form

    v'_(a+t_a mod d) = v_a - q t_a.

Therefore the multiset of residues {v'_r mod q} is exactly the multiset
{v_a mod q}; the destination map is a permutation. This gives a safe
post-energy floor. Choose centered representatives rho(u) in [-q/2,q/2]
of the residue multiset U, and let s=sum rho(u). Since sum v'=0, s is a
multiple of q. For any real lift with these residues and mean zero,

    sum_r (v'_r)^2 >= sum_u rho(u)^2 - s^2/d.

The bound is the continuous mean-correction relaxation; integer lifts can only
increase it. Thus a residue multiset with centered spread Omega(q^2 d^3)
forces comparable Epost regardless of the q-pass routing.

This invariant cannot be applied across a new band without handling the
mandatory anchor m-1. That pass has residue -1 mod d and may change the
multiset modulo the next q. A valid transition dichotomy is:

1. the anchor leaves enough centered modulo-q spread, so the collision floor
   applies at the following q-pass; or
2. the anchor changes the residue multiset enough to lower the floor, and its
   own actual movement/rank-span energy must be charged.

No claim is made here that case 2 has already been bounded. In particular, a
regular-only coset persistence experiment that omits the -1 anchor cannot serve
as a whole-word multiband lower.
