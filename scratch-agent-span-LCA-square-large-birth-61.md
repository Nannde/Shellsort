# Span divided by LCA square also has an exact large birth

This supplements the frozen all-input alternating-half source without
editing that source or its verifier. It is not a retained-fine or
complete-prefix large-birth theorem.

Use N=2^m, k=N/2, q=k, and the exact source A/output B from
scratch-agent-rank-normalized-large-birth-61.md. The pass makes W=N/4.
Define

    Phi(A)=sum_{i<j,A_i>A_j} (A_i-A_j)/L(A_i,A_j)^2.

At rank-LCA width 2, the opposite-parity internal export contributes k/8.
At every larger internal width w, the opposite-parity cross-child pairs
have total rank gap w^3/16. After division by w^2, their contribution is
w/16 per node, hence k/16 per rank-tree level. There are m-2 such levels.
Thus the internal positive contribution is

    k/8+(m-2)k/16=N m/32.

Every old cross-half pair has LCA width N. Let r=k/2. Their total rank
gap is

    2k r^2 + sum_{odd t<k}(k-t)t
      = k^3/2 + k^3/12 + k/6
      = 7k^3/12+k/6.

Divide by N^2 to obtain old cross-half potential

    7N/96+1/(12N).

The exact complete-pass birth is consequently

    Phi(B)-Phi(A)=N(3m-7)/96-1/(12N).                 (1)

It is positive for m>=3 and Theta(N log N), while W=N/4. Thus the
straightforward span/LCA-square repair also lacks an all-input O(N)
positive-birth budget. It has O(N log N) total capacity: at each dyadic
node the full cross-child rank-gap sum is w^3/8, which contributes w/8
after normalization, for O(N) per rank-tree level.

The separate high-fit retained-fine birth for this kernel has been derived
by anchor_61 using the retained source from this agent; it is not needed
for the all-input identity (1).
