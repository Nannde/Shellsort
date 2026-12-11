# Exact ordinary rank-path folding in a completed two-chain merger

2026-10-19, root continuation. This records the actual ordinary-key
counterpart of the binary Haar result. It preserves one rank path and
its fragmentation. It is not a sub-Pratt ordinary upper and is not a
stopping result. No frozen verifier or registration is used.

Take an actual ordinary 2-sorted list, and execute odd gaps 3^b in
descending order through 1. For each numerical threshold tau let a,b
be its even/odd LOW counts, e=a-b and u=2e-1. These are counts on the
ONE current list. For successive global rank thresholds, e changes
by exactly +1 or -1; equivalently u changes by +2 or -2.

At an actual complete g-pass its entry holds 2g and 3g, hence its
successes form a matching. For a threshold, the exact binary number
of inverted g-pairs is

    J_g=(e-(g+1)/2)_+ +(-e-(g-1)/2)_+
       = (|u|-g)_+/2.                                  (TF1)

The 3g order implies |u|<=3g. Indeed the maximum inverted physical
span in a 2-sorted binary list is 2D-1, where
D=max(e-1,-e)=(|u|-1)/2; holding 3g is equivalent to D<=(3g-1)/2.
For positive u each threshold success moves a LOW even-to-odd and
reduces e by2; for negative u the sign is reversed. Thus the TRUE
complete-pass output profile is the scalar tent fold

    u'=u                              if |u|<=g,
    u'=sign(u)*(2g-|u|)                if g<|u|<=3g.     (TF2)

This formula is simultaneous for all thresholds, not a selection of
independent binary entries. On the odd integer lattice its breakpoints
are odd; therefore adjacent u-values differing by2 continue to differ
by2 after TF2. The folded curve is still the actual ordinary rank path.
The sign of a step says which physical parity contains that numerical
key after the pass. No numerical rank span has been charged as moves.

Every successful ordinary pair has two distinct numerical endpoints,
and no key participates twice in a matching pass. Its threshold interval
contributes one to J_g. Consequently

    2 W_g = TV_tau J_g.                                (TF3)

TF1-TF3 give an exact whole-merger computation using only the initial
ordinary rank walk and the fixed scalar folds. Each initial rank edge
retains its identity through all folds. Its endpoints never increase
their maximum absolute value. If that initial maximum is R>=1, its
J_g variation is either0 or1 at each pass and can be nonzero only when
g<R. Hence this ONE merger has the intrinsic bound

    W_merger <= (1/2) sum_rank_edges ceil(log_3 R_edge). (TF4)

Thresholds outside the key range are included as the two constant
exterior states; their rank edges are precisely the keys, so there are
n terms. Initially no LOW keys gives e=0, while the final all-LOW
threshold has e equal to the difference of actual parity-chain lengths;
both exterior states are genuine, including odd finite list lengths.
R_edge is at most2n+1; TF4 recovers O(n log n), and often a smaller
input-sensitive price. It does not improve the worst ordinary order.

The distinction from the binary Haar theorem is explicit. Binary cost
uses the values J_g at one threshold, and admits a common squared Haar
budget. Ordinary cost uses variation in tau; each fold may turn an
initially monotone part into multiple active arms. Pointwise decrease
and squared area do not prevent repeated activity of the same rank
edge. Summing TF4 over a completed binary hierarchy still permits the
known squared-logarithm cost. A useful positive construction must share
this rank-edge occupation across an interleaved word or alter the
merger/frontier so that repeated folds acquire genuine new witnesses.

Fresh direct actual insertion probes checked792 ordinary two-sorted
inputs at lengths2 through89 and2916 complete pure-three passes. Every
simultaneous scalar fold and TV equality TF1--TF3 passed. This run wrote
no registered artifact and establishes no new ordinary asymptotic bound.

The transport route's binary-column-haar note proves a sharp binary
Theta(N sqrt(log N)) result. The present formula explains precisely
which ordinary fragmentation term remains after that genuine binary
gain; it must not be omitted in a proposed transfer.
