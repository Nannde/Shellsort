# Plateau-aware extended rising-core transport

Independent anchor_61 continuation, 2026-10-11. This note records the endpoint-domain bridge for the reflected max cone. It uses small phase-core width, not uniqueness of numerical extrema.

For a nonconstant weakly unimodal vector, take the minimal weak falling arm from the last maximum before the descent to the first minimum. Its complementary **extended rising path** starts at that first minimum, follows all minimum plateau edges, then the strict rise, then all maximum plateau edges, and ends at the last maximum. If the falling length is `L`, this extended path has length `P=d-L`, regardless of extrema plateau lengths.

Odd reflection exchanges the two extended rising endpoints and reverses the path. Thus it is a reflection-symmetric weak rising path. Its trimmed core removes the first and last path edges, including a plateau edge when one is present. Define its block deficit `D_ext(v;Q)` at slope `Q/2` exactly as for the minimal rising core, but on this extended core.

## 1. Positive regular pass copies the extended core

Let the input be positive `p` sorted, `q=1 mod d`, `q<p<2q`. Along the old minimal falling arm use phases `y_j=j+v_j/q` and intervals `I` for all its phase vertices and `I_c` for the trimmed vertices. Suppose

\[
|I_c|<1.
\tag{EC1}
\]

For an arm of length one, take its two endpoint phases directly; when their span is less than one the same argument has no central core. The actual fine-mesh regime supplies this separate small-arm bound from `p-q<q` and strict `p` stability.

Reflection gives concentric `I,I_c`. The old two endpoint phase vertices either lie inside `I_c`, so `I=I_c`, or are the only two exterior vertices, one at each side. Each exterior endpoint is within phase distance at most one of `I_c`, because its adjacent old falling vertex lies in `I_c` and old falling phase steps have absolute value at most one.

Every circular sorted gap inside `I` is at most one: the old falling unit-step path covers `I`. Every gap strictly outside `I` joins consecutive vertices of the old monotone extended rising phase path and is at least one. The two crossing gaps at the boundary of `I` are the only possible additional shoulders.

Because `I_c` has width less than one, a unit sorted gap inside `I` cannot have both endpoints inside `I_c`. A unit gap at a boundary of the output falling arm can occur only in one of the two exterior strips, each of width at most one. Hence there is at most one such interior unit gap at either side. These unit gaps are zero-gradient extrema plateau edges of the output. Trimming one edge at each end of the **extended** output rising path removes those potential new zero shoulders, just as it removes a nonzero crossing shoulder when no plateau intervenes.

Every remaining extended rising core edge lies outside `I` and joins consecutive vertices of the old extended rising path. Its physical gradient is copied exactly. The copied edges form a contiguous sublist: `I` is a single interval and the old extended rising phase path is monotone. The old extended rising endpoints lie in `I`; any crossing edge involving an old endpoint is a removed boundary shoulder. Thus the retained sublist lies in the old **trimmed extended** rising core.

Consequently, for every retained normalization `Q`,

\[
D_{ext}(v';Q)\le D_{ext}(v;Q).
\tag{EC2}
\]

The small-width condition follows in the actual band from the trimmed falling-core recurrence: `q|I_c|<=max(C_old-(p-q),(L-2)(p-q))`. The current-scale cap and sufficiently fine mesh make the right side less than `q`. No pass-count error is added in (EC2).

## 2. Negative anchor uses the same extended block norm

For the negative anchor, let every gradient on the old minimal falling path be strictly negative. This strictness follows from a falling trimmed slack below its retained positive normalization: a zero interior falling edge alone would contribute one full normalization to that slack, while the minimal arm endpoints are strictly negative by definition.

Apply negative phase coordinates to the old extended rising path. Its phase interval `I` has width less than `d` under the old positive-gradient cap `2q`. The complementary old falling phase path is now strictly monotone with every gap greater than one. Thus output plateau edges strictly outside `I` do not occur; there is at most one crossing shoulder at either boundary. Removing the two end edges of the extended new rising path puts its entire core inside `I`.

If its endpoint net `E>=0`, the reflected endpoint argument from the trimmed rising-cone note puts that entire new extended core inside the old extended-core interval `I_c`. The endpoint-positive count applies to the old extended-core path itself, whose endpoint phase net is at least `-2`. If `E<0`, the universal dense reset applies directly inside `I`. The same proof therefore yields

\[
D_{ext}(v';q)\le
\max\{D_{ext}(v;Q)/2,\ 3q+d\eta/4\},\qquad Q\ge2q,
\tag{EC3}
\]

where the retained old falling cap is `q+eta`. Plateau length never enters this bound.

## 3. Consequence of a bounded normalized extended cone

At a band-entry checkpoint with current negative normalization `q` and retained positive sorted gap `p`, suppose `D_ext(v;q)<=Cq`. The extended rising core has `d-L-2` edges, and its increment is at most the full numerical range `R`. Thus

\[
R\ge(q/2)(d-L-2)-Cq.
\]

Positive sortedness gives `R<pL`. Therefore

\[
L\ge\frac{q}{2p+q}(d-2-2C).
\tag{EC4}
\]

In the actual dyadic regime `p/q=1+o(1)`. A fixed normalized cone constant therefore gives `L>=d/3-O(C)`, and in particular a `d/4` floor for sufficiently large fixed `d` and sufficiently fine mesh. This is the entry falling-arm gate; the parent transport argument must still supply its energy/cost consequence and finite protected-region coupling.

The companion exact verifier uses reflected generic windows with deliberately long equal maximum/minimum plateaus, arbitrary palindromic rising slopes, nearly uniform falling slopes, and reflection-preserving residue permutations. It checks literal contiguous-sublist copying of extended core gradients under a positive pass, followed by the negative-anchor cone on that same retained vector. Its 20,000 windows all had nontrivial positive folds, 15,289 had input extrema plateaus, and all 20,000 subsequent same-vector negative folds passed the max cone. This finite audit supports endpoint bookkeeping; it does not establish the domain statement by extrapolation.
