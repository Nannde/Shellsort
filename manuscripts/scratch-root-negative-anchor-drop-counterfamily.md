# Adding the mandatory negative anchor still does not pay the net-drop gate

2026-10-11. Independent continuation of the frozen exact-mixer counterfamily. This covers the concrete prefix [M-1,M-5,p], not all older sampled gaps. No Lean verification.

Use the exact-mixer parameters of the previous independent note: d=8, g=2^m-5, R=m, N=qR, k=M-1, h=M-5, q=Kg-2, p=(K+2)g. Start with the distinct lexicographic-color permutation x. Execute the complete k-sort and denote the output y. The subsequent h and p passes are inert, as justified below. Thus y is an actual entry state after the three complete passes [k,h,p] on one initialized distinct input.

For any finite input, a complete t-sort preserves every previously established s-sortedness. One proof uses binary thresholds with ordered padding: the binary sorter is coordinatewise monotone and commutes with joint translation of the full active interval. If b<=shift_s(b), then Q_t(b)<=Q_t(shift_s(b))=shift_s(Q_t(b)). Thresholding commutes with sorting. Applying this at all thresholds proves s-sortedness. Equivalently the r-th ordered statistic is monotone under coordinatewise domination in a common padded finite window; the entire translated active interval must be included. Since x is p/h-sorted, y is still p/h-sorted. In particular the actual h and p passes after k are no-ops.

Now k=4 modg. Every k-chain has length at most R, and its old colors advance by +4. If 4(R-1)<g there is at most one wrap. A chain without a wrap is already sorted. All old colors in a chain that wraps lie in the boundary set

\[
 E=[0,4(R-1))\cup[g-4(R-1),g).
\]

Therefore the number A of physical positions changed by the entire k-pass satisfies

\[
 A\le A_*:=8R\lceil N/g\rceil.
\]

For clarity, this counts physical sites whose distinct value changes, not merely individual swaps. The bound deliberately overcounts boundary phases.

The q-inversion count equals the complete q-pass shift count. Each changed input site participates in at most R-1 pairs in its q-chain, so

\[
 W_q(y)\ge W_q(x)-A_*(R-1).
\]

Also y and x differ in at most A_* sites. If a q-chain has no changed input sites its sorted output is identical for both inputs. There are at most A_* affected q-chains, each of length R; hence Q_q(y) and Q_q(x) differ at at most A_*R physical sites. A changed site belongs to fewer than ceil(N/8) ordinary I_8 pairs. Combining these site-edit bounds with the frozen H_* indicator bound gives

\[
 |I_8(y)-I_8(Q_qy)|\le H_*+A_*(R+1)\lceil N/8\rceil.
\]

Since q=Theta(M), a=3q-h>=M, g~2^m and R=m, the exact initial q-cost and these bounds imply

\[
 W_q(y)/N\ge (R-1)/2-O(R^2/g)\longrightarrow\infty,
\]

\[
 (8/a)|I_8(y)-I_8(Q_qy)|/N=O(R^3/g+R^2/M)\longrightarrow0.
\]

Every fixed CN+c(8/a)net-I_8-drop gate therefore still fails after the actual mandatory negative anchor, the exact aligned mixer, and a retained positive gap have all been executed on the same initialized input.

The prefix is explicitly [M-1,M-5,p]. It does not include the complete earlier word, all earlier dyadic bands, or all intervening quasiuniform central choices. Thus the result does not negate the full-prefix temporal packing route or a full-word upper bound. It does show that simply adding the mandatory negative anchor to the two-gap hypotheses is insufficient for this specific net-drop payment formula. The initial source is not assumed free after a longer preparation.
