# A fully prefix-fixed triangle rejects even burst-sized negative-cut T/m pricing

2026-10-14. Root working alone. Analytic existence proof using finite
pigeonhole and exact integer triangles; no Lean verification. This closes
the revised negative-cut gate tested after §367. It rejects that local
constant-price certificate, not the balanced word or the full goal.

## Parameters on the actual balanced constructor

For each integer K>=12 take

    B=2^K, H=KB, N=2^H, R=B,
    m=2^(H/2), d=m-1, Q=2^floor(K/4), A=BQ/16.             (1)

The actual balanced parameter law selects exactly this K and R. The
scale m is a sampled burst level because H/(2K)=B/2 is an integer.
The preceding sampled level is Bm, and all earlier sampled levels are
at least B²m. Consider the true block from immediately AFTER negative
anchor Bm-1 through and including negative anchor m-1=d. It includes
the sampled band [Bm/2,Bm), all intervening positive and negative
anchors, and the final m/d anchors. Its deduplicated pass count satisfies

    P_block<=R+2K=B+2K<=2B.                               (2)

If a sample coincides with the preceding negative anchor, it was already
executed and only lowers this count. There are no samples at intermediate
levels. Samples of the new m band are below d except possible d itself,
which is already included as the final anchor.

## Simultaneous head resonance, including a small anchor phase

List ALL B actual sample choices g_1,...,g_B in the preceding Bm band.
They are fixed independently of the input. Use the Q^B+1 torus points

    (j g_1/d,...,j g_B/d) mod1, 0<=j<=Q^B.

Partition each coordinate into Q equal bins. Two points share a box;
their positive index difference gives an integer

    1<=t<=Q^B,  ||t g_i/d||_(R/Z)<1/Q for ALL i.             (3)

This is the ordinary finite torus pigeonhole principle, not a claimed
new approximation theorem. Crucially,

    B Q^(B+1)<d,
    t/d<=1/(BQ),
    D:=d/gcd(t,d)>=d/t>=BQ.                               (4)

For the first inequality, its base2 exponent is
K+(B+1)floor(K/4)<=KB/4+5K/4<=KB/2-1. Thus its value is
at most2^(H/2-1)<m-1=d. This also proves t<d and the nontrivial phase
orbit length D. No unverified search for a good character is assumed:
existence is guaranteed for EVERY fixed choice of the B head samples.

## Exact integer triangular source

Let z_r=tr mod d and define

    F_r=floor(A*min(z_r,d-z_r)/d), S=sum_r F_r,
    v_r=dF_r-S, X_i=i+v_(i mod d), 0<=i<N.                 (5)

All keys are distinct: the numerical residue map is r->r-S mod d,
independent of the values of F. Rank-compress this one finite array to
obtain an ordinary permutation x. Comparisons, moves and inversions are
preserved. There is no periodic equality or finite-core transfer premise.

The circular triangular distance is1-Lipschitz, and taking floors gives
the exact bound for ANY integer gap g

    max_r(F_r-F_(r+g mod d))<=ceil(A ||tg/d||_(R/Z)).        (6)

This remains valid for noncoprime t/d and at the triangle corner. A
one-sided floor difference is bounded by the ceiling of the real
difference, so there is no extra +1 to forget at small allowances.

## Every actual gap of the full older prefix is inert

Raw g-order is equivalent to requiring the maximum F-drop to be at
most floor((g-1)/d). We check EVERY gap g>=d in the actual word:

* Positive anchors are g=cm, with c a positive power of2. Since m=d+1,
  their phases equal ct/d mod1. By (4)–(6) the drop is at most
  ceil(c/16)<=c, whereas floor((g-1)/d)>=c.
* Negative anchors are g=cm-1. For c=1 this is d, so its phase is0
  and the drop is0. For c>=2 the phase is (c-1)t/d, the drop is at most
  ceil((c-1)/16)<=c, and floor((g-1)/d)>=c.
* Every head sample g_i>=Bm/2 has allowance at least B/2, while (3)
  gives maximum drop <=ceil(A/Q)=B/16.
* All older samples are >=B²m/2. The offset range is at most dA/2,
  and A=BQ/16<=B²/16, so their gaps exceed this range and are inert.

All cases are finite inequalities for the original raw input. Thus the
ENTIRE true prefix through the final d anchor fixes x. In particular
both block checkpoints are literally x, W_block=0, and its real key
comparisons equal its scan budget sum_(g in block)(N-g). The input is
a member of the TRUE candidate prefix image, not just a relaxed
intersection of selected old sortedness constraints.

## The finite inversion reserve is large despite all those constraints

The phase orbit consists of each Dth root repeated d/D times. As D>=BQ
and K>=12, D is large. At least d/8 residues lie in the low phase region
[0,1/8] union[7/8,1); at least d/8 lie in the high region[3/8,5/8].
This follows by counting grid points: each region has length1/4, and
its endpoint discrepancy is at most2; D/4-2>=D/8 for D>=16.
On these regions respectively,

    F_low<=A/8, F_high>=3A/8-1,
    F_high-F_low>=A/4-1>=A/8.                             (7)

We count actual finite inversion pairs directly. Take any root site
i<N/2 of a high residue r. For EACH low residue s and each integer
1<=h<=floor(A/16), put

    j=i+hd+s-r.

Then1<=j-i<dA/8, and X_j-X_i=(j-i)+d(F_s-F_r)<0. These are distinct
actual later sites in the finite array because A<m and dA/8<N/2.
Each high residue occurs at least floor(N/(2d))>=N/(4d) times in the
first half, so there are at least N/32 roots. There are at least d/8
low residues and at least A/32 allowed row gaps, giving

    Inv(x)>=N d A/8192.                                    (8)

All inequalities A>=32, A<m and N>=4d follow immediately from (1),
with K>=12. No boundary keys or inversion partners were omitted from
the counted set, and counting only a subset supplies a genuine lower.

For every finite permutation the elementary gap2 swap count gives
Inv/3<=T<=Inv, as proved in §367. Therefore T(x)>=N d A/24576.

## The revised block gate also fails

The proposed potential values at the two negative cuts are T(x)/(Bm)
and T(x)/m. Applying (2), (8), B>=2 and d/m>=1/2, the normalized price is

    [W_block+T(x)/m-T(x)/(Bm)]/(N P_block)
       >=T(x)/(4NBm)
       >=dA/(98304Bm)
       >=Q/3145728.                                      (9)

Since Q=2^floor(K/4) tends to infinity, NO absolute constant scan,
comparison or pass-count allowance can pay this gate on all actual
candidate prefix images. Here actual comparisons are <=NP_block, so
switching the denominator to actual comparisons cannot repair the claim.

The arithmetic constants are conservative. The relevant conclusion is
the unbounded factor, not their numerical size. The torus resonance is
used to construct an actual finite prefix-fixed source and its inversion
reserve, rather than only to show that a spectral upper price is large.

## Consequences and proof boundary

§367 rejected every-dyadic positive cuts. The present family rejects the
coarser AFTER-negative sampled-burst cuts as well. Every pass through
both cuts is idle. Thus the failure is not a rank-path export born at an
active swap: it is a scalar reserve repriced faster than the real history
has removed it. Positive results on the known coherent periodic family
and the68 specified finite stress inputs remain true within their stated
scope; they cannot establish this uniform gate.

This does NOT reject the balanced gap word. Its later sampled gaps may
act strongly on (5), and no super-target lower on their actual cost has
been proved. The full signed telescope may contain compensating later
decreases. It also does not exclude a state-dependent price, a global
signed budget that borrows across blocks, or a different rank/residue
reserve. Those possibilities need independent proofs, with all earlier
fees and finite boundaries preserved.

The input character t is selected using the already-fixed word, which is
permitted for an adversarial input. The schedule never depends on that
input. The construction works for any legal cell choices in the balanced
architecture at the stated lengths, including its actual fixed seed.
Final matching bounds for all fixed words and the move optimum remain open.

## Verification scope

`verify_root_negative_cut_triangular_reprice_obstruction.py` imports no
constructor/kernel/discovery/old verifier. It checks the all-K integer
parameter inequalities, finite torus-box witnesses on smaller exact
replicas, exact floor-triangle differences for every old prefix gap,
phase-region counts and explicit finite inversion pairs, and the true
tail using independent inversion counts. Small replicas have their
stated independent head counts and are NOT mislabeled as the actual
balanced parameter law. The full actual balanced law is handled by
(1)–(4) and the universal pigeonhole proof, not finite extrapolation.

The completed independent run checked 4085 actual-law parameter choices
K=12,...,4096 using exponents without materializing astronomical N,
1381968 exact floor-triangle residue inequalities, and three explicitly
labeled one-head finite replicas with 48 old gaps/60368 old residue
coordinates/688128 actual input positions and1024 individual finite
inversion pairs. It computed the complete finite tail by independent
merge inversions. These replicas check finite semantics and the argument's
ingredients; they do not replace the universal B-head existence proof.
