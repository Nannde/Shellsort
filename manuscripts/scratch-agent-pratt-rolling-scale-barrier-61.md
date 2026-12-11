# Pratt rolling old-cross score: a rigorous large-gap scaling barrier

2026-10-10. Independent note; main manuscript unchanged.

The finite rolling-cut data should not be extrapolated to a uniform
linear-in-B score at a fixed relative dyadic gap. Such a statement is false.
This note proves the obstruction and locates a necessary scale window.

Let B=D=2^k, use the complete descending Pratt word, and let X_h be the
cross-original-birth-band old-old inversion count at gap h, as in
`scratch-agent-rolling-birthcuts-61.md`. Let m_h be the number of earlier
legal Pratt gaps, namely the count of 2^a3^b in (h,B), and define

\[
 A_h=\left\lfloor\frac{B-1}{h+1}\right\rfloor.
\]

Every old endpoint u<B is a sum of earlier gaps, each at least h+1.
Every such representation uses at most A_h summands. Counting multisets
of at most A_h members from m_h generators gives

\[
 |S_{\rm before}(h)\cap[0,B)|\le\binom{m_h+A_h}{A_h}.
\tag{P1}
\]

Coin representations need not be unique, so this is an upper bound. It
includes endpoint zero via the empty multiset. No numerical-semigroup
conductor estimate is assumed.

The completed 2h/3h parents make every actual h-chain inversion an
adjacent-chain inversion, and those inverted edges form a matching.
Every X_h edge uses two old positions. Hence

\[
 \boxed{X_h\le\frac12|S_{\rm before}(h)\cap[0,B)|
       \le\frac12\binom{m_h+A_h}{A_h}.}
\tag{P2}
\]

This also bounds any valid union score restricted to old-old pairs.
Selecting only recently born boundaries cannot evade the same inventory.

For any fixed integer r>=1 and h=B/2^r,

\[
 A_h\le2^r-1,
 \qquad m_h=O_r(\log B).
\]

For the second estimate, fix b. The permitted a satisfy
log_2 h-b log_2 3<a<log_2 B-b log_2 3, an interval of length r;
there are at most r+1 choices of a, and O(log B) possible b. Thus

\[
 X_{B/2^r}=O_r((\log B)^{2^r-1})=o(B).
\tag{P3}
\]

In particular, for no fixed r can X_{B/2^r}>=cB hold at infinitely many
powers-of-two B for a fixed c>0. This is an actual asymptotic obstruction,
not merely a failure of a proposed proof.

## A growing relative depth is necessary

The crude global m_h=O((log B)^2) suffices for a uniform consequence.
If B/h<= (log B)^(1-epsilon), where epsilon>0 is fixed, then A_h is at
most that quantity and

\[
 \log\binom{m_h+A_h}{A_h}
 \le A_h\log(e(m_h+A_h)/A_h)
 =O((\log B)^{1-\epsilon}\log\log B)=o(\log B).
\]

Consequently X_h<=B^{o(1)} uniformly in that region. A stage with
X_h>=cB, if one exists asymptotically, must therefore have

\[
 \frac Bh>(\log B)^{1-\epsilon}
 \quad\text{eventually for every fixed }\epsilon>0.
\tag{P4}
\]

For a dyadic h=B/2^r this means r is at least
(1-o(1)) log_2 log B. Equation (P4) is necessary, not sufficient; no
linear score is proved in the remaining window.

## Why the finite apparent plateau is inconclusive

Using the O(B * number-of-passes) disjoint-matching color recurrence,
the pure dyadic target h=B/64 has the following exact X_h values:

| B | h | X_h | X_h/B |
|---:|---:|---:|---:|
| 8,192 | 128 | 1,164 | 0.1421 |
| 16,384 | 256 | 2,302 | 0.1405 |
| 32,768 | 512 | 4,511 | 0.1377 |
| 65,536 | 1,024 | 8,979 | 0.1370 |
| 131,072 | 2,048 | 17,582 | 0.1341 |
| 262,144 | 4,096 | 34,949 | 0.1333 |

These finite values look nearly proportional to B, but (P3) proves that
the fixed-depth ratio tends to zero. The polynomial degree in its coarse
bound is 63, so this obstruction can be invisible at practical B. The
numbers do not establish a moves lower or a density of linear-cost stages.

## Small-gap barrier and a sub-pass-count upper on the total cross score

There is a second independent barrier. For a single current binary rank
cut, each h-chain has at most one binary inversion at distance h. Two such
edges in the same chain would give a binary inversion at distance at least
2h, contradicting the completed 2h/3h parent sorts. Every longer binary
inversion is likewise impossible. Thus one cut charges at most h pairs.
There are at most m_h numerical birth boundaries separating two old bands.
Union counting therefore gives

\[
 \boxed{X_h\le h m_h=O(h(\log B)^2).}
\tag{P5}
\]

In particular, if h=o(B/(log B)^2), then X_h=o(B). A linear-score stage
must obey both (P4) and h=Omega(B/(log B)^2). These are necessary
conditions; they do not supply a lower in the remaining window.
For a dyadic h=B/2^r with X_h>=cB, fixed c>0, the necessary depths are
therefore between (1-o(1)) log_2 log B and 2 log_2 log B+O_c(1).

Equations (P2) and (P5) also give the analytic total bound

\[
 \boxed{\sum_{h\text{ Pratt}}X_h
            =O(B\log B\log\log B).}
\tag{P6}
\]

To prove it, put L=log B and split at H_lo=B/L^3 and H_hi=B/L^(1/2).
For all large gaps h>=H_hi, A_h<=sqrt(L), so (P2) is bounded uniformly
by exp(O(sqrt(L)log L))=B^{o(1)}. Summing O(L^2) gaps contributes
B^{o(1)}=o(B).

For intermediate gaps H_lo<h<H_hi, fix b. The allowed a occupy an
interval of length O(log L), and b has O(L) choices. Thus there are
O(L log L) gaps in this interval. The matching bound X_h<=B/2 charges
O(B L log L) in total.

For small gaps h<=H_lo, use m_h=O(L^2) and

\[
 \sum_{2^a3^b\le H}2^a3^b
 \le 2H(1+\lfloor\log_3 H\rfloor)=O(H\log H).
\]

The inequality follows by fixing b and summing the powers of two, whose
total is less than twice their last value. Hence the small-gap part is
O(L^2 H_lo L)=O(B). The three parts prove (P6). Integer cutoff rounding
does not affect these estimates.

This is a bound on the canonical rolling birth-boundary certificate and
on its cross-original-band old queue term, not on the full canonical
orbit. Its same-band old queue contribution Y_h is not covered. No
O(B log B log log B) upper on actual insertion moves follows.

The remaining research target is a lower in a scale window whose relative
depth grows with B, or a sum over many such scales. Recently born masks
remain a valid common-history certificate, while (P6) constrains the total
gain available from the unrefined birth-band rolling cuts.
