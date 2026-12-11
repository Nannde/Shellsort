# Pairwise orthogonal columns still do not pay the full coupled bank

2026-10-27. Root extension of the lower lane's collapsed-column example.
This is an all-size counterfamily to a proposed general service theorem.
It is not a counterexample to the original CB law, whose K independent
coordinate characters realize all 2^K joint sign patterns.

Later same-day quantifier correction: the existing519.1 random-word
theorem implies that EVERY fixed original input law has some fixed word
of O(NlogN) mean TOTAL. See `scratch-root-oct27-universal-law-fixed-word.md`.
Thus even the full original CB joint-pattern law cannot give the desired
super-logarithmic mean lower against all fixed words. The counterfamily
below remains valid, but full joint independence alone cannot repair that
universal service target; a worst-case lower must respect word-dependent
hard-input quantifiers.

## OB1. A smaller joint pattern space with K orthogonal columns

Fix K>=2, q=2^K, r=ceil(log_2(K+1)), and d=2^r. Then d divides q,
K+1<=d<2(K+1), and F_2^r has at least K distinct nonzero vectors.
Choose any fixed such a_0,...,a_(K-1). Define

    chi_j(s)=(-1)^(a_j dot binary_r(s mod d)).

Each chi_j is balanced over d, and distinct columns are pairwise
orthogonal over d and therefore over q. They are not jointly independent:
there are only d possible sign vectors, with entropy at most r bits,
instead of all 2^K possible patterns in the original coordinate law.

Keep the original independent parameters

    0<=E_j<2^(K-j-1),

and the original periodic raw-key construction

    A_E(i)=i+q sum_j chi_j(i mod d) E_j.

For integer parameters this is an integer bijection: residues modulo q
are unchanged, and each residue progression is shifted by a fixed
integer multiple of q. Its period-q displacement has mean zero because
all columns are balanced. Let D=q^2. Its raw displacement is strictly
less than D, and A_E(i+d)=A_E(i)+d. In particular every finite restriction,
rank-standardized once to an ordinary input, is truly d-sorted.

The same original bit involutions flip one parameter by Delta=2^ell,
changing every raw key by exactly +/-qDelta. Thus the initial normalized
coupled bank is still K(K-1)/2. Raw L1 contraction through every actual
complete pass is unchanged. At the actual sorting endpoint, the
zero-mean periodic integer bijection agrees with the ordinary index in
the finite bulk; the existing CB boundary argument at N=64K^2q^3 gives
the same terminal bank <=1/(8K). No orthogonality is needed for these
initial-bank or boundary statements, so they apply to this family.

## OB2. A fixed genuinely matching word sorts this whole law cheaply

Use in decreasing numerical order the finite gap set

    G={2^a3^b : 0<=a<r, b>=0, 2^a3^b<2D}.

Omit gaps >=N on length-N inputs. Every gap in G is fixed by K alone;
the word does not inspect the parameters, sign realization, or input.

For a current g=2^a3^b, its double has one of two sources. If a+1<r,
then 2g is an earlier larger member of G or is at least2D. If a=r-1,
then 2g=d3^b is a positive multiple of the original held d. Its triple
3g is an earlier larger member of G or is at least2D. Thus both parents
are genuinely held before every executed pass.

Orders of size at least2D are available throughout. To justify this
without a finite/infinite shortcut, the original raw finite array lies
coordinatewise strictly between the two sequences i-D and i+D. Every
complete g-sort is coordinatewise monotone and fixes these increasing
bounding sequences, so every actual raw intermediate array retains the
same displacement envelope. For j-i>=2D the raw value at j is therefore
larger than at i. Rank-standardization preserves the entire comparison
history and every sortedness premise. Also, all previously held gap
orders persist through complete gap sorts.

True 2g and3g order imply that only adjacent g-chain edges can be
inverted, and those inversions form a matching. Hence each actual pass
costs W<=N/2, scans<=N, C<=W+scans, TOTAL<=3N. The last gap is1, so
the finite array is fully sorted. The number of gaps satisfies

    |G|<=r[1+log_3(2D)]=O(K log K),
    worst TOTAL on this entire original law = O(NK log K).     OB1

This is uniform over all independent parameter choices and all finite
lengths N, including the large declared CB length. Entry d-order is a
property of every original input in this counterfamily, not an unpaid
prerequisite artificially added during the schedule.

## OB3. What this rules out and what it leaves open

The family has K balanced, distinct, pairwise orthogonal columns, the
full K(K-1)/2 initial coupled bank, its small terminal boundary, and the
generic same-law min/max contraction and kinetic identities. Nevertheless
its entire law is sorted with O(NK log K)=o(NK^2) actual TOTAL.

Therefore those hypotheses alone cannot imply an Omega(NK^2) service
bound. A proof must use more than pairwise orthogonality. In particular,
the full joint-pattern structure of the original coordinate Walsh law
is not redundant. An immutable permutation of its 2^K residue rows
preserves that full structure and is not covered by this counterexample.

This does not rule out an Omega(NK^2/log K) bound for the weaker class,
does not supply a matching lower for it, and does not say that joint
independence alone suffices for the original required service theorem.
The requested unrestricted Shellsort matching bounds remain open.

The fresh independent checker
`verify_root_oct27_pairwise_bank_boundary.py/.json` verifies balanced
and pairwise orthogonal columns, the small joint-pattern space, actual
parent sortedness, matching cost and complete sorting on21 ordinary
inputs for K=2,...,8. It checks876 parent orders over438 complete
passes. Reduced lengths are used for this mechanism audit; the all-K
declared-CB-length bank assertion follows from OB1 and the existing
boundary proof, not from replacing that length by these samples.
