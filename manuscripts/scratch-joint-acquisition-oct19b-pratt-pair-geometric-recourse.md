# Any original pair has only logarithmically many matching Pratt successes

2026-10-19. Constructive actual-history theorem. The complete kernel
is retained, including all external numeric keys. The matching premise
is supplied by the hard-cap compiler in
scratch-joint-acquisition-oct19b-hard-cap-matching-background.md.

## PG1. A narrow smooth band has no coefficient-two zero relation

Let distinct h_i=2^(a_i)3^(b_i) all lie in [u,v] with v/u<3/2.
Then every nonzero integer relation sum_i c_i h_i=0 has some
|c_i|>=3. To prove this, the a_i are distinct: equal a gives a
ratio at least3. Moreover no two a_i differ by1, because a ratio
of the form 2*3^z cannot lie strictly between2/3 and3/2. Thus the
least a_i is at least TWO below every other a_i. If all nonzero
|c_i|<=2, the minimum-valuation term has 2-adic valuation either
a_i or a_i+1, whereas every other term has valuation >=a_i+2.
The unique minimum-valuation term cannot cancel. This proves PG1.

Negative exponents would not change the argument, but only ordinary
nonnegative Pratt exponents are needed here. At ratio exactly3/2,
the relation 3*(2h)-2*(3h)=0 requires a coefficient3, so the strict
band version is sufficient and avoids endpoint bookkeeping.

## PG2. The literal same-pair geometric separation

Execute descending DISTINCT smooth multipliers h<m at one core g,
and suppose EVERY actual nonzero pass is matching. Fix ANY two
original keys A and B, with arbitrary external keys in the same
runner or elsewhere. If they successfully exchange in two consecutive
such encounters at multipliers h_old>h_new, then

    h_new <= (2/3) h_old.                            PG2

After the earlier complete pass, their signed physical position
difference is exactly +/-g*h_old: they exchanged directly and each
participates at most once in that pass. Just before their later
exchange, the difference is +/-g*h_new; neither has moved earlier
within that matching pass. In every intervening matching pass h,
each key moves either0, +g*h, or -g*h. Therefore division by g gives
an exact integer zero relation among the distinct multipliers from
h_new to h_old, with endpoint coefficients +/-1 and every intermediate
coefficient in {-2,-1,0,1,2}. It is nonzero as a formal relation.
If h_new>(2/3)h_old, PG1 rules it out. This proves PG2.

No assumption about the numeric span of A,B or about their intermediate
relative order occurs. Their movements caused by ALL external keys
are exactly the intermediate coefficients in this actual relation.
Zero-move top boundary passes may be present; their coefficients are0.

Consequently any fixed original pair exchanges in the complete kernel
at most

    J_m=1+floor(log_(3/2)(max(1,m)))=O(log(2m)).       PG3

The previously explored stronger divisibility-chain claim is false
(a fresh actual n16 source has successive hits9 then2); PG2 is the
needed weaker conclusion and has the direct valuation proof above.

## PG3. A stronger actual interval bill per coarse-runner group

Let I be any original numeric interval. In one coarse g-runner group
with k I-keys, the complete actual kernel has at most

    min(P_m*k/2, J_m*binom(k,2))                     PG4

I--I successes: the first bound is matching participation, the second
is PG3 applied to all ORIGINAL pairs among those k keys. All external
effects remain in the same actual kernel. In particular this is not
an invalid compression of I to an independently sorted k-point input.

Write z=log(2m), P_m<=C z^2, J_m<=C z. Suppose log B>=c log(2+z),
as holds for DA's B comparable to L and m a fixed power of L. Then
for all k>=2,

    min(P_m*k/2, J_m*binom(k,2))
       <= C [z^2/log(2+z)] k log min(k,B).            PG5

For k<=z, use k*z/log k<=C z^2/log(2+z), with the bounded k cases
absorbed into the same constant. For k>=z, use z^2/log min(k,B)
<=C z^2/log(2+z). This proves PG5 uniformly.

The actual population entropy PE3 from
scratch-joint-history-oct19b-population-entropy.md gives
sum_groups k log min(k,B)<=2D log D for ANY original interval |I|=D.
Summing PG5 over the SAME whole phase therefore yields

    W_(I--I, whole matching phase)
       <= C [log^2(2m)/loglog(4m)] D log(2D).         PG6

Randomly shifted original numeric rank blocks then give, for everyD,

    W_(delta<=D/2, whole matching phase)
       <= C N [log^2(2m)/loglog(4m)] log(2D).        PG7

This is a genuine growing improvement over PE6 for the same retained
actual history. It alone is not the final worst-MOVES theorem: its
large-span complement still has to be paid, and scans are unchanged.
The matching premise must not be dropped for a soft-F truncated
kernel with actually nonmatching boundary movements. Those movements
would change the coefficient bound in PG2.

Fresh scratch_joint_acquisition_oct19b_pair_geometric_check.py checked
46,732 literal actual kernels (ALL permutations through N8 plus500
new random inputs N16..256),413,981 original pairs and438,700 actual
successes. Every pass was matching and every consecutive same-pair
hit obeyed PG2. Maximum observed same-pair recourse was4. Exit code0.
The valuation and position-relation proof is the all-size argument;
the finite run is not a final asymptotic Shellsort registration.

## PG4. Stronger narrow-band origin entropy, with ALL external transport

Partition the descending multipliers into O(log(2m)) consecutive bands
of multiplicative width at most4/3, hence strictly less than3/2. Fix
ONE band and the k original keys of I in one coarse g-runner. At its
entry attach singleton original-I-key supports to their actual slots.
At every actual successful exchange, use these symbolic update rules:

* if exactly one endpoint contains an I-key, transport its entire
  support with that key to the other endpoint;
* if both endpoints contain I-keys, put the UNION of their two input
  supports at both output slots;
* if neither does, nothing happens to the I supports.

These are overapproximations on ONE actual history. They do not assert
that arbitrary internal relabelings realize every symbolic origin.

At any I--I gate its two input supports are DISJOINT. Indeed suppose
one original origin belongs to both. Following its symbolic ancestry
from its initial singleton to either gate input gives two physical
paths with a common start and distinct endpoint positions. At any
earlier matching pass each such path moves0 or +/-g*h: it can choose
either output of an I--I union gate, and deterministic external
transport has the same bound. It cannot move twice in a matching
pass. The two paths together with the current gate gap therefore
give a zero signed multiplier relation, with current coefficient
+/-1 and every earlier coefficient in {-2,-1,0,1,2}. The current
multiplier has not occurred before, so this formal relation is
nonzero. All its multipliers lie in the SAME narrow band. PG1 forbids
it. This proves disjointness, including arbitrary actual external
key traffic and any intermediate change of the I-key order.

Set Phi=sum_(the k I-slots) log |support|. External transports leave
Phi unchanged. An I--I gate with disjoint input sizes a,b increases
it by

    2log(a+b)-log a-log b>=2log2.

Always Phi<=klogk. Hence each band has at most klogk/(2log2) actual
I--I successful exchanges, and the COMPLETE actual kernel satisfies

    W_(one runner I--I)<=C k log(2k) log(2m).         PG8

This is stronger than PG4's quadratic pair-count estimate. Its valid
reason is the coefficient-two relation obstruction on FORMAL origin
paths, not a generic assertion that actual no-repeat pairs imply an
entropy bound. General bubble-sort pair-once histories would not
justify this argument without the stated narrow-band obstruction.

PG8 itself holds for ANY fixed subset of original keys in the coarse
runner, including a noncontiguous numeric set or an actual component
selected for analysis. Its proof uses only membership, actual support
transport, and k origins; it never uses contiguity of I. Numeric
contiguity is required subsequently in PE's balanced consecutive
runner-output argument. This distinction permits using PG8 on actual
noninterval contexts without asserting the PE phase telescope for
those arbitrary contexts. The chosen membership stays fixed during
the band being charged.

## PG5. Population entropy now pays an entire logm factor less

In DA put z=log(2m), where log B is comparable to z. Combine PG8
with the matching bound kP_m/2. For k<=B, PG8 is at most
C z k log min(k,B). For k>B, matching gives
C z^2 k<=C' z k log B. Consequently, for ALL k>=2,

    W_(one runner I--I)<=C z k log min(k,B).          PG9

PE3 summed over the entire actual ascending digital phase yields

    W_(I--I, whole matching phase)<=C log(2m) Dlog(2D),
    W_(delta<=D/2, whole matching phase)
                              <=C N log(2m) log(2D). PG10

The second line uses one shifted original-rank block partition, with
all actual external effects retained in the first line. With L=log R,
m a fixed power of L, choose D=exp(c L/log(2L)) to pay these thin
moves by O(NL) in the whole phase. The global large-span complement
and the honest actual scan bill remain separate obligations.

Fresh scratch_joint_acquisition_oct19b_origin_band_check.py ran80
literal actual kernels,400 original numeric intervals and4,960 actual
band entries. It checked every symbolic input-support disjointness,
the exact successful-gate entropy increase, all9,340 external-key
support transports, and all43,066 internal successes. Exit code zero.
The symbolic path valuation proof above is the all-size argument.

## PG6. A direct whole-phase physical density, with unrestricted set size

For DA with B a power of two and m polynomial in B, the entire
helper support of ONE phase also has an unconditional elementary
density bound, without the global ell-size restriction. For
g_j=K+B^j c_j with c_j odd and K=B^t,

    v_2(h*g_j)=j log_2 B+v_2(h).

For a fixed valuation a, at most1+log_2(m)/log_2(B)=O(1) cores can
contribute. Inside each such core fixing v_2(h) leaves at most
1+log_3 m possible multipliers. Thus at any valuation there are
at most C log(2m) DISTINCT physical helper distances. The optional
K core adds just one further family with the same bound.

In an arbitrary integer vertex set A, every distance of valuation a
joins the two children of a congruence class modulo2^a. One endpoint
has at most two neighbors at that fixed distance, so each distance
contributes at most2min(n0,n1) in a parent class. Summing all at most
C log m distances at that valuation, then telescoping the binary
congruence-tree entropy, proves for EVERY A of arbitrary size

    e_phase(A)<=C log(2m) |A| log(2|A|).             PG11

Actual nonzero matching helper edges occur at most once in a phase:
different coarse cores have different valuations before multiplying,
but if a helper gap happens to coincide across cores, only its first
complete pass can move since held orders persist. Hence the complete
actual phase's successful edge count is bounded by PG11 on its actual
physical support. This recovers the O(N logm logN) upper at full
size, or its localized counterpart after an authorized whole-cost
hard-block transfer. In the DA scaling that remains at the previous
worst baseline, so it does not remove the large-span obligation.
Across ALL phases the same valuation is revisited, and this one-phase
entropy must not be reset for free in a claimed global improvement.
