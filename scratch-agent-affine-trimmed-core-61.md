# A nonaccumulating trimmed-core invariant on the actual reflected affine orbit

Independent retree_61 continuation, 2026-10-11. This note proves a local contraction and a band-scale reset for one discrete affine trajectory. It does not prove a lower on its arm length or amplitude; that remaining quantitative step cannot be replaced by a fresh triangle profile.

Let `X_i=i+v_{i mod d}` be an integer affine bijection, `sum v=0`. Assume `v` is weakly cyclically unimodal. Its minimal weak falling arm starts at the last maximum before the descent and ends at the first minimum. Write its consecutive vertices as `v_0,...,v_L`, with `L<d`, falling increments nonpositive, and first/last increments strictly negative. A constant vector has no falling arm and all core quantities below are zero.

If `p=1 mod d` is already sorted, define its whole falling slack and its trimmed core slack by

\[
S(v;p)=pL-(v_0-v_L),\qquad
C(v;p)=\sum_{j=1}^{L-2}(p+v_{j+1}-v_j).
\tag{TC1}
\]

For `L<=2` the core sum is zero. The core removes exactly the first and last arm edges. Sortedness makes every summand nonnegative. At a `p`-sorted checkpoint,

\[
S(v;p)<C(v;p)+2p.
\tag{TC2}
\]

The strict inequality uses the strictly negative endpoint gradients. Thus the two shoulders are a checkpoint quantity, rather than an accumulating charge.

## 1. Exact positive-pass core contraction

Suppose in addition `v_{C_0-a}=-v_a` for an odd reflection index `C_0`, and let `q=1 mod d`, `q<p<2q`, `Delta=p-q`. A complete `q` pass preserves this reflection and weak cyclic unimodality. Then

\[
C(v';q)\le\max\{C(v;p)-\Delta,\ L\Delta\}.
\tag{TC3}
\]

### Phase widths, including the strict improvement

Lift the old falling phase path as `y_j=a_0+j+v_j/q`. Put

\[
u_j=pj+v_j-v_0.
\]

The `p`-sortedness makes `u_j` increasing. The whole endpoint difference is `u_L=S(v;p)`, and

\[
q(y_j-y_0)=u_j-\Delta j.
\tag{TC4}
\]

For `i<j`, its difference lies between `-LDelta` and `S(v;p)-Delta`. The whole interval `I` containing the phase vertices therefore has physical width

\[
q|I|\le\max\{S(v;p)-\Delta,L\Delta\}.
\tag{TC5}
\]

For the trimmed old vertices `y_1,...,y_{L-1}`, the same argument uses their total old slack `C(v;p)`. For every distinct pair `i<j`, the forward difference is at most `C(v;p)-Delta`, because `j-i>=1`; the reverse difference is at most `(L-2)Delta`. Thus their interval `I_c` obeys

\[
q|I_c|\le\max\{C(v;p)-\Delta,(L-2)\Delta\}.
\tag{TC6}
\]

A singleton interval has width zero. The `-Delta` in (TC6), rather than just a nonincrease, is what permits scale reset.

### Why the new shoulders replace old shoulders

The old falling phase steps lie in `(-1,1]` since its falling gradients are greater than `-p>-2q` and at most zero. Hence `|I|<=L<d`, and its circle projection is injective. The complementary rising phase path is monotone with steps at least one. It starts at `y_L` and ends at `y_0+d`. Outside `I` this path has exactly one preimage; its consecutive phase vertices have gaps at least one. Inside `I`, all gaps between the old falling vertices are at most one.

The canonical fold has output gradient `q(g-1)` at each circular sorted phase gap `g`. Its minimal weak falling arm therefore consists of the interval `I`, or a subarc of it, together with at most one extra rising-path vertex at each boundary. Exterior unit-gap plateaus are excluded by the minimal maximum/minimum endpoint convention. Removing the first and last output arm edges removes those possible boundary shoulders. Therefore the new trimmed core lies inside `I`.

We need a sharper statement when `I` is larger than `I_c`. The odd reflection exchanges the two old arm endpoints and reverses the arm's vertices. Consequently

\[
y_j+y_{L-j}=2a_0+L.
\tag{TC7}
\]

Both `I` and `I_c` are centered at that fixed phase midpoint. The two omitted old endpoint phase vertices are either both inside `I_c`, or one lies on each side outside it; a one-sided mixed case is excluded.

If `y_L-y_0<0`, the whole old slack satisfies `S(v;p)=qL-(v_0-v_L)+LDelta<LDelta`. Equation (TC5) gives `q|I|<=LDelta`, and the new-core inclusion already proves (TC3).

Suppose instead `y_L-y_0>=0`. The rising phase path has span at most `d` and no vertices strictly inside the endpoint segment `[y_0,y_L]`. If the old endpoints lie inside `I_c`, then `I=I_c`, and the new-core inclusion and (TC6) prove (TC3). If the endpoints lie outside `I_c`, symmetry gives `I=[y_0,y_L]`. This interval contains only old falling vertices. The exterior rising gaps adjacent to the endpoint vertices are at least one, so no strict falling shoulder extends past them. Trimming the first and last output arm edges then removes these two old endpoint vertices. The remaining core lies inside `I_c`, again proving (TC3).

For `L=1`, if the range is at most `q` the whole input is already `q`-sorted and the pass is inert. Otherwise the whole interval width is at most `Delta` by (TC5); trimming the new shoulders gives the same bound. For an odd reflection the nonconstant arm has odd length, so this handles the only case with no old core vertices. Constant output has core zero.

This proves a replacement of shoulders, with no `+2q` term in the core recurrence.

## 2. The opposite pass copies a contiguous central core

Let now `q=-1 mod d`, and suppose every old rising gradient is at most `2q`. The old vector need only be weakly cyclically unimodal; reflection is unnecessary for this copying statement. In negative-pass phase coordinates `theta_a=a-v_a/q`, the old rising path has steps in `[-1,1]` and lies in an interval `I` of width less than `d`. The old falling path is monotone with phase steps at least one. Outside `I` its phase vertices form exactly one contiguous central subpath.

Sorted gaps inside `I` are at most one and therefore produce nonnegative physical output gradients. Strict falling output gradients occur outside this arc or in its two boundary gaps. The minimal output falling arm has at most one boundary shoulder at each end. Remove its first and last edges. Every remaining edge joins consecutive vertices of the old monotone falling phase subpath. Its physical gradient is copied exactly:

\[
q(1-(\theta_{a+1}-\theta_a))=v_{a+1}-v_a.
\tag{TC8}
\]

Both endpoints of the old falling path belong to `I`, so these copied interior edges are a contiguous sublist of the **old trimmed falling core**. Exterior zero-gradient plateaus cause no difficulty: the minimal endpoint convention excludes end plateaus, while interior plateaus are copied with their zero gradient.

Thus, if the retained positive gap `p` is sorted,

\[
C(v';p)\le C(v;p).
\tag{TC9}
\]

Each retained old-core term is nonnegative, so deleting a sublist cannot increase its sum. The normalization here remains the same old positive gap `p`; it is not replaced by the negative gap `q`.

The mirrored statement says that a positive pass copies its trimmed **rising** gradient core from a contiguous central sublist of the old rising core, whenever the old falling gradients have magnitude at most `2q`. This is useful for carrying cumulative block-slope inequalities through a regular positive mesh; it does not impose a pointwise slope floor.

For a mandatory negative anchor `q=m-1`, the retained old negative anchor `2m-1` and integer strictness give rising gradients at most `2m-2=2q`, exactly the hypothesis of (TC9). All other prescribed divisibility anchors are inert.

## 3. The core cap resets with the current band

Within one positive mesh let `Delta_j=p_{j-1}-q_j`, `p_j=q_j`, and `delta=max Delta_j`. Equation (TC3) gives

\[
C_j\le\max\{C_{j-1}-\Delta_j,d\delta\},\qquad
C_{\rm end}\le\max\{C_{\rm entry}-\sum_j\Delta_j,d\delta\}.
\tag{TC10}
\]

The second inequality follows by induction: once the constant cap branch is used, the state never exceeds that cap; otherwise every decrement is subtracted.

Across the mandatory negative anchor, (TC9) carries the previous band's ending cap into the next band's entering core, with the retained previous positive normalization. Thus if

\[
d\delta_{\rm previous}\le\sum_{j\text{ in current band}}\Delta_j+d\delta_{\rm current},
\tag{TC11}
\]

the next ending core is bounded by `d delta_current`. In a sufficiently fine dyadic mesh the total gap descent is comparable with half the band scale, while `d delta_previous` is of order `band_scale*d/r_previous`; hence (TC11) holds once `r_previous/d` exceeds a suitable fixed constant. This is an explicit scale-reset condition, rather than an assumption that an absolute old cap automatically scales with later gaps.

At a current positive checkpoint, (TC2) then gives

\[
S(v;q)<2q+C(v;q).
\tag{TC12}
\]

In particular a current-band core cap gives the observed form `2q+d delta` for whole falling slack. The two shoulders are measured anew at that checkpoint and are not summed over the trajectory.

These results do not supply an arm-length floor. A short arm may have small trimmed slack while carrying little range. The remaining candidate bridge is a cumulative rising block-slope inequality that survives negative folds and combines with the falling core cap to force macroscopic arm lengths. That statement is not assumed here.

## Independent verification

`verify_agent_affine_trimmed_core_61.py` passed 7,975 generic nontriangular reflected-window positive contractions and 5,578 opposite-pass contiguous-core copying checks. It additionally followed four faithful correct-anchor trajectories: `d=16,k=128` and `d=32,k=256`, each with midpoint and alternating endpoint meshes, exact registered phase cardinalities, all negative anchors, and unchanged state between bands. In total it checked 552 bands, 177,468 positive passes, and 548 successive-band resets. Its audit is `scratch-agent-affine-trimmed-core-audit-61.json`, seed `202610118`.

The maximum whole falling slack divided by `q` was between `2.02386` and `2.05175` across these trajectories, consistent with the replacement bound rather than an accumulated shoulder sum. As a separate diagnostic it checked every rising-arm block immediately after each negative anchor, including shoulders, for the deficit `(q/2)(j-i)-(v_j-v_i)`. Its largest normalized deficit was `0.603121`; a universal bound on that deficit is not proved by this note.
