# Full insertion chains admit a finite Euclidean inverse lock

2026-10-17. Unregistered research continuation. This strengthens the
matching-only inverse lock discovered by transport_fee_continuation.
There is no new global asymptotic bound here; the common quantitative
budget remains the research target. No registered artifact is changed.

Let X be an ordinary finite array of distinct keys, g>R>0, and let
Y=Q_g(X) be its complete ordinary g-insertion-sort output. Assume X is
R-sorted and the SAME output Y is (g-R)-sorted. Then X=Y. This needs
neither the 2g/3g entry orders nor disjoint successful comparisons.

Indeed Y is g-sorted by definition. If X differs from Y, equality of
their multisets implies some i has X_i>Y_i. In its sorted g-chain the
key X_i occupies j=i+kg for an integer k>=1. Consequently i+R<j<N,
and

    j-(i+R)=(k-1)g+(g-R).

The retained g and g-R orders of Y give

    Y_(i+R)<Y_j=X_i<X_(i+R).

Thus the set of coordinates with X_i>Y_i is nonempty and is closed
under increasing i to i+R. This is impossible in a finite array. The
right boundary is paid directly: the target j certifies that i+R
exists. No periodic averaging or ordered padding is needed.

For a fixed word (g_1,...,g_P), choose for every t an initially held
positive anchor R_t<g_t. Gap-order preservation keeps it held at the
actual entry to that pass. If ONE final output Y holds every g_t-R_t,
then the whole word has a unique preimage among those entries, namely
Y, and its total moves are zero. Reverse the last pass using the
one-pass result, then continue backward. Intermediate outputs are not
chosen separately. This proves a genuine paid-prefix deficiency on a
specified output class, for full insertion chains at every finite N.

The theorem here is for ordinary FINITE arrays. The infinite periodic
matching theorem has its own cycle hypotheses in the agent's note;
the finite proof must not silently erase those separate boundaries.

Do not infer a small fee from a small COUNT of output predecessor
inversions alone. An explicit R=2,g=3,N=8 input is

    X=(3,0,5,1,6,2,7,4),
    Y=(1,0,2,3,4,5,7,6).

X is R-sorted and the g pass makes three shifts, whereas Y has only
two ordinary inversions for g-R=1. A quantitative extension must charge
real propagation lengths or a shared rank-position reserve. The exact
zero-defect lock does not supply that missing bound.
