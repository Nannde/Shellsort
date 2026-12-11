# A finite ordinary pressure input for OP's first direct macro

Date: 2026-10-27. This makes root's recognized classical affine bulk
source explicit at every finite length and counts its first macro.
It is not a new worst-case source family: the affine interior agrees
with the old affine extremal construction. It is not a whole-row lower
bound and does not decide the complete direct OP fee.

## RF1. The actual finite input

On positions 0,...,n-1 put a directed edge i->i+H and i->i+H+1 whenever
its endpoint exists. Produce a linear extension by repeatedly assigning
the next smallest rank to the LARGEST currently available physical
position. The resulting ordinary permutation X is truly Fix(H,H+1),
with no paid-entry omission or independent per-pass inputs.

The infinite version of this priority extension has the following exact
site order. Its initial triangular groups indexed k=0,...,H-2 are

    H-1-k+q(H+1),  q=0,...,k.

Thereafter group z=0,1,... consists of

    zH+q(H+1), q=0,...,H-1.

Each displayed next site is the largest ready site: its two predecessors
are in previous groups or immediately earlier in the current group,
and any larger not-yet-output site has an unprocessed predecessor.
These facts also give a direct induction proof of the group description.

Put C=H(H-1)/2. In a full group z, the site's ordinary rank is
zH+C+q. Thus for i=kH+r, whenever k>=r and its group has not been
affected by the upper finite boundary,

    X(kH+r)=kH-(H-1)r+C.                            (RF1)

In the finite extension all complete groups satisfying
zH+(H-1)(H+1)<n agree exactly with the infinite extension: before the
first missing site the finite ready-set process is identical. In
particular RF1 holds throughout the conservative finite bulk interval

    H^2 <= i < n-H^2.                              (RF2)

This interval is intentionally smaller than the maximal true bulk and
does not require a boundary correction formula for the remaining sites.

## RF2. Exact inverted pairs in the affine bulk

Let H be even and let g=qH+H/2, q>=1. If i and i+dg lie in RF2, then
for even d the rank difference is dg>0. For odd d it is

    X(i+dg)-X(i)=dg-H^2/2,  if i mod H < H/2,
    X(i+dg)-X(i)=dg+H^2/2,  if i mod H >=H/2.

Hence precisely the odd lags d with dg<H^2/2 give inverted runner pairs,
and precisely in the first half of each position residue period. Define

    D=floor((H^2-1)/(2g)), K=floor((D+1)/2).

There are K such odd lags. Complete ordinary g-insertion makes exactly
one successful shift for each entry inversion within a g-runner. Thus
these are a SAME-INPUT ordinary move lower bound without simulating
boundary dependency or resetting the input between requests.

Counting only pairs with both endpoints in RF2 gives

    W_first >= K [n-(5/2)H^2-H]/2.                  (RF3)

Indeed for every allowed lag its source interval has length at least
n-2H^2-H^2/2, and a half-residue class occupies at least half that length
minus H/2. Negative right sides are interpreted as the trivial bound.
For n>=8H^2 and H>=2 this implies the convenient W_first>=nK/4.
On the infinite periodic bulk the exact density is W_first/n=K/2.

## RF3. Apply to the actual first OP request

At valuation h-1 in row 1, OP has r=H/2, no current higher/far endpoints,
old physical lift (H/2)(H+1), and odd parent ell=2^t+3. Its exact
endpoint is therefore

    q=max(1,ceil((H-ell+1)/(2ell))),
    g=qH+H/2.                                      (RF4)

This g is 2g-sorted on the actual entry because 2g is an H multiple.
The direct pass is genuinely nonmatching for growing ell: for H/ell
tending to infinity, K is asymptotic to ell/2 and its bulk move density
is asymptotic to ell/4. The finite RF3 bound keeps an absolute fraction
of that density. Each positive shift also entails a key comparison.

This establishes an expensive first actual macro, not a sum of expensive
independent macros. With ell of order h it costs only order nh, still
compatible with a hoped-for whole-row order nh fee. The remaining row
must be analyzed after this SAME actual fold. Global's periodic fold
analysis addresses that separate question; RF3 cannot be added again
for later valuations on a fresh affine input.
