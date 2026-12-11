# Audit of the exact far-traffic prefix-inert construction

Use a single old gap `2q`, with `q>=4`, and let
`h=floor((N-1)/(4q))`. The active q-chain starts at position zero; its first
`2h` positions are `0,q,...,(2h-1)q`, all below `N/2`.

Let `ell` be the full length of this residue-zero q-chain. Assign the entire
q-chain a contiguous top rank interval of length `ell`, not only the first
`2h` tokens. On the first `2h` positions put the interleaved two-stream block `[h,0,h+1,1,…,2h−1,h−1]`; on
its suffix put the remaining interval ranks in increasing order. Every other
q-chain receives a lower contiguous rank interval and is increasing.

Each 2q-chain is then increasing: the active even and odd subchains have
increasing high/low prefixes and increasing suffixes above them, while all other
2q-chains are increasing by construction. Thus the original input is fixed by
the old 2q pass. The q-pass acts only on this interleaved prefix and makes
`h(h+1)/2` swaps.

Since `ell<=ceil(N/q)`, active homes are at least `N-ell>=3N/4-1` for `q>=4`,
whereas active positions are below `N/2`. For `q=o(sqrt(N))`, all active
home distances exceed q eventually. Each inversion swap has both homes to the
right of both physical positions, so the convex-Monge equality gives zero
ordinary-footrule drop. The low token moves left q, making a far wrong-way
birth of q; hence `beta_far/q` equals the number of swaps on this pass.

For any fixed radius rho, `F_rho=sum_i (|i-home_i|-rho)_+` is also nonincreasing
under inversion swaps because `(t-rho)_+` is convex and its distance matrix is
Monge. Changing rho between passes creates separate birth terms; fixed-radius
Monge monotonicity does not bound those terms, and no O(N log N) shrinking-radius
claim follows without additional prefix-height structure.


