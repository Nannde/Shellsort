# A normalized two-endpoint span potential is born on a retained-fine pass

Agent 61 supplement, 2026-10-11. The input family is retree's existing construction in scratch-agent-rank-normalized-retained-fine-birth-61.md. The new result here checks the distinct kernel rank-span divided by squared LCA size. It does not introduce a new source family, refute a controlled-birth Carleson theorem, or claim compatibility with a complete older prefix. The frozen four-color export files are untouched.

## 1. Why this normalization has the desired initial capacity

Use the full balanced dyadic rank tree on P leaves, with N<=P<2N. Write Lambda(a,b)=2^bit_length(a xor b), the size of the rank pair's LCA. Define

\[
\Phi_d(x)=\sum_{\substack{i<j\\i\equiv j\ (d)\\x_i>x_j}}
\frac{x_i-x_j}{\Lambda(x_i,x_j)^2}
=\sum_{J\text{ internal}}\frac{S_{d,J}^{RL}(x)}{|J|^2},
\]

where S_(d,J)^RL is the weighted rank span of d-inversions crossing J's two children. Every inversion is assigned to its unique LCA.

There are at most |J|^2/4 cross-child pairs, each of span less than |J|. Thus each node contributes at most |J|/4. Summing by tree level gives Phi_d<=P log_2(P)/4=O(N log N). This is a positive, genuine two-endpoint potential with the desired small static capacity.

## 2. Exact birth on retree's fitting family

Let M>=16 be dyadic, d=4, q=M-3,p=M+1,h=M-1. On positions0,...,M-1 assign

```
position: 0 1 2 4 6 M-5 M-1
rank:     0 1 5 4 2   6   3.
```

Fill the remaining positions by ranks7,...,M-1 in increasing positional order. Extend by x_i=i for M<=i<N, with N>=3q+1. Retree proved this input is p/h-sorted, satisfies the fine margin, and the complete q-pass swaps only ranks5 and3 at positions2 and M-1. The same source fits M=8192,r=128 with M>=16rd. Its only q-inversion is short, and its ordinary I_d is unchanged while linear S_d drops by M/2.

For the new Phi_d kernel, the exact drop is

\[
\boxed{\Phi_d(x)-\Phi_d(S_qx)
=-\frac14-\frac1{4M}-\frac2{M^2}< -\frac14.}
\]

Only pairs incident to a swapped endpoint change. The pair at source residue2 against rank2 contributes

\[
w(5,2)-w(3,2)=3/64-1/4=-13/64.
\]

At sink residue3, the pair against rank6 contributes w(6,3)-w(6,5)=-1/64, and the pair against rank7 contributes w(7,3)-w(7,5)=-1/16. These three contributions sum to -9/32.

Every remaining affected upper rank is c=9,13,...,M-7. Both lower ranks3,5 have the same LCA size with such a c, so its contribution is

\[
w(c,3)-w(c,5)=2/2^{2\operatorname{bit\_length}(c)}.
\]

If M=2^m, summing by dyadic rank block gives

\[
\sum_{c=9,13,\ldots,M-7}\frac2{2^{2\operatorname{bit\_length}(c)}}
=\sum_{j=3}^{m-1}2^{-j-3}-\frac2{M^2}
=\frac1{32}-\frac1{4M}-\frac2{M^2}.
\]

The subtraction removes the missing last rank M-3 of the final dyadic block. Add the -9/32 base contribution to prove the stated exact birth. Identity-tail ranks above M-1 produce no incident inversion and do not affect the formula.

## 3. Unweighted ancestor cancellation removes the available weighted credit

For a node J, its unweighted cross-child d-defect D_(d,J)^RL depends only on the spatial four-color word. Consider an elementary inverted swap whose rank LCA is W. At every proper ancestor J of W, both endpoints belong to the same child. Exchanging them leaves that node's entire four-color word unchanged, so D_(d,J)^RL is unchanged. The same holds at unrelated nodes. This is an exact consequence of the four-color state, irrespective of the swap's physical residues.

However the weighted cross-child span can change at these ancestors. An exterior rank c in the other child has different pair weights with endpoints a and b, even when their categorical colors are equal. The remaining credit is proportional to a-b times the exterior ordered residue count. It is precisely the rank-dependent mixed contribution lost by reducing the state to unweighted four-color counts.

The root's fine I_d-birth example illustrates the issue: local d-defects can be born, while proper-ancestor unweighted defects provide no drop and the linear span potential pays through changing weights against exterior ranks. Therefore ordinary M4 ancestor/descendant count cancellation does not itself pay residue-compatibility births. A weighted, channel-sensitive history state is required.

The present formula shows that dividing this weighted state by squared rank-node size does not automatically preserve the complete-pass monotonicity. It leaves open a bound that separately charges normalized births, as well as nonlinear states and extra prefix assumptions.
