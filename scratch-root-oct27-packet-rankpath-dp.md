# Bit-packed common-rank optimization of actual mixed packet programs

2026-10-27. Unregistered, not Lean verified. This is a computational
application of the existing section306 marked-rank path method to MP's
directed programs with the ORIGINAL root comparison weights. It is not
a new generic longest-path theorem or an asymptotic Shellsort bound.

For a d-wire program K and every initial LOW mask I, execute the complete
binary program and store the bitset A(I) of gates that actually exchange.
LOW bits are1, so a directed comparator(u,v) exchanges iff u has0 and v1.
Let X be the bitset of gates whose original chi comparison weight is1.

For a rank-path edge I -> I+{z}, the two coupled binary states differ by
one marker at all times. The marked ordinary key is the LARGER endpoint
of a success exactly when the lower threshold exchanges and the upper
does not. Consequently the exact edge fees are

    w(I,z)=popcount(A(I) AND NOT A(I+{z})),
    c(I,z)=popcount(A(I) AND NOT A(I+{z}) AND X).

A maximal initial rank path assigns ranks successively to the original
packet wires and represents ONE fine input permutation. Summing these
fees gives its complete W/C kernel cost. Therefore for fixed alpha,beta

    V(full)=0,
    V(I)=max_(z notin I)[alpha*w(I,z)+beta*c(I,z)+V(I+{z})]

is the exact joint optimum. Stored maximizing edges reconstruct an
ordinary source; no maximum is taken independently at different ranks.
The inequalities on every edge form a finite upper certificate and the
chosen full path an attaining lower certificate.

Binary histories use2^d simulations. There are d*2^(d-1) rank edges,
whose fees can be computed by bit operations on the gate histories.
Thus factorial fine enumeration is avoided. Uniform INPUT conditional
first and second joint moments follow by summing, rather than maximizing,
over the same edges, weighting each continuation by the factorial of
its remaining ranks. They concern fixed Q, not random word order.

The independent brute check covered288 weighted objectives on arbitrary
directed programs at d2..7, comparing all permutation costs and the five
joint moment sums(W,C,W²,WC,C²). Actual complete Gray fibers through N129
were also optimized and their ordinary attainers replayed. At width12,
the largest sample fiber has approximately2.3e92 fine inputs; its joint
maximum W+C=4296 and TOTAL=7314 were obtained from the common-rank
programs, not sampled as an estimated maximum.

`scratch_root_oct27_paid_packet_compression.py` further proves and checks
that the forced constant ledgers shift these exact maxima and moments
correctly when the original long programs are replaced by quadratic
cores. This enables analysis of genuinely mixed rank packets; the outer
coarse-history extremum and its forced transport still need a useful
all-input bound for an explicit legal schedule.
