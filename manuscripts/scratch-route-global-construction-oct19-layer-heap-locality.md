# Actual degree-layer heap regeneration is local apart from a constant toll

2026-10-19. New continuation toward the whole degree-DESC word. This
does not bound its worst moves. It isolates the real star regeneration
which remains to be paid, rather than assuming a layer is all-unit.

Let D_k={2^a 3^(k-a):0<=a<=k}. On physical sites [0,N), join two sites
when their positive distance belongs to D_k. For an ordinary permutation
x, define P_k(x) as the transitive closure of all its numerical order
relations on NONEDGES of this graph. Its incomparable pairs are allowed
edges. This is the same forbidden-comparison heap used in joint's
`scratch-joint-history-oct19-forbidden-poset-unit-pool.md`.

## A uniform nonedge three-walk bound

For h not in D_k, the number of ordered signed triples

    h=epsilon_1 g_(a_1)+epsilon_2 g_(a_2)+epsilon_3 g_(a_3),
    g_a=2^a 3^(k-a), epsilon_i in {-1,+1},

is at most 64. The same bound holds for negative h by sign reversal.
Consequently any two NONADJACENT physical sites have at most 64
length-three walks in the allowed-distance graph. Finite boundaries
can only delete such walks.

Here is an explicit bound, including repeated terms. Opposite signs
at an equal index cancel two terms, leaving h in +/-D_k, which is
excluded. Thus equal indices always have the same sign.

* Three distinct indices a<b<c have nu_2(h)=a and nu_3(h)=k-c.
  The extreme indices are fixed by h. For each of the four choices
  of their signs, the residual uniquely fixes the third signed term.
  At most 4*6=24 ordered triples result.
* If the smaller index a occurs twice and b>a occurs once, nu_3(h)
  fixes b. When b>=a+2, nu_2(h)=a+1 fixes a. When b=a+1, a=b-1.
  Hence there are at most two candidate a values, four sign choices,
  and three orderings, giving at most 24.
* If the larger index b occurs twice, nu_2(h)=a and nu_3(h)=k-b
  fix both indices; four sign choices and three orderings give 12.
* Three equal terms give h=+/-3g_a; nu_2(h) fixes a. For a fixed
  nonzero signed h there is at most one such ordered triple.

The resulting bound is 61, so 64 is a convenient uniform constant.
No S-unit finiteness theorem or hidden k-dependent constant is used.

## One adjacent-rank flip: all nonlocal activation has a witness

Suppose two adjacent numerical ranks occupy physical sites a,c with
|a-c| not in D_k, and exchange their values. Only ONE generating
relation of P_k changes: a<c numerically becomes c<a, or vice versa.
All other nonedge numerical comparisons stay the same.

Consider a pair u,v, BOTH outside {a,c}, which was comparable before
and becomes incomparable afterwards. Its direct comparison cannot be
a nonedge, so |u-v| belongs to D_k. Every old witnessing path must use
the one changed relation, say

    u -> ... -> a -> c -> ... -> v.

Because a,c were adjacent numerical ranks and u,v are outside them,
their numerical positions lie strictly below and strictly above both.
If u,c were a nonedge, the unchanged direct edge u->c followed by the
unchanged old suffix would survive the flip. Similarly, a,v cannot be
a nonedge. Therefore

    c -- u -- v -- a                                      (HL1)

is an allowed length-three walk. Different activated ordered pairs
give different walks. At most 64 incomparable pairs with both endpoints
outside {a,c} can therefore be created. Apply the same argument in
reverse to bound destroyed incomparable pairs by 64 as well.

Thus the external symmetric difference is at most 128. No assertion
is made that incident activation is constant: the genuine degree-layer
stars in joint's note show why those terms cannot be discarded.

If |a-c| belongs to D_k, this adjacent-rank flip changes NO nonedge
comparison, so the heap is unchanged exactly.

## A literal arbitrary-span exchange

For an actual exchange of keys A>B, let delta=A-B and let V be the
delta+1 physical sites occupied before the exchange by the ranks
B,B+1,...,A. Swapping A and B is a product of 2delta-1 adjacent
numerical-rank transpositions. Every intermediate transposition uses
two physical sites of this SAME V. This is only a proof decomposition;
it does not introduce extra Shellsort operations or uncharged passes.

At every intermediate step the preceding heap lemma applies to the
ordinary permutation. Consequently

    # newly incomparable pairs with BOTH endpoints outside V
       <=64(2delta-1),                                    (HL2)

and the external symmetric difference is at most 128(2delta-1).
When delta=1 and the actual gap is allowed, the exact bound is zero.

The orientation of every pair outside V is unchanged by the actual
exchange. Hence HL2 also bounds the increase of the inverted
incomparable-pair pool outside V. Its remainder is genuinely incident
to the numerical window, not an arbitrary global re-creation of a new
2N unit bank.

The required whole-history bridge remains the incident term. A crude
bound by |V| times the layer degree reintroduces the unwanted logarithm.
The continuing positive target is to pay those actual incident-star
activations using the degree-DESC / gap-DESC chronology and the SAME
keys' service history, with HL2 accounting for external activation.
This note alone makes no sub-Pratt claim.
