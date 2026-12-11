# Exact held8 matching scan completion despite shared threshold updates

This continues RB14--16 in scratch-agent-constructive-single-rough-bridge.md.
The entry is the image of a REAL prefix whose held semigroup S includes8,
with every distance>=N adjoined as vacuous. Earlier scans remain paid.
The result optimizes only the subsequent UNIVERSALLY MATCHING scan bill;
arbitrary nonmatching words and actual move optima are not identified.

## H8.1. Three minima and their ternary scan prices

Define odd integers O,b,c by the least positive members of S with exact
2-adic valuations0,1,2 being respectively O,2b,4c. Vacuous-tail members
are included, so these always exist, even when N<8. Closure under doubling
implies

    1<=c<=b<=O.

For odd m>=1 let p(m)=min{j>=0:3^j>=m}, and put

    F_d(m)=p(m)N-d(3^p(m)-1)/2,
    Phi(S)=F_1(O)+F_2(b)+F_4(c).                    (H8.1)

All summands N-d*3^j in these prices are positive: d*3^j<d*m, and if
d*m is vacuous it is the smallest integer>=N with that exact valuation.
A smaller integer of the same valuation is below N.

The exact conditional matching scan optimum is

    min_completion B=Phi(S).                       (H8.2)

The attaining fixed suffix executes the ternary columns in order d=4,2,1:

    d*3^(p(m)-1),...,3d,d,
    with (d,m)=(4,c),(2,b),(1,O).

Before the d=4 column, all multiples of8 hold. Its first triple has the
same residue4 modulo8 as4c and is at least4c; later triples were requested.
All doubles are multiples of8. It acquires4-order. This cannot lower b
or O: new distances made using4 preserve the lower valuation, and adding
positive multiples to the previous minima cannot reduce them. The same
argument makes d=2 legal once4 holds, and d=1 legal once2 holds. Each
column's price is its actual sum of N-gap scans. The suffix sorts and
attains H8.1; no rearrangement of the original entry keys is installed.

## H8.2. A single actual pass cannot spend two price levels

We prove Phi(S)-Phi(S+<g>)<=N-g for every active matching g. Requests
already in S are inert and need not be charged. Every active request has
both2g,3g held. Thus ALL multiples kg with k>=2 are already held, and
every new distance has the form g+s with s in S.

If g is even, adding it cannot decrease the odd minimum O. Restrict S to
its even distances and divide by2. The resulting semigroup contains4.
The RB16 two-variable argument applies to b,c: an active request can
reduce only one of these two minima, by a factor at most3. Consequently
at most one ternary price level changes, corresponding to a physical
gap d*3^j with g<=d*3^j. Its price N-d*3^j is at most N-g. This is the
same elementary threshold argument, with physical prices retained;
it does not substitute a shorter array's scans for the real scans.

Now suppose g=r is odd. The double parent gives b<=r. The triple parent
gives O<=3r. The new odd minimum is min(O,r), so its ternary exponent can
decrease by at most one. The valuation1 minimum is UNCHANGED: any newly
created even distance r+s has odd s>=O. If r<O, then r+s>2r, whereas2r
is already held with valuation1; if r>=O, then r+s>=2O, whereas2O is
already held with valuation1. Neither case can create a smaller2b.

If the valuation2 minimum drops, it must come from r+s with s odd and
s>=O, so

    c'>= (r+O)/4 >= c/2,                           (H8.3)

using r>=b>=c and O>=c. Thus its ternary exponent also drops by at most
one. Both RAW minima O and c may drop, but BOTH ternary exponents cannot.
For a contradiction suppose they cross powers3^u and3^v respectively:

    r<=3^u<O,   c'<=3^v<c<=r.

Then u>=v+1. It follows that r+O>3^v+3^u>=4*3^v, contradicting H8.3.
At most one scan-price level is therefore lost. If it is the odd level,
its physical gap3^u is at least r. If it is the valuation2 level,
4*3^v>=4c'>=r+O>r. Again the lost price is at most N-r.

The price is zero after sorting. Telescoping along the SAME chronological
closure sequence proves every matching completion pays at least Phi(S).
This proves H8.2. The argument is about deterministic scans and does not
require a common input attaining independent passwise move maxima.

## H8.3. Genuine sharing, and the boundary at held16

The threshold distinction is necessary. At N16, execute a real matching
prefix(8,10,14,7). Its normalized minima are(O,b,c)=(7,5,5). The next
matching request5 has true parents10 and15=7+8, and changes them to
(5,5,3): the odd minimum and valuation2 minimum BOTH fall. But their
ternary exponents change only from(2,2,2) to(2,2,1). This is genuine
cross-valuation sharing without a reduction of two scan-price levels.
The exact optimum for this entry is68 scans, attained by(12,4,6,2,3,1).

One must not extend the price theorem mechanically to held16. At N32,
the real universally matching prefix

    (16,17,21,28,14)

ends at S={0,14,16,17,21,28,30,31} below32. The next gap7 has its true
parents14 and21. It newly holds7,23,24. For the naive four-column price
defined as H8.1 with d=1,2,4,8, the drop is31, whereas this pass costs
only25 scans. Specifically the d=1 level9 and the d=8 level24 disappear
together, costing(32-9)+(32-24)=31. This refutes that proposed per-step
lower certificate; it does not by itself prove a better full completion
than the four-column construction. The held8 proof used c<=b<=O and
the precise factor4 in H8.3; its exclusion of two price drops does not
survive arbitrary higher valuation differences.

Here the failed price certificate also reveals a REAL conditional scan
improvement. At the infinite semigroup S=<16,17,21,28,14>, truncated at
any N>=32, the four-column completion is

    (24,8,12,4,6,2,9,3,1), with B=9N-69.

The true matching completion

    (7,8,12,4,6,2,3,1), with B=8N-43,

saves N-26>0 scans. Gap7 has true parents14 and21, and supplies both
24=7+17 and9-order later via the retained smaller constraints. Each
subsequent displayed request has its double and triple already held;
this can also be verified directly in the additive closure. An exact
finite shortest-path audit at N32 gives optimum213, attained by the
second suffix, compared with219 for the column suffix.

The entry can be acquired with a REAL universally matching prefix at
every N: compile the fixed requests(16,17,21,28,14) by recursively
acquiring2g,3g beforeg, skipping held/vacuous requests. Every helper is
a positive multiple of an eventually requested generator, so the final
closure is EXACTLY S plus the vacuous tail. Execute this identical paid
prefix in both compared words. It cancels in their scan difference,
but is not removed from either full bill. All-size legality follows
from the true-parent induction, not from a free installed entry.

This is a conditional improvement over the four-column completion. It
does not show a sub-Pratt whole-word order, and it does not claim that
the improving suffix minimizes actual moves or comparisons. Reusing
such shared-row events across growing scales, while paying acquisition,
is a separate constructive obligation.

## H8.4. Independent checks

python verify_root_held8_completion.py enumerates the reachable closed
held8 states at N=8,12,16,20,24,28,32. It compares H8.1 with an independent
shortest-path recurrence over every legal matching gap, checks every
actual closure edge and the explicit attaining suffix. The enumeration
does not replace the all-entry proof above; arbitrary held8 entries are
covered by the analytic argument, not only the reachable test subset.

PASS:11681 states,98173 transitions, including697 transitions which reduce
more than one RAW minimum. The checker verifies that no transition reduces
more than one ternary PRICE level. It also literally executes the paid
N16 acquisition and its attaining suffix, retaining W/C/B/R, and checks
the held16 failed price certificate. Four whole-word comparison pairs at
N32,64,128,257 additionally execute the real compiled acquisition and both
suffixes on the same ordinary original, verify every matching premise and
the exact scan saving N-26. The N32 conditional optimum is independently
exhausted. No unrestricted optimum is claimed.

## H8.5. Smooth-scale reuse of the held16 improvement cannot improve the order

The H8.3 macro can be deployed on several scales with genuinely shared
acquisition. For example, process smooth scales d in decreasing order.
At each scale acquire the missing orders16d,17d,21d,28d,14d using the
actual2/3 compiler, retaining all orders from earlier scales. Then execute
the missing requests from d*(7,8,12,4,6,2,3,1). All skips depend only on
the real held closure. Every executed macro pass has its true parents;
the final d=1 macro sorts every input. The helper requests are paid and
shared, rather than separately installing the same entry at each scale.

In fact THIS decreasing-all-smooth-scales implementation reduces EXACTLY
to the numerical decreasing Pratt word. Before scale d, the larger smooth
scales2d,3d were already processed, or are vacuous. Every multiplier k>=2
is a nonnegative combination of2 and3. Hence every seed at this scale
and every suffix request other than d is already held. Only d executes.
It cannot have been generated from larger positive gaps. Induction from
the largest smooth scale proves exact word equality, not merely equal
asymptotic counts. Thus this first obvious shared deployment completely
removes the local improvement by acquiring its orders before the macro.
Different scale selection/order is covered by the broader bound below.

Every request in this entire construction has rough core in C={1,7,17}.
The same is true for ANY deployment of these macros on smooth scales,
with any order, repetitions, partial selections or additional conditional
2/3 compilation. Positive smooth multiplication does not change core.
Apply the already proved RB7 support theorem. Its exact service sets are

    E(1)={1}, E(7)={3,4}, E(17)={8,9}.

Thus each requested gap serves at most TWO of the mandatory smooth
separator targets below N/18. On the SAME final word,

    B(w)>=(2N/3) ceil(P(N/18)/2)
         >=(N/3)P(N/18)=Omega(Nlog^2N).             (H8.4)

Pratt belongs to this alphabet and attains the corresponding upper order.
The explicit shared deployment above is exactly that word. Therefore the
smooth-scale deployment idea has precisely the same asymptotic order,
despite its real N-26 local conditional saving. No assumption about the
cost or benefit of each individual macro is needed for the lower.

This is an application of RB7, not a new general lower mechanism. It
rules out this particular route from the held16 gain to a better order.
It does not forbid changing the set of cores as N grows, rescaling by
genuinely rough scales, nonmatching words, or improvements in constants.
Those alternatives need their own real acquisition and actual cost bills.

The same verifier constructs the shared deployment at N32,64,128,256,513,
executes its whole matching word on an ordinary reverse original, checks
every helper/macro parent and all core memberships, and independently
reconstructs the chronological separator assignments using exact coprime
membership. It verifies H8.4, exact equality of the entire generated word
with Pratt, and saves the full real scan bill alongside Pratt's scan bill.
All five cases pass; no saving over Pratt is inferred
from the existence of the local gain.
