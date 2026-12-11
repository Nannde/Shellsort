# Two-sorted merging: exact block replication and a noncircular recursive Shellsort reduction

2026-10-11. Independent agent 61 theorem/audit. This studies a structured fixed-word optimization problem, rather than adding another original-source support bound. Main manuscript and frozen artifacts remain untouched. The comparison lower below transfers Poonen's existing theorem; it is not a new universal Shellsort lower. No Lean verification.

## 1. Model, minima, and quantifiers

A standard complete gap-h pass is ordinary gapped insertion sort. Count W as successful insertion shifts (equivalently adjacent exchanges along h-chains) and C as actual key comparisons; loop-index tests and pass-start fees are excluded. For distinct keys, if R_h(x) is the sum of the numbers of strict left-to-right minimum records in all nonempty h-chains, including each chain's first key, then

    C_h(x)=W_h(x)+N-R_h(x), h<N.                         (MR1)

Also N-h<=C_h(x)<=W_h(x)+N-h. The padded count W_h+(N-h) is within a factor two of actual comparisons, but MR1 is used for the exact embedding calculation.

Let H_2(N) be the permutations with both physical parity subsequences increasing. For X in {W,C}, define

    beta_(2,X)(N)=min_(fixed words Q sorting EVERY x in H_2(N))
                         max_(x in H_2(N)) X_Q(x),
    Opt_X(N)=min_(fixed words Q sorting EVERY x in S_N)
                         max_(x in S_N) X_Q(x).

The word may depend on N but is chosen before looking at x. Arbitrary positive-gap order and repetitions are allowed. Complete passes preserve every previously attained sortedness. Therefore a merge word's completed prefixes retain 2-sortedness; all even passes are inert and can be deleted, saving their comparisons. Repeated gaps after their first occurrence are inert by the same preservation theorem and can be deleted. Gap 1 is necessary: the 2-sorted source (1,0,2,3,...) is sorted at every gap >=2 and cannot otherwise be changed. Once gap 1 is executed the entire array is sorted, so its suffix can be deleted.

Thus the minima are attained in the FINITE class of words formed from distinct odd gaps <N, in arbitrary order, ending in 1. This proves existence of an optimal fixed merge word without assuming an algorithm can efficiently compute it. The same finite-reduction argument applies to Opt with all gaps <N. A globally optimal word is valid on the subclass H_2, giving

    beta_(2,X)(N)<=Opt_X(N).                              (MR2)

All statements use worst-input minima separately for W and C. They do not assume the same word minimizes both.

## 2. Scaling gives two independent actual child sorts

Let Q be any fixed word on length L. Apply the word 2Q (every gap doubled) to an actual array of length 2L. The two parity subsequences evolve independently under Q, with their original distinct key sets. Order-preserving rank compression of each child preserves its complete-pass states, moves, and key comparisons. For each pass and hence the whole word,

    X_(2Q)(x)=X_Q(x_even)+X_Q(x_odd), X=W,C.              (MR3)

This is literal execution on the same input; the children are not restarted and their rank sets need not be adjacent intervals. A child worst-input bound applies uniformly to each actual order type.

Choose, for every k=1,...,m, a fixed length-2^k merge word M_k with worst X-cost B_X(2^k). Set A_0 empty and recursively form

    A_k=(2A_(k-1)) followed by M_k.                       (MR4)

The scaled first part sorts both parity subsequences. Its actual output is 2-sorted, so M_k sorts it completely. Induction proves A_k sorts EVERY input of length 2^k. Its cost obeys

    max_x X_(A_m)(x)<=D_X(2^m)
       :=sum_(k=1)^m 2^(m-k) B_X(2^k).                   (MR5)

The full recursive word's initial prefixes on an arbitrary unsorted input need NOT be 2-sorted. The invariant required by the proof begins at each merge entry, after the actual parity child sorts have completed, and persists through that merge's completed prefixes. At deeper levels the analogous invariant lives inside the corresponding residue subsequences. No claim about individual swap intermediates is needed.

In particular choose each M_k optimal for X. This gives the unconditional, noncircular reduction

    Opt_X(2^m)<=sum_(k=1)^m 2^(m-k) beta_(2,X)(2^k).       (MR6)

The resulting global word can have increases in gap size. With reduced odd minimizers M_k, repeated gaps are absent: gaps originating at different levels have different powers of 2 dividing them. Arbitrary unreduced merge words may contain repetitions, which preservation can remove without increasing cost. Arbitrary gap order and duplicates are allowed by this model and by Poonen's fixed-schedule theorem. This proof does not silently impose descending order on the constructed word; the matching-upper implication concerns this unrestricted fixed-word Opt, and no rearrangement into a descending word is asserted.

## 3. Contiguous ordered rank blocks have no interblock exchanges

Let N=kL, with L even, and let z be ANY 2-sorted permutation of length L. Embed k identical copies by

    E_k(z)_(tL+i)=tL+z_i, 0<=t<k, 0<=i<L.               (MR7)

This is globally 2-sorted: within each block its parity chains are increasing, and all keys of an earlier physical block are lower than every key of a later block. The even-length restriction is sufficient and avoids parity-orientation issues.

At any complete h-pass, every global h-chain is a concatenation of its intersections with the contiguous blocks. Those intersections have successively larger rank ranges. Sorting a concatenation therefore sorts EACH intersection independently and preserves its number of keys from each block. There are no interblock inversion pairs and no interblock successful exchanges. Consequently, at every prefix,

    F_Q E_k(z)=E_k(F_(Q_<L) z),
    W_Q(E_k(z))=k W_(Q_<L)(z),                           (MR8)

where Q_<L deletes all gaps >=L. For h>=L every edge crosses at least one physical block boundary; the pass is already sorted, has zero moves, and costs (N-h)_+ comparisons. This remains true after arbitrary earlier passes because the ordered block rank sets stay in their original physical blocks.

Comparisons for h<L have a nonzero boundary overhead. Write z' for the ACTUAL local block state at that pass. The global chain records all occur in the FIRST block; every later-block key is greater than every key of the previous block, even if its own block-chain subsequence has local minimum records. Therefore

    R_h(E_k(z'))=R_h(z'),
    C_h(E_k(z'))=k C_h(z')+(k-1)R_h(z').                 (MR9)

Using MR1 proves this exactly, including uneven local/global chain lengths and cases where h does not divide L. Direct insertion interpretation: a local chain record would reach its own autonomous chain root; in a later block it additionally makes one failed key comparison against the lower key in the preceding block. Each such boundary stopping comparison is charged once. Already sorted even h supplies a check: MR9 becomes k(L-h)+(k-1)h=N-h.

For a whole word the exact identity is

    C_Q(E_k(z))=k C_(Q_<L)(z)
      +(k-1)sum_(passes h<L) R_h(z'_h)
      +sum_(passes h>=L)(N-h)_+.                         (MR10)

The old guard-based identities in the manuscript are not assumed; guards are unnecessary for MR8 and the explicit record correction in MR10 replaces a claim of exact comparison multiplication.

If Q merges EVERY 2-sorted length-N input, MR8 shows its restriction Q_<L merges EVERY length-L 2-sorted input: otherwise embed a local failing input to contradict global correctness. Now choose z maximizing the restricted local word's X-cost. MR8/MR10 and the nonnegative overhead give

    beta_(2,X)(kL)>=k beta_(2,X)(L), X=W,C.               (MR11)

There is no maximization across incompatible stage inputs. One fixed local source is copied into one global input. In particular

    a_k:=beta_(2,X)(2^k)/2^k
    is nondecreasing in k.                              (MR12)

## 4. Poonen's comparison theorem transfers to each dyadic merger size

Primary source: Bjorn Poonen, The worst case in Shellsort and related algorithms, author manuscript dated October 11, 1992, published J. Algorithms 15 (1993), 101-124. The local PDF references/papers/poonen-1993-worst-case-shellsort.pdf has SHA-256 ee8dc9027ac380fc643fb8acd8b8ce39d67a24964cf0beeec450a8d8a7423d1de. The author-hosted original is https://math.mit.edu/~poonen/papers/shell.pdf . Its printed pp.3-4 allow a fixed sequence depending on N, arbitrary increment order, and duplicates, and establish complete-pass preservation. THEOREM 4 (not Theorem 3) is the universal worst-comparison lower

    Opt_C(N)>=c N (log N/log log N)^2                   (MR13)

for all sufficiently large N, with some absolute c>0. Theorem 3 is the increment-count-dependent predecessor. The manuscript's section164 already registers this classical lower.

For N=2^m combine MR6 and MR13 to obtain

    sum_(k=1)^m beta_(2,C)(2^k)/2^k
                      >=c' m^2/(log m)^2.                (MR14)

This is a restriction on the TOTAL normalized multiscale merger cost; alone it would not locate an expensive individual size. MR12 repairs that quantifier gap: every summand is at most a_m, so

    beta_(2,C)(2^m)/2^m>=c' m/(log m)^2,
    beta_(2,C)(N)=Omega(N log N/(log log N)^2)
                      at EVERY sufficiently large dyadic N. (MR15)

The absolute constant and threshold are inherited from Poonen. No finite enumeration estimates them, and no same-input sum of adversarial source costs is claimed. The universal lower is applied to the fixed recursive sorting word constructed from uniform merger worst-case bounds, then normalized monotonicity is applied to the optimization values.

This transfer does NOT establish MR15 for beta_(2,W). Poonen's theorem counts comparisons, and its large-pass-count branch can be paid by failed comparisons with zero moves. MR11 and MR6 hold independently for moves, but an appropriate Opt_W lower must be supplied before transferring a move-only asymptotic. The elementary adjacent-transposition source gives the linear lower beta_(2,W)(N)>=N/2 for even N: all gaps >=2 are inert on (1,0,3,2,...), and its necessary first gap-1 pass pays N/2 moves.

## 5. Existing merger upper and the precise structured target

For comparison, take the descending odd gaps 2^j+1<N with j>=1, followed by 1; for N<=3 use only 1. The first nontrivial gap is at least N/2. Consecutive nonterminal gaps p>q obey p=2q-1, and the last pair 3,1 has p=3q. At every entry the actual state remains 2-sorted and, after the first pass, p-sorted. An even q-chain lag has ordered physical difference 2a q. For an odd lag t>=3, tq>=p and tq-p is an even nonnegative integer, so tq lies in the retained semigroup generated by 2 and p. Only lag-1 edges can invert, and these form a matching because any two sharing an endpoint would violate 2q-sortedness. The first pass has chain length at most two. Thus each complete pass pays W_q<=floor(N/2), C_q<=floor(N/2)+N-q. There are at most ceil(log_2 N) passes. This is a direct corollary of the classical retained-semigroup/matching mechanism registered in manuscript section200 and scratch-agent-mixed-router-sorted-source-upper-61.md; it is not claimed as a new mechanism.

The descending odd powers-of-3 word ending at 1 has the same O(N log N) bound and supplies a particularly simple recursion verifier.

A direct verification: at a q=3^j pass, 2q-sortedness follows from retained 2-sortedness, and 3q-sortedness is retained from the preceding pass or is vacuous at the top. Every q-chain inversion has separation q, since all larger lags are sums of 2q and 3q. Adjacent reversed edges form a matching by 2q-sortedness. Therefore W_q<=floor(N/2), C_q<=floor(N/2)+N-q. There are ceil(log_3 N) such passes, hence

    beta_(2,C)(N)=O(N log N),
    beta_(2,W)(N)=O(N log N).                            (MR16)

Together with MR15, the rigorously established merger comparison window is

    Omega(N log N/(log log N)^2)
          <=beta_(2,C)(N)<=O(N log N)                   (MR17)

on dyadic sizes. Nothing here extrapolates the finite costs of a halving/router word into a linear move upper.

The general optimization sandwich is

    beta_(2,X)(2^m)<=Opt_X(2^m)
       <=D_X(2^m):=sum_(k=1)^m2^(m-k)beta_(2,X)(2^k)
       <=m beta_(2,X)(2^m).                             (MR18)

It makes structured merging a concrete sufficient route to the global problem, with a rigorously bounded logarithmic loss. It does not prove equality between full Opt and the dyadic merger sum, nor a converse one-log saving from every optimal full word.

In particular, fixed merger words satisfying

    beta_(2,C)(2^k)=O(2^k k/(log k)^2)

would give Opt_C(2^m)=O(2^m m^2/(log m)^2) through MR6. The sum estimate sum_(k=2)^m k/(log k)^2=Theta(m^2/(log m)^2) follows by splitting at sqrt(m) and by the last half of the range. Combined with the already known classical lower, this would close the comparison gap at dyadic lengths. MR2 alone cannot infer that merger bound from an optimal full-word bound: it supplies beta<=Opt without removing a logarithm.

The separate move target is also concrete: a family of fixed merger words with B_W(N)=O(N) would give Opt_W(N)=O(N log N) through MR5. This would not contradict Poonen's comparison lower; the merger words' scan/failed-comparison overhead could be superlinear, and move minimizers need not minimize comparisons. No such linear merger move family is established here.

## 6. Relationship to previous state interfaces and external models

Section158 prices a specified divisor-halving merge on one coupled rank allocation; MR6 optimizes over ALL fixed merge words and uses a uniform merger bound for every actual entry. It makes no assertion that a specific divider pass is cheap. Section253's lineage and regeneration counterexamples prohibit adding surviving per-node reserves without actual routing; MR6 neither preserves such a reserve nor adds independent lower payments along an input. Section270's common-word ensemble retains preimage/cost weights and has an entropy barrier; this reduction takes the minimax fixed merge word itself, without assuming a useful local stochastic kernel or fresh uniform current state.

Classical adaptive merging and fixed comparator-network bounds have different permitted operations or different comparison schedules. Poonen's pp.2-3 explicitly distinguishes Shellsort networks from insertion-based Shellsort; no stronger network lower is imported here. The primary-source check did not identify a stronger lower with a justified transfer to these fixed gapword/standard insertion mergers. Thus MR15 is the established comparison claim; the matching structured merger construction and a stronger move-only theorem remain open.

## 7. Audit and freeze boundary

The new verifier exhausts small 2-sorted rank allocations to calculate exact finite beta_(2,W), beta_(2,C), allowing all permutations of subsets of odd gaps ending in 1. It separately checks actual recursive parity execution, exact scaling costs, every copied-block state and the record overhead MR9/MR10, including gaps not dividing L, gaps >=L, repetitions, and even inert passes. These finite checks audit the proof's interfaces; they do not establish the asymptotic comparison theorem or any move-only extrapolation.

The primary Poonen PDF and stable model/record/fixed-sortedness notes are hashed. The parent-maintained manuscript, README, and ledger are compared within each run but their volatile hashes are omitted from the saved audit. Only this new note, verifier, and audit are written. The previously frozen actual-support and rank-transport triples remain unchanged.


The completed audit checks 17,614 exhaustive reduced-word/input pairs at N=2,4,6,8,10; 534 actual copied-block orbits and 3,738 complete passes, including 2,664 exact record-overhead checks; 3,000 literal scaled-pass cost identities; and 40,706 actual recursive inputs with 424,538 merge passes. Full-input recursion is exhaustive through N=8 and samples actual inputs at N=16,32,64. The pure-three merger is exhausted on 4,706 two-sorted inputs through N=14; the binary odd-semigroup merger is exhausted on 17,579 inputs through N=16, with 70,199 actual matching passes. The asymptotic conclusion comes from MR6/MR11 and Poonen's primary theorem, not the finite table.

| N | exact beta_(2,W)(N) | exact beta_(2,C)(N) |
|---|---:|---:|
| 2 | 1 | 1 |
| 4 | 3 | 5 |
| 6 | 5 | 10 |
| 8 | 7 | 16 |
| 10 | 9 | 22 |

These are separate optimization values over all reduced odd words, with repeated/even gaps excluded by the analytic domination proof. Their near-linear small move values are not extrapolated to an all-N linear merge bound.
