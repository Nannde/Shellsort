# Canonical divisibility antichains and unique lowest-valuation circuit witnesses

2026-10-11. Independent analytic refinement of canonical-face circuits.
No frozen verifier or shared manuscript edited. This note extracts
per-circuit carry witnesses; it does not prove a global reuse bound.

Use the canonical face complex and additive circuits of
`scratch-agent-pratt-canonical-face-toggle-61.md`. The independently
derived predecessor-tree/postorder recurrence in
`scratch-agent-pratt-growth-tree-green-geometry-61.md` computes the same
fixed Green permutation, so all final faces and tails here agree with
that recurrence. The original rank tree and predecessor tree remain
distinct; no birth group is treated as a predecessor subtree.

## Every canonical face is a divisibility antichain

Let g<G be two coins of one canonical face. If G=mg with an integer
m>=2, then at the residual whose birth is g both coins are present.
Their sum is (m+1)g. Every integer n>=3 is a nonnegative combination
of 2 and 3: an even n uses only 2, and an odd n uses one 3 plus 2s.
Replace g+G by that combination of the Pratt generators 2g and 3g.
Both generators are strictly above g. All other residual coins are
also above g. This would represent the residual in S_{>g}, contradicting
birth g. Therefore no two face coins divide one another.

Write each coin g as 2^a3^b. Equal a or equal b would make the smaller
coin divide the larger. Hence each face has at most one coin at each
2-adic valuation and at each 3-adic valuation. If its coins are ordered
by increasing a, their b values decrease strictly:

\[
 a_1<\cdots<a_k,\qquad b_1>\cdots>b_k.           \tag{1}
\]

This property is stronger than the earlier no-repetition statement.
It does not characterize all faces: additional additive birth constraints
can exclude divisibility antichains from the canonical complex.

## Cancel common processed coins first

At a listed nongreen q-gate, the processed final-face parts satisfy
sum B_i-sum B_j=q. Cancel their common coins and put

\[
 U=B_i\setminus B_j,\qquad V=B_j\setminus B_i,
 \qquad\sum U-\sum V=q=2^a3^b.                  \tag{2}
\]

U,V are disjoint divisibility antichains of coins strictly greater
than q. U is nonempty; V is allowed to be empty. Their union is
nonempty. Let

\[
 r=\min_{g\in U\cup V}v_2(g),\qquad
 s=\min_{g\in U\cup V}v_3(g).
\]

Since the left side of (2) is divisible by 2^r3^s, necessarily
r<=a and s<=b.

## The unique lowest binary witness

Each side has at most one coin of 2-adic valuation r. After dividing
(2) by 2^r, every other term is even. Therefore:

* If r<a, the right side is even. The lowest-valuation coins must
  occur once on each side. There are unique x in U and y in V with
  v_2(x)=v_2(y)=r.
* If r=a, the right side is odd. Exactly one side has its unique
  lowest-valuation coin; the other has none at that valuation.

In the paired case write x=2^r3^c, y=2^r3^d. Disjointness gives c!=d.
With e=|c-d|, the exact carry depth is

\[
 v_2(|x-y|)=
 \begin{cases}
 r+1,&e\text{ odd},\\
 r+2+v_2(e),&e\text{ even}.
 \end{cases}                                    \tag{3}
\]

For odd e, 3^e-1 is 2 modulo 4. For even e, write e=2^t m with
m odd and t>=1; factoring repeated differences of squares gives
v_2(3^e-1)=2+t. Thus the lowest pair creates a uniquely located
binary carry, with explicitly determined depth. Other circuit terms
can cancel or interact with this carry at higher valuations.

## The unique lowest ternary pair below the target valuation

If s<b, the right side of (2), divided by 3^s, is 0 modulo 3.
There can be at most one nonzero lowest-valuation residue per side,
and each is plus or minus 1 modulo 3. A singleton cannot sum to 0;
there must be unique x in U and y in V at valuation s, and their
residues must agree. Write x=3^s2^c, y=3^s2^d. Agreement modulo 3
means c,d have the same parity. Disjointness then gives e=|c-d|
positive and even. The exact carry depth is

\[
 v_3(|x-y|)=s+1+v_3(e).                          \tag{4}
\]

Indeed e=2m and 2^e-1=4^m-1, whose 3-adic valuation is
1+v_3(m)=1+v_3(e), by repeated geometric-sum factorization.

When s=b, the lowest terms instead have the nonzero target residue
2^a modulo 3. A singleton or a pair with unequal residues can produce
it; there is no binary-style singleton conclusion at this endpoint.
The distinction avoids asserting a nonexistent unique ternary singleton.

## Relation to terminal backward tails and the remaining reuse problem

The same gate is backward in final Green-slot order precisely when

\[
 \sum(\beta_j\cap(h,q))-\sum(\beta_i\cap(h,q))>q.
                                                               \tag{5}
\]

After canceling the common tail coins, the positive right tail must
contain at least two coins: each individual tail coin is strictly
less than q, so a singleton cannot exceed q. Those coins also form
a divisibility antichain. Thus a backward gate has a processed carry
witness from (2)--(4) and an unprocessed antichain reserve from (5).

These witnesses are unique within the stated lowest-valuation case of
one circuit. They are not unique across different gates. The same
wire's processed coin or future tail membership can occur in several
circuits, and nothing in (1)--(5) makes those occurrences disjoint.
The discrete budget sum_w|beta_w|=C_h remains available, but assigning
that stock once per observed circuit without controlling reuse would
not prove an upper. A further structural bound must connect the first
activation of a processed carry to its later paid tail uptake, or show
that the conservative static source really has a larger infinite-family
order. Neither result is claimed here.

## Verification

`verify_agent_pratt_face_valuation_circuit_61.py` reconstructs the exact
canonical faces from births, checks every divisibility antichain and
its valuation ordering, and reads the registered filtered Green-wire
gate list. For every circuit it cancels common processed coins, checks
both lowest valuations, their forced placement, and the exact carry
depths. It also checks every terminal-backward gate has the strict tail
surplus.

The audit passes 22 full canonical complexes, 2420 face antichain pairs,
and 417 circuit extractions, plus h=243,729,1024. At h=1024 it checks
1438 circuits, including 502 paired binary minima, 936 binary singleton
minima, and 12 paired ternary minima. Counts include listed gates whose
comparisons are inactive; no eligible gate is silently treated as an
actual swap, and no asymptotic rate is inferred from these counts.
