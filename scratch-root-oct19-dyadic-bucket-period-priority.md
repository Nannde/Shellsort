# One priority preserves every arithmetic first-minimum certificate

2026-10-19 live constructive research. The combinatorial and actual
marked-key statements DB1--3 below are proved. The joint rough-rank
MOVE budget DB4 is OPEN. No new final Shellsort order is asserted.

## DB1. A period-universal order without total numerical ascent

For indices 0,...,m-1, visit0 first and then visit the nonempty buckets

    [1,1], [2,3], [4,7], [8,15], ...

in this order, truncating the last at m-1. Inside each bucket choose ANY
fixed permutation, for instance reflected Gray or ordinary bit reversal.
For EVERY positive integer p, the first visited member of every nonempty
residue class modulo p is its NUMERIC MINIMUM.

Indeed that minimum is j<p. Any other member is i=j+kp, k>=1, so
i>=j+p>2j. If j>0, i lies in a strictly later dyadic bucket than j;
if j=0, it is visited before all other indices. This proves the assertion
simultaneously for all p, with no additional passes and no input knowledge.

More precisely, a permutation of0,...,m-1 has this simultaneous property
if and only if it places j before i whenever i>2j. Necessity follows by
taking modulus p=i-j, for which j<p and i has residue j. Sufficiency is
the same argument above for any residue minimum j<p.

## DB2. Apply the order to the actual raised arithmetic bank

The full raised RB class support is exactly

    G={g0+8*l:0<=l<m},       m=d/8.

Keep skipped-as-held candidates as literal inert passes if desired.
Choose their order by DB1 on l. A modulus r induces index period

    p=r/gcd(r,8).

Thus the FIRST actual gap from each used residue modulo r is its numeric
minimum. This remains true although the gap sequence is not globally
increasing, because the index-to-gap map is increasing.

At entry, let one real numerical key's two adjacent binary threshold
arrays both hold gap r. Those two orders persist under every complete
gap sort. After the first gap g in a residue modulo r, both binary arrays
hold g and hence every later same-residue h>=g by positive addition.
Both binary endpoints of that later pass are unchanged. Since every RB
pass is genuinely MATCHING at its actual checkpoint, the key can move
at most once in that pass, so unchanged endpoint implies ZERO gross
movement. This is the exact local-rank argument of LP-R1--3 applied to
DB1's more general priority.

Consequently this marked key has at most min(m,r/gcd(r,8)) endpoint
participations during this WHOLE bank. The key's certificate may differ
from every other key's and need not hold for the ordinary input as a whole.
For several real banks, certificates can be taken at the actual bank
entries and their service bounds summed on the SAME numerical history.

## DB3. What this construction improves, and what it does not prove

Unlike ordinary bit reversal, DB1 preserves numeric first-minima for ALL
periods, including odd periods. It also permits interleaved priorities
through each large numerical bucket, avoiding an obligation to process
the entire bank in ascending order. All parent orders needed for the
raised bank are held before its first pass, so changing this priority is
a legitimate fixed-word construction on every input. It does not rely
on comparison with the old Gray word after a changed prefix.

DB2 by itself is still at most O(Nd) in the worst case, since only the
old period d is universally available. It does not prove that most keys
have small periods, that low-origin-gain events imply periodicity, or
that the new large-bucket histories cost less than the old ones.

## DB4. The remaining whole-word objective

The intended use is to combine the exact service of all small-period
keys with ONE shared account for the remaining rough keys, retaining
the real rich-child entries and raised single-cluster geometry. The
dyadic buckets must not each receive a fresh independently optimized
input or a freely reset origin/Hall bank. A true saving such as total
prefix price o(log^2 q) would feed the paid ceiling three-cell bootstrap.
Neither DB1--3 nor a finite priority comparison establishes that saving.

The original goal stays ACTIVE. This priority is a new actual candidate
for continued whole-input analysis, not a reason to end the research.

Pure implementation: scratch_root_oct19_bucket_priority.py. It keeps
the FULL arithmetic class, including candidates held by the seed or
earlier orders, as actual inert passes. This makes the minimum argument
literal and preserves all comparison/scan obligations. A fresh bounded
check tested16,770 exact index-order/period combinations and54 ordinary
rich-child-entry histories,1,170 matching passes and1,553 actual swaps.
Every pair/triple barrier was checked in the compiler at its real bank
entry. These checks validate the indexing; they do not prove DB4.
