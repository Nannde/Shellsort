# A fixed numeric-window shallow fee on one ordinary history

2026-10-19. Independent continuation of the TG construction. This pays
an actual subclass of the remaining thin events; it does not close the
whole-word moves bound. No frozen registration or old verifier is used.

Let x be any permutation of 0,...,N-1. Allow ANY subsequent ordinary
inverted exchanges, with arbitrary lengths, roles and intermediate
states. Fix a physical cut p between sites p and p+1, and a FIXED set
V of numerical keys. At a crossing A>B define the actual post-degrees

    d_A = #{keys > A in the prefix},
    c_B = #{keys < B in the suffix}.

These also equal the same strict counts just before the exchange.
For every integer q>=0, the number of crossings satisfying

    A in V and d_A<=q

is at most |V|(q+1). The symmetric count satisfying B in V and
c_B<=q has the same bound. There is no cofinite-barrier premise and
the bound covers the ENTIRE same history, including uncounted exchanges.

For a fixed numerical A, let h_A be the number of prefix keys greater
than A, even while A itself is in the suffix. A crossing replaces a
larger prefix key by a smaller suffix key, so h_A never increases;
internal exchanges do not change it. Between two departures of A
from prefix to suffix, A must return as the smaller endpoint of a
crossing D>A. That return removes D from the prefix and inserts A,
so h_A decreases by exactly one. Hence the h_A values at successive
departures are strictly decreasing nonnegative integers. At most q+1
are <=q. The proof for B uses the nonincreasing number of suffix keys
smaller than B and its successive arrivals. This charges the actual
numerical key, not a physical site that may acquire fresh keys.

Now fix H>=1 and the sparse grid cuts p=tH-1 in [0,N-2]. Assign each
exchange of physical length >=H to its FIRST crossed grid cut. At the
assigned cut, consider a thin event 0<A-B<H for which at least one
endpoint has numerical distance <=H from p. Both endpoints then lie
in the FIXED window

    V_p = [p-2H,p+2H] intersect {0,...,N-1},

whose size is at most 4H+1. Applying the two bounds above at each cut
pays every such event with min(d_A,c_B)<=q by the union bound:

    W_near,shallow
      <= 2(4H+1)(q+1) floor((N-1)/H)
      <= 10 N(q+1).                                  (NW1)

All quantities refer to the same actual history. The selection of the
first cut only removes events from each fixed-cut account. Extra
crossings at the cut can only decrease the key depth and do not refill
its q+1 allowance. In particular NW1 has NO factor C/H=B when used in
a tail-C-to-tail-H TG band. It remains valid after the exact exception
compilation because that is another literal ordinary history.

This does not pay near-window deep events, or far-window shallow/deep
events. In particular it does not assert that a near key has only q+1
total crossings: its permitted departures require the ACTUAL shallow
depth test at this fixed cut. The common all-band credit and the Gray
chronology of the remaining events are still required for a new order.
