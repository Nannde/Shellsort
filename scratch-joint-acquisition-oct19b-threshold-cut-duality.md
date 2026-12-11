# Exact threshold-grid coefficients and optimality cone

2026-10-19. Auxiliary formulation for the unresolved whole-color drift of the variational harmonic threshold field. This is not a drift theorem or an asymptotic Shellsort bound. No frozen file is changed.

Let H_0=0, H_n=sum_(a=1)^n 1/a. At column i the field cost is C+H_d-H_m on an HL or LR error, and zero on a correct column. Eligibility and visible counts are exactly as in scratch-joint-acquisition-oct19b-balanced-threshold-initial-bank.md. Its minimum over nondecreasing fields is at most (C+3)q: H_d-H_m <= log((d+1)/(m+1))+1, and the balanced field pays at most 2q for the logarithms and at most q for the added 1's.

The direct harmonic timeline argument added to that balanced-field note improves this valid loose bound to (C+2)q: it pays H_d-H_m directly, without the added one per erroneous column.

Let a numeric atom mean one distinct key, crossed by increasing a threshold from immediately below the key to immediately above it. Write Delta_(i,v) for the resulting local cost change at column i.

* At v=R_j,

      Delta_(i,R_j) = C*1_(i=j)
                      - 1_(i<=j and L_i>R_j)/(m_i+1).

  In the second term the threshold is still below L_i and m_i is the old HL visible count. At its own R_i, immediately creating an LR error has d=m and therefore costs exactly C.

* At v=L_j,

      Delta_(i,L_j) = -C*1_(i=j)
                      + 1_(i>=j and R_i<L_j)/m_i.

  In the second term the threshold is above R_i and m_i is the old LR visible count, including L_j, so m_i>=1. At its own L_i the HL fee before crossing has d=m and disappears with cost change -C.

These identities retain remote-endpoint visibility. They do not replace it by the endpoint's status at its own physical column. The numerators d are fixed when the threshold moves and cancel from these differences.

Encode a field by z_(i,v)=1 if its threshold lies above atom v. Its constraints are z_(i,v)<=z_(i+1,v) and z_(i,v_next)<=z_(i,v). Therefore minimizing the exact field is a minimum-weight order ideal, equivalently an s-t cut in the q by 2q grid, with objective constant+sum Delta_(i,v) z_(i,v). The full grid is necessary: a change at remote R_j or L_j can alter the fee while leaving all own-column endpoint classifications fixed.

An entry-minimizing field satisfies every feasible path-rerouting inequality: the total Delta weight of a region added to its ideal is nonnegative; the total weight of a region removed from it is nonpositive. Standard cut-flow duality packages these inequalities as a nonnegative flow on the constraint arcs, whose divergence equals the unsaturated vertex weights. Establishing whole-color drift would require expressing the actual averaged generator remainder as such a nonnegative combination (plus an explicitly favorable term). No such identity is proved here.

**Scope correction after fresh search.** The minimizing field must be recomputed after an actual color. A frozen entry-minimizer can have negative total harmonic change (a fresh q=32 search found such a state), so entry-cut optimality alone cannot certify generator drift. Any future cut-flow argument must construct a post-color feasible path before using nonnegative rerouting inequalities. The isolated-edge HG2 identity in scratch-root-oct19-harmonic-field-generator.md remains exact, but its signed remote terms and batch corrections are not a free rebate.

For reference, under one real successful comparison (i,j), swapping L_i=A>R_j=B, the balanced construction has an exact pool response:

    k<=i:    S_k replaces B by A,
    i<k<=j:  S_k contains both values and is unchanged as a multiset,
    k>j:     S_k replaces A by B.

Its chosen order statistic consequently moves upward on the first tail, is fixed in the middle, and moves downward on the last tail. This is an exact response, not a sign theorem for the total fee. Disjoint matching gates can still interact through remote harmonic denominators; their mixed second differences are not assumed nonnegative.
