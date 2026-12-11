# A bulk obstruction to long-gap ordinary-inversion efficiency

2026-10-11. Root completion and independent audit of the construction and
analytic draft saved by global_potential_bridge (gpt-6.1-sol/high). Its turn
stopped with service rate limiting before its stated companion verifier was
saved. That draft is preserved as provenance. This note and its new Root
verifier constitute the completed source/audit pair. No Lean verification
or unrestricted Shellsort optimum is claimed.

For every m>=1, set k=2m+1, q=2m, L=m+1 and P=kL. There is an explicit
permutation X of length P, both k-sorted and (k+1)-sorted, such that

    W_q(X)=m(m+1)(m+2)/3,
    Inv(X)-Inv(F_q X)=W_q(X).                              (BE1)

Every conceptual adjacent-q exchange in standard gapped insertion has
ordinary-inversion decrease exactly one. The ranks being exchanged need
not be consecutive; the condition is that no rank between them lies at an
intermediate physical position.

For arbitrary b>=1, concatenate b copies after adding jP to the ranks in
copy j. With N=bP, the resulting input has

    W_q/N=(k-1)(k+3)/(12k),
    [q W_q-(Inv(X)-Inv(F_q X))]/N
        =(k-2)(k-1)(k+3)/(12k).                           (BE2)

Thus W_q=Theta(Nk) while the shortfall from q-fold inversion payment is
Theta(Nk^2). In particular no universal constant C makes

    Inv(X)-Inv(F_q X) >= q W_q(X)-C N k                    (BE3)

valid on all consecutive-sorted entries. This is a counterexample to one
potential bridge, not a lower bound on all Shellsort words.

## Construction and retained sortedness

Read ranks in groups j=0,...,k-1. Group j has ranks Lj+ell, 0<=ell<=m,
and assigns them in this order to colors (j+ell) mod k. Put each rank in
the first unused physical site of that color. Every color occurs L times.
The resulting sequence is k-sorted by construction.

Let B_r(j) count color r among the first j complete groups. Then

    B_(r+1)(j)-B_r(j)
       =1_{((r+1) mod k)<j}-1_{((r-m) mod k)<j}.            (BE4)

Indices are cyclic. During the next group, a partial block of colors
adds +1 to this adjacent difference only at r=j-1 (cyclic). At this r,
the positive indicator on the right of BE4 is zero, so the new difference
is still at most one. A -1 change at the other end cannot violate that
upper bound. Hence at every rank cut A_(r+1)<=A_r+1 cyclically. This
implies all the required (k+1)-sorted cut inequalities, including the
weaker wrap inequality A_0<=A_(k-1)+2.

At complete group boundaries the differences BE4 are in {-1,0,1}.
Consequently B_(r-1)<=B_r+1 for r>=1. The additional q=k-1 wrap
condition is B_(k-1)<=B_0. For 1<=j<=k,

    B_(k-1)(j)=max(0,j-m),
    B_0(j)=1+max(0,j-m-1),

so it also holds; j=0 is immediate. The group labels floor(X_i/L)
are therefore nondecreasing along every q-chain. Two different rank
groups never exchange during the actual q pass.

## Exact within-group positions

Put u=max(0,m-j) and v=min(m,k-j). Counting the previous occurrences of
color (j+ell) mod k gives the physical position of rank Lj+ell:

    p(j,ell)=(k+1)j+ell,                 ell<u;
    p(j,ell)=km+j-q*ell,                 u<=ell<=v;
    p(j,ell)=(k+1)j+ell-k(m+1),          ell>v.             (BE5)

The middle interval is a reversed consecutive-rank block on a single
q-chain, with consecutive physical sites separated by q. The first
region occurs only for j<m; its q residues are 2j,...,m+j-1, all
different from the middle residue m+j. The last region occurs only
for j>m+1; its q residues run from j+m+1 through 2j-1 modulo 2m,
again all distinct and different from the middle residue. Each of these
other entries is a singleton of that group on its own q-chain.

Thus group j contributes exactly choose(v-u+1,2) moves. The block lengths
are 1,2,...,m,m+1,m+1,m,...,2, whose binomial sum is
2 sum_(s=1)^(m+1) choose(s,2)=m(m+1)(m+2)/3.

Only middle-block tokens move. Between two adjacent physical sites of
one such block there is no other token from that block. Tokens of other
groups have ranks outside the entire group interval; singleton tokens
from the same group have ranks outside its middle interval. This remains
true through the complete insertion pass. Therefore each exchanged pair
has no intermediate-position rank between its ranks. The exact identity

    decrease of Inv = 1+2*#{intermediate positions whose ranks
                            lie strictly between the exchanged ranks}

gives unit decrease for every actual exchange. This proves BE1.

## Repetition and scope

In an ordered concatenation all ranks in a later copy exceed all ranks
in an earlier copy. Both retained orders persist, there are no cross-copy
q inversions, and the q-chain insertion moves sum exactly. This proves
BE2 and the failure of BE3 as k grows. A larger ordered terminal tail
also preserves the one-block equality, although BE2 uses exact multiples
of P to state clean densities.

These entries are fixed by every prefix whose gaps lie in <k,k+1>, so
the obstruction applies to real chronological histories with that
retained information. It does not claim that arbitrary richer prefixes
can leave these entries unchanged. The universal unit-payment inequality
of section 289 remains valid and is sharp even in this bulk sense.

The independent verifier constructs the permutation directly from rank
colors, checks BE5, checks group-chain decomposition and both retained
orders, and executes literal adjacent-q insertion swaps. Every swap is
tested for the absence of an intermediate rank. Independently counted
inversions before and after confirm BE1, and ordered repetitions confirm
the exact BE2 densities. Finite checks audit the construction; the proof
above supplies the unbounded-parameter conclusion.
