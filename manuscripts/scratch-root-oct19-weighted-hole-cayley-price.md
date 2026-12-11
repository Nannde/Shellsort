# A cyclic distance-graph price for a complete ordinary gap acquisition

2026-10-19, root ongoing constructive research. This strengthens the
available weighted-hole certificate without assuming an acquired Apéry
profile is free. It is not a new whole-word asymptotic bound, and is not
a stopping result. No registered artifact is changed.

Let the actual entry hold an additive semigroup S, with q in S. For an
entry inversion distance L define E_L={i:x_i>x_(i+L)}. The full ordinary
insertion g-pass has the exact identity

    W_g = sum_(k>=1) |E_(kg)|.

These are entry pair distances, not distances at the time the pairs
eventually exchange. One complete pass has one scan, even when many of
these distances are absent from S.

## CG1. A literal cyclic host for inversion starting sites

For a missing L put

    B_L={d in {1,...,q-1}: L-d in S and L-q+d in S}.

Membership includes zero reflexively and excludes negative integers.
The set B_L is symmetric under d -> q-d. If d belongs to B_L, then
adding the genuinely held q also proves L+d and L+q-d held. Hence
both physical differences d and q-d are forbidden between two
members of E_L: two length-L inversions and the two corresponding
held cross relations would give a strict cycle of numeric inequalities.

Consequently, in every q consecutive physical sites, E_L is an
independent set of the simple undirected Cayley graph on Z/qZ with
connection set B_L. Write alpha_L for its independence number. Then

    |E_L| <= N alpha_L/q.                                  CG1

To remove the physical end effect, repeat the actual array in t
rank-separated blocks. All S-orders persist across the block
boundaries, and the number of length-L inversions is exactly t|E_L|.
Sum the q-window independence bound over all translated windows;
only O(q) endpoint terms remain. Divide by t and let t increase.
No wraparound keys or cyclic comparisons are introduced into the
actual Shellsort execution.

If B_L is empty the ratio is one. If L is held the price is zero.
One may take the minimum of CG1, every proved interval-packing price,
and any separately proved distance-clique price. The q used here can
be any genuinely retained positive order, not necessarily min(S).

## CG2. An explicit spectral upper certificate

The graph is d_L-regular, d_L=|B_L|. Its real eigenvalues are

    lambda_s=sum_(d in B_L) cos(2*pi*s*d/q), 0<=s<q.

When d_L>0, lambda_min<0 and the standard elementary quadratic
independence bound gives

    alpha_L/q <= -lambda_min/(d_L-lambda_min).             CG2

For completeness, if u is the indicator of an independent set of
size a, write u=(a/q)1+z. Its edge quadratic form is zero, while
z perpendicular to 1 and ||z||^2=a-a^2/q. Thus

    0 = d_L*a^2/q + z^T A z
      >= d_L*a^2/q + lambda_min*(a-a^2/q).

Rearrangement proves CG2. A numerical FFT value alone is not a
rigorous upper certificate: a proof or outward-certified lower bound
on lambda_min is required, because the displayed ratio increases
as -lambda_min increases. Exact graph independence is also an
allowed finite certificate, but a uniform growing bound must still
be proved.

## CG3. The paid constructive objective

For each actual entry semigroup choose any rigorous resulting
rho_S(L). Then one literal complete g-pass satisfies

    W_g <= N sum_(k>=1) rho_S(kg),
    C_g <= N sum_(k>=1) rho_S(kg) + max(0,N-g).

The actual next retained semigroup is S+g*N_0. A sequence ending in
held order 1 therefore has an all-input comparison upper obtained
by summing ONE scan per actual acquisition and these weighted-hole
prices at the successive genuinely acquired semigroups. The same
gap may collect many constraints at once; replacing it with separate
fundamental passes does not preserve its scan count.

CG1 does not imply that an Apéry vector with small average height has
a spectrally good B_L. The connection set is an intersection of two
specific genuine lower-held neighborhoods. Neither a random residue
model nor a low Fourier norm of one neighborhood can be substituted
for a proof about that intersection. Acquiring and maintaining such
neighborhoods is the current whole-word construction obligation.
