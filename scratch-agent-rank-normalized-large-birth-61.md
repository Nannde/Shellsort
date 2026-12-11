# Exact all-input large births under rank-normalized inversion kernels

These are all-input statements. The large-birth family below is not claimed
to satisfy retained fine p/h sortedness or any complete selected prefix.
It does not exclude a different potential depending nonlinearly on richer
history. No frozen classification proof is modified or duplicated.

For a permutation of ranks 0,...,N-1, define the global inversion potentials

    Phi_inv(A)=sum_{i<j,A_i>A_j} 1/(A_i-A_j),
    Phi_LCA(A)=sum_{i<j,A_i>A_j} 1/L(A_i,A_j),

where L(x,y)=2^bit_length(x xor y) is the width of their least common
ancestor in the aligned dyadic rank tree, padded to the next power of two.
The same kernels can be restricted to one physical lag or to d-chain pairs.

## Minimal-length failures

Exact permutation enumeration gives these minimal-N counterexamples:

* Inverse gap, physical lag 1: q=2 maps [1,2,0] to [0,2,1], and the
  potential increases from 1/2 to 1.
* Inverse LCA, physical lag 1: q=2 maps [2,0,1] to [1,0,2], and the
  potential increases from 1/4 to 1/2.
* Inverse gap, all global inversion pairs: q=2 maps [1,2,3,0] to
  [1,0,3,2], with potential 11/6 -> 2.
* Inverse LCA, all global inversion pairs: q=3 maps [2,0,3,1] to
  [1,0,3,2], with potential 3/4 -> 1.

The separate exact search audit exhausts every smaller N before finding
these cases. Minimal length is asserted; no lexicographic-minimality claim
among all same-length witnesses is needed.

## An analytic family with Theta(N log N) birth in one pass

Let N=2^m, m>=2, k=N/2, and q=k. Set

    low_i=k-1-i,  high_i=N-1-i,  0<=i<k.

The q-sorted output is

    B=[k-1,...,0, N-1,...,k].

The input A places (low_i,high_i) at physical positions (i,i+k) when i
is even, and (high_i,low_i) when i is odd. Every q-chain has two entries.
Exactly k/2=N/4 of them are inverted, so the complete q-pass makes precisely

    W_q=N/4

insertion shifts and produces B.

For a pair of column indices i<j, both output rank-half pairs invert.
If i,j have the same parity, both remain inverted in A. If they have
different parity, exactly one remains inverted in A. Thus the new internal
potential minus the old internal potential is the sum of one kernel weight
over all opposite-parity pairs in one reversed rank half.

### Exact inverse-LCA birth

At LCA width 2, each two-leaf node contributes 1/2 to that sum, for a
total k/4. At each width 2^ell>=4, opposite-parity pairs crossing the two
children number (2^ell)^2/8 per node. Their weighted contribution is
2^ell/8 per node, hence k/8 per level. There are m-2 such levels. The
total new internal contribution is therefore

    k/4+(m-2)k/8=N m/16.

All cross-half rank pairs have LCA width N. With the alternating column
assignment their old physical inversion count is exactly k^2/2:
k^2/4 cross the two physical halves, and k^2/4 lie within them. The old
cross-half potential is consequently N/8; the output has no such inversion.
Hence the exact positive birth is

    Phi_LCA(B)-Phi_LCA(A)=N(m-2)/16.                  (1)

For completeness,

    Phi_LCA(B)=N(m-1)/4,
    Phi_LCA(A)=N(3m-2)/16.

Thus one complete pass creates Theta(N log N) normalized potential while
making N/4 shifts. Its birth per shift is (m-2)/4, unbounded with N.

### Inverse-rank-distance birth

The new internal contribution is

    H_k=sum_{odd 1<=t<k}(k-t)/t=Theta(k log k).

The old cross-half contribution is at most the weight of all unordered
pairs between the two rank halves. For rank gap t there are at most t
such pairs; there are fewer than N possible gaps. Thus that total is at
most N. If C_cross denotes the actual old cross-half weight, the exact
change is

    Phi_inv(B)-Phi_inv(A)=H_k-C_cross,
    0<=C_cross<=N.                                   (2)

Equation (2) is Theta(N log N) for all sufficiently large N. The ordinary
global inversion count still decreases: this is concentration into closer
rank pairs, not creation of more unweighted inversion pairs.

## Consequence and scope

Neither kernel is universally monotone. More strongly, neither permits a
uniform O(N) positive-birth allowance per complete pass on all inputs.
A positive birth of order N log N is possible in one actual pass with
only N/4 shifts. This rules out repairing these particular normalized
potentials with an all-input additive O(N) birth budget.

Both potentials have only O(N log N) total all-input capacity. For inverse
gap, sum every unordered rank pair to obtain

    Phi_inv <= sum_{t=1}^{N-1}(N-t)/t <= N H_{N-1}.

For inverse LCA, a full dyadic tree of P<2N leaves contributes P/4 at
each rank-tree level, giving O(N log N). These capacity bounds do not
restore monotonicity or cost dissipation.

The finite retained-fine failure is supplied separately, with its own
proof and verifier. The large-birth construction here must not be called
a retained-fine or full-prefix lower.
