# A reflected trimmed rising-core max cone

Independent anchor_61 continuation, 2026-10-11. This strengthens the phase count without changing any preceding registered note. It proves a shoulder-free core recurrence. It does **not** assert that minimal-arm cores control arbitrary extrema plateaus.

Let a weakly cyclically unimodal affine vector have odd reflection `v_(C-a)=-v_a`, with `C` odd. Choose its minimal weak rising arm, starting at the last minimum before the rise and ending at the first maximum. Write the consecutive arm vertices `v_0,...,v_P`. Reflection exchanges its endpoints and its vertices in reverse order; `P` is odd. Use negative-pass phase

\[
w_j=j-(v_j-v_0)/q,\quad E=w_P,
\quad I=[\min w_j,\max w_j],
\quad I_c=[\min_{1\le j\le P-1}w_j,\max_{1\le j\le P-1}w_j].
\]

Assume rising gradients lie in `[0,2q]`, so `|w_(j+1)-w_j|<=1`, and all complementary falling gradients have magnitude at most `q+eta`, where `eta>=0`. Zero-gradient extremum plateaus are allowed in the complementary weak falling path. Its phase steps are in `[1,2+eta/q]`.

For a normalization `Q>=2q`, define the old trimmed-core block deficit

\[
D_c(v;Q)=\max_{1\le i<j\le P-1}
\big[(Q/2)(j-i)-(v_j-v_i)\big]_+.
\]

An empty or singleton core has deficit zero. Let `v'` be the complete negative `q` fold. The claimed recurrence is

\[
D_c(v';q)\le\max\{D_c(v;Q)/2,\ 3q+d\eta/4\}.
\tag{RC1}
\]

## Reflected positive endpoint net

Reflection gives `w_j+w_(P-j)=E`, so both `I` and `I_c` have center `E/2`. Suppose `E>=0`. If the old endpoint phases `0,E` lie inside `I_c`, then `I=I_c`. Otherwise they lie on opposite exterior sides and `I=[0,E]`.

In the latter case the complementary falling path has no phase vertices strictly inside `(0,E)`: its lifts lie in `[E,d]` and `[E-d,0]`. All sorted phase gaps within `[0,E]` are at most one because the old rising unit-step path covers this interval. The two exterior gaps adjacent to `0,E` are at least one. Therefore the new minimal rising arm is contained in this interval; its two shoulder edges remove the old endpoint vertices whenever those endpoint vertices remain at its extremities. Its new trimmed core lies in `I_c`.

In the former case the usual phase-domain argument places the new rising trimmed core in `I=I_c`, after removing the at most two boundary shoulders. Thus in either case the new core is inside `I_c`. For `P=1`, `E>=0` means the old physical rising gradient is at most `q`; the negative pass is inert and the new core is empty.

Apply the forward/backward crossing dichotomy directly to the **old core path** `w_1,...,w_(P-1)`, which has steps of absolute value at most one. Its endpoint net satisfies

\[
E_c=w_{P-1}-w_1=E-2w_1\ge-2,
\tag{RC2}
\]

because `w_1<=1`. For a sorted block inside `I_c`, a forward core passage gives defect at most `A_c/2`, where `A_c` is the maximum forward core excursion. If there is no such passage, the main backward crossing and disjoint prefix/suffix crossings give at least `2s-J_c-3` strict interior core vertices, where `s` is the block's phase span and `J_c` is its intersection length with the reversed core-endpoint interval. By (RC2), `J_c<=2`. Including the two block endpoints therefore gives at least `2s-4` gaps and defect at most two. Hence

\[
D_c(v';q)/q\le\max\{A_c/2,2\}\quad(E\ge0).
\tag{RC3}
\]

The old core cone implies `A_c<=D_c(v;Q)/q`, with no shoulder charge.

## Negative endpoint net: a direct dense reset

Suppose `E<0`. Every phase point in the middle interval `[E,0]` has at least one rising-path crossing. Every phase point in each fringe `I outside [E,0]` has at least two rising-path crossings, because both path endpoints lie on the same side of that fringe and the path reaches its extremum there.

For a block of phase span `s` inside `I`, let `J` be its intersection length with `[E,0]`. Splitting at `E,0` uses at most five unit-step crossing pieces: two in each fringe and one in the middle. Counting strict interior vertices separately gives

\[
N_{rise}\ge2s-J-5.
\]

The two complementary falling lifts cover the block once in the fringes and twice in the middle. Their total covered length is `s+J`, and their internal vertices are disjoint from the rising vertices. Their step cap `2+eta/q` gives

\[
N_{fall}\ge\frac{s+J}{2+\eta/q}-2.
\]

Consequently the number of sorted gaps is at least

\[
n\ge2s-J-6+\frac{s+J}{2+\eta/q}
\ge2s-6-\frac{d\eta}{2q}.
\]

This proves defect at most `3+d eta/(4q)` on every block inside `I`. Removing the at most two boundary shoulders places the new rising trimmed core there. This reset does not depend on the old forward excursion at all. Together with (RC3), it proves (RC1).

## Scope of the same-orbit implication

For the actual anchors, `Q=2m-1` and `q=m-1`, so the normalized inherited branch is `(Q/(2q)) D_c(v;Q)/Q`. The factor is `1+1/(2q)`. Over high bands its product differs from one by `o(1)`. The mesh term appears only in the reset branch.

The existing mirrored opposite-pass core-copy result preserves every block inequality on the **minimal rising trimmed core** throughout the regular positive mesh. Thus (RC1) gives a bounded normalized cone on those cores without adding a shoulder charge each band.

To infer a macroscopic falling-arm length, one must also control extrema plateau lengths, or prove the corresponding transport statement for the reflection-symmetric extended rising complement. Minimal rising/falling lengths need not sum to `d` when extrema plateaus are present. This note leaves that distinction explicit.

`verify_agent_affine_trimmed_rising_max_cone_61.py` checks the core-domain inclusion and recurrence with exact integer arithmetic on generic reflected affine windows, including arbitrary palindromic positive and negative gradient profiles. No finite-data extrapolation or fresh-band source substitution is used in the claim.
