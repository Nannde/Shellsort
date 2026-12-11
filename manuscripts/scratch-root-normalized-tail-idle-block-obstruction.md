# An actual prefix-fixed balanced input rejects the dyadic T/m block gate

2026-10-14. Root working alone. Analytic all-size family on the actual
§347 balanced architecture; no Lean verification. This rejects the
specific proposed normalized block potential, NOT the constructor or the
unrestricted optimum. All earlier sampled gaps remain present and paid.

## The gate being tested

Let T(x)=W2(x)+W1(F2x) be the TRUE complete (2,1) tail move cost. The
unregistered post-§366 proposal partitions the descending actual word
into blocks between positive dyadic anchors, keeping all sampled gaps
and negative anchors. At a block from scale M to M/2, it asks for a
single absolute c such that, on every actual prefix image,

    W_block + T(after)/(M/2) - T(before)/M
        <= c N P_block.                                      (G)

The initial T/m0<=N/2 and terminal value0 make this a sufficient upper
certificate if it held. Here it fails on one idle block of the ACTUAL
word, even though the original input is fixed by its entire older prefix.

## Parameters and a single finite source

Let N=2^H, K the balanced constructor's largest integer with K*2^K<=H.
Take K>=4 and set

    B=2^K, d=B/8=2^(K-3), m=N/B, A=2m-2,
    X_i=i+A*(i mod d-(d-1)/2), 0<=i<N.                        (1)

Every offset is an integer because A is even. Since A+1=2m-1 is odd,
and d is a power of2 dividing m, its numerical residue map is bijective
mod d. In particular the finite raw keys are distinct. Rank-compress
them to obtain one ordinary input x. Compression preserves every old
comparison, checkpoint, inversion count and complete-pass move cost.
There is no periodic-to-finite cost transfer assumption in this proof:
the finite raw array itself is sorted by every actual prefix gap below.

The parameters also satisfy m>=8 and N/d=8m. For a fully explicit growing
subfamily one can take H=K*2^K for each integer K>=4; the balanced
parameter is then exactly K and d tends to infinity.

## The entire actual prefix is inert, regardless of its sample choices

The first sampled band has gaps at least N/2. The next sampled band is
at scale m and its samples are BELOW m. There are no other sampled bands
between them. The raw offset range is

    A(d-1)<2md=N/4.

So every first-band sampled gap is strictly larger than this range and
is inert on the finite source. This holds for all choices in the sampling
cells, not just the registered PRNG seed.

Every positive dyadic anchor g>=m is divisible by d and hence obeys
X_(i+g)-X_i=g>0. Every negative anchor g>=m is at least 2m-1, satisfies
g=-1 mod d, and obeys

    X_(i+g)-X_i >=g-A >=1.

These inequalities cover EVERY actual prefix gap g>=m, including the
largest legal negative anchor N-1 and all older samples. Thus the true
finite prefix leaves x unchanged and has zero moves. Its comparisons
are still fully paid, exactly sum_(g in prefix)(N-g), because all
insertions fail once and have no nonroot minimum records.

Between the positive anchors 2m and m the actual block is exactly

    Q_block=(2m-1,m), P_block=2.                              (2)

The previous band index K-1 is not sampled; the earlier sampled gaps
are >=N/2>2m, and the next sampled gaps are <m. Both gaps in (2) are
inert by the preceding inequalities. The block cost is W_block=0,
C_block=2N-3m+1. Both endpoint arrays are literally the SAME original x.

This is therefore an admissible state of the actual candidate, reached
through its actual earlier word, without dropping any connector, building
free chains, swapping inputs, or extrapolating periodic equality.

## T is comparable to ordinary inversion count

For ANY distinct-key finite array z, ordinary inversion count I(z)
satisfies

    I(z)/3 <= T(z) <= I(z).                                  (3)

A successful gap2 insertion shift is an inverted exchange at sites
distance2. Ordinary inversion count drops by1 or3, according to whether
the middle key lies outside or inside the exchanged numerical interval.
Let R=W2(z), S=I(F2z). Summing gives R<=I(z)-S<=3R. Hence
I(z)<=3R+S<=3(R+S) and R+S<=I(z). These statements also cover uneven
parity-chain lengths and small arrays. They are elementary swap counts,
not assumptions about a typical rank span or comparisons.

## Exact inversion reserve of the finite ramp

Write sites as ad+r with 0<=a<L=N/d=8m and 0<=r<d. A pair of physical
sites in different rows is inverted only when its earlier residue r is
larger than the later residue s. Put u=r-s in1,...,d-1. For row gap h>=1,
the inversion condition is

    hd < (A+1)u=(2m-1)u.

There are exactly d-u residue pairs of this difference and L-h row pairs
of gap h. Since d divides m, the allowed row gaps are

    1<=h<=ell_u=(2m/d)u-1<L.

No same-row pair is inverted, and no r<=s pair is inverted. Therefore
the exact ordinary inversion count of the finite x is

    I(x)=sum_(u=1)^(d-1)(d-u)
             [L ell_u-ell_u(ell_u+1)/2]
        =m(d-1)*(15d m-23d+15m+1)/6.                         (4)

The closed form follows by summing (d-u), (d-u)u and (d-u)u². It is an
ordinary finite inversion count; arbitrary boundary keys are included.
For m>=8,

    I(x)-2m²(d²-1)
      =m(d-1)[d(3m-23)+3m+1]/6 >=0.                         (5)

Combining (3)–(5) shows that the proposed normalized block price divided
by its allowed N P_block is

    [0+T(x)/m-T(x)/(2m)]/(2N)
      =T(x)/(4Nm)
      >=I(x)/(12Nm)
      >=(d²-1)/(48d) >=d/64.                               (6)

This tends to infinity along H=K*2^K, K->infinity. Replacing N P_block
by the actual scan or comparison budget 2N-3m+1 makes the ratio at
least as large, since that budget is <2N. Thus no fixed constant c
can make (G) true on all actual candidate prefix images.

## What this obstruction does and does not say

There are zero moves in the exhibited block. The diverging price comes
entirely from doubling the normalization on stored inversions, not from
a newly expensive orbit. The construction rejects the SPECIFIED
dyadic T/m potential and per-block constant scan allowance. It does not
give an actual whole-word move lower above the candidate's target order,
or reject balanced sorting. Later blocks may cheaply destroy this reserve,
and the whole signed telescope may have compensating negative terms.

One cannot avoid this example by claiming the required state is absent
from the true prefix image: every prefix comparison was explicitly checked
and the input is fixed by that prefix. Conversely, one should not add all
per-block positive repricing costs and call them actual sorting costs.

The failed gate also isolates a timing issue: first reaching positive
anchor m prices the reserve at1/m, while the potentially active negative
anchor m-1 and its sampled band have not yet run. Moving block endpoints
past those passes could alter the bound. Such a change would require
fresh same-input inequalities and payment of all connectors; it is not
proved by the present example. More generally a valid potential needs
to price reserve when the real word acts on it, or maintain a global
signed budget that retains deferred decreases.

The global objective is unchanged: matching bounds for ALL legal fixed
gap words, with moves and comparisons distinguished. §347 remains an
unexcluded candidate without an all-input upper. No new unrestricted
lower or final complexity theorem is claimed here.

## Independent verification

`verify_root_normalized_tail_idle_block_obstruction.py` imports no frozen
constructor, affine kernel, discovery laboratory or old verifier. It
reconstructs the fixed-seed balanced prefix and checks every gap against
the finite ramp inequalities, checks that the exhibited actual block
contains precisely the two prescribed passes, and checks the exact
finite inversion formula. Smaller scaled replicas literally execute
the inert prefix and both tail passes, checking inversion drops per
exchange and exact comparison counts. These diagnostics supplement the
analytic all-K argument above; they are not a finite-fit proof.

The completed independent audit passed two symbolic finite-count identities,
six exact actual balanced prefixes (K=4,...,9, H=K*2^K), 1086 prefix gaps
and 45720 residue coordinates. Twelve smaller spacing-matched finite
replicas checked 180 literal passes, 662016 checkpoint coordinates,
8515200 successful shifts and 9007169 actual key comparisons. These
replicas test finite arithmetic and pass semantics, not the actual
balanced parameter law at those smaller N. The actual parameter law is
checked separately on the six large prefixes and proved for all K.
