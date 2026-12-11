# Raised seed-first clusters have four genuine fixed-role banks per node

2026-10-19. Constructive joint continuation with root and actual-history.
This modifies the actual legal word, rather than assuming historical
roles for the old TG or SR words. It preserves one absolute-width gap
cluster and gives true fixed-role hosts. The whole MOVE admission is
still required; no improved final Shellsort bound is asserted here.

## RB1. The recursive input-independent word

Let d=2^J, R=bd+1, b>=1, and genuinely start holding <d,R>.
Run twice the new child word on (d/2,R), on all actual even runners.
At the odd phase visit z=3^(-1) mod d first. For the seed use its
least positive qualifying representative g (2g,3g already held),
skipping it if already held. Next visit the complete residue classes

    7 mod8, 5 mod8, 1 mod8, 3 mod8,

omitting z from its later class. Use any fixed computable priority
inside each class; restricted reflected Gray is one option. In each
7 or5 residue choose the UNIQUE representative in

    [R/3+4d, R/3+5d).

In each1 or3 residue choose the unique representative in

    [R/3+5d, R/3+6d).

Execute its literal complete insertion pass, or skip if held. The
following proof certifies its actual parents; these choices do not
look at the input array. For d2 use the sole least-qualifying seed;
for d4 use seed3 then the least-qualifying residue1. These bounded
bases each have at most two one-pass banks.

## RB2. Stable ALL-odd bound and real acquisition

The simultaneous induction is

    w_r <= R/3+6d       for every odd r,
    w_r <= 2R/3+12d     for every even r.                 RB2a

These bounds use the genuinely acquired Apéry representatives of the
actual prefix. The child odd bound at modulus e=d/2 supplies a real
doubled representative in EVERY even residue2u with u odd, of size
at most2R/3+6d. The seed therefore has least qualifying representative

    g_z <= R/3+4d,                                      RB2b

because its triple residue1 has the original representative R and its
double uses the child odd bound. The actual seed pass is matching.

For the7 class, write its triple residue t as z+2u mod d. Since
t=5 mod8 and z=3 mod8, u=1 mod4 is odd. The already performed seed
plus a retained doubled child odd representative gives a REAL t
representative of size at most

    (R/3+4d)+(2R/3+6d)=R+10d.

For any chosen7 representative g, 2g>=2R/3+8d and
3g>=R+12d. Both parents are therefore held before the bank starts.
For5, the triple residue is in the completed7 class and has a real
representative below R/3+5d; its double is again supplied by the child.
Thus every chosen5 pass is genuinely2g,3g-parented as well.

At this checkpoint every residue of classes7 and5 is represented by
an actually held gap below R/3+5d. Their THREE-fold sums cover every
odd residue, because

    7+7+7=5, 7+7+5=3, 7+5+5=1, 5+5+5=7 (mod8).

Each specified sum of full cosets fills its whole coset in Z/dZ,
including d8. Its actual representative has size below R+15d.
For a chosen1 or3 gap, 3g>=R+15d and its double is larger than the
retained child bound. These parents are held BEFORE EITHER final
bank, rather than borrowed from an unperformed final order.

The chosen odd representatives and seed all satisfy the first RB2a
bound. Two odd representatives cover every even residue and give the
second. The d2,d4 bases satisfy the same loose constants directly:
d2 uses the initial triple parent R, and d4 then uses the performed
seed for residue1's triple parent. This closes the genuine recursive
acquisition induction with constant6, with no constant depending on J.

The final conductor is at most2R/3+11d+1<=12R. Every new odd-phase
gap lies in[R/3,R/3+6d], using the same new-generator lower-bound
argument as NC2. The raised nonseed choices satisfy that lower bound
directly. All passes are matching, since each has its real2g,3g
parents; every previous held order persists.

## RB3. ALL pair and triple sums are held at each bank ENTRY

Fix one of the four class banks and let G be its full chosen support,
including any candidates skipped as already held. For any g,h in G,
(g+h)/2 has odd residue modulo the child modulus: all members of one
class are congruent modulo8. The retained doubled child odd bound
therefore gives a representative of g+h's residue of size at most
2R/3+6d. But g+h>=2R/3+8d. Hence

    g+h is genuinely held at bank entry.                 RB3a

For ANY THREE bank members, their sum has the same mod8 residue as
the corresponding triple parent. For7 that residue is5 and RB2's
seed-plus-child certificate bounds it by R+10d, whereas the sum is
at leastR+12d. For5 it is7, already held belowR/3+5d. For1 or3,
the earlier complete7/5 classes give a representative belowR+15d,
and the three actual members sum to at leastR+15d. Thus

    g+h+k is genuinely held at bank entry                RB3b

for ALL g,h,k in the same bank. In particular this covers repetitions,
so h+2g is held. To infer heldness from these comparisons of real
representatives, both numbers have the same residue mod d; their
nonnegative difference is a multiple of the original held d.

The child ALL-odd bound is essential. The old UC bound cheap on only
three odd classes would require a mod16 split and would not justify
RB3a for an arbitrary one-class pair.

## RB4. True ordinary historical fixed roles

At entry consider EVERY ordinary inverse edge at a distance in G.
Two such edges cannot form a directed path i->j->k: their total
distance is a held sum g+h, contrary to x_i>x_j>x_k. Thus each site
has only a source role or only a sink role in this entry inverse graph.

Run one actual matching g-pass in this bank and inspect any output
inverse h-edge. A single anti endpoint update is impossible by the
retained held order g+h, as in RA1. Double anti updates would imply
an old outer inverse at the held distance h+2g, impossible by RB3b.
With no anti updates its SAME physical h-edge was inverse on entry
and its old numeric interval contains its new interval. Therefore

    the ordinary inverse graph on ALL G-distances only loses edges.

This is an induction through the literal complete bank history.
No new endpoint can acquire the opposite role, and all successful
gates use the original fixed source/sink partition. The seed is its
own one-pass bank. There are consequently at most FIVE genuine
fixed-role banks per node: the seed and four class banks.

This statement deliberately differs from the false historical-v2-role
claim: RB3b supplies the THREE-term outer order which was missing
there. No binary-only projection or free intermediate permutation is
being substituted for the actual ordinary matching passes.

## RB5. Whole-word localization and the remaining common service

At physical recursion depth j, normalized d=q/2^j, all real gaps are
in[2^jR/3,2^jR/3+6q]. The total actual dependency length is at most

    T <= qR log2(q)/6+6q^2.

Thus the ONE persistent original-site support bank still has capacity
sum_i log2|O_i|<=N log2(1+2T)=O(N log q) for R=q+1, on every
ordinary length. The O(R) conductor also keeps the root CB bootstrap
available. Every node now offers real fixed-role hosts to HT6--HT13,
without paying a fresh import for an internally regenerated role.

These are constructive reductions, not the missing service inequality.
Restarting independent worst-case banks at every node would discard
the shared original stock, and a per-fixed-input random-color mean
would not establish an ALL-input deterministic word. The desired
next step is an actual whole-word admission for near-identical origin
supports / locally rank-thin gates, or an equally paid cross-node
Hall-strand embedding. The raised word leaves that obligation explicit.

Fresh independent literal validation is implemented in
scratch_route_transport_oct19b_raised_seed_banks.py. It recomputes the
whole current Apéry vector from the actual acquired generators, checks
each entry pair and repeated-triple certificate, and runs random genuine
Fix(q,R) entries through complete insertion passes. Its completed120
histories q2..32,b1/3/20 contained1008 matching passes,53573 real shifts,
and53648 bank-entry inverse edges. Every successive ordinary candidate
inverse graph was a subgraph of its predecessor and every real success
used the frozen entry source/sink sets. The all-size proof is RB2--4;
this diagnostic establishes no additional ordinary fee estimate.
