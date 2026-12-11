# Exact closed periodic cost and span formula for an actual gap pass

Independent retree_61 note, 2026-10-11. The formula was proposed by the parent and independently checked here. It computes the actual inversion cost of one complete periodic pass, rather than a maximum over fresh inputs. No registered note or verifier is edited.

Let `X_i=i+v_{i mod d}` be a bijection of the integers, `sum v=0`, and let `q>0`, `s=q mod d`. Invertibility of `s mod d` is **not** needed. A physical `q`-chain inversion starting at residue `a` and ending `k` chain positions later has positive numerical span

\[
v_a-v_{(a+ks)\bmod d}-kq>0.
\tag{AC1}
\]

Count inversions up to simultaneous translation of both physical positions by `d`, by choosing the lower physical position's residue `a` in `[0,d)`. This gives the exact periodic cost `L` and total positive numerical inversion span `S` in the existing affine energy ledger.

## Closed count

Put `P=dq`. For each `a=0,...,d-1` and `r=1,...,d-1`, set

\[
b=(a+rs)\bmod d,\qquad
A_{a,r}=v_a-v_b-rq,\qquad
J_{a,r}=\max\{0,\lceil A_{a,r}/P\rceil\}.
\tag{AC2}
\]

Then

\[
L=\sum_{a,r}J_{a,r},\qquad
S=\sum_{a,r}\left[J_{a,r}A_{a,r}
                  -P\frac{J_{a,r}(J_{a,r}-1)}2\right].
\tag{AC3}
\]

**Proof.** Partition every `k>=1` in (AC1) as `k=r+d ell`, `1<=r<d`, `ell>=0`, or as a positive multiple of `d`. The latter cannot invert: its endpoint has the same residue and the span is negative. In the former class the endpoint residue is always `b`, and the span is exactly `A_{a,r}-P ell`. The nonnegative integers satisfying `ell<A_{a,r}/P` are precisely `0,...,J_{a,r}-1`. This explains the ceiling, including the strict boundary when `A` is a multiple of `P`. Summing their arithmetic progression gives (AC3).

This takes `O(d^2)` arithmetic operations, independent of the size of `max|v|/q`. Integer bit complexity still depends on the input magnitudes. For integer windows Python may implement the ceiling exactly as `-((-A)//P)`; floating point division must not decide strict endpoints.

## Exact numerical output from the same closed counts

Accumulate

\[
U_a=\sum_rJ_{a,r},\qquad
D_b=\sum_{a,r:(a+rs)\bmod d=b}J_{a,r},\qquad
t_a=U_a-D_a.
\tag{AC4}
\]

Each inversion moves its smaller later token one chain position left and its larger earlier token one position right in the endpoint rank calculation. Thus the original token at residue `a` moves `qt_a` physical positions, giving

\[
a'=(a+st_a)\bmod d,\qquad v'_{a'}=v_a-qt_a.
\tag{AC5}
\]

The residue destination map is a permutation because actual sorting commutes with translation by `d` and is a bijection of tokens. This is the same exact inversion-rank recurrence as the existing verifier, with its previously unbounded `k` loop replaced by residue-class counts. It retains the exact actual energy identity

\[
E(v)-E(v')=2qS.
\tag{AC6}
\]

One proof of (AC6) is the existing periodic adjacent-exchange argument: an inverted adjacent `q` edge and all its translates decrease squared error by twice `q` times its key span; all other pair inversions retain their numerical key spans, and the exchanged inversion disappears. Summing over the complete pass gives (AC6). When `s=0`, every `q` comparison is increasing by `q`, so the pass is inert and (AC2)--(AC6) give `L=S=0`, `v'=v`.

## Canonical folding for noncoprime gaps

The `O(d log d)` canonical fold in the separate affine-alcove note extends to noncoprime `s`. Let `g=gcd(s,d)`, `T=d/g`, and partition the residue graph into its `g` cycles. For each cycle order `a_j=a_0+js mod d`, `0<=j<T`, put

\[
y_j=v_{a_j}+qj,\qquad P_c=Tq.
\]

The cycle's sum of `v` is conserved, although it need not be zero. Periodic `q` exchanges are ordinary adjacent swaps of these `y` coordinates, with wrap translations by `P_c`. Their residues are distinct, by the same numerical-key collision argument. Sorting their residues and selecting the unique increasing lift of width less than `P_c` and the conserved sum gives the cycle's output. Apply the rotation/lift formula (AF3) with `d` replaced by `T` and sum `sum y`, then set `v'_{a_j}=z_j-qj`.

For `s=0`, each cycle is a singleton and this immediately gives the inert pass. This extension allows all mandatory anchors to be computed by one exact folding routine; it does not omit negative or divisible anchors.

## Verification and limits

The independent verifier `verify_agent_affine_closed_cost_61.py` passed 384 checks of (AC2)--(AC6) against the original explicit `k`-loop recurrence on arbitrary normalized affine windows, including 208 noncoprime passes and 79 divisible passes. It additionally compared both exact output formulas in 30 cases with integer translation coefficients as large as `10^60`, where the explicit `k` loop would be impractical, and checked 6,503 strict ceiling boundaries separately. Its audit is `scratch-agent-affine-closed-cost-audit-61.json`, with seed `202610116`.

These formulas accelerate exact correct-anchor trajectories. They do not prove persistence, supply a long-word lower, or justify substituting a regular-only orbit for the prescribed word.
