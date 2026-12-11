# A retained-fine counterfamily to every constant unweighted drop charge

This is an analytic finite input family. It refutes the proposed implication
from p/h sortedness, p=q=1 mod d, h=3 mod d, and the fine margin alone.
It can also fit the quasiuniform first central window and a high-fit scale.
It does NOT satisfy a claimed full retained prefix. In particular its h
differs from the specific aligned mixer M-d+3. That stronger hypothesis
remains open. No frozen artifact is changed.

## 1. General parameters and distinct ranks

Fix d=8, odd g=2^m-1 with m>=3, and b>=5 with b=5 mod 8. Let

    h=bg, p=(b+2)g, q=bg-2,
    a=3q-h=2bg-6, delta=p-q=2g+2.

For an integer R with 2<=R<g/2, put N=qR. Assign distinct ranks in
lexicographic order of

    (i mod g, i),  0<=i<N.                            (1)

Both p,h are multiples of g, so every retained edge has the same color
i mod g and a larger second coordinate. The rank input is strictly
p/h-sorted. Also

    p=q=1 mod8, h=3 mod8,
    a=2bg-6 >= 2delta=4g+4.

All these retained gaps are physically present because R>=2 and p<2q.
The array need not be initially d-sorted.

## 2. Exact complete-pass cost

Every q-chain has exactly R entries. Its colors advance by q=-2 mod g.
Since 2R<g, a chain has at most one wrap. Starting color c>=2(R-1)
gives a strictly decreasing chain and binom(R,2) inversions. If the
initial decreasing segment has length t, 1<=t<R, the chain has

    binom(t,2)+binom(R-t,2)=binom(R,2)-t(R-t)

inversions. Each such t occurs for exactly two starting colors. Thus

    sum_{c=0}^{g-1} chain_inversions(c)
      =g binom(R,2)-R(R^2-1)/3.

Among the q=bg-2 physical roots, each color occurs b times except colors
g-2,g-1, which occur b-1 times. Both exceptions have no wrap. Hence the
actual complete q-sort makes exactly

    W_q=qR(R-1)/2-(b/3)R(R^2-1).                    (2)

In particular

    W_q/N=(R-1)/2-b(R^2-1)/(3q).                     (3)

These are actual insertion shifts on one numerical permutation.

## 3. A small bound on the unweighted d-inversion change

Write B=2(R-1). At each physical site after sorting, its new color comes
from some other entry of its own q-chain. Its circular color displacement
is therefore at most B. Let E consist of sites whose old color is within
B of the wrap boundary: colors [0,B) or [g-B,g). Then

    |E| <= 2B ceil(N/g).                             (4)

For any pair of sites outside E, color displacement is ordinary linear
displacement by at most B. If their old colors differ by more than 2B,
their color order, hence their rank order, cannot change. This includes
all possible within-color rank-order effects in the exceptional near-color
case; no rank tie is assumed.

Since gcd(d,g)=1, a prescribed old color in a prescribed physical d-chain
occurs at most ceil(N/(dg)) times. Count every site pair whose inversion
indicator can change. A pair either meets E or has old colors within 2B.
The first kind has at most |E| ceil(N/d) pairs. For each site the second
kind has at most (4B+1) ceil(N/(dg)) possible d-chain partners. Overcounting
is harmless. Consequently the complete pass satisfies the exact finite
bound

    |I_d(input)-I_d(output)| <= H,
    H=2B ceil(N/g) ceil(N/d)
       +N(4B+1) ceil(N/(dg)).                        (5)

This argument compares inversion indicators at the same physical site
pairs before and after the actual pass. It does not substitute rank-span
threshold sums for unweighted inversion counts.

Because ceil(N/g)<=bR and ceil(N/(dg))<=bR/d+1, (5) gives

    (d/a) H/N
      <= [(6B+1)bR+d(4B+1)+2B bR d/N]/a
      = O(R^2/g),                                   (6)

uniformly over b>=5. The final O constant is absolute for d=8.

## 4. Every fixed coefficient and O(N) allowance fail

Take R=m and g=2^m-1, with either fixed b=5 or a growing b=5 mod8.
Then R->infinity, R^2/g->0, and b/q=O(1/g). Equations (3) and (6) give

    W_q/N -> infinity,
    (d/a)|Delta I_d|/N -> 0.

Therefore, for EVERY fixed C and c>=0, sufficiently large members obey

    W_q > C N + c(d/a)(I_d(input)-I_d(output)).       (7)

The sign of Delta I_d is immaterial because (5) bounds its absolute value.
This closes the generic retained-fine charge conjecture, rather than just
refuting its proposed binary constants C=5/2,c=3.

## 5. High-fit and central-window placement

Choose b=2^k-3 with k>=3, and M=2^(m+k). Then

    p=M-2^m-2^k+1,
    h=M-3*2^m-2^k+3,
    q=M-3*2^m-2^k+1,
    delta=2^(m+1),
    ell=M-q=3*2^m+2^k-1.                            (8)

All three gaps lie in [M/2,M). Put

    r_M=ceil(max(128,16 log M/log log M)).

For each sufficiently large m, choose k to be the least integer >=3 with

    2^k > 8 r_(2^(m+k)).

Monotonicity of r_M and minimality imply

    8 < 2^k/r_M <=16,  k=O(log m).

Thus delta<=2M/r_M and M>=16r_M d. The actual offset obeys

    ell/(M/r_M)=3r_M/2^k+r_M/2^m-r_M/M.

Its first term lies in [3/16,3/8). The upper-end margin is at least
3/(8*2^k), because 2^k-8r_M is a positive integer. Since 2^m dominates
r_M^2, the remaining positive term is eventually smaller than that
margin. Therefore

    M/(8r_M) <= ell <= 3M/(8r_M),                   (9)

which places q in the permitted first central window. The same input and
same estimates (2)-(7) survive this growing-b choice.

For a manageable high-mesh example, m=k=7 gives d8,M16384,r128,
g127,b125,p16129,h15875,q15873,N111111. Its decrement is exactly
2M/r=256 and M=16rd. This example is not asserted in the first central
window; (9) uses the separate minimal-k choice.

## Scope of the surviving question

The p/h sortedness and fine margin, even augmented with generic central
placement and fit inequalities, cannot imply a constant unweighted drop
charge. The common retained divisor g and slowly changing q-chain colors
are the mechanism. A complete prefix with additional generators can remove
it. Also the construction's h in (8) is not the aligned h=M-d+3=M-5.
No conclusion is drawn for that stricter mixer or the full proposed mixed
word. The latter still needs its own analysis.
