# Fixed-lag weighted inversions contract under every complete gap sort

Agent 61 continuation, 2026-10-11. These are finite all-input statements. No retained sortedness, periodicity, or protected interior is needed. The long-inversion charging question in section 4 is separate and remains open here. None of these statements is Lean verified.

## 1. Every single physical lag contracts

For a finite real array x of length N and a positive physical lag L, define

\[
A_L(x)=\sum_{0\le i<i+L<N}(x_i-x_{i+L})_+.
\]

If S_q is a complete ascending sort within every modulo-q chain, then for every q,L>=1,

\[
A_L(S_qx)\le A_L(x). \tag{1}
\]

In particular this holds separately for every lag, not only after summing lags or imposing a common retained residue class.

To prove (1), threshold x at an arbitrary real theta, with b_i=1[x_i>theta]. Extend b to all of Z by b_i=0 for i<0 and b_i=1 for i>=N. These padding values create no additional pair (i,i+L) of type (1,0). The infinite complete q-sort is well-defined: on each chain, b differs finitely from an ascending step function, so its sorted output is the unique step function with the same net number of ones relative to that reference. Its finite restriction is exactly S_qb; outside the array it remains the chosen padding.

The infinite sorting operator commutes with translation. It also contracts the Hamming distance between any two sequences with zero left tail and one right tail, whenever their distance is finite. Indeed, on each q-chain, two sorted outputs are step functions. Their Hamming distance is the absolute value of the difference in their finite net one counts, which is at most the original Hamming distance on that chain. Sum over chains. This is the same chain-count proof as the previously recorded finite Hamming nonexpansion, now applied to a sequence and its translate on Z.

Put (T_Lb)_i=b_(i+L). Telescoping gives

\[
\sum_{i\in\mathbb Z}(b_i-b_{i+L})=-L.
\]

All differences have finite support. Consequently the lag-L binary inversion count satisfies

\[
I_L(b)=\sum_i(b_i-b_{i+L})_+
=\frac{\|b-T_Lb\|_1-L}{2}.
\]

Commutation and Hamming contraction imply I_L(S_qb)<=I_L(b). Finally

\[
(x_i-x_j)_+=\int_{\mathbb R}1[x_i>\theta\ge x_j],d\theta,
\]

and thresholding commutes with complete sorting. Integrating the binary inequality proves (1), including arrays with ties. For integer ranks, the integral is a finite sum of thresholds.

## 2. Exact local cancellation, with the padding included

For a binary threshold b, a lag L, and a q-chain residue a, let

\[
P_{a,L}=\#\{i\equiv a\pmod q:b_i=1,b_{i+L}=0\},\qquad
M_{a,L}=\#\{i\equiv a\pmod q:b_i=0,b_{i+L}=1\}.
\]

The counts use the padded infinite sequence, so both are finite. After sorting, the two compared sequences restricted to this chain are ascending step functions. Their positive mismatch count is exactly

\[
P'_{a,L}=(P_{a,L}-M_{a,L})_+.
\]

Thus the loss is an identity:

\[
I_L(b)-I_L(S_qb)=\sum_{a=0}^{q-1}\min(P_{a,L},M_{a,L}). \tag{2}
\]

Negative mismatches that cross a finite-array boundary must be included. Restricting M to pairs with both endpoints in [0,N) would give the wrong identity. It suffices to enumerate i=-L,...,N-1, because outside that interval both bits agree.

## 3. Weighted defect potentials

For any nonnegative lag weights w_k, define

\[
V_{d,w}(x)=\sum_{1\le k\le(N-1)/d}w_k A_{kd}(x).
\]

Every complete gap sort contracts this potential, and its exact loss is

\[
V_{d,w}(x)-V_{d,w}(S_qx)
=\int_{\mathbb R}\sum_k w_k\sum_a\min(P_{a,kd}(\theta),M_{a,kd}(\theta)),d\theta. \tag{3}
\]

In particular the rank-span defect S_d=sum_k A_(kd) and the mixed position/rank-span defect T_d=sum_k k A_(kd) are universally nonincreasing. Binary I_d is also universally nonincreasing, because it equals S_d for a binary array. The distinct-key unweighted I_d is different: it is a sum of pair inversion indicators rather than a sum of threshold inversion counts, and it can increase.

## 4. Exact scope of the unresolved charge

The retained p/h certificate maps each long q-inversion (i,i+tq) to an existing d-inversion, with bounded multiplicity, when p=q=1 mod d, h=3 mod d, and 3q-h>=2(p-q)_+. For general real keys it bounds the weighted span of the long q-inversions by 3S_d(x). It does not yet bound that span by S_d(x)-S_d(S_qx).

Equation (3) identifies the precise extra ingredient: the mapped positive mismatches need opposite mismatches on the same q-chain, and their multiplicities must be controlled. Merely establishing that each positive mismatch has some opposite mismatch somewhere is insufficient. Likewise monotonicity alone only offers the initial rank-span capacity, which for rank permutations can be of order N^3/d.

Finite binary searches described in the independent verifier test the conjectural drop charge. Any success in those searches is finite evidence, not a proof of the charge or a full-word complexity bound.

## 5. The fine unweighted birth consumes weighted span exactly

Use the root birth family p=M+1, h=M-d+3, q=M-d+1, N=q+2d+1, with raw value 3 at 0,h,p, value 1 at q, value 2 at q+2d, and value 0 elsewhere. Lift by (N+1)raw_i+i and rank once. Put m=(q-1)/d. The only q-inversion swaps positions 0 and q. Root's unweighted count is m+4 before and m+5 after.

The ranks at positions q,q+2d,0,h,p are N-5,N-4,N-3,N-2,N-1. The d-chain of position 0 has m+2 later positions, all raw-zero keys. Replacing rank N-3 by N-5 decreases the inversion span against every such key by 2. In the d-chain of position q, the moved rank N-3 creates only the inversion against rank N-4 at q+2d, of span 1. Earlier keys are smaller and the next rank at p is larger. Therefore

\[
S_d(x)-S_d(S_qx)=2(m+2)-1=2m+3. \tag{4}
\]

One can also enumerate the initial span:

\[
S_d(x)=\frac{d(m+1)(m+2)}2+d+9.
\]

The zero-residue chain contributes d(m+1)(m+2)/2+5, the inversion from h to h+d contributes d+1, and the inversion from p to q+2d contributes 3. Thus a distinct-key inversion-count birth of 1 is accompanied by a weighted-span loss of 2m+3, which tends to infinity with M/d. This explains this family only; it is not a general cost/drop charge.
