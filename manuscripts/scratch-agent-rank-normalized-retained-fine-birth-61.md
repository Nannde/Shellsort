# Rank-normalized potential births on a high-fit retained-fine input

This is a finite retained p/h-sorted input family. It does not assert
sortedness at every gap of the complete selected prefix. Its pass has one
short q-inversion, so it is not a long-inversion cost lower. It separately
refutes monotonicity of the proposed normalized d-chain pair potentials
within the retained-fine class, including an explicit high-fit scale.

## Input and complete pass

Let M>=8 be divisible by four, and put

    d=4, q=M-3, p=M+1, h=M-1.

For any N>=M, first build a length-M permutation by assigning

    index:  0  1  2  4  6  M-5  M-1
    rank:   0  1  5  4  2   6    3.

Fill the other positions, from left to right, with the unused ranks
7,...,M-1 in increasing order. Append rank i at every index M<=i<N.
The seven designated positions are distinct even at M=8.

The initial array is p/h-sorted. Within the original length M, the only
nonvacuous h edge is index 0 to M-1, with ranks 0<3, while p is vacuous.
Every retained edge ending in the appended portion has a larger target
rank. Hence for N>=3q+1 both retained gaps are present and the same proof
still applies.

In the q-pass, the only inverted pair is indices 2 and M-1, of ranks 5
and 3. Every other first q-chain pair is increasing; all appended chain
entries exceed the original ranks. Thus the complete pass swaps exactly
those two positions and makes one insertion shift.

The residue and fine conditions are

    p=q=1 mod d, h=3 mod d,
    3q-h=2M-8 >= 2(p-q)=8.

For example M=8192,r=128 satisfies M>=16rd and p-q=4<=2M/r.
The verifier uses N=3q+1, so this high-fit example is not relying on a
vacuous physical retained gap.

## Exact potential changes on d-chain inversion pairs

Consider Phi_inv,d=sum over inverted d-chain pairs of 1/(rank gap), and
Phi_LCA,d with weight 1/2^bit_length(rank_x xor rank_y).

The source index 2 lies in residue 2. Its only inverted outgoing d-pair
is to index 6, with rank 2. Its rank changes 5 -> 3, so this pair changes

    inverse-gap weight 1/3 -> 1,
    inverse-LCA weight 1/8 -> 1/2.

The sink M-1 lies in residue 3. All its preceding d-chain ranks exceed
5. In particular the rank at index M-5 is 6. Its rank changes 3 -> 5,
so that designated pair changes

    inverse-gap weight 1/3 -> 1,
    inverse-LCA weight 1/8 -> 1/4.

All other incoming inverse-gap weights also increase, because their
unchanged upper rank x>5 has 1/(x-5)>1/(x-3). Every subsequent appended
rank is larger, so it supplies no new outgoing inversion. Consequently

    Phi_inv,d(output)-Phi_inv,d(input) >= 4/3.          (1)

At M=8, the two listed pairs are all affected inversions, so equality
holds in (1). At M>=12, index 3 has rank 7; its incoming inverse-LCA
weight changes 1/8 -> 1/4. Every other relevant rank is at least 8, for
which LCA(x,3)=LCA(x,5). Hence

    Phi_LCA,d(output)-Phi_LCA,d(input)
      =1/2 when M=8,
      =5/8 when M>=12.                               (2)

The ordinary unweighted I_d does not change: each affected inversion
survives, and no other pair changes its inversion status. The linear
key-span potential decreases. There are (M-4)/4 incoming sink pairs,
each losing span 2, and the source pair loses span 2. Therefore

    S_d(input)-S_d(output)=M/2.                       (3)

The large loss in (3) is fully compatible with births in (1)-(2). It is
the rank-interval narrowing that inverse normalization rewards.

## Limits of this obstruction

These kernels fail monotonicity even with the retained fine certificate.
This family alone does not rule out an O(N) controlled-birth allowance
under richer history: its own normalized birth is bounded and its cost
is one. The separate all-input construction gives Theta(N log N) births
in one pass, but that construction has not been shown retained-fine.

Both kernels have O(N log N) total capacity. Consequently the earlier
p/h-common-period family, at fixed fitting q and N->infinity, also rules
out a local estimate W_q<=C_0N+C_1 Delta Phi with N-independent constants
on p/h-sorted inputs alone: its W_q=Theta(N^2/q), whereas any potential
drop is at most O(N log N). This is a capacity obstruction on that local
class, not a complete-prefix lower.

A nonlinear two-endpoint/history occupation functional might use more
than these pairwise normalized weights. None is constructed or ruled
out here. The exact min(P,M) threshold cancellation cannot simply be
summed with either proposed pair kernel, as the explicit births show.
