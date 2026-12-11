# Sharp hole-budget occupancy and the necessity of suffix refunds

2026-10-28. Positive sharpening of KD's actual nonmatching deletion price,
with an all-size attainer for the price itself. It is NOT an attainer of
the actual deletion move penalty, and does not improve global Shellsort
complexity. The distinction is demonstrated explicitly below.

## HO1. Wrong-side pairs consume distinct missing distances

Take one binary threshold of an actual child runner of length m. Let q
be its number of LOW keys, A the HIGH positions among0,...,q-1, and B
the LOW positions amongq,...,m-1. Write |A|=|B|=sigma. Every difference
b-a, a in A,b in B, is the distance of an ACTUAL inversion, hence is
missing from the retained quotient semigroup.

For any sigma>=1 the integer difference set has at least2sigma-1 members.
An explicit increasing list is obtained by fixing the least b, traversing
a from largest to smallest, then fixing the least a and traversing the
remaining b from smallest to largest. Every successive difference
strictly increases and all are positive. No primality or unproved
sumset estimate is needed.

If the quotient has at most K holes, this gives the sharper bound

    sigma <= floor((K+1)/2)=ceil(K/2).                  HO1

This improves KD's sigma<=K. It uses the JOINT distances of all wrong
positions of this one actual threshold, not separately optimized inverse
pairs. The bound is sharp: the binary word1^s0^s holds every distance>=2s,
has sigma=s, and the ordinary quotient semigroup{0} union[2s,infinity)
has exactly2s-1 holes. For any K with floor((K+1)/2)=s that example has
at most K holes and attains HO1.

## HO2. Stronger all-suffix deletion certificate

Keep KD's same original entry, actual a-cleanup, d-parents, t=a/d, and
endpoint comparison-distance decomposition D=w+X. The cross-child proof
counts at most2sigma_i changed comparisons with each outside key. Using
HO1 therefore strengthens KD3 to

    0<=X<=2sum_parents sum_children sigma_i(m-m_i)
          <=2floor((K+1)/2)(t-1)N.                    HO2

Every subsequent KD4/KD5 inequality remains valid with this improved
allowance. A certified common module of d-multiple passes ending in a
real d-sort still gives equal endpoints, actual scans savedN-a, and a
successful-move penalty bounded by HO2. The complete prefix and remaining
module remain paid, and comparisons/TOTAL still retain the actual record
correction and possible increases. Reverse deletion continues to place
all prices on ONE original baseline trajectory.

For K1 andK2, the coarse coefficient is the SAME2(t-1)N: permitting two
shifts per insertion does not increase the maximum threshold occupancy.
This does not assert that the corresponding actual move-cost functions
are equal or that every such deletion improves TOTAL.

## HO3. The coefficient of the cross-distance price is asymptotically sharp

Fix s>=1 and m>=2s, with N=2m. Use two physical parity children (a2,d1).
Assign distinct ranks in SIX ordered groups, listed from smallest to largest:

    A_low:s keys;
    B_fixed:m-2s keys;
    A_high:s keys;
    B_low:s keys;
    A_fixed:m-2s keys;
    B_high:s keys.

Give the even child the list reverse(A_low,A_high), followed by A_fixed
in increasing order. Give the odd child B_fixed in increasing order,
followed by reverse(B_low,B_high). Interleave these children at their
original physical sites; this is one explicit ordinary permutation.

Within each child, inversions lie only inside its reversed2s-key block,
so every local distance>=2s is already ordered. A real prefix consisting
of physical gaps2j for j=2s,...,4s-1 acquires the quotient semigroup
{0} union[2s,infinity), while making no moves on this source. Out-of-range
requests may be omitted as vacuous. All prefix comparisons/scans are
still executed and paid. No favorable state is granted for free.

The next real gap2 has maximum insertion length2s-1 and total

    w=2s(2s-1).

Each child has sigma=s. For every B_fixed key, sorting the A block flips
its comparisons with exactly2s A-block positions. For every A_fixed key,
sorting the B block similarly flips2s comparisons. There are no other
cross-child changes: the entire A block is numerically below the entire
B block, and fixed groups do not move. Thus EXACTLY

    X=2s[(m-2s)+(m-2s)]=2s(N-4s).                    HO3

For each fixed K, choose s=floor((K+1)/2). This source has capacity at
most K, and as m grows, X/(2sN)->1. Hence HO2's coefficient cannot be
replaced by a smaller uniform leading constant even for two equal
children. This sharpness concerns the UNSIGNED endpoint distance X.
It is not a lower bound on any final sorting word's successful moves.

## HO4. On the same source, direct completion cancels almost all this price

For m>=4s, compare the complete suffixes(2,1) and(1), with the same real
prefix above. A gap2 exchange has one intervening physical key. In the
A reversed block, exactly the s^2 pairs crossing from A_high to A_low
have that intervening B_fixed key numerically between their endpoints.
All other A-block exchanges have no such intermediate-rank bonus.
The B reversed block contributes the symmetric s^2 bonus pairs, since
its intervening even keys lie in A_fixed when m>=4s.

An inverted transposition lowers ordinary inversions by1 plus twice
the number of such intermediate keys. Therefore, with final1 genuinely
executed on both paths,

    Delta W = W_(1)(x)-W_(2,1)(x)=4s^2,              HO4
    B_W = X-DeltaW =2sN-12s^2.                      HO5

Here B_W is the OLD SR move-refund quantity. While X grows linearly in
N for fixed s, the actual deletion move penalty is independent of N.
No independently selected input or favorable suffix state is used.

This gives a concrete reason to preserve the signed refund accounting:
even a SHARP bound on the unsigned cross-price can overcharge a whole
actual deletion by an unbounded factor. It does not prove large refunds
for arbitrary suffixes; that remains the construction-dependent issue.
Nor does a cheap deletion imply a cheap whole sort: the paid prefix and
remaining sorting cost are still in the complete bill.

## HO5. Verification and unresolved task

verify_root_oct28_sharp_hole_occupancy.py independently checks16382 binary
masks through length13, including16278 nonempty wrong-side sets, with
the explicit increasing2sigma-1 difference list. It constructs40 actual
ordinary sources for K1..10 and growing child lengths, executes their
paid prefix, cleanup and true final1, and verifies exact X, capacities,
threshold occupancies and nonnegative even refunds. The source's primitive
capacity is2s-1<=K; no exact-K claim is made in the even-K tests.

At K10,s5,N400 the literal values are X3800 versus upper4000, whereas
the actual final1 deletion penalty is100 and its move refund3700. These
are exact finite illustrations of HO3--5, whose all-size derivations are
given above. No old checker is imported or frozen artifact overwritten.

The main problem remains ACTIVE/OPEN. We now have a sharp unsigned local
price and a source demonstrating its possible cancellation. The missing
global theorem must control the signed sum across many real deletions
for a competitive family, including the actual baseline and all scans.
