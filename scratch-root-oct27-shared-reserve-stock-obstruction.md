# A sharp boundary for the shared-defect reserve

2026-10-27. Solo, unregistered, not Lean verified. This is a route
boundary, not a lower bound for all Shellsort schedules.

The GS reserve for center q is

    M_q(x)=sum_i (x_i-x_(i+q))_+.

Even under the real entry premise that 2q is already held, its universal
worst case is quadratic. For N=4q take the four consecutive rank blocks

    x=(q,...,2q-1 | 0,...,q-1 | 3q,...,4q-1 | 2q,...,3q-1).

The 2q chains are ordered because the first block is below the third and
the second below the fourth. The q edges from block one to block two and
from block three to block four are inverted, each with rank span q. Hence

    M_q(x)=2q^2=N^2/8.

This is an ordinary distinct-key input, not a relaxed mask. The two
cross-order premises required by GS can be obtained from a real retained
prefix containing 2q and 3q when those gaps are legal; the example then
shows that the resulting shared reserve itself is still quadratic. If a
prefix does not universally acquire the needed orders, the route is even
less applicable; no free premise is being used here.

Consequences:

* GS3's single-history inequality remains exact and useful, but it cannot
  be turned into an all-input O(N log N) acquisition bound by replacing
  M_q with a universal linear estimate.
* Deferred dyadic phases cannot be summed by independently invoking one
  M-stock per center. A successful global construction must first force a
  source-dependent reduction of this four-block obstruction, use several
  centers jointly, or avoid requiring a large 2q-held entry.
* This family does not prove an unrestricted Shellsort lower bound. It
  only rejects the naive claim that the new reserve mechanism alone gives
  a cheap universal schedule.

The small independent check evaluates q=2,4,8,16,32 and obtains exactly
8,32,128,512,2048 respectively, equal to 2q^2. The main goal remains active.
