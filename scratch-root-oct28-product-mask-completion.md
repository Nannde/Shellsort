# Arbitrary omissions from a coprime product alphabet: paid completion

2026-10-28. This is a corollary of the existing pointwise refinement
MR1 and the coprime frontier theorem GF/FR. For (A,B)=(2,3), its
conclusion was ALREADY proved in AW10--11 and MR section 5 on October 19.
Recent notes describing arbitrary Pratt masks as an open escape were
incorrect. The extension here allows other coprime bases, including
growing bases, and explicitly transfers the new frontier fee to submasks.

Dependencies:
- scratch-root-oct19-all-word-matching-move-reduction.md, MR1 and section 5;
- scratch-joint-history-oct19-apery-wholeword-obstruction.md, AW10--11;
- scratch-root-oct28-ferrers-frontier.md, FR1--2;
- scratch-root-oct28-coarse-grid-exact-ray.md, CG4.

## AC1. Completion is pointwise cheaper for successful moves

Fix N and coprime integers A,B>=2. Let w be ANY fixed universally sorting
word using only gaps from G_N={A^a B^b<N}. It must contain 1: the
identity with the first two entries reversed is fixed by every g>=2.

Trim w after its first 1. At the state immediately before that 1,
insert every missing member of G_N in a fixed order, then execute 1.
Every success is an inverted transposition and lowers ordinary inversions
by at least one. Since final 1 eliminates all residual inversions,

    W(inserted gaps followed by 1, x) <= Inv(x) = W(1,x).

All earlier states are identical. Thus the saturated word s satisfies

    W_s(x)<=W_w(x) for EVERY ordinary original x.       (AC1)

This is the existing MR refinement argument. It does NOT claim that
adding a gap at an arbitrary checkpoint is cheap for a fixed suffix.

## AC2. Obtain a full parent-respecting word without leaving the alphabet

Replace each saturated request g by the deterministic recursion

    acquire(g):
        if g>=N or g was executed: return
        acquire(Ag)
        acquire(Bg)
        execute g; mark g executed

The new requests remain in G_N, recursion terminates, and saturation
ensures each member of G_N eventually executes once. Both parents of
each gap are already held when nonvacuous.

During acquire(g), all executed requests are multiples of g. They
preserve every g-runner's key set. Every successful swap lowers that
runner's ordinary inversion count by at least one, and the final g
sort produces exactly the original g-output. A previously executed g
is inert, by preservation. Therefore, at every original request
boundary, the compiled and saturated states coincide, with

    W_compiled(x)<=W_s(x)<=W_w(x) for EVERY x.          (AC2)

The compiled order can depend on w but not x. The full-grid frontier
lower holds for every such parent-respecting order on ONE same original,
which is essential to the next deduction.

## AC3. Transfer the rectangle lower to every mask

Choose m,K>=1 with 10 A^m B^K<=N. Put R=A^m, P=B^K, Q=mK.
Use the origin-rectangle frontier source, restricted to N sites and
ranked once. Outside-rectangle product gaps are multiples of R or P,
so all are permanently inert on this original.

Each rectangle pass in the compiled word pays period fee
M=A^(m-1) ell(A,B), not merely ell(A,B). With the finite boundary
loss from FR2, the correct normalization is

    W_compiled(x)>=N/(2R) * Q * M
                 =N Q ell(A,B)/(2A)
                 >=N Q (B-1)floor(A^2/4)/(4A).        (AC3)

In particular, the N Q ell/(2R) formula in the earlier augmentation
and extraction summaries omitted the factor A^(m-1); AC3 corrects it.
Applying AC2 to this SAME original proves AC3 for w itself, regardless
of omissions, order, repeats or pass count.

No comparisons or scans of the auxiliary completed word are transferred
backwards. Only W is pointwise cheaper. Since C_w>=W_w and
TOTAL_w>=W_w on the actual original word, the lower also applies to
those original costs.

## AC4. Uniform family order when log(AB)=o(log N)

Write h=log N, alpha=log A, beta=log B, and assume alpha+beta=o(h).
Choose m=floor(log(N/10)/(2alpha)) and
K=floor(log(N/10)/(2beta)). Then mK=Theta(h^2/(alpha beta)),
uniformly once the two floors' arguments are at least two.
For all integers A,B>=2,

    (B-1)floor(A^2/4)/(4A) >= AB/48.

Consequently EVERY legal word supported in G_N has

    worst W >= c N AB h^2/(alpha beta).               (AC4)

The full numeric-decreasing grid gives the matching upper. Its
per-pass move upper is N(A-1)(B-1)/2 from the normalized semigroup
<A,B>, and its number of passes is O(h^2/(alpha beta)).
It has scans of that same pass count times at most N, and
C<=W+scans. Thus the infimum over ALL sorting words in this alphabet is

    optimal worst W, C, TOTAL
      =Theta(N AB (log N)^2/(log A log B)).            (AC5)

These are uniform order bounds in the stated subpolynomial-base regime;
they do not assert a sharp leading constant or matching scan lower
for every word. In particular, scans alone can be only N-1 for word (1).

Fixed 2/3 recovers the OLD smooth-only Theta(N log^2 N) result.
Balanced bases A,B=Theta(sqrt(log N/loglog N)) give
Theta(N(log N)^3/(loglog N)^3), now for the optimum over all submasks,
not merely the full grid. No deletion inside that alphabet can attain
the smaller proposed scan-scale TOTAL target.

The unrestricted problem remains open: adding a gap outside the alphabet
can be active on the hard original, so AC2 does not turn AC4 into a lower
for all integer-gap schedules.

## AC5. A finite certificate allowing genuinely non-grid helper gaps

The same lower applies to any word with gap 1 whose support satisfies

    support(w) subset G_N(A,B) union <R,P>, R=A^m, P=B^K,
    10RP<=N.                                          (AC6)

Only insert the missing product gaps before final 1. Compile the product
requests by AC2 and leave the other requests unchanged. This transformation
is still pointwise no-more expensive in moves at every original boundary.
On the chosen frontier input, every non-grid request in <R,P> is initially
held and remains held through every actual complete pass; it can therefore
be deleted from THIS transformed history with zero change in moves.
The remaining product passes form the full parent-respecting word, and
AC3 applies. No non-grid pass is being assumed inert on arbitrary inputs.

Thus a putative uniform bound W*<=NU must, for every rectangle with

    mK ell(A,B)/(2A)>U and 10 A^m B^K<=N,

use at least one gap outside BOTH the product alphabet and <R,P>.
This is a necessary support condition, not a sufficient construction:
such a gap can destroy the witness, but need not do so.
It concerns one original per rectangle, and does not add different
rectangle witnesses' costs.

For coprime R,P membership is exactly computable without an array of
length N. For g>=0, set b=(g P^(-1) mod R), with 0<=b<R. Then
g is in <R,P> iff g>=bP. This uses the least nonnegative P-coefficient
in its residue class; any other representation has b increased by a
nonnegative multiple of R.

## AC6. Verification boundary

verify_root_oct28_product_mask_completion.py materializes ordinary
frontier sources and sparse/nonmonotone/repeated words. It executes the
original, saturated and compiled words, checks actual state equality at
EVERY refinement boundary, W dominance, genuine parent orders, finite
AC3, and literal C/scans. All source ranks are assigned once.
The all-size result follows AC1--4 and the stated existing frontier proof;
finite checks do not establish the asymptotic claim by extrapolation.

Completed audit: 48 ordinary histories and 1,256 exact refinement
boundaries, including genuine non-grid helpers R+P, 2R+P and R+2P
interleaved with sparse product masks. Every such helper is checked
inert on the same source; all 48 histories satisfy AC3 and sort.

