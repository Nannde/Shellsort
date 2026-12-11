# The exact price of the child slot transport in NI

2026-10-27. A finite quantitative follow-up to
`scratch-agent-oct27b-lower-numeric-interval-autonomy.md` (NI). The basic
rank coarsening and entry-inversion facts are reused. This identifies a
sharp scale factor that must be retained in a proposed NI child-geometry
dichotomy. It does not prove a new all-word complexity lower.

## NT1. A precise permutation at every actual complete pass

Fix one actual current state, a consecutive numeric interval J containing
m keys, and one real complete g-pass. Number its current J-sites in
increasing physical order by 1,...,m. NI's fixed coarse trajectory gives
the postpass J-sites and partitions the input J-sites by their actual
g-runner. Sort the J keys within each such group at their INPUT sites,
then send the k-th key of each group to the k-th OUTPUT J-site in that
same runner. The second map is a permutation tau of the m abstract slots
when the output J-sites are again numbered in physical order.

Let E_J be the genuine number of successful shifts of this pass whose
two named keys include exactly one key in J. This number is determined
by the coarse trajectory, independently of J's internal rank order.
The actual same-J shifts remain the group's true entry-inversion fee.

Then, for m>=2,

    Inv(tau) <= min(g-1,m-1) E_J.                 NT1

For g=1 the transport is order preserving, even when outside keys cross
J keys. Thus tau is the identity in this case. For m<=1 its inversion
count is also zero.

## NT2. Proof without a free operation in the execution

For the proof only, fill the SAME current coarse template with the J
ranks increasing in global physical order. Each actual g-runner's J
subsequence is now increasing. The complete g-pass therefore has zero
same-J entry inversions, hence zero same-J successful shifts. Its real
outside-key endpoints and E_J are unchanged by NI's monotone coarsening.
Its final J order is exactly the output labels of tau, since the group's
sorting step was inert on this chosen order.

View every successful insertion shift as its genuine inverted exchange
of two named keys at distance g. An exchange of two outside keys leaves
the J order unchanged. An exchange of one J key and one outside key
moves that one J key past at most min(g-1,m-1) other J keys, so changes
the ordinary inversion count of the abstract J order by at most this
number. There are E_J such exchanges and no same-J exchanges in this
proof execution. The initial J inversion count is zero. Summing the
absolute changes proves NT1.

The auxiliary internal filling proves a bound on the fixed transport;
it is not substituted for the actual input in a lower construction.
E_J is the actual input's fixed external bill. No actual comparisons,
scans, group sorting, or physical outside exchanges have been omitted.

## NT3. One external shift can erase or create m-1 descendant inversions

Take n=m+1, gap g=m, and J={1,...,m}. The actual current template is

    [ a_1, a_2, ..., a_m, 0 ],

where (a_1,...,a_m) is ANY permutation of J. The only nontrivial runner
contains sites 0 and m. Its one true successful shift exchanges a_1
with 0. Every other runner is a singleton. The actual result is

    [ 0, a_2, ..., a_m, a_1 ].

Here E_J=1, the same-J fee is zero, and tau is the left cyclic rotation
of m slots, whose inversion count is m-1. Equality holds in NT1.

With (a_1,...,a_m)=(m,1,...,m-1), this one external shift removes m-1
ordinary J inversions. With (1,2,...,m), it creates m-1. Both statements
concern actual ordinary permutations and a genuine complete pass.
Appending gap one gives a complete word sorting every ordinary input;
its final insertion fee is respectively 0 or m-1, and its scans and
comparisons are retained. No independent child input is substituted
between these two passes.

Thus a proposed scale-free inequality such as

    child transport inversions <= C * external successful shifts

fails for every universal C. The amplification m-1 already occurs in
one pass, with no delicate rough prefix or boundary limit.

The coefficient in NT1 is sharp for every pair g,m>=2. If g<=m,
take the m+1 sites, put 0 at site g, and fill every other site with
1,...,m increasingly. If g>m, take g+1 sites, put 1,...,m at sites
0,...,m-1, put outside ranks m+1,...,g at the intervening sites, and
put 0 at site g. In both cases the unique g-inversion is between
sites 0 and g, so E_J=1. The J key initially at site 0 moves past
exactly min(g-1,m-1) other J keys. Their induced transport has exactly
that many inversions.

## NT4. What NI can safely export

Each fixed child transport can be represented by an adjacent-swap
factorization of exactly Inv(tau) abstract swaps. NT1 pays this
representation by a weighted REAL external bill, with weight at most
min(g-1,m-1). This is an exact description of the induced program;
the abstract swaps are not claimed to be additional actual Shellsort
operations or independently chargeable lower costs.

Consequently NI's exact compatible-child maximum identity remains valid,
but retaining near-arithmetic child geometry cannot be justified by
counting external moves alone. A new quantitative dichotomy must retain
the physical gap, the child population, or stronger information about
the moving support. Absorbing the factor g or m for free would recreate
the same missing multiscale payment.
