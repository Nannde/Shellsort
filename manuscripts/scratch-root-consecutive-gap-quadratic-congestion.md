# Consecutive retained gaps can leave quadratic-in-arity insertion congestion

2026-10-11. Root independent family and finite static certificates. No Lean or literature-priority claim. This concerns a specified sortedness class and pass, not all fixed Shellsort schedules or the final optimum.

## 1. One uniform actual input for every k

Let k>=2, N=kt, t>=k-1, and define distinct numerical keys

    X_(ak+r)=ka-(k-1)r, 0<=a<t, 0<=r<k.

Equivalently extend X(i+k)=X(i)+k with window X(r)=-(k-1)r. Modulo k the keys have residue r, so they are distinct; order-preserving standardization makes an ordinary permutation without changing costs or sortedness.

Distance k always increases the key by k. At distance k+1, a nonwrap residue r<k-1 increases its block index once and its residue once, giving key difference1. At residue k-1, the block index increases twice and residue becomes0, giving difference2k+(k-1)^2=k^2+1. Thus the input is simultaneously k-sorted and(k+1)-sorted, at every finite boundary.

For a physical pair with residues r<s and residue difference d=s-r, its later block displacement is ell>=0. It is inverted exactly when

    k*ell < (k-1)d,

hence ell=0,...,d-1. All pairs with the other residue orientation are already ordered. For each d there are k-d residue pairs, and for fixed ell there are t-ell admissible block pairs. Therefore the actual gap1 insertion shifts are exactly

    W_1(X)=sum_(d=1)^(k-1)(k-d) sum_(ell=0)^(d-1)(t-ell)
          =N(k^2-1)/6-k(k^2-1)(k-2)/24.                 (CQ1)

This is an exact finite inversion count, so no limit exchange or assumption of periodic finite endpoints is used. For N>=k(k-1), it implies

    W_1(X)>=(k^2-1)N/8.                               (CQ2)

Thus the worst gap1 cost on Fix(k) intersect Fix(k+1) is Omega(Nk^2), including growing k with N>=k(k-1). For arbitrary N>=2k^2, choose N0=k*floor(N/k) and append larger increasing keys. Every old sortedness relation persists and the tail creates no inversions. Since N0>=N/2, this gives W_1>=(k^2-1)N/16. Thus the lower is uniform over every sufficiently large length relative to k, not only multiples.

## 2. Matching order from the retained numerical semigroup

Every positive distance h=ak+b with 0<=b<k and a>=b is a nonnegative combination of k and k+1. All such pairs are ordered. The positive gaps missing from this semigroup are exactly a<b, and there are k(k-1)/2 of them. For any input sorted at both gaps, an inversion's physical distance must be one of these gaps. At each distance there are at most N pairs. Hence

    W_1<=N*k(k-1)/2.                                  (CQ3)

Combining CQ2/CQ3 gives the order-sharp uniform statement Theta(Nk^2), for N a multiple of k with N>=k(k-1), and the upper for every finite N. This is a sharp order in both N and k; it does not claim the leading constant1/6 for all k.

By putting such inputs independently into q physical residue chains, the same construction gives actual q-pass congestion after retained kq and(k+1)q sorting. When every q-chain has lengthL=kt,

    W_q=N(k^2-1)/6-q*k(k^2-1)(k-2)/24.

This shows why two-generator retained-order estimates can genuinely lose a quadratic arity factor. It does not exclude extra constraints, richer nondivisor histories, or the conditional polylog-arity merger target.

## 3. Exact leading constants for fixed k=2,...,7

For these six k, a separately generated static rank-count certificate improves CQ3 to

    W_1<=floor(N(k^2-1)/6)                              (CQ4)

for every finite input in Fix(k) intersect Fix(k+1). Together with CQ1, this gives exact asymptotic density(k^2-1)/6 at these fixed k. For k>=8, CQ4 is only a candidate here; no finite trend is used as a universal theorem.

The normalized rank-count state a satisfies

    a_((r+k+1) mod k)<=a_r+floor((r+k+1)/k), min a=0.

This finite graph has one edge for each admissible next-rank color r. Its exact inversion fee is

    G_r(a)=sum_(s>r)(a_s-a_r)_+ + sum_(s<r)(a_s-a_r-1)_+.

For each listed k, the supplied integer potential h and reduced fraction P/D=(k^2-1)/6 satisfy D*G<=P+h(next)-h(a) on every edge. All finite terminal residue-count states have the same potential as origin; telescoping proves CQ4 with no endpoint loss. The graph sizes for k2..7 are4,15,56,210,792,3003 states and6,30,140,630,2772,12012 edges. The potentials themselves are explicit certificate data, independently checked against direct edge enumeration.

The all-k construction is an analytic theorem. The finite static certificates are computer-assisted proofs only for their stated k, and the universal order upper is the elementary semigroup count. Keeping these scopes separate prevents a guessed leading coefficient from masquerading as a solved general bound.
