# Complete rough words: permanent numerical cores remove the temporal boundary factor

2026-10-27. This is a new application of the already proved §§345 and 348,
not a claim of a new boundary potential. It improves the complete finite
RC/SA/TO source-family bounds and their range of validity. It does not
give an arbitrary-input Shellsort upper or change the final optimum's
known asymptotic window. No frozen artifact or shared index is edited.

## GB1. A whole-word upper with one boundary payment

Let X:Z -> Z be an integer bijection with |X(i)-i| <= D. Restrict its
original raw keys to physical [0,N), then rank-standardize. Let Q contain
p fixed ordinary complete-insertion passes. Assume on the actual infinite
X history every Q-pass is matching and the final infinite output is an
increasing translation. Run exactly Q followed by a gap-1 pass on the
finite original source. This is a complete finite sorter, including its
actual last cleanup and all actual scans.

Fix the ORIGINAL numerical keys

    A=[D,N-D) intersect Z,  M=(N-2D)_+,
    E=the other original keys present in the finite restriction,
    R_E=number of current ordinary inversion pairs touching E.

The exact hypotheses and all-time finite/infinite coupling are §345,
`scratch-root-alltime-numerical-core-transfer.md`. The already established
§348, `scratch-root-boundary-upset-paid-reserve.md`, supplies, for the SAME
history including the final gap 1,

    W_E + R_E(final) <= R_E(initial),
    R_E(initial) <= 2 binom(min(N,2D),2) <= 4D²-2D.       (GB1)

There is no new reserve after a checkpoint. Conceptual adjacent-chain
swaps are used to count the successful shifts of standard insertion;
the actual implementation is still a complete insertion pass.

At every Q-pass entry, both members of a core/core inversion have their
same positions in the finite and infinite executions by §345. Complete
insertion exchanges each entry chain inversion exactly once. Therefore
finite core/core moves equal the number of infinite pass-entry inversions
with both original endpoints in A. A true infinite matching uses each
key at most once, so this number is at most floor(M/2). Summing over the
ACTUAL p-pass history gives

    W_A(Q) <= p floor(M/2).                              (GB2)

The increasing infinite endpoint has every core pair ordered. By the same
coupling, the finite endpoint also has every core pair ordered. Its final
gap-1 insertion therefore has NO core/core inversion and NO core/core
successful shift. All its work is included in GB1. Consequently the
complete finite word has the rigorous pointwise upper

    W_(Q,1) <= p floor((N-2D)_+/2)+R_E(initial)
             <= p floor((N-2D)_+/2)+4D²-2D.              (GB3)

If D=0, take R_E=0. If N<=2D the numerical core is empty and the same
proof remains valid. This explicitly covers finite passes that fail to
be matching even though their infinite references are matching.

Let

    B=sum_(g in Q followed by 1) (N-g)_+.

The real standard insertion cost obeys, on this SAME finite input,

    scans=B,
    C_key <= W+B,
    W+C_key+scans <= 2p floor((N-2D)_+/2)
                     +2R_E(initial)+2B.                (GB4)

The raw periodic values are used only for analysis and input generation.
Rank standardization preserves every comparison and shift. The word is
predeclared and independent of all original key choices in its class.

## GB2. Explicit RC arrays and the improved all-N range

For k>=1 put q=2^k, g_j=2^j3^(k-j). For each b in [0,q), define

    w(b)=sum_(j with bit_j(b)=1) g_j,
    r=w(b) mod q,
    L_k(r)=r-w(b)+q-1-b.

Distinct b give distinct residues r. The original finite raw input for
EVERY positive integer N is

    x_i=L_k(i mod q)+q floor(i/q),  0<=i<N,

followed by rank standardization. Use the RC word: first the k gaps g_j
in increasing j; then j=k-1 down to 0 with d=k-j, request

    2^j(3^d+(-1)^d)/2,

and additionally 2^j when d is even; finally execute one gap 1. The exact
RC infinite normalization proof is reused. Its p=2k+floor(k/2) passes
before final cleanup are matching and have an increasing infinite
endpoint. D=3^(k+1) is a uniform displacement bound. GB3 gives, for
EVERY N, the complete finite cost

    W <= p floor((N-2*3^(k+1))_+/2)+36*9^k-6*3^k,
    C_key <= W+B, scans=B <= N(p+1).                     (GB5)

Thus for N>=ceil(36*9^k/k), all three costs together are O(Nk), with
absolute constants. This is an actual complete-word range, with its
original prefix and its final insertion cleanup paid. The previous RC3
proof used N_k=100(k+1)²9^k for its displayed O(Nk) family. The older
uniform boundary term was 8D²(p+1)²; GB5 has a one-time O(D²) term.
The new displayed sufficient N scale is smaller by Theta(k³), rather
than merely a better fixed-tile constant.

For an all-N specification of this SOURCE FAMILY, choose the largest k
such that 36*9^k<=Nk, with a finite direct-insertion base when no such k
exists. This k=Theta(log N) and its ONE predeclared word has O(Nlog N)
TOTAL on the corresponding RC source. The algorithm still sorts every
other input because its last pass is 1; no O(Nlog N) bound is asserted
on those other inputs.

## GB3. The full SA/TO common classes get the same improvement

Use precisely the prescribed centers/radii, common word, and original
inverse position maps of

- `scratch-root-oct27-signed-affine-uniform-collapse.md`, SA1--3;
- `scratch-root-oct27-tree-offset-common-word.md`, TO1--3.

All their infinite p-pass reference histories are matching and their
infinite endpoints are increasing translations. Thus replace their
finite locality estimate by GB3/GB4 without changing their words or
their original classes. With their respective prescribed D,

    W <= p floor((N-2D)_+/2)+4D²-2D,
    C_key <= W+B, scans=B,
    TOTAL <= Np+8D²-4D+2B <= 3Np+2N+8D².               (GB6)

In particular N>=4D²/p suffices for uniform O(Np) TOTAL whenever p>=1.
For their fixed-E, M_j=3^(k-j), translation-O_E(3^k) families, p=O_E(k)
and D=O_E(3^k), so the range is N>=C_E9^k/k. Every allowed independent
node sign, allowed magnitude error and allowed translation uses the SAME
word at a given prescribed profile. No sign or tree coefficient is read
by the sorting algorithm. This remains a source-family statement: their
numeric-rank-to-physical-residue condition is not acquired for arbitrary
ordinary inputs by this result.

## GB4. Fresh full-history reproduction

Run, from this directory:

    python scratch-agent-oct27-global-build-paid-boundary.py

The new standalone driver imports no project verifier. It separately
implements literal finite insertion swaps/key comparisons, Fenwick exact
inversion counting, original RC/SA/TO source generation, and the infinite
matching state update. It checks before every actual pass every permanent
core key, core/core inversion counts versus literal shifts, and the SAME
initial reserve against cumulative boundary moves plus current reserve.
The final actual gap 1 is counted, including cases where it has nonzero
work. It computes scans exactly and checks the real C<=W+B transfer.

Completed 40 full histories, 786774 actual moves and 1154304 permanent-core
position checks. SA/TO cases include empty cores, overlapping spatial
boundary strips, arbitrary N not divisible by q, and sizeable cores.
RC examples at the NEW smaller N scale are:

| k | N | complete moves | actual comparisons | scans | GB3 using initial reserve | old uniform upper |
|---|---:|---:|---:|---:|---:|---:|
|1|324|323|1287|967|326|6156|
|2|1458|3639|12348|8724|3704|213597|
|3|8748|30658|100508|69897|31817|3389850|
|4|59049|295934|945024|649243|308377|57454677|

The k=3 final gap-1 cleanup has 75 real moves, all charged to the original
boundary reserve. These finite counts verify the implementation, not the
asymptotic theorem. GB1--6 follow from the existing all-word numerical-core
and boundary-upset theorems plus the actual matching normalization proofs.

The general construction problem remains to acquire a useful normalization
class, or control the remaining interior core transport, on ALL original
ordinary inputs with one fixed word. The new range and reserve cannot be
substituted for that missing obligation.
