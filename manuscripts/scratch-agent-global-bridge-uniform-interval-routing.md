# A uniform interval-to-small-gap routing theorem

2026-10-11. Independent analytic continuation; the quadratic residual
potential was supplied by Root and checked here. No registered source,
Lean source, or high-school guide is edited. This is a uniform upper bound
on an entry class, rather than a witness-family repair or an assembled
optimal Shellsort word.

## Uniform two-pass theorem

Let m,r>=2, K=mr, and d>=1 be integers. Suppose an actual N-key array is
sorted at every gap

    dK,d(K+1),...,d(K+r).

The fixed two-pass word (dr,d) completes sorting inside every d-chain and
satisfies

    W_(dr,d) <= floor[N(m^2-1)/6] + floor[N m(r-1)/2],
    C_(dr,d) <= W_(dr,d)+(N-dr)_+ +(N-d)_+.

For d=1 this sorts the entire array. Both moves are evaluated on the
actual successive states of the same input. In particular one may use

    W_(r,1) <= N[(K/r)^2/6 + K/2]

as a coarser expression. At r=m and K=m^2 the cost is O(NK), uniformly
on all arrays in the interval-sorted class. The previous interval-source
repair only established such an order on its special affine phase family.

## First pass: existing cubic theorem

Within each dr-chain, the entry constraints dK and d(K+r) are precisely
m-sortedness and (m+1)-sortedness. The proved all-m cubic theorem bounds
the gap-1 move count on a chain of length n by floor[n(m^2-1)/6]. Summing
over all dr-chains gives at most floor[N(m^2-1)/6] moves for the actual
dr pass. Complete gap sorting preserves all previously established
sortedness constraints, so its output retains the entire old interval.

The output is also dr-sorted. After restricting to a d-chain, it is
r-sorted and sorted at every mr+s for 1<=s<r. The following new quadratic
lemma bounds its final insertion cost more sharply than the elementary
semigroup genus bound.

## Quadratic lemma for the residual interval poset

Let a finite array of length n be r-sorted and sorted at every
mr+s, 1<=s<r, with m>=1 and r>=2. Then

    Inv <= floor[n m(r-1)/2].

Reveal ranks in increasing order. Let a_i count the already revealed
positions in physical residue i modulo r; r-sortedness makes each such
set an initial segment. A rank edge of color i increments a_i by one.
Set

    b_i=r a_i+i,
    V(a)=sum_(i<j)(b_i-b_j)^2,
    Psi(a)=-V(a)/(4r^2).

Consider a legal color-0 edge a->a+e_0, and put n_i=a_i-a_0 for 1<=i<r.
The retained lag mr+i gives a_i<=a_0+m, hence n_i<=m. The retained lag
mr+(r-i), from residue i to residue 0, applied after the color-0 increment
gives a_0+1<=a_i+m+1, hence n_i>=-m. Thus all legal color-0 edges obey

    -m<=n_i<=m.

The ordinary inversion reward when the new largest revealed rank is
placed at the next color-0 site is

    G_0(a)=sum_(i=1)^(r-1) (n_i)_+.

Indeed these are exactly the smaller revealed ranks physically to its
right. Direct expansion gives

    V(a+e_0)-V(a)
      =2r sum_(i>0)(b_0-b_i)+(r-1)r^2
      =-2r^2 sum_(i>0)n_i,

and therefore

    Delta Psi=(1/2) sum_(i>0)n_i.

The scalar inequality z_+<=(m+z)/2 for -m<=z<=m proves the legal edge
inequality

    G_0 <= m(r-1)/2 + Delta Psi.

Changing physical origin cyclically rotates the b_i and adds one common
constant. V is unchanged. The interval of retained lags is translation
invariant, so the same inequality holds for every legal rank color.

At the initial rank state the b_i form {0,...,r-1}. At the terminal rank
state for an array of any finite length n, they form n+{0,...,r-1} as a
multiset: the unused next positions in the r chains are exactly the r
successive positions n,...,n+r-1. Hence V and Psi have identical initial
and terminal values. Telescoping over all n ranks proves the lemma.
This is an explicit quadratic potential and exact endpoint cancellation;
it does not sum independent pass maxima or use a remaining-cost oracle.

## Completing the actual word

Apply the quadratic lemma separately to every d-chain of the actual
dr-pass output, and sum. The final d-pass uses its exact chain inversion
counts, at most floor[N m(r-1)/2]. The first-pass and final-pass bounds
therefore add on every input. Each complete gap-g insertion pass makes
at most W_g+(N-g)_+ key comparisons, which supplies the displayed bound.

For comparison, the simple retained semigroup after the first pass is

    <r,mr+1,...,mr+r-1>.

Its Apéry representatives modulo r are 0 and mr+b for 1<=b<r. Its holes
are ar+b with 0<=a<m and 1<=b<r, and its genus is m(r-1). Ordinary
distance counting would only give N m(r-1). The quadratic lemma halves
that coefficient; no sharpness claim for general m,r is made here.

## Exact symmetric rank-clock identity and a general Apéry corollary

The same potential has a useful exact interpretation without the interval
assumption. At a rank edge of color s in any r-sorted finite input, put

    h_t^s=a_t-a_s-1_{t<s},       t!=s.

Then direct expansion, with the same b_i and Psi, gives

    Delta Psi=(1/2) sum_(t!=s) h_t^s,
    G_s-Delta Psi=(1/2) sum_(t!=s) |h_t^s|.

The endpoint cancellation therefore proves the exact identity

    Inv(x)=(1/2) sum_(actual rank edges s) sum_(t!=s) |h_t^s|.

This identity is for one actual rank-revelation path; it is not a temporal
telescoping claim between different physical gap coordinates.

More generally, let the array be sorted at all distances in a numerical
semigroup S containing r, with Apéry representatives

    w_d=r c_d+d,       1<=d<r.

On a legal edge, the forward and backward Apéry constraints give, for
d=(t-s) mod r,

    -c_(r-d)<=h_t^s<=c_d.

Thus the exact identity supplies the uniform estimate

    Inv(x) <= floor[(N/2) sum_(d=1)^(r-1) max(c_d,c_(r-d))].

It never exceeds the usual N*genus(S) bound: pairing d with r-d gives
max(c_d,c_(r-d))<=c_d+c_(r-d). When the Apéry heights are symmetric it
halves the genus coefficient, as for the interval gate c_d=m. It is not
always stronger than specialized cubic certificates. In particular the
all-k consecutive cubic theorem remains the sharper bound in its class.

## General lengths, scaling, and the remaining assembly problem

There is no divisibility condition on N and no equal-chain-length
assumption. All empty or short chains are included in the same bounds.
Taking d=1 gives a common sorting suffix for the entire interval entry
class. Taking arbitrary d gives a local routing gate usable on all
physical residue chains simultaneously.

For an interval starting at arbitrary K, the slightly wider entry
[K,K+2r-1] contains the consecutive r-multiples mr,(m+1)r with
m=ceil(K/r), and contains a full residue set modulo r. It gives the
weaker but immediate suffix bound

    W_(r,1) <= N(m^2-1)/6 + N(K+r-1),

by first applying the cubic theorem and then the conductor/genus bound.
The clean half-genus quadratic statement above uses the exact K=mr
interval and is the principal theorem.

This does not construct the low-cost common prefix which produces all
K,...,K+r constraints. In particular, charging each of the r+1 input
constraints independently can exceed the intended Poonen-scale budget.
The new interface is that a supplied interval of constraints of width
sqrt(K) can be routed to gap 1 at O(NK) cost; the missing theorem is an
efficient multiscale construction of those overlapping intervals.

The companion verifier checks 270 literal histories from independently
generated linear extensions of the retained-distance posets, including
unequal finite chains, actual moves/comparisons and the residual bound.
It also checks the quadratic edge algebra over integer boxes. These
checks supplement the uniform proof rather than replace it.
