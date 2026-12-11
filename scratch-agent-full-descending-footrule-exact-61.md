# Exact successful-move cost of the full descending gap word

2026-10-10. Independent supplement; shared manuscript unchanged.
All positions and ranks use 0,...,n-1. A unit insertion move is one
adjacent step on a gap chain, equivalently one successful gap comparator
exchange. Failed comparisons do not enter any budget here.

The half-rotation quadratic lower is already established in manuscript
Section 114, Proposition 114.1, formulas (114.1)--(114.5), and recalled
in Section 137. The useful addition below is a matching global upper,
including a pointwise weighted identity. The sharpness appendix also
states the odd-length extension with a complete state induction.

## 1. Every maximum-span inversion encloses both home ranks

Suppose every inversion of x has physical span at most h. Take a
successful swap at positions i<j=i+h, with a=x_i>b=x_j.

For each k<i, j-k>h, hence x_k<b. There are i such ranks, so b>=i.
For each k>j, k-i>h, hence x_k>a. There are n-1-j such ranks, so a<=j.
Therefore

    i <= b < a <= j.                                   (FD1)

This swap preserves the condition that no inversion has span greater
than h. Indeed, every value strictly to the left of i is <b<a, and every
value strictly to the right of j is >a>b. A position inside [i,j] is
within distance h of both endpoints. Thus no newly created pair involving
an exchanged endpoint can be an inversion of span >h. Other pairs do
not change.

This is an elementary-swap invariant, not merely a pass-end preservation
claim. It remains true before every successive insertion step in that
h-pass.

Let

    F(x)=sum_i |x_i-i|.

FD1 gives the exact drop

    F(before)-F(after)
      =[(a-i)+(j-b)]-[(b-i)+(j-a)]
      =2(a-b).                                        (FD2)

## 2. Full descending word: weighted identity and global upper

Run the complete word (n-1,n-2,...,1) by standard full chain insertion.
Before its first pass, the maximum-inversion-span condition is vacuous.
Suppose before gap h all spans >h are ordered. FD1 and its invariant
hold through every successful insertion exchange. On finishing the full
h-sort, span h is ordered as well; all greater spans remain ordered.
This supplies the induction for the next gap h-1. The final state is the
identity permutation.

For every input, telescope FD2 over all successful exchanges e:

    sum_e (a_e-b_e)=F(input)/2,
    W(input)<=F(input)/2.                              (FD3)

Here W counts exchanges, so the inequality uses a_e-b_e>=1.

For completeness, the pass's successful edges are a disjoint matching.
All multiple-h lags >=2h were already ordered. Two consecutive inverted
h-edges on one chain would contradict its 2h-order. The initial inverted
edges are therefore disjoint. Swapping them sorts the chain: the outside
prefix is below both swapped ranks and outside suffix above them by FD1,
so no new chain inversion is created. Hence each such edge is used once.
The proof of FD3 did not need this matching assertion.

For a permutation define its rank-cut misplacement

    C_m=#{i<m:x_i>=m},  1<=m<n.

The equal number of low ranks on the other side gives

    F(x)/2=sum_(m=1)^(n-1) C_m
           <=sum_(m=1)^(n-1) min(m,n-m)
           =floor(n^2/4).

Consequently

    max_input W_(n-1,...,1) <=floor(n^2/4).             (FD4)

There is also an exact cut interpretation. A successful swap with
b<m<=a necessarily has i<m<=j by FD1, and decreases C_m by one.
Swaps with both ranks on one side of the cut leave C_m unchanged.
Thus the number of successful swaps whose rank interval crosses m is
exactly initial C_m. This recovers the weighted identity without
requiring any logarithmic bound on repeated adjacent-rank exchanges.

## 3. Matching half-rotation lower, including odd lengths

For n=2k, manuscript Proposition 114.1 already proves the input

    (k,k+1,...,2k-1,0,1,...,k-1)

uses min(h,2k-h) swaps at gap h, each of rank span one, for k^2 total.
Thus FD4 immediately gives exact worst W=n^2/4 for every even n.
The existing lower is not presented here as a new family.

The same state induction extends to every n. Put k=floor(n/2) and
l=ceil(n/2), and take

    x=(k,k+1,...,n-1,0,1,...,k-1).

For the high-gap phase h>=l set r=n-1-h. The complete pre-pass state is

    x_i = k-r+2i,                     0<=i<=r;
          k+i,                        r<i<l;
          i-l,                        l<=i<h;
          k-r-1+2(i-h),                h<=i<n.          (FD5)

These intervals are disjoint, and r<=k-1. Every possible pair
(i,i+h), 0<=i<=r, has ranks

    (k-r+2i, k-r-1+2i),

so every one of the n-h pairs is a consecutive-rank inversion. All other
chain comparisons are absent since h>=n/2. Swapping these pairs gives
FD5 with r+1 at the next gap until the last high gap h=l. At that gap,
the result is the increasing even ranks followed by the increasing odd
ranks: for even n, each block has k entries; for odd n, the even block
has k+1 entries and the odd block has k entries.

For the low-gap phase h<=l-1 set p=l-h. Its complete pre-pass state is

    x_i = i,                          i<p or i>=l+h;
          p+1+2(i-p),                 p<=i<l;
          p+2(i-l),                   l<=i<l+h.        (FD6)

The transition from the last high pass to FD6 is immediate from the
even/odd block state: its first position has already become 0. Its
active window [p,l+h) has length 2h. Each of its h gap pairs has ranks
(p+2s+1,p+2s), 0<=s<h, and the exterior is sorted with values below
or above the whole active window. These are precisely the h successful
swaps. After swapping, the first and last active positions equal their
indices; the remaining window has FD6 at h-1. At h=1 the output is
sorted. This proves the state formulas and cost without extrapolation
from finite data.

Therefore every gap h has min(h,n-h) successful swaps, and

    W(half-rotation)=sum_(h=1)^(n-1) min(h,n-h)
                    =floor(n^2/4).

Combining with FD4 gives

    max_input W_(n-1,...,1)=floor(n^2/4)                (FD7)

for every n, with n=1 interpreted as an empty word and zero cost.

## 4. Scope and audit

This exact result concerns only the full **descending** ordering. It
neither excludes an O(n log n) move bound for some other long word nor
bounds the minimum over all permutations/orderings of the full gap set.
An arbitrary-order all-gap suffix that is inert after an earlier sorting
word preserves that earlier word's move cost; FD7 does not contradict
that extension principle.

Run `python verify_agent_full_descending_footrule_61.py`. The verifier
uses actual chain insertion realized by adjacent successful swaps,
checks FD1 and FD2 for every swap, checks the span invariant at pass
boundaries, verifies FD3, and exhausts all inputs through n=8. It also
checks the analytic half-rotation pre-pass states FD5/FD6 for n=2,...,64.
No comparison overhead enters the checks or the theorem.
