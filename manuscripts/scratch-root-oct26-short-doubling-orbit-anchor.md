# Paid short-doubling-orbit anchors for growing block arity

2026-10-26 solo continuation. Unregistered, not Lean verified.
This is a uniform constructive anchor bound, not a new full Shellsort
asymptotic upper. It replaces the m-point sweep in the block compiler
on explicit growing arities, without buying any parent for free.

## One shared set of parent positions

Let X be a finite nonzero subset of Q/Z closed under doubling, allowing
the doubled value0 as well. Let L=|X|. For a true chronological circular
metric d from CC1--2, assume max_X d<=M. At each x in X execute the
tight action alpha=max(d(2x)/2,d(3x)/3), when it improves d(x).

Subadditivity gives d(3x)<=d(x)+d(2x). Both terms are at most M
through the whole sweep; d(0)=0. Therefore alpha<=2M/3. A skipped
point already has d(x)<=alpha. Once all L points have been visited,

    max_X d_new <= (2/3) M.                           DO1

This pays actual sequential actions on ONE state; it does not
evaluate every parent on a separately favorable state. The third
parent is supplied by a positive sum of two current retained costs,
not by adding a third orbit or by a signed representation.

## Mersenne arities have logarithmic orbit length

Let m=2^a-1, a>=2, and take

    X={2^j/m:0<=j<a} mod1.

These a points are distinct and doubling sends the last to the first.
Starting at d_0(s)={s}, M_0<1. T sweeps therefore acquire

    d(1/m)<=(2/3)^T,
    number of genuine actions <= a*T.               DO2

For target0<epsilon<1 choose the least T with (2/3)^T<=epsilon.
This uses O(log m * log(1/epsilon)) actions. The old all-residue
sweep used O(m log(1/epsilon)). Every rational position denominator
divides m, irrespective of T. The word is computed from m,T, before
the ordinary input; its chronological tight prices are deterministic.

Every residue j/m is a sum of at most a of the orbit positions via
the ordinary binary expansion of0<=j<m. Hence this SAME paid prefix
also has

    sup_s d(s) <= a(2/3)^T+1/m.                       DO3

Indeed write s=j/m+rho with0<=rho<1/m, use the binary sum and
d(rho)<=rho. This gives a universal cover but does not by itself
beat the quadratic logarithm: obtaining heightO(1/m) needs
T=Theta(log m), and aT=Theta(log²m).

## Direct integer lift with only a rounding floor

Take ANY q divisible by m and R=q+1. Start with true orders q,R.
Visit the residues r_j=q*2^j/m on the same cyclic sweeps, and request
the current least fundamental candidate from AR1/SC2, skipping only
semigroup-held candidates. This is a legal complete-insertion prefix.
For an ordinary array of any length N it pays at most

    W<=N*aT/2, C<=3N*aT/2, scans<=N*aT.               DO4

These bounds do not require q<N; genuinely vacuous passes can be
deleted and positive-additive implications remain valid.

For the actual finite Apéry state put
d_hat(j/q)=w_j/[q(q+1)], periodically extended. Its subadditivity
follows from w_(u+v modq)<=w_u+w_v. The true integer candidate price
is at most the tight circular parent price plus1/R. Thus one sweep
obeys M_new<=2M/3+1/R, and induction gives

    max_X d_hat <= (2/3)^T+3/R,
    w_(q/m) <= q(q+1)(2/3)^T+3q.                    DO5

For all other residue points use their binary orbit representation
plus the remaining positive grid residual; hence

    c(S_final) <= q(q+1)[a((2/3)^T+3/R)+1/m]-q+1.   DO6

The generic reciprocal-action budget A=sum1/alpha is not used in
DO5--6. The rounding error has a fixed floor, not an exponential
growth with the number of visits. This is a direct actual integer
proof, including all parents, rather than a zero-error limiting claim.

## Connection to the existing reusable-block construction

DO2 supplies the genuinely acquired anchor required by BC1--7.
Thus on m=2^a-1 a rational block V of t actions can be scaled after
an anchor prefix costing at most a*ceil(log_(3/2)(1/epsilon)) actions,
then at most t additional requests. Old boundO(m log(1/epsilon))
is replaced byO(log m log(1/epsilon)) with denominator onlym.
Use the existing BC carry or depth-slack inequalities for the output
height; they are not waived by this improvement.

This is a uniform improvement of a growing-arity acquisition component.
It is still insufficient for the full goal: if l=log m and an old
block's target log precision is k, the anchor bound can cost order
l(k+l), so independent recursion can still sum to order k².
An actual loglog saving needs sharing BEYOND these repeated short
orbits, a better joint moves bound, or a different schedule.

## Fresh exact and ordinary-input verification

verify_root_oct26_short_orbit_anchor.py checked rational sweeps on
a2..6,90integer-prefix states against fresh independent Dijkstra
Apéry minima, and90literal ordinary complete passes with168208moves
and778887comparisons. All parents and matching bounds were paid and
checked. DO1--6 are proved above; these finite checks do not supply
the asymptotic argument.

The actual anchor_short_orbit implementation is now available to
compose_slack in scratch_root_oct26_code_composition.py. Full30-action
block compositions at m7 passed independent parent/cover checks for
BOTH anchor policies. At that smallm the orbit took69prefix passes
versus56for the all-residue method; the new asymptotic bound is not
pointwise dominance. Saved scratch-root-oct26-short-orbit-composition-lab.json.

For the common target epsilon1/4096, completed exact anchor trials:
m7 old38/new45passes; m31 old128/new70; m127 old415/new91. These
figures are finite calibration. The uniform proven saving is the
DO2 logarithmic dependence on m, and every later reuse still pays
the actual anchor prefix. Both policies may remain in the compiler.
