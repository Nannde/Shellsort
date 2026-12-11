# Shared rough cores remove whole ternary-exponent blocks by actual fixed passes

2026-10-27 continued construction. This supplies a new common normalization
program for the ORIGINAL signed/error/tree centers M_j=3^(k-j), with a
controllable tradeoff between word length and parent dictionary size.
The previous shared-center RU word changed the original source class;
this construction does not require that change. It also applies to the
original RC/AW source after paying its original top layer. It remains a
source-class theorem, not an ALL-input asymptotic improvement. No Lean
claim, old audit, shared index, registration or goal change.

## CK1. One true matching pass removes any prescribed even exponent block

Suppose the actual scalar two-chain map is

    position(2n)=2n, position(2n+1)=2n+c,
    c=s*3^d+delta, s in{-1,+1}, |delta|<=2E.

Fix an EVEN t>=2 and d-t>=b0, where b0 is the least integer satisfying
3^b0>=16(E+1). Put

    r_t=(3^t+1)/2,
    q=r_t3^(d-t)=(3^d+3^(d-t))/2.                     CK1

The integer q is odd. Write A=3^d,B=3^(d-t), so A>=9B. The actual map
is 2-sorted. Also 3q=(3A+3B)/2>=A+2E+1>=|c-1|, so its true3q-order
holds. It is genuinely active: for s=+1,

    c-1-q >= (A-B)/2-2E-1 >=4B-2E-1>0;

for s=-1 the corresponding |c-1|-q is at least4B-2E+1>0. Therefore
the ordinary complete q-pass is a true matching, with exact update

    c' = c-s*2q = -s*3^(d-t)+delta.                    CK2

Thus one fixed pass removes t ternary-exponent units, reverses the sign,
and leaves the ACTUAL signed error delta unchanged. No approximation
of a physical displacement or statistical threshold height is used.
The same update applies to every independent TO node in that stage.
The algorithm never reads s or delta; the comparator outcomes supply
the correct branch of the one predeclared q-pass.

## CK2. A shared additive block dictionary determines the whole program

Let T be a prescribed set of positive even integers. Suppose every even
integer0<=z<=k has a computable sum of at most h elements of T. For
level j put d=k-j. If d>=b0 choose b=b0+(d-b0 mod2); then d-b is
nonnegative even. Use ONE fixed representation d-b=t_1+...+t_l,
l<=h. In its prescribed order, execute CK1 for these t values, using
the current exponent d and then subtracting each chosen t. Every
intermediate remaining exponent is at least b>=b0, so CK1's exact
matching/activity hypotheses hold throughout the real history.

Afterwards c=s'3^b+delta with b in{b0,b0+1}. If the original d<b0,
skip the chunk part. In every case |c-1|<=R_E for a prescribed finite
constant R_E=3^(b0+1)+2E+1. Finish this level by the fixed descending
powers of3 strictly below its proved tighter bound3^b+2E+1, ending1.
The first triple is at least that bound; every later triple was actually
completed, and every double is held by parity. These cleanup passes
are matching and establish c=1.

Process j=k-1 down0 and multiply each scalar gap by2^j. This is ONE
input-independent complete infinite normalization word. Its count is

    p <= k(h+C_E),                                    CK3

where C_E is the finite cleanup constant. TO's exact parent-mean
invariant is preserved by equal-and-opposite child translations in
each actual matching pass. Thus each stage ends at its predetermined
parent offset map and supplies the NEXT stage's true entry. All node
signs/errors may vary independently within the original SA/TO class.

Every coarse gap has the form2^j3^a r_t. Since t is even, r_t is odd
and not divisible by3. Its {2,3}-rough core is EXACTLY r_t. Cleanup
uses core1. Hence the full target dictionary uses at most

    1+|T| rough cores.                                CK4

This is a genuine shared resource. Even though CK3 contains k actual
levels, repeated instances of a rough core share their BM parent
cones. RU's exact antichain formula applies to their chronological
union; a safe complete upper is

    T_compiled <= (1+|T|) P(2D),                       CK5

where P(X)=#{2^a3^b<X}=O((1+logX)²).

## CK3. Fixed-depth base digits give O(k) original passes and fewer cores

For ANY fixed h>=1 choose the smallest integer B>=2 satisfying

    B^h > floor(k/2).

Use the shared even-block dictionary

    T={2a B^s:1<=a<B,0<=s<h}.

The ordinary base-B expansion of z/2 represents every even z<=k
using at most h nonzero digit blocks. Therefore |T|<=h(B-1) and
B=O_h(k^(1/h)). The representations are computed from k,j alone.
No original input or actual coefficient chooses a representation.

For the original fixed-E signed or TO center3^d class, prescribed
D=O_E(3^k). CK3/CK5 and the proven BM boundary matching compiler give

    p=O_(E,h)(k),
    T_compiled=O_(E,h)(k^(2+1/h)),
    W<=p floor((N-2D)_+/2)
          +min(R_E(initial),2D T_compiled).             CK6

In particular the complete finite SAME-source word satisfies

    N>=C_(E,h)3^k k^(1+1/h) => W=O_(E,h)(Nk),
    scans=O_(E,h)(N k^(2+1/h)),
    C_key<=W+scans=O_(E,h)(N k^(2+1/h)).               CK7

This gives a continuum of proved whole-word resource tradeoffs on the
ORIGINAL class. For h2 a square-root-sized rough dictionary replaces
the old linear-sized dictionary, while preserving O(k) infinite passes.
For any prescribed epsilon>0, take a fixed h>=1/epsilon to obtain an
O(k^(2+epsilon)) compiled comparison/scan upper and useful move range
N>=C_(E,epsilon)3^k k^(1+epsilon). Constants may depend on the chosen
h or epsilon; no uniform constant as h->infinity is asserted.

To recover the ORIGINAL RC/AW source rather than the signed SA/TO input,
prepend its genuine k top-degree passes2^j3^(k-j), exactly as in RC2.
They put that original input into the positive center3^d map required
above. They add k to p and only core1 to the already present dictionary.
BM compiles and pays the entire prefix AND chunked tail, so CK7 applies
with E0 to that original source as well. The older RC rough pass program
is not silently substituted at an unproved internal checkpoint.

## CK4. Binary blocks give a complementary explicit tradeoff

Use T={2,4,8,...} throughk and the binary expansion of d-b. Then each
stage uses O(logk) blocks and |T|=O(logk). The same exact normalization
proof gives

    p=O_E(klog(k+2)), T_compiled=O_E(k²log(k+2)),
    N>=C_E3^k k => W=O_E(Nklog(k+2)),
    scans,C_key=O_E(Nk²log(k+2)).                      CK8

Unlike RU's new shared-center construction, this one keeps the old
center3^d source class, including all its independent original node
choices. CK7 and CK8 concern different fixed words and cannot combine
one word's better moves with another's better scans.

## CK5. Complete reproduction and proof boundary

Run:

    python scratch-agent-oct27-global-build-chunked-centers.py

It imports only this task's NEW mutable implementations; no registered
verifier or prior audit is imported or rerun. It checks CK1/CK2 using
exact integers, both signs, all tested errors and all true matching
parent conditions. Actual infinite tree outputs are compared after
EVERY level with the predetermined parent offset array, rather than
testing only the final order. The finite branch independently inserts
along the whole actual array, checks real parents and matching, helper
core/core fee0 and SAME-source direct/compiled module endpoints. Its
final gap1 is fully included. Scans and actual comparisons are counted.

The first binary-block run passed10180 scalar identities,40 periodic
profiles and31 full finite histories with535656 actual moves and1900
actual parent-order checks. The expanded same-new-audit run adds fixed
h1,2,3,4 digit programs at ordinary sizes throughk8 and integer resource
profiles throughk128: all12 additional full finite histories passed,
with1948104 actual moves. The exact completed data are in the accompanying
NEW chunked-centers-audit.json. Integer profiles at k128 had actual
rough-core counts63,15,11,9 for h1,2,3,4 respectively; their actual
compiled T values59360,104687,91068,73573 show that asymptotic dictionary
upper bounds need not order finite resource counts. No empirical
monotonicity or finite optimum is claimed.

These are program checks, not a fit for the asymptotic formulas. CK1's
exact scalar update, the predetermined TO parent induction, the standard
base-digit representation, and BM/RU prove the full all-k statements.

The global ALL-input goal still requires a paid actual concentration
or common interior transport bound beyond these original source classes.
The construction does supply a mechanism for sharing parent acquisition
across many genuine normalization levels, with fully paid finite
endpoints and separate move/comparison/scan bills. It does not assume
all input profiles have affine coefficients or numeric residue alignment.
