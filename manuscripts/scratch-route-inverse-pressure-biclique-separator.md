# Wholeword inverse pressure: a complete-biclique Gray block

2026-10-18. Unregistered active continuation. No global complexity gain is
claimed. New files only; no registered verifier, ledger, or frozen source
was changed or executed.

## A numeric separator fact inside one coherent history

Consider ordinary numerical arrays on two finite site sets L,R. Process
each comparator (l,r) in L x R exactly once, always putting min on L and
max on R. Each L value decreases and each R value increases throughout.
Consequently final L <= final R globally: if final x_l > final x_r,
then at the time their own comparator was processed its left input was
at least final x_l and right input at most final x_r, so that comparator
would have removed the alleged final inversion. This is independent of
comparator order and uses the SAME real numerical history.

For the reflected bit-reversed Gray diagonal schedule on K_(m,m), m a
power of two, first process even diagonal differences. These are exactly
the two complete parity subblocks (up to the offset parity): A x C and
B x D. At their completion one has ALL A <= ALL C and ALL B <= ALL D.
The later odd comparisons belong to A x D and B x C. At most ONE of
these two crossed blocks can contain even one successful comparison.
Indeed an inversion a>d would imply

    every b <= every d <= d < a <= every c,

so B x C is wholly ordered. Subsequent A x D comparisons lower A and
raise D, and leave B,C untouched, preserving the impossibility. The
other case is symmetric. This is a whole numeric statement, stronger
than independently choosing an active orientation at each rank cut.

The straightforward recursion still yields only

    T(2m) <= 3 T(m),       T(2)=1,

where T takes the maximum over BOTH centered offsets m-1,m and BOTH
Gray orientations: parity restriction can switch the offset and reverse
the child order. Thus T(n) <= 3^(log2(n)-1). It DOES NOT prove the desired logarithmic
ordinary fee. In particular one must not sum a separately maximized
inverse partition for each of the three surviving child blocks: their
intermediate rank arrangements come from the SAME preceding children.
The useful future information is the excluded fourth block plus this
rank-arrangement coupling.

## Exact small calibration, without an asymptotic inference

New scratch-route-inverse-pressure-biclique-search.py enumerates all
permutations at n=4,8 and hill-climbs larger numerical orders. Its static
network consists of the true whole diagonal comparator schedule, no
independently reset binary backgrounds. Exact maxima are 3 at n4 and9
at n8. Found lower values at n16,32,64,128 are26,70,160,355. Only the
first two are maxima. Their orders are saved in the paired JSON. These
values do not prove polynomial growth or a logarithmic upper.

This abstract complete-biclique block can be realized as an isolated
first-band genuine q,q+1-held ordinary threshold/numeric subinstance by
the existing source_for_order construction. That embedding by itself
pays neither the earlier even child nor another odd window phase. The
present block fact must not be reported as a whole Shellsort bound.

## What remains active

The new separator fact is being used to seek a weighted inverse-fiber
recursion retaining the child output rank arrangements. An estimate on
just the NUMBER of inverse inputs omits the 2^W success decorations;
an estimate on each child's worst output erases the needed coupling.
Neither relaxation is an acceptable closure of the global obligation.


## Coherent decorated table and a small optimization result

The separate new biclique-whole-fiber.py enumerates the entire actual
input permutation, performs all comparators on that SAME permutation,
then adds 2^W to the fiber of the actual final output. It never multiplies
independent intermediate-output maxima. For n2/4/8, both centered offsets
and both Gray orientations give maximum decorated fibers3/27/17739.
All final outputs are globally left/right separated; their number is
(m!)^2, namely1/4/576. The complete histogram is in its paired JSON.
The finite table is a data object for discovering a coupled recurrence,
not a proof that weighted inflation is sub-log-squared.

A new standalone Z3 exact comparison network encoding at n16, offset7,
forward Gray has UNSAT for at least27 successful comparators (20.8s).
The earlier found literal numerical input attains26, so this one finite
block has maximum26, assuming the fresh encoding. There has been no
external independent mathematical review of this new computation. The
SMT and JSON files preserve its status exactly; an UNSAT finite instance
supplies no bound for larger n or full ordinary histories.

Numerical rank bisection supplies another exact common-history fact:
all swaps crossing a fixed numerical median form a matching on physical
sites. A left site changes HIGH to LOW at most once and a right site
changes LOW to HIGH at most once. Same-side swaps preserve these flags.
However, deleting the high-half rank keys transports surviving low keys
from right to left along those matching edges. The resulting restricted
trajectory is NOT automatically the original Gray network on half as
many sites. Any rank-recursive encoding must pay that genuine physical
transport. Ordinary row-major biclique processing has quadratic swaps,
so a proof ignoring this transport cannot be correct for general orders.
