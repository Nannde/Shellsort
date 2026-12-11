# Two cleanup moves can save linearly many moves in a two-pass suffix

2026-10-28. An explicit actual-history family continuing HO. It disproves
bounding deletion moves by only the deleted pass's own moves and the
number of retained suffix passes. All original inputs, prefixes, endpoints
and comparison/scanning costs are given. It is NOT a universal Shellsort
lower, and these particular words are not competitive sorting candidates.

The broader arbitrary-suffix upper from KD/HO remains valid. The sharp
maximum for all4/6-held inputs and arbitrary suffixes in the older DJ/SC
problem is STILL not proved here; matching a proposed bound on one family
does not prove an upper over that whole class.

## TA1. One original input and two complete fixed words

For integer q>=1 let m=3q,N0=6q. Put the following m-element lists on the
even and odd physical positions, respectively:

    A=(m-1,0,m+1,m+2,...,2m-2),
    B=(1,2,...,m-2,2m-1,m).

Interleave them to obtain x=(A0,B0,A1,B1,...). It is a permutation of
0,...,N0-1. In the even child only its first adjacent pair is inverted;
in the odd child only its last adjacent pair is inverted. Thus all even
physical distances>=4 are ordered, including4 and6.

Compare the fixed full words

    baseline P=(4,6,2,3,1),
    deleted  Q=(4,6,3,1).

The actual prefix4,6 makes zero moves on this original x, but pays its
real comparisons and scans. Gap6 is vacuous only at N0=6. Gap2 then
swaps exactly those two inverted pairs: w2=2, and its nonroot prefix-minimum
record count is R2=1. Let y=S2(x). Its even child starts0,m-1; its odd
child ends m,2m-1; all other positions are the same.

## TA2. The gap3 outputs are explicit

For x, its residue0 keys modulo physical3 are precisely the ranks2mod3,
its residue1 keys are ranks1mod3, and its residue2 keys are ranks0mod3.
Consequently S3(x) is EXACTLY the direct sum of2q reversed triples:

    (2,1,0,5,4,3,...,6q-1,6q-2,6q-3).

Its ordinary inversion count is6q, and its later1-pass has two nonroot
prefix-minimum records (the first triple gives successive minima1,0).

The other output S3(y) is the identity permutation except for adjacent
swaps at positions

    (3t+2,3t+3), t=0,...,q-2,
    (3q+3t+2,3q+3t+3), t=0,...,q-2.

To verify this directly, its three sorted runner lists are:

    residue0: 0; 2,5,...,3q-4; 3q; 3q+2,3q+5,...,6q-4,
    residue1: 1,4,...,6q-2,
    residue2: 3,6,...,3q-3; 3q-1; 3q+3,...,6q-3; 6q-1.

Empty ranges at q1 are omitted. Interleaving the lists gives the stated
adjacent swaps. Hence Inv(S3(y))=2(q-1), and its final1-pass has no new
prefix minimum because rank0 is already first.

The gap3 FEES before these endpoints are also equal in moves. Relative
to y, runner0 of x changes its first value0 to3q-1, creating q-1 inversions
with its smaller interior keys, and its last value3q to6q-1, removing q-1
inversions with its larger interior keys. Their mutual order stays the
same. Runner2 has the reverse changes and the same cancellation.
Runner1 is unchanged. Thus W3(x)=W3(y), including q1.

For q>=2 runner0 gains one prefix-minimum record and runner2 loses one;
for q1 neither changes its record count. Thus R3(x)=R3(y) as well.
No independently selected source is used in any of these computations.

## TA3. Exact whole-word cost differences

Write Delta=deleted minus baseline. The common prefix cancels, and TA2
gives

    Delta W=0+[6q-2(q-1)]-2=4q=2N0/3.               TA1

The omitted2-pass saves N0-2 scans. The deleted history's record count
exceeds the baseline's by2-R2=1. Using the actual identity C=W+B-R:

    Delta C=4q-(6q-2)-1=1-2q,
    Delta B=2-6q,
    Delta TOTAL=3-4q.                                TA2

Thus on THIS input deleting a pass with ONLY TWO moves increases total
successful moves by2N0/3, even though its retained suffix has just TWO
passes,3 and1. No bound DeltaW<=C*w2 with a universal constant C can hold
for this deletion class; neither can a bound depending only on w2 and
suffix length. These exact small-support words do not represent optimal
algorithms, so no all-word minimax conclusion follows.

At the same time, comparisons and TOTAL DECREASE here. A successful-move
amplification is not a total-time regression. The precise cost distinctions
are part of the result, not a warning about an unmeasured quantity.

## TA4. Same input, different suffix, genuinely different refund

HO's same source with s1 gives cross-distance price

    X=2N0-8=12q-8.

With retained suffix(3,1), the OLD signed-refund identity therefore has

    B_W=X-DeltaW=8q-8.                               TA3

For q>=2, using retained suffix(1) on this SAME original source instead
gives DeltaW=4 (HO4), and refund12q-12. One intervening legitimate3-pass
changes the deletion penalty from a constant to a linear function of N.
The original deleted pass and its two moves are unchanged.

Both refunds are still nonnegative, so this does not refute SR/KD. It
does show that the useful cancellation is sensitive to the actual suffix
action and cannot be inferred solely from the cleanup's entry statistics.
The total prefix acquisition and all retained scans remain real.

## TA5. All lengths and block stitching

For arbitrary N>=6 choose q=floor(N/6) and append r=N-6q increasing largest
keys to the original N0-key source. No pass can make a successful exchange
across that ordered rank boundary. Thus DeltaW=4q remains valid, giving
a uniform Omega(N) amplification for all sufficiently large N.

Each of those r trailing keys performs exactly one failed key comparison
and one scan per pass. The deleted word has one fewer pass, so the exact
differences become

    Delta W=4q,
    Delta C=1-2q-r,
    Delta B=2-6q-r,
    Delta TOTAL=3-4q-2r.                              TA4

Multiple copies of the active source can also be placed in consecutive
blocks with increasing disjoint rank ranges. Successful costs add on
ONE actual array; scans are computed on its full physical length, not
by summing artificial separate-array scans. No paid boundary cost is
discarded in the stated all-N formulas.

## TA6. Independent verification and remaining constructive task

verify_root_oct28_two_move_suffix_amplification.py imports no previous
checker. It executes both full words at63 source sizes through N1080
(126 complete histories), verifies both gap3 endpoints, their equal moves
and records, the final1 fees, exact whole-W/C/B differences, X and refunds.
It additionally checks12 stitched double-source arrays and72 all-N tails.
All assertions report PASS; the infinite formulas are proved above.

This closes a tempting local-payment shortcut while supplying a concrete
suffix-sensitive test for a future positive pruning theorem. It does not
establish the sharp arbitrary-Q upper, nor provide a growing-scale family
with controlled signed deletions and competitive baseline. Those remain
necessary for the original main goal, which stays ACTIVE/OPEN.
