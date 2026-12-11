# Canonical birth queues: an exact multicolor decomposition and its entry-pool limit

Date: 2026-10-10. Independent scratch. Shared main file unchanged.

This note studies the actual canonical semigroup-birth input, not a
worst-case maximization over arbitrary permutations. It gives an exact
stage recurrence retaining old-old inversions omitted by the Green
creation ledger. It does not prove an asymptotic Pratt moves lower.

## 1. Definitions

Let q_0,...,q_(s-1) be any positive gap word on B positions. Set
S_j=<q_0,...,q_(j-1)>, I_j={x:B-1-x in S_j}, and t_j=|I_j|.
Let E_j=I_(j+1)\I_j. Give physical positions the canonical initial
ranks by lexicographic order of

    (tau(B-1-x),x),

where tau is the first semigroup-prefix membership time and endpoints
still unborn at S_s form the final group. Every birth group is a
contiguous rank interval, initially physical-increasing.

## 2. Future birth groups keep their token identities

### Lemma 1 (strong future-band invariance)

Immediately before pass j, every token whose birth time is at least
j+1 is still at its **original physical position**. Only the old ranks
0,...,t_j-1 may have moved, and they occupy exactly I_j.

Proof: each future birth group K_l, l>=j+1, has physical set
I_l\I_(l-1). Both cuts are sorted for every gap q_i with i<j, because
q_i belongs to S_(l-1). Thus none of these actual earlier passes swaps
a token across either group boundary: its binary cut has zero chain
inversions. Inside the group the initial ranks are physical-increasing,
so an earlier pass cannot perform an inverted same-group swap either.
Induction leaves every group token at its original position. The old
set I_j is fixed by its threshold as in the shared-birth theorem. QED.

The final unborn group is treated by the same argument; it is bounded
below by I_s and above by the full physical set. Gaps larger than B,
repeats and cardinality-zero new groups require no exception.

## 3. Exact Green plus old-queue stage identity

Let Q_j be the current ranks 0,...,t_j-1 read along physical positions
of I_j in increasing physical order. It is a permutation of the old
rank interval. For x in I_j, let a_j(x) denote its current queue rank.
Define

    L_j=# {x<y in I_j: q_j divides y-x,
                            a_j(x)>a_j(y)}.          (1)

### Theorem 2 (exact stage cost)

For the actual canonical birth input,

    kappa_(q_j)=Gamma_(q_j)(S_j;B)+L_j.              (2)

Proof: by Lemma 1 the new group E_j consists of unchanged original
tokens, in physical-increasing rank order, above all old ranks.
All groups born after j+1 stay untouched even during pass j: both
bounding cuts contain q_j in their semigroup, and their internal order
is increasing. Thus only the active set I_(j+1) can participate in
inversions.

Within the active set, old-old inversions are exactly (1); new-new
inversions are zero. Old/new inversions are precisely new positions
before old positions in the same q_j-chain. The old low mask is still
I_j. Every Green high endpoint outside S_j but above an old source
at a q_j-multiple is newly in S_(j+1), so it belongs to E_j, not a
later group. Hence the cross count is exactly Gamma. Complete gapped
insertion costs exactly its chain inversion count, giving (2). QED.

The L_j term includes both old tokens in the **same** original birth
band and tokens from **different** old birth bands. Calling it simply
same-band cost would lose an essential part of the multicolor dynamics.

### Exact queue transition

The initial queue Q_0 has the single lowest rank at endpoint zero.
To obtain Q_(j+1), assign Q_j to I_j, and assign consecutive new ranks
t_j,...,t_(j+1)-1 to E_j in increasing physical order. For each q_j
residue chain, sort the values on its active positions in I_(j+1).
Read the result along increasing physical positions of I_(j+1).
That is exactly Q_(j+1); outside active groups can be ignored.

This is a deterministic fixed-input recurrence. It uses O(B) state,
not factorial local-order enumeration. It is not a closed semigroup-only
formula: Q_j remembers the actual multicolor routing that S_j loses.

## 4. Pratt passes are disjoint adjacent-chain matching updates

For the complete descending Pratt word, each target h has every legal
multiple kh with k>=2 in its completed prefix closure, by the earlier
2h,3h representation. Therefore a current h-chain inversion can occur
only between adjacent positions i,i+h. Two successive adjacent edges
cannot both be inverted, since that would imply an inversion at distance
2h. The inversion edges in each chain are thus disjoint.

### Corollary 4.1 (linear-scan exact update)

For canonical Pratt birth input,

    L_h=# {i: i,i+h in I_before(h), x_i>x_(i+h)}.

The pass swaps each such old-old inversion edge and the Green
old/new edges once, as a matching. All farther pairs are already sorted.
One scan and the matching updates compute the complete stage cost.
This gives O(B) work per pass and O(B) queue memory for this fixed input.

The canonical Green sum is exactly B-1, but the queue terms can be much
larger. For B=5 and word (3,2,1), actual stage costs are (1,2,2), whereas
Green charges are (1,2,1). The old queue supplies the final extra move.

## 5. A rigorous entry-pool bound for original birth bands

Partition ranks into the contiguous original birth bands K. Initially
there are no same-band inversions. Use section 111's injective inversion
particle transport. A particle's rank interval can enter a single band
K at most once: after it lies inside K, all descendants remain in K.
Let A be the total number of particles that first enter any band.
Every same-band swap retires the particle of its swapped pair, so

    M_same <= A.                                    (3)

An entry into K is created only by a cross-band swap. If swapped ranks
are a>b at positions i<j, its entry count is exactly

    #{i<k<j: x_k<b and band(x_k)=band(b)}
    +#{i<k<j: x_k>a and band(x_k)=band(a)}.           (4)

This is the old-parent/new-child interval rule; different newborns use
different parent particles. It is a rigorous upper inventory, not a
moves lower.

Let X(x) count inversions whose endpoints lie in different bands.
The indicator of crossing at least one birth boundary is an
interval-inclusion-monotone weight. Same-band swaps leave X unchanged.
A cross-band swap decreases X by

    1 + its entries from (4)
      +#{intermediate b<c<a in either endpoint band}
      +2#{intermediate b<c<a in other bands}.        (5)

Thus cross swaps and the entry pool can be paid by initial X. For the
canonical input initial X equals its full ordinary inversion count
C_tau, so this alone returns an O(B^2) upper, not O(B log B).
A sharper bound requires information on actual queue routing or parent
interval capacities, not merely monotonicity of the crossing inventory.

## 6. Entry count can be large while actual same-band moves are constant

The reverse inequality to (3) is false even for a legal three-pass
schedule and initially physical-increasing rank bands.

Let m>=5 be odd, B=m+2, and take input

    (m+1,1,2,...,m,0).

Use bands {0}, {1,...,m}, {m+1}, all individually physical-increasing.
Execute decreasing gaps

    (m,(m+1)/2,1).

The first m-pass has exactly two cross-band swaps: m+1 with m,
and 1 with 0. The middle band becomes

    (m,2,3,...,m-1,1)

in its physical position order. It has 2m-3 new inversion particles;
the first swap contributes m-1 entries and the second contributes m-2.

At h=(m+1)/2, the only reversed chain is positions (0,h,m+1) with
ranks (m,h,1), costing three same-band insertion swaps. All middle-band
ranks are now in physical increasing order; its entire entry pool has
been retired with only three swaps. The final gap-1 pass fixes only
the adjacent pairs (1,0) and (m+1,m), costing two cross-band swaps.
Total moves are seven, independently of m.

Hence A=2m-3 but M_same=3. The example is an arbitrary three-band input,
not claimed to be the canonical semigroup-birth input of that word.
It disproves using the abstract entry-pool count as a same-band moves
lower without a new structural hypothesis. One swap can retire many
inside-rank particles, which is precisely the missing conversion.

## 7. Pratt numerical evidence and the unresolved asymptotic claim

Independent exact integer simulations of the canonical Pratt birth input
gave:

| B | passes | actual moves | moves/B | moves/(B log2 B) |
|---:|---:|---:|---:|---:|
| 128 | 21 | 372 | 2.906 | 0.415 |
| 1024 | 40 | 5141 | 5.021 | 0.502 |
| 8192 | 64 | 64007 | 7.813 | 0.601 |
| 65536 | 94 | 731009 | 11.154 | 0.697 |

At B=65536, the Green creation sum is only 65535, while all remaining
665474 moves are the exact old-queue contributions L_j. The trend is
consistent with substantial multicolor growth. It is not a proof of
Omega(B log B), Omega(B(log B)^2), or any asymptotic order.

No conversion of Pratt's Theta(B(log B)^2) comparison/pass overhead
into a moves lower is made. The next needed result is an explicit lower
or upper on the deterministic queue sum sum_j L_j for this input family.
The exact recurrence isolates that target and the entry counterexample
explains why a simple particle-count lower cannot settle it.

## 8. Independent exact-semantic checks

All words of length up to four over gaps 1,...,B+1, for B<=6, supplied
5,630 canonical birth inputs and 21,354 stages. At every stage, checks
verified future token identities, event endpoints' old/new cutoffs,
exact cross count Gamma, and total=Gamma+oldold. Repeated/unsorted and
out-of-block gaps were included. Every check passed.

For the entry counterexample, all odd m=5,...,501 (249 sizes) gave
actual pass counts (2,3,2), same-band moves three, first-entry count
2m-3, and the fully sorted final state. These checks support the stated
closed-form example; neither set of diagnostics proves the unresolved
Pratt asymptotic growth.
