# Complete-insertion descending reordering has a paid linear loss

This follows the N24 sweep-network counter, but tests STANDARD COMPLETE
INSERTION rather than a one-sweep surrogate. Reordering a universally
matching word can increase actual moves, comparisons and TOTAL on the same
input. The explicit all-length lift below pays for every acquisition pass.
The general warning that reordering can change costs is old; the result
here is this exact family and its full comparison/root accounting.

## Finite kernel

At length9 set

    w=(5,6,3,4,2,1),   d=(6,5,4,3,2,1),
    x=(2,4,6,0,7,8,1,3,5).

The word w is universally matching: the first5 and6 have vacuous parents;
3 has held6 and vacuous9; 4 has held8=5+3 and vacuous12; the last2 and1
have their explicit parents. No reordering is used for these premises.
Standard complete insertion on x has the following literal per-pass fees.
R counts moving insertions that reach their runner root.

| Original gap | W | C | R | Descending gap | W | C | R |
|---:|---:|---:|---:|---:|---:|---:|---:|
|5|2|4|2|6|3|3|3|
|6|0|3|0|5|2|4|2|
|3|3|8|1|4|2|6|1|
|4|0|5|0|3|3|8|1|
|2|1|8|0|2|3|9|1|
|1|1|9|0|1|2|10|0|
|Total|7|37|3|Total|15|40|8|

Both words scan33 entries and sort x. The differences are8 moves and3
comparisons. An exhaustive, masked literal-insertion check of all9!
permutations also gives max_x W(w,x)=16 versus max_x W(d,x)=19.
This is a finite comparison of THESE two words, not their optimality among
all words and not an asymptotic minimax separation.

## One fixed all-N extension, with real parents

For N>=9, make a prefix H_N by applying the OLD MR recursive compiler
to the requests9,10,12,15,18, in that order. A request g>=N is vacuous;
otherwise recursively acquire2g and3g, execute g, and mark g seen.
Use one shared seen set. Every executed gap is at least9. The compiler
is fixed before any input is supplied and really executes all parent passes.
Its requests lie in five 2/3-smooth cones, so its length is O(log^2 N).

Define the sorting words

    u_N = H_N followed by w,
    v_N = all gaps of u_N in numerical decreasing order.

The prefix does not contain any of w's gaps, so no duplicates occur.
The entire u_N is universally matching: the formerly vacuous parents of5,
6 and3 are now held by H_N; 8=5+3 supports gap4 as before, and12 is held.
Thus u_N has an all-input O(N log^2 N) TOTAL upper, by the existing matching
per-pass estimate. The final1 makes v_N a valid complete sorter too, without
asserting that its intermediate passes are matching.

Write N=9k+r, 0<=r<9, k>=1. Set x_N to k consecutive copies of x with
the b-th copy translated in rank by9b, followed by the increasing r largest
keys. This is ONE original ordinary permutation. Every gap>=9 is initially
held because each physical block has a lower rank interval than the next.
All H_N passes are consequently move-inert on x_N in either ordering;
their actual comparisons and scans are still paid.

Every subsequent complete pass preserves the ordered block boundaries.
No success crosses a boundary, so the true within-block shifts are precisely
the isolated nine-key shifts of the finite kernel. This is the existing
rank-separated block-stitching property, used rather than claimed anew.
Hence W(u_N,x_N)=7k and W(v_N,x_N)=15k.

Let B_N be their common actual scan count sum_(g in u_N)(N-g). For any
ordinary insertion word, C=B+W-R. For all small gaps here (at most6), a
moving insertion in a block after the first has an earlier same-runner
position in a preceding block. That earlier value is smaller, so it stops
with a failed comparison instead of reaching the GLOBAL runner root.
Therefore only the first block contributes root records: R(u_N)=3 and
R(v_N)=8. The final sorted tail has no shifts or moving root records.
The high prefix also has no moving root records. We obtain EXACTLY

    C(u_N,x_N)=B_N+7k-3,
    C(v_N,x_N)=B_N+15k-8,
    Delta W=8k,  Delta C=8k-5,  Delta TOTAL=16k-5.

All N residues and all prefix comparisons are included. The construction
does not grant free parent sortedness or substitute a different input after
the prefix. Both schedules and the source are specified from original N.

## Consequence and limitation

This refutes pointwise nonincrease of complete-insertion costs under
descending reordering even when the starting word is universally matching.
An additive O(1) repair cannot describe this family. It does NOT refute a
constant-factor cost bound for reordering, does not show a growing ratio,
and does not transfer the small-N maxima to an asymptotic minimax claim.
In particular a network-sorting failure by itself would not have implied
these actual insertion cost differences: on the earlier N24 distinct-key
witness both orders have24 moves, and descending has185 versus188
comparisons. That earlier witness cannot stand in for the present proof.

The main all-schedule matching problem remains open. Any attempt to use
descending-network lower bounds via reordering needs a proved total cost
bound for the transformation, not just endpoint correctness or the common
support. This probe supplies no such upper bound.

## Independent execution

Run python verify_root_paid_matching_reorder.py. It uses masked literal
complete insertion for all362880 N9 permutations, independent of the
discovery code's inversion-count scorer. It checks the finite maxima and
their original witnesses. A separate scalar insertion implementation then
checks306 lifted histories, every N residue for k=1..32,100,1000; all high
prefix parent premises are validated by positive-combination closure.
Both final outputs, exact W/C/B/R formulas and prefix zero-move assertions
pass. JSON records the actual costs. The all-N result rests on the explicit
compiler and block/root proof, not on extrapolating the finite cases.
