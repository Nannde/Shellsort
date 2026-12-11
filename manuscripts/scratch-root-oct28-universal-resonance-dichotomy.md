# A universal prefix resonance versus scan dichotomy

2026-10-28. A direct all-word corollary of the existing finite weighted
resonance certificate. It applies to every input-independent legal sorting
word, including arbitrary order, repetitions, and nonmatching passes. It
does not close the optimal Shellsort problem; the suffix maximum and the
gcd escape remain genuine limitations.

## UR1. Choose the first small gap

Fix a word $Q=(g_1,\ldots,g_P)$ that sorts every input, and choose an
integer $d\ge2$ and amplitude $A\ge32$ with $dA\le N/2$. Let $j$ be the
first index with $g_j<d$; it exists because the word contains gap $1$.
The prefix $P_0=(g_1,\ldots,g_{j-1})$ therefore has every gap at least
$d$. Let

    $G=\max(g_j,\ldots,g_P)$

be the true maximum gap in the remaining suffix. This $G$ is measured
from the actual fixed word and includes later large gaps; no monotone-order
assumption is made.

For a prefix gap $g$, put $c_g=\lfloor(g-1)/d\rfloor$. In the earlier
resonance certificate, the zero-allowance set $\{g\in P_0:c_g=0\}$ is
either empty or consists of gap $d$ itself; in both cases its gcd with
$d$ is exactly $k=d$. The earlier assertion that it must be empty was
incorrect. Let

    $H_A=\{g\in P_0:1\le c_g<\lfloor A/2\rfloor\}$,
    $L_A=\prod_{g\in H_A}\lceil A/c_g\rceil$.

The product is over DISTINCT prefix gaps; repetitions are paid in the
prefix scans but do not create new phase constraints.

## UR2. The dichotomy

The two arithmetic cases below are exclusive; the numerical move and
scan lower bounds themselves may both hold. The prefix may be empty.

### Resonant move alternative

If

    $d\ge16L_A,$

then the existing finite resonance construction produces ONE ordinary
input $x$, chosen before execution, on which the complete word pays

    $W_Q(x)\ge \frac{NdA}{8192(2G-1)}.$

Every prefix move is zero on this same $x$, every prefix comparison and
scan remains real, and the suffix's actual successful shifts pay for all
inversions created by the triangular source. The proof is the earlier
torus collision, triangular finite rank compression, and elementary
inversion-drop bound; no stagewise adversaries are summed.

### Scan alternative

If the displayed condition fails, then $L_A>d/16$. Each factor in
$L_A$ is at most $A$, so

    $|H_A|>\frac{\log(d/16)}{\log A}.$

For every $g\in H_A$, $c_g<A/2$ implies

    $g\le dA/2\le N/4.$

Thus that prefix pass scans $N-g\ge3N/4\ge N/2$ entries. The deterministic
prefix scan bill consequently satisfies

    $B(P_0)\ge\frac N2\,\frac{\log(d/16)}{\log A}.$

This is an actual scan bill on every input, independent of the resonance
input. The alternatives are not added as if they used the same witness;
the first is a moves lower on one input, the second is a word property.

Combining them, for every legal sorting word and every admissible $d,A$,

    $W_Q^*\ge\frac{NdA}{8192(2G-1)}$
    $\quad\text{or}\quad$
    $B_Q\ge\frac N2\frac{\log(d/16)}{\log A}.$

Here $W_Q^*=\max_xW_Q(x)$ and $B_Q$ is the deterministic scan total.
The first branch uses the true suffix maximum $G$, so the result remains
valid for nonmonotone schedules and repeated late large gaps.

## UR3. What this closes and what it does not

The result turns the heterogeneous prefix into a direct two-resource
statement: either many active head gaps force scans, or their phase
product creates a single actual resonant input with many successful moves.
It handles the whole prefix at once and pays its scans, unlike a static
support inventory.

It does not imply a universal super-$N\log N$ move lower. A schedule can
make $G$ large, weakening the resonant branch. At this particular cut
there is no small-gcd escape: the gcd is exactly d. A useful stronger
same-witness comparison bound IS available: prefix comparisons are exactly
$B(P_0)$ and suffix comparisons are at least suffix moves, so
$C_Q(x)\ge B(P_0)+NdA/[8192(2G-1)]$. It does not need a record correction
because the two terms are from disjoint passes. It must not be replaced
by the generally false inequality $C_Q\ge B_Q+W_Q$.

If one discards the arithmetic branch and uses ONLY the disjunction,
its unconditional TOTAL lower is the minimum of the move lower and twice
the nonnegative scan lower. This minimum is at most
$N\log N/\log32$, since $A\ge32$ and $d\le N/64$. Therefore optimizing
this bare parameter-only minimum cannot give a super-$N\log N$ lower.
Retaining word-specific certified branches or combining compatible
constraints could be stronger, but is additional unproved work.

The certificate permits $H_A$ empty. Then $L_A=1$; for $d\ge16$ the move
branch applies directly. If $d<16$, the logarithm is nonpositive and the
scan branch is read as the trivial lower; no false positive is claimed.

## UR4. Independent arithmetic checks

The original resonance verifier checks the torus collision, triangular
source, and actual suffix inversion-drop inequalities on its finite cases.
The new script `verify_root_oct28_universal_resonance_dichotomy.py`
independently checks the floor inequalities, active-gap scan threshold,
and the implication $L_A>d/16$ on synthetic prefixes through $N=512$,
including repetitions and arbitrary nonmonotone suffix maxima. It does not
test the old resonance theorem by finite extrapolation.

The newer verify_root_oct28_resonance_actual_audit.py constructs collision
bins using INTEGER arithmetic, rank-compresses each actual triangular
source once, and runs the complete original word. It covers empty prefixes,
gap-d zero-allowance requests, nonempty active constraints, odd amplitude,
unequal finite boundaries, repeats and nonmonotone suffixes. It checks
the source inversion lower, every prefix's real zero-move property, all
per-pass inversion-drop bounds, and the SAME-witness comparison transfer.
The old floating ceil/log arithmetic audit is not evidence for these
actual-source claims. No finite execution proves an asymptotic optimum.

The all-schedules objective remains ACTIVE/OPEN. This is a reusable global
tradeoff interface for the missing scan-versus-move proof, not the final
optimal complexity theorem.
