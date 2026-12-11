# Strict falling arms give plateau-aware extended core transport

Independent anchor_61 addendum, 2026-10-11. This removes the small central phase-width condition from the preceding conservative extended-domain note. The domain argument was independently audited by retree_61.

Keep the definitions of the minimal falling arm and its extended rising complement. Assume the input's minimal falling arm is strictly falling at **every** edge, rather than merely weakly falling with strict endpoint edges. Extrema plateaus remain allowed and belong to the extended rising complement.

## Positive pass

For a complete positive `q=1 mod d` pass, suppose all old falling gradients lie strictly between `-2q` and zero. Their phase steps `1+gradient/q` have absolute value strictly less than one. The connected polygonal phase path covers its interval `I`, whose width is less than `d`.

Any sorted phase gap with both endpoints in `I` is strictly less than one: a gap of length at least one could not be crossed by any of the old falling path's steps. Therefore every output edge inside `I` is strictly falling. Strictly outside `I`, sorted gaps join consecutive vertices of the old monotone extended rising phase path and are at least one. Those gaps produce copied rising or zero gradients. The two crossing gaps are the only possible extra shoulders.

Thus every edge of the output's minimal falling arm is strictly falling. Output zero-gradient edges occur on its extended rising complement, including possible zero crossing shoulders at the two extrema. Trimming one edge at each end of that extended path removes the possible crossing shoulders. Every remaining extended-core edge joins consecutive vertices of the old extended rising path and copies its physical gradient exactly. Because the old path's endpoints lie in `I`, the retained list is a contiguous sublist of its **trimmed** extended core.

Hence `D_ext(v';Q)<=D_ext(v;Q)` for every retained normalization `Q`. This statement does not require a bound on the old falling core slack or the length of an extrema plateau.

The output is nonconstant: the old falling arm has at least two distinct circular phase vertices by the affine bijection property, and their internal sorted gaps are strictly less than one.

## Negative pass

For a complete negative `q=-1 mod d` pass, suppose old rising gradients are in `[0,2q]`. The old extended rising phase image is an interval `I` of width less than `d`, and all sorted gaps inside `I` are at most one. Strictly outside `I`, the sorted vertices belong to the old strictly monotone falling phase path and its physical negative gradients are copied. Every nonconstant output's minimal falling arm is therefore strictly falling. The two boundary gaps may be strict shoulders or zero extrema plateau edges; extended trim1 removes them and puts the new rising extended core inside `I`.

The reflected core-domain and counting argument consequently gives

\[
D_{ext}(v';q)\le\max\{D_{ext}(v;Q)/2,\ 3q+d\eta/4\},\qquad Q\ge2q,
\]

where `q+eta` caps the old falling magnitude. The positive-endpoint-net branch uses the old extended trimmed core directly; the negative-endpoint-net branch is a dense reset independent of its old deficit.

Strict falling alone does not rule out constant output for arbitrary huge old falling gradients. For example, `d=4,q=3,v=(-9,-3,3,9)` has strictly falling complementary edge `-18` and rising edges `6`; its negative fold is identity. This is outside the actual near-equal falling cap.

For the actual anchor, every old falling magnitude is strictly less than `2q`, and the reflection index is odd. These conditions rule out identity exactly. If the output were identity, the token-shift recurrence would imply `v_a=q t_a` for integers `t_a`. A rising gradient could then be `0,q,2q`. The value `q` is impossible: adjacent negative phase vertices would coincide modulo `d`, equivalently their original numerical `X` residues would coincide because `q=-1 mod d`. Thus rising gradients are `0` or `2q`. Every strictly negative old falling gradient must be `-q`. The falling arm's total drop is `qL`, while the total rise is an even multiple of `q`, forcing `L` even.

Odd reflection exchanges the minimal falling endpoints; its start `a` and end `a+L` obey `2a+L=C mod d`. Since `C` is odd and `d` even, `L` is odd. This contradiction proves nonconstant output. It allows arbitrarily long paired extrema plateaus.

## Actual same-orbit closure and arm floor

The exact reflected source has a strictly falling arm. The regular passes satisfy the strict falling cap via the prior sorted positive gap `p<2q`; negative anchors satisfy the rising cap via retained old negative sortedness and the old falling cap via retained positive sortedness. The previous two paragraphs preserve strict falling and nonconstancy throughout the same actual orbit.

A negative anchor `q=m-1` retains prior negative normalization `Q=2m-1=2q+1`. Hence the normalized cone satisfies

\[
C_{new}\le\max\{(1+1/(2q))C_{old},\ 3+d\eta/(4q)\}.
\]

Regular passes do not increase the retained block deficit. Over high bands `q>=N^epsilon`, the inherited multipliers have product `1+o(1)`. The correct fine mesh has `d eta/q=o(1)` for fixed `d` and increasing `N`. The initial source's extended trimmed rising deficit at its first negative normalization is zero. Therefore the normalized cone is at most four on all sufficiently high bands.

At entry, let `p` be the retained positive sorted gap and `L` the strictly falling arm length. The extended rising core has `d-L-2` edges. Its increment is at most the numerical range `R`, so

\[
R\ge(q/2)(d-L-2)-4q,
\qquad R<pL.
\]

Thus `L>=q(d-10)/(2p+q)`. When `p/q=1+o(1)` and fixed `d>=64`, this gives `L>=d/4` for all sufficiently high bands. All extrema plateau edges are included in the complementary core norm; no unique-extremum checkpoint assertion is used.

The companion broad exact audit passed 25,000 generic reflected affine windows with arbitrary large inherited falling-core slack and deliberately paired extrema plateaus: 25,000 nontrivial positive folds, 25,000 literal contiguous-copy checks, 50,000 strict-falling preservation checks over positive then negative orientations, and 25,000 extended negative cone checks. It is numerical support for the proof's endpoint bookkeeping, not a finite-data extension to infinitely many bands.
