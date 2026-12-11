# One periodic original source pays the full four-sorted Pratt strip

2026-10-11. Root independent construction following the static congestion certificates. No Lean, all-word optimum, or universal merger lower claim. It proves a sharp leading worst cost for one specified nondivisor family and establishes genuine same-source compatibility through its whole chronological word.

Let S_n be the descending word of all 3^j and 2*3^j less than n. Initially Fix(4) makes all higher powers-of-two Pratt columns inert. Every pass in S_n has retained 2q/3q ordering, either from preceding passes, original4 ordering, or a vacuous top. Its q-chain inversions are a disjoint matching, so W_q<=n/2. The number of passes is 2log_3 n+O(1), giving Wmax<=nlog_3 n+O(n).

## 1. Explicit affine windows

A four-periodic numerical permutation has values X(i)=x_(i mod4)+4floor(i/4). Begin x_0=(0,1,2,3). For level j, q=3^j, undo a perfect odd-q matching whose starting residues are0,2, then undo a perfect2q matching whose starting residues are0,3 for even j and0,1 for odd j. The inverse swaps use the current post-window evaluated at i+q for starting residues and i-q for their partners.

The resulting two-step window recurrence is

    x_(j+1)=(x3+3q-3,x2-3q-1,x1-q+1,x0+q+3), j even;
    x_(j+1)=(x1+3q-1,x0+q+1,x3-q-1,x2-3q+1), j odd.

Bases x_0,x_1,x_2,x_3 are (0,1,2,3),(3,-2,1,4),(6,7,0,-7),(17,-28,-1,18). For R=4s+b, 0<=b<4, the closed formula is

    x_R=x_b+3^b*(81^s-1)/80*V_b,
    V_even=(52,44,-12,-84), V_odd=(52,-84,-12,44).

This follows by four recurrence steps; the constant corrections cancel. Every window is an affine bijection: each reverse step is an actual involution on positions, commuting with translation by4. Its mean remains6.

## 2. Retained ordering and exact infinite passes

Put p=3^R. The four increments X(i+p)-X(i) are strictly positive. For b=0,1,2,3 their base vectors are respectively (1,1,1,1),(1,9,1,1),(9,1,1,25),(25,73,1,9). In the closed formula their added coefficients are 3^b*(81^s-1)/80 times (72,24,8,216) for even b, and (72,216,8,24) for odd b. All are nonnegative, with positive bases. Therefore x_R is exactly4-sorted and p-sorted for every R.

Undoing the odd-q matching from x_j produces an intermediate U. Since x_j is q-sorted, U is 2q/3q-sorted: the perfect matching is periodic after2q, and its displacement is +/-q, so an odd lag at least3 still compares positive q-chain distance. U is also4-sorted by affine periodicity. Undoing2q gives x_(j+1), now3q-sorted by the proved window formula. On this entry 4q ordering comes from Fix4 and6q from Fix3q; hence its2q-chain inversions are a matching. The reverse pairs are inverted because U is2q-sorted, so the complete2q pass restores U. The subsequent q-pass similarly restores x_j.

Thus the descending truncated strip w_R with levels0,...,R-1 performs a perfect matching at every one of its2R passes on this same infinite original source, finishing at identity. This is not a sum of independently chosen stage adversaries.

## 3. Restrict to an actual finite array

Restrict X_R to physical sites0,...,n-1, then optionally standardize its distinct keys to ranks. It retains4/p-sortedness. All larger prefixes of S_n consist of multiples of p, so they are literally inert. The remaining suffix is w_R when 2*3^(R-1)<n.

Finite w_R passes also retain2q/3q ordering and swap a disjoint inversion matching. Suppose before a pass the finite numerical state agrees with the infinite state on [B,n-B). After the q-pass they agree on [B+q,n-B-q): every such site's prescribed matching partner was inside the old agreement interval. Starting with B=0 gives B_j=sum of earlier/current gaps. At least n/2-B_(j-1)-q matching edges per pass are fully inside the old interval (a negative lower is harmless). Therefore

    W_(S_n)(source)>=Rn-sum_(j=1)^(2R)B_j
                    >=Rn-3R(3^R-1).

This explicitly pays finite boundaries; no new source is substituted between stages.

For large n choose the largest R with 3^R<=n/[6ceil(log_3 n)]. Then R=log_3 n-log_3(log n)+O(1), and the boundary loss is at most n/2. Consequently

    max_(Fix4) W_(S_n)>=nlog_3 n-nlog_3(log n)-O(n),
    max_(Fix4) W_(S_n)=(1+o(1))nlog_3 n.

## 4. Actual comparisons

At each strip pass, retained2q ordering makes each q-chain a merge of two increasing subsequences, so each chain has at most one nonroot minimum record. Thus C_q=W_q+n-q-R_q with0<=R_q<=q. Summing q over the strip is O(n), uniformly for every input. Hence

    max_(Fix4) C_(S_n)=(3+o(1))nlog_3 n.

The one-column direct powers-of-three merger from the static15-state theorem has uniform upper (7/3)nlog_3 n+O(n). It therefore strictly improves the actual full two-column strip comparison leading coefficient as well as the earlier explicit parity-divisor benchmark. It is not a matching merger upper, and the arbitrary fixed-word optimum remains open.

The verifier checks the algebra and all-r positive-gap coefficients with big integers, the infinite forward perfect-match restoration, and literal finite insertion/core agreement and comparison records. The exploratory search was only used to discover the alternating matching phases; the theorem uses the explicit recurrence and closed form.
