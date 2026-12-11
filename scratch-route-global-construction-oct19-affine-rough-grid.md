# An acquired affine grid above the original small anchors

2026-10-19. New constructive route, separate from the pure smooth
parent lattice and from the excluded small-gap ternary columns.
All statements below retain one ordinary input and complete passes.
Its improved total ordinary fee is still open.

Let q=2^m, R=q+1, and assume both q and R are genuinely held.
Fix1<=T<=m and put h_t=q/2^t. A finite word requests

    g_(t,j)=R+h_t 3^j,
    t=1,...,T, and within each row j=J,...,0.       (AR1)

Choose J so that3^(J+1)>=q^2. Requests already in the retained
semigroup, or beyond N, are inert and may be left in the word.
No input-dependent choice is required. Before row t the old actual
orders give

    2g_(t,j)=R+g_(t-1,j),
    3g_(t,j)=2R+g_(t,j+1).                         (AR2)

Row0 elements R+q3^j belong to the INITIAL <q,R>. The upper missing
column g_(t,J+1) belongs to the same initial semigroup: its value
exceeds q(q-1), the conductor of <q,q+1>. Therefore every actual
request is matching, including the first request of every row.
All helpers in AR1 exceed q. Thus copying a hard source into physical
blocks of length less than q makes EVERY request inert, instead of
creating the small-gap completed hierarchy obstruction.

## A shared growing postcondition

After the rows finish the actual retained semigroup contains

    q, R, R+q/2, R+q/4, ..., R+q/2^T.              (AR3)

Put h=q/2^T. The available residues modulo q include1 and

    c_v=1+h2^v, 0<=v<T.

Greedily represent any a in[0,q) by the c_v in decreasing v order,
then by copies of1. Each c_v is used at most once: initially a<q<
2c_(T-1), and after passing the preceding coin the current remainder
is less than c_(v+1)=2c_v-1. The final remainder is less than c_0,
and hence uses at most h copies of1. Thus this representation uses
at most h+T coins altogether. Lift1 to R and c_v to R+h2^v, which
are all genuinely retained generators in AR3. If there are k coins,
their ACTUAL lifted sum is exactly

    kq+a <=q(h+T)+q-1.                            (AR4)

These are actual Apéry candidates, not fictitious small gap orders.
Adding the retained q gives a cofinite bound

    c(S_after)<=q(h+T).                           (AR5)

Taking T approximately(2-a)log_2 q buys c(S_after)=O(q^a+qlogq)
for every fixed1<a<2. This long-gap acquisition genuinely changes
support: the orders R+h_t are rough affine translates, and their
parent identities use the actually retained R. Neither subtracting
R from a held gap nor treating h_t itself as held is permitted.

There are O(T logq) matching requests, yielding the honest baseline

    W<=O(N T logq),  C<=O(N T logq).               (AR6)

The fixed-a choice still gives log-squared cost. AR5 alone therefore
does not meet the paid compressor target. The possible gain is in
the SAME R-runner/rank-path history across rows, not in charging an
independent worst source to each translated column.

For the actual canonical Q=R-head process, h_t need not be held.
Nevertheless each rank event has a well-defined head queue modulo
h_t because R is held. Every AR1 exchange shifts its physical
residue by R modulo h_t. A unit numerical exchange has an explicit
adjacent-queue effect, but nonunit complete passes can change the
departure logarithm in either direction. Consequently no logarithmic
capacity or residue congruence is being promoted to a move charge.
The missing result is a true shared batch fee for these ordinary
services, or a better interleaving of this growing affine dictionary.
