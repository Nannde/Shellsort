# Sparse all-unit Gray blocks need ambient physical credit

2026-10-18. All-parameter construction jointly with inverse-pressure.
This gives the precise boundary of the rank-interval fee proposal. It is
not a lower bound on the complete multi-node word and is not a stopping
result. The harmonic AMBIENT bound for unit-only full blocks remains true.

Let a>=2, h=2^a and m=h^2. Consider the complete source/sink comparator
block with m sites on each side. Source coordinates are l=0,...,m-1,
sink LOCAL coordinates c=0,...,m-1. The true normalized diagonal color
is

    d(l,c)=c-l+m-1 in [0,2m-2],

with colors in the reflected bit-reversed Gray order reflected(2m), the
same low-bit recursive order used in the compiled window. Equal-color
gates are disjoint. A translated physical sink coordinate is m+c.

Choose the sparse sites

    L={l in [0,h-2] : popcount(h-2-l) is even},
    K=|L|=h/2-1_(a even),
    C={jh+h-1 : j=0,...,K-1}.

For these gates,

    d(l,jh+h-1)=m+jh+(h-2-l).                       (SG1)

No borrow or carry enters the low a bits. The low a-bit word u_l=h-2-l
depends only on the source and has even popcount. The high word h+j
depends only on the sink. All a-low-bit prefix classes are contiguous
blocks in the true reflected traversal. Within one such block the high
word order is the forward or reverse reflected traversal according to
the parity of the low word's popcount. Here this parity is the SAME
for every selected source. Thus the selected K-by-K chronological gate
sequence has

    some source block order l_0,...,l_(K-1),
    one COMMON sink order c_0,...,c_(K-1)

inside EVERY source block. It is exactly row-block order with the same
column direction each time. Ignoring the reflected orientation here
would give an invalid construction; the parity selection is essential.

## Consecutive ranks, all successful exchanges unit

Assign ranks K+t to source l_t and ranks K-1-j to sink c_j. In the first
row the source successively meets K-1,K-2,...,0, so each exchange has
numeric span1. Its old larger keys left in the sink row are now
K,K-1,...,1. The next source starts at K+1 and again meets exactly the
one-smaller sequence. By induction, row t has K unit exchanges and
leaves sink values K+t,K+t-1,...,t+1. Therefore the ENTIRE selected
process has

    W=K^2,     every span delta=1.                  (SG2)

It uses exactly2K distinct consecutive ranks. A repeated numerical pair
is allowed and is part of this literal unit trajectory.

To obtain an ordinary permutation on all2m sites, give outside sources
the lowest m-K ranks, give the selected2K sites the next consecutive
2K ranks in the order above, and give outside sinks the highest m-K
ranks. Initially every gate touching an outside site is ordered. In a
fixed-role comparator network source values only decrease and sink
values only increase, so such an ordered gate remains ordered forever.
The selected numeric interval I is genuinely isolated:

    |I|=2K,       boundary_I=0,      internal_I=K^2. (SG3)

No arbitrary birth, external gate, padding reset, or hypothetical inverse
choice is used. This is one ordinary numerical history.

## Precise implication for the proposed local fee

Since K=Theta(sqrt(m)), SG3 disproves every uniform fixed-constant bound

    internal_I <= C [|I| log(m+2)+boundary_I log^b(m+2)]

for fixed b, already when all successes inside I are unit and there are
ZERO boundary events. It also disproves replacing ambient physical size
by the number of active vertices in the unit-only harmonic theorem.
The selected sparse coordinates themselves carry enough distinct Gray
colors to support this traffic; numeric block size alone cannot pay it.

There is no contradiction with the true ambient estimate m H_m, since
K^2=Theta(m), smaller than that bound. There is also no inference that
these isolated hard blocks can coexist at all physical scales of one
original source. A positive global estimate must allocate ambient
physical-coordinate capacity jointly across scales, rather than give
it away anew for every isolated numeric block.

Root's all-size numeric isolation theorem in
`scratch-root-numeric-primary-isolation.md` permits arbitrary numerical
orders on a complete K_(m,m) block inside the ACTUAL final primary bank
of the two-bank Shellsort word, with its complete preceding prefix
inert. Applying that theorem to this ordinary full block transfers the
example to a true whole-prefix source. The exact translation/reversal
of its normalized color is retained; the even-popcount selection can be
reversed together with both common row and column orders. This transfers
a local obstruction to the false fee proposal, not a multi-level lower.

Fresh pure `scratch-route-actual-positive-sparse-gray-compiled-check.py`
checked the true normalized color and the common row/column ordering for
a=2,...,8 (up to ambient m=65536). It directly replayed all selected
exchanges and checked unit spans. The all-size proof is SG1 and the
row induction; the finite replay only validates the offset and parity.

## Exact offset for the ACTUAL two-bank primary, not a free color shift

The generic normalized network above uses d=c-l+m-1. Root NI's literal
selected positions instead give physical gap

    g=R+2m+2(c-l),    D=4m, R=D+1.

The true two-bank primary is ordered by reverse reflected(2m) on

    t=(g-R)/2=m+c-l,                              (SG4)

with the irrelevant t=0 omitted. Thus the transfer should use the
following offset-adjusted sparse selection directly, rather than assume
that an arbitrary color translation preserves a fixed chosen input:

    L_true={0<=l<h : popcount(h-1-l) even},
    K_true=h/2,
    C_true={jh+h-1 : 0<=j<K_true}.

Then

    t=m+jh+(h-1-l),                               (SG5)

again without carry or borrow in the low a bits, and every selected low
word has EVEN popcount. Reverse reflected traversal reverses BOTH the
source-block order and the common column order. Assigning the consecutive
selected source/sink ranks in these actual two orders gives exactly
K_true^2 unit exchanges by the same row induction. All outside sites of
the full K_(m,m) module are buffered low/high as before, so root NI embeds
this input into the real whole prefix with its earlier complete passes
inert. This is the exact ordinary whole-prefix version of SG3.

The fresh `scratch-route-actual-positive-sparse-gray-truebank-check.py`
reads the literal pure two-bank builder's final primary word, extracts
the selected actual gaps R+2m+2(c-l), and checks the row-block/common-column
property and every unit exchange. It passed a=2,3,4,5 before the larger
optional build; the proof of its all-parameter offset is SG4--SG5.

## A repeated exact numeric pair in the true whole-prefix source

In SG2 row t, column s, the exchanged selected ranks are

    (K+t-s, K+t-s-1).

Therefore the SAME middle pair (K,K-1) occurs at every t=s, a total of
K times. The fixed key K is the larger endpoint at all these K actual
successful exchanges, and K-1 is the smaller endpoint K times. In the
true-bank SG5 version K=h/2=Theta(sqrt(D)), and root NI keeps all prior
passes inert on this same ordinary source. Thus a per-original-key
O(log D) successful-fee bound is false for both larger- and smaller-key
charges, already in the actual complete prefix. This does not contradict
the ambient O(D) total of the example. Long individual key trajectories
must be shared with other physical-coordinate capacity in a positive
amortization.
