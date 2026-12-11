# Directed residues strengthen the same-input anchor inventory

2026-10-14. Root works alone after section348. This addresses actual
interior fees, using one original source and its whole word. It strengthens
section346 without changing any frozen theorem or constructor. No Lean
verification, no priority claim, and no unrestricted fixed-word optimum.

## The complete old prefix, including numerical residues

Let Q be a distinct descending word of legal gaps below N that contains
all legal dyadic and dyadic-minus-one backbone gaps. Call the others EXTRA.
For a power of two d>=2, put r_d(g)=(-g) mod d in {0,...,d-1}, and define

    C*_d={dyadic m: d<=m<=N/(8d),
          every EXTRA g>m-1 satisfies g>=2(m-1) r_d(g)}.

Then there is ONE genuine finite input with

    W_Q>=Nd |C*_d|/8, and C_Q>=W_Q.

The original section346 inventory C_d is a subset of C*_d, since
g>=2dm implies the new inequality. Extra gaps divisible by d impose NO
restriction here, regardless of their physical size. This is a stronger
necessary condition on a scan-order family:

    max_x W_Q(x)<=C NP implies d|C*_d|<=8C P for EVERY d.

As before, maximize across d; do not add the distinct source lower bounds.
Words without the complete descending backbone, or nonmonotone words,
remain outside this theorem's scope.

## Exact gap-sortedness of the actual ramp

On X_i=i+A((i mod d)-(d-1)/2), with A even, the numerical-residue map is
a bijection because A+1 is odd. For g mod d=s>0, the minimum adjacent
g-chain difference is

    min_i (X_(i+g)-X_i)=g-A(d-s)=g-A r_d(g).

For s=0 this minimum is g>0 and the pass is inert automatically. Thus,
for r_d(g)>0, the pass is inert exactly when g>A r_d(g). Equality cannot
occur: g=A r_d(g) together with g=-r_d(g) mod d would give
(A+1) r_d(g)=0 mod d, impossible for 0<r_d(g)<d. A weak nonnegative
test is therefore equivalent to strict ordering for this source.

This uses the actual POST-prefix slope, not a residue price assigned to
a fresh state. The old range criterion discarded this directed arithmetic.

## One backward slope construction, all selected stages charged

Order C*_d as m_1>...>m_M, put q_t=m_t-1, A_(M+1)=0 and

    A_t=2q_t-A_(t+1).

The dyadic separation gives q_t<A_t<=2q_t, with each A_t even. Initialize
the source ONCE with slope A_1. Its original displacement cap is at most
Vbar=m_1 d<=N/8. Before the first selected anchor and between successive
ones, positive backbone gaps are multiples of d. Unselected negative
backbone gaps before q_t have length at least 2m_t-1>A_t and residue -1.
Every extra g before q_t obeys

    g>=2q_t r_d(g)>=A_t r_d(g)

by membership of m_t in C*_d. All these passes are genuinely inert on
the current infinite ramp. Section345's exact selected q_t-pass pays
d(d-1)/2 inversions per period and folds A_t to A_(t+1). After the last
fold the infinite source is the identity, so all later gaps are inert.
This is the full original word with no omitted connectors or resets.

The same all-time numerical-core transfer and protected pair counting as
section346 give at least Nd/8 finite moves at EVERY selected stage on
this same source. Finite boundary passes may add fees. This proves the
all-N lower above, including arbitrary extra counts and locations.

## Quantitative consequence: band occupancy is insufficient

Section347 controls the older, purely physical inventory for every cell
choice. That statement is unchanged. The directed-residue inventory can
nevertheless be enormous on a word with exactly that count and cell layout.
The separate aligned-cell constructor below gives an all-scale witness.
It does not exclude the frozen fixed-seed balanced candidate; its actual
sample residues must still be analyzed.
