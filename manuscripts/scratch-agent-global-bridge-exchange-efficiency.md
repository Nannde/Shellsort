# Consecutive retained orders do not force efficient long-gap exchanges

2026-10-11. Independent analytic scratch. No registered sources, Lean files,
or high-school guides were changed. This is an explicit growing-arity
counterfamily, not a general Shellsort lower bound or a matching construction.

## Exact theorem

For every integer m>=1 put k=2m+1, q=k-1=2m, L=m+1 and P=kL.
There is an explicit P-element permutation X which is both k-sorted and
(k+1)-sorted and whose complete standard gap-q insertion pass satisfies

    W_q(X) = m(m+1)(m+2)/3,
    Inv(X)-Inv(F_q X) = W_q(X).

In fact every successful elementary adjacent-q exchange decreases ordinary
inversions by exactly one. For any t>=1, concatenate t copies of X, adding
bP to all ranks in copy b. This gives an actual N=tP element input with
the same retained orders and

    W_q/N = (k-1)(k+3)/(12k),
    [q W_q - (Inv(X)-Inv(F_q X))]/N
        = (k-2)(k-1)(k+3)/(12k).

Consequently the moves are Theta(Nk), but the deficit in a proposed
q-fold inversion-payment inequality is Theta(Nk^2). These inputs can be
actual entries after any prefix of gaps from <k,k+1>, since those passes
are all inert. This does not assert reachability after arbitrary richer
prefixes.

## Construction by ranks

Reveal ranks 0,...,P-1 in k groups indexed j=0,...,k-1. In group j reveal
the L colors

    j, j+1, ..., j+m       (mod k),

in that order. Put each new rank at the first unused physical position
of its color modulo k. Each color occurs L times, so exactly the P
positions are filled. Equivalently rank Lj+l, 0<=l<=m, has color
(j+l) mod k. This completely specifies an ordinary permutation.

For example, m=2 gives k=5,q=4 and

    X=(0,1,2,5,8,11,3,4,7,10,13,14,6,9,12).

Its four q-chains are (0,8,7,6), (1,11,10,9), (2,3,13,12), and
(5,4,14). Their eight inversions are removed at eight units of ordinary
inversion decrease.

## The two retained orders

The color-filling rule makes X k-sorted. Write B_r(j) for the number of
occurrences of color r in the first j complete groups. During group j,
after l entries, the height is

    A_r=B_r(j)+1_{(r-j mod k)<l}.

All residues here are modulo k. The cyclic adjacent differences of B are

    B_(r+1)(j)-B_r(j)
      =1_{(r+1 mod k)<j}-1_{(r-m mod k)<j}.

For l>0 the partial group adds +1 only at r=j-1 and -1 only at
r=j+l-1. At r=j-1 the first positive indicator in the displayed formula
is zero. Hence A_(r+1)-A_r<=1 at every rank prefix. This includes cyclic
r=k-1; at final j=k all heights are L. The usual prefix-height criterion
for (k+1)-sortedness requires A_(r+1)<=A_r+1 for r<k-1 and
A_0<=A_(k-1)+2. Both follow. Thus the construction is simultaneously
k-sorted and (k+1)-sorted, including all finite boundaries.

## Different groups never exchange

At a complete group boundary B_r(j), the displayed difference lies in
{-1,0,1}. Therefore B_(r-1)<=B_r+1 for r>=1. The exceptional carry-free
condition for q=k-1 is B_(k-1)<=B_0. For 1<=j<=k,

    B_(k-1)=max(0,j-m),
    B_0=1+max(0,j-m-1),

which proves this last condition; j=0 is immediate. Thus at every group
boundary its low-rank set is q-sorted. Equivalently the group labels
floor(X_i/L) are nondecreasing along every q-chain. No q-chain inversion
uses two different groups, and a complete q pass never exchanges them.

## All within-group inversions and their exact count

Let p(j,l) be the position of rank Lj+l. Put

    u=max(0,m-j),   v=min(m,k-j).

Counting previous occurrences of its color gives

    p(j,l)=(k+1)j+l,                 l<u;
    p(j,l)=km+j-q l,                 u<=l<=v;
    p(j,l)=(k+1)j+l-k(m+1),         l>v.

The first region can occur only for j<m, the third only for j>m+1.
The middle region lies in one q-chain and presents consecutive ranks in
reverse order. The other regions have distinct q residues, each different
from that middle chain: in the first region the residues are
2j,...,m+j-1, below the middle residue m+j; in the third region they are
j+m+1,...,2j-1 modulo 2m, following the middle residue m+j. Thus these
other entries are singletons within this group on their q-chains.

The only group-j q-chain inversions therefore form a reversed consecutive
rank block of length n_j=v-u+1. The list of lengths is

    1,2,...,m,m+1,m+1,m,...,2.

Consequently

    W_q=sum_j binom(n_j,2)
       =2 sum_(n=1)^(m+1) binom(n,2)
       =m(m+1)(m+2)/3.

Every successful elementary exchange stays inside one of these middle
blocks. Between its physical endpoints, which are distance q apart,
there is no other token of that block. Tokens from another group have
ranks outside the entire group interval; the singleton tokens in the
same group have ranks outside its middle interval. This remains true
throughout insertion, since only middle-block tokens exchange. Hence
there is no intermediate physical token with rank strictly between the
two exchanged ranks. The exact ordinary-inversion exchange identity

    drop Inv=1+2 #{intermediate tokens with rank between the endpoints}

is therefore one at every actual successful exchange. Summing proves
the claimed equality of inversion decrease and shifts. The exchanged
ranks need not themselves be consecutive: it is the absence of an
intermediate-position rank between them that gives unit decrease.

## Ordered repetition and scope

An ordered concatenation preserves every forward sortedness relation
which holds within a copy, since all ranks of a later copy are larger.
It creates no cross-copy inversions, including within q-chains. Complete
q insertion therefore has exactly the sum of the within-copy shifts,
and still unit ordinary-inversion decrease per successful exchange.

For every fixed C, the candidate bound

    Inv(X)-Inv(F_q X) >= q W_q(X)-C N k

fails for all sufficiently large odd k. More generally this family
requires an Omega(Nk^2) correction to a q-fold payment rule. Any purely
multiplicative improvement over the universal unit payment also fails
on this retained class, even though q tends to infinity and W_q/N tends
to infinity. This is a limitation of that potential bridge, not of every
multiscale algorithm. A useful positive bridge could exploit richer
retained history, history-dependent reserves, or a different potential.
The arbitrary fixed-word matching complexity remains unresolved.

The companion scratch-agent-global-bridge-exchange-efficiency.py checks
the explicit position formula, both retained orders, the group-chain
decomposition, and literal standard insertion exchanges. Its JSON audit
records the finite verification; the theorem above is proved uniformly.
