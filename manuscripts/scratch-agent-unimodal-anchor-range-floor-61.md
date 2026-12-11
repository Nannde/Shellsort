# A generic quantitative range floor for a negative anchor

Independent anchor_61 continuation, 2026-10-11. This extends the reflected unimodal-domain note, without changing it. Retree_61 independently audited the counting argument. It is a one-pass range theorem; it does not establish repeated band persistence.

Let X_i=i+v_(i mod d) be an integer affine bijection, with a cyclically unimodal vector v. Let q=-1 modulo d. Assume every positive adjacent v increment is at most 2q, and every negative increment has magnitude at most q. If R=max v-min v and R' is the range after the complete q-pass, then

    R' >= R/2-5q.                                       (U1)

The analogous continuum statement, with no vertex discretization, is R'>=R/2. The additive term is necessary for finite d: small unimodal affine windows can be annihilated exactly by an anchor.

## Geometry and exact counting

Take a lifted positive arm of P edges, and the complementary negative arm of L=d-P edges. Use the negative torus phase T_a=a-v_a/q. On the positive arm its steps lie in [-1,1]. Its image is an interval I of width W<d (or W<=P<d in the weak endpoint case). The positive arm's net phase displacement is P-R/q. A path of P steps of absolute size at most 1 with this net displacement has range at most

    W <= (P+|P-R/q|)/2
       = max(P-R/(2q),R/(2q)).                         (U2)

Indeed, traversing both extrema requires total path length at least twice their separation minus the absolute endpoint displacement. The negative arm's phase increases monotonically with steps in [1,2], spanning H=L+R/q. Outside the circle projection of I, this negative path has exactly one preimage; missing or double-covered arcs between its endpoints lie inside I. Consequently output phase gaps outside I are at least 1, and their total positive excess is a lower bound for R'/q, with the physical output orientation reversed.

Let N be the number of negative-arm phase vertices outside I. The contiguous lifted exterior interval has length d-W. Its first and last missing portions have length at most 2 each, because the negative path steps are at most 2. The internal consecutive-vertex gaps have total excess above 1 at least

    (d-W)-4-N.                                         (U3)

If there are no internal vertices, the exterior length is at most 4, so this bound is nonpositive and remains valid. Distinctness of affine keys excludes coincident phase vertices.

If H<=d, then R/q<=P and N<=L+1. From (U2)--(U3),

    R'/q >= P-W-5 >= R/(2q)-5.

If H>d, the double-covered negative arc J has length J=H-d=R/q-P and lies within I. Its two lifts are endpoint-anchored intervals: one starts at the first negative-arm vertex, and one ends at the last. Since each negative step is at most 2, together they contain at least J vertices. Thus N<=L+1-J. Now R/q>P, and (U2)--(U3) give

    R'/q >= R/q-W-5 >= R/(2q)-5.

This proves (U1). Weak zero-slope arms follow by the same inequalities, or by continuous approximation. The source/output unimodality needed to identify the exterior excess with a single range is supplied by the registered domain lemma.

## Slightly larger old negative cap

If the negative increment bound is q+eta instead, the negative phase steps are at most 2+eta/q. The exterior endpoint omissions are at most twice that step bound, and the endpoint-anchored double-covered mass is at least 2J/(2+eta/q). A conservative perturbed bound is

    R' >= R/2-5q-2eta-d eta/2.                          (U4)

The registered next-band anchor has eta at most the previous positive mesh's endpoint discrepancy, of order q/r_m. For d<=r_m/8, this perturbation remains O(q), so (U1)'s d-scale content survives. No assertion here propagates that floor through the additional regular sweep; the range can change again under those passes.

## Verification and scope

The independent verifier checks the exact canonical-fold output on general normalized affine windows satisfying the hypotheses, including random curved unimodal profiles and broad two-slope profiles. It also records the explicit small annihilation window, which demonstrates why a finite additive term cannot be omitted. This range floor strengthens the earlier exact non-annihilation observation, while remaining insufficient by itself for a full-word cost lower.
