# Whole fixed-word rounding costs numerical L1 once, independent of pass count

2026-10-17. Mutable continuation. This applies registered307 to ordinary
rounding and to one coherent periodic reference. It is NOT an improved
Shellsort asymptotic bound; the small initial defect/wholeword occupation
obligation remains unpaid. No frozen files or audits are modified.

## Finite ordinary rounding

For ANY two permutations x,y of the same ranks0,...,N-1 and ANY fixed
finite gap word w, arbitrary order/repetitions, let

    D(x,y)=sum_i |x_i-y_i|,
    pi(x_i)=y_i,   K(x,y)=Inv(pi).

The adjacent-numerical-label theorem307 and the classical
Kendall--Spearman inequalities give the simultaneous estimates

    |W_w(x)-W_w(y)| <= K(x,y) <= D(x,y),
    |C_w(x)-C_w(y)| <= K(x,y) <= D(x,y),
    D(x,y)/2 <= K(x,y).

Indeed adjacent swaps of the numerical labels generate pi in exactly
Inv(pi) steps. Apply307 to the ENTIRE w at each step and use triangle
inequality. Footrule(pi)=D(x,y), and Inv(pi)<=Footrule(pi)<=2Inv(pi).
No comparison of intermediate x/y or pass-by-pass error is needed.
The label metric is not Inv(x)-Inv(y), which can have either sign.

Consequently a computable same-rank ordinary reference y in ANY useful
entry class R gives W_w(x)<=W_w(y)+D(x,y), without a |w| multiplier.
For y=F_d x the earlier342 bill2S_d-W_d is still valid, and one can use
the smaller of it and D(x,F_d x). Neither bill is asserted small.

The new pure tool scratch_root_whole_word_numeric_l1_rounding.py checked
259,029 exhaustive input/wholeword pairs and1,000 longer random words,
including missing1, repeats and vacuous gaps. Both W and C bounds passed.
It writes no registered artifacts. The all-size proof is307 plus the
standard two permutation metrics, not extrapolation of these checks.

## Periodic averaging with an explicit wholeword defect

Here is a useful extension of the finite statement. Let x be an ordinary
N-key input retaining a set S of positive gap orders, q in S. Use its
rank-separated extension X(i+N)=X(i)+N and v(i)=X(i)-i. Put

    K=N/gcd(N,q),
    bar v(i)=(1/K) sum_(k=0..K-1) v(i+kq),
    epsilon_q(x)=(1/N) sum_(i=0..N-1)|v(i)-bar v(i)|.

Then bar v is q-periodic (and N-periodic). Let R_per(S,q,w) be ANY
uniform per-key upper for the same wholeword w on ALL genuine integer
affine q-periodic bijections retaining S. With its value and acquisition
obligations explicit, one has

    W_w(x)/N <= R_per(S,q,w)+2 epsilon_q(x).

Proof uses one reference, not a new one at every pass. The real source
Y(i)=i+bar v(i) retains every S order: Y(i+s)-Y(i) is an average of
strictly positive INTEGER original differences, and is at least1.
It has slope1 and q-periodic displacement. Add a sufficiently small
generic q-periodic perturbation to break all real-value ties modulo q;
retained strict orders survive. Call this Y_eta. Its increasing infinite
rank-standardization is a genuine integer q-periodic bijection Z_eta,
with the same entire ordering and hence same wholeword comparison
outcomes as Y_eta. A global numerical translation may center its charge;
this changes none of its comparisons or fees.

Take M a multiple of lcm(N,q), restrict X,Y_eta to[0,M), and rank-standardize
the latter finite vector to a permutation y_M. X restricted to this
interval is exactly M/N ordered real copies of x, so its moves are
(M/N)W_w(x). If A is the restricted Y_eta vector, monotone matching on
the line gives

    sum_i |y_M(i)-A(i)| <= sum_i |X(i)-A(i)|.

The right side uses X as a permutation of the SAME0,...,M-1 labels.
Thus D(X,y_M)<=2 sum_i|X(i)-Y_eta(i)|. Apply finite wholeword rounding.
For the ONE fixed w, bounded displacement makes finite Y_eta sorting
agree with its infinite source on a protected core. The O_(w,Yeta)(1)
boundary contribution vanishes after division by M. Order preservation
under infinite standardization identifies its limiting fee with the
integer q-periodic source Z_eta, bounded by R_per. First M tends to
infinity, then eta to0, proving the displayed inequality.

This proof neither assumes q|N nor rounds each physical q-chain
separately. Repeating the original rank-separated input pays no new
fee density and leaves epsilon unchanged. The same argument controls C
if a periodic COMPARISON density upper is supplied; a move upper alone
requires separately adding the actual scan budget.

By Cauchy, epsilon_q<=sqrt((1/N)sum_i(v(i)-bar v(i))^2), connecting this
one-time error to the existing true divisor-tail bank. For comparisons,
copies can add failed comparisons at local chain minima, so their costs
are not asserted additive. They are at least the sum of the local C,
which is the direction needed for the same upper-bound argument.
That bank can be
large, and mere monotonicity does not make it small. This is a stable
quantitative periodic approximation, not a free reduction to periodic
inputs, and not a substitute for proving low periodic wholeword fee.

## The single periodic reference can be computed, rather than maximized

There is an explicit integer rank-standardization for this particular
average. With K=N/gcd(N,q), choose eta=1/(4Kq^2) and put

    y_r=r+bar v(r)+eta*r,
    z_r=sum_(s=0..q-1) ceil((y_r-y_s)/q).

Every nonzero difference modulo q before perturbing has magnitude at
least1/K, so this eta breaks only ties and preserves all strict orders.
The z_r form a genuine zero-charge affine permutation: their residues
modulo q are distinct, and pairwise ceil symmetry gives
sum_r z_r=q(q-1)/2. It orders the complete real point process y_r+kq
exactly. Its ordering is unchanged when eta decreases toward0.

Let W_w^per(z) count the actual successful shifts per q spatial period
along the SAME complete fixed word. The preceding proof therefore gives
the stronger, directly evaluable bound

    W_w(x)/N <= W_w^per(z)/q + 2 epsilon_q(x).

An all-periodic supremum is not needed for this individual comparison;
only if a uniform entry theorem is desired does one replace its first
term by R_per. Periodic q itself does not mean arrays of only q keys:
the integer representative z can have large offsets, all of which the
actual infinite matching pass must retain.

New pure scratch_root_computed_periodic_rounding.py implements the
rational average, this ONE quantizer, and exact matching periodic replay.
It verified1,120 ordinary histories,57,120 actual passes,1,119 nonzero
finite costs. All rational defect terms were retained. No bound making
them small or any improvement in the final asymptotic order is inferred.
