# A uniform growing-arity inherited-credit bound, and its composition boundary

2026-10-15. Root alone. Continues433/434 with an explicit ALL-q
signed-occupation certificate, not another finite price table. Uses
304's already proved half-hole bound,287's sharp cubic density, and
standard interval-semigroup arithmetic. No new half-hole theorem or
priority claim. Not Lean-verified. This is conditional on a paid retained
entrance and does not improve the unrestricted global asymptotic bounds.

## Uniform acquisition and cleanup on the SAME finite input

Let q>=3. Entry x is ANY ordinary N-key permutation simultaneously
q-sorted and(q+1)-sorted. Put g=q-1 and y=T_g x. Vacuous gaps>=N can
be discarded. Two exact retained inventories are

    #{ell>=1:ell*g notin<q,q+1>}=floor(q/2),
    genus<q-1,q,q+1>=floor((q-1)^2/4).            (1)

For the first formula, for1<=ell<q write
ell(q-1)=(ell-1)q+(q-ell). The Apéry representatives of<q,q+1>
are w_r=r(q+1). Membership is therefore equivalent to
ell-1>=q-ell, or2ell>=q+1. All ell>=q are representable since their
distances are at least the conductor q(q-1). Thus the missing multiples
are exactly1,...,floor(q/2).

For the second formula let k=q-1. The Apéry representatives of
<k,k+1,k+2> modulo k are

    w_r=k*ceil(r/2)+r, 0<=r<k.

To produce residue r using increments0,1,2 above k requires at least
ceil(r/2) generators. Any wrap requires an even larger total increment,
so cannot improve this representative. The genus is
sum_(r=1)^(k-1)ceil(r/2)=floor(k^2/4).

Apply the existing304 half-hole theorem to each ACTUAL g-chain at
entry. Then apply it to the single final ordinary-insertion chain of
the ACTUAL output y, which genuinely holds q-1,q,q+1. This yields

    W_g(x)<=N*floor(q/2)/2,
    W_1(y)<=N*floor((q-1)^2/4)/2,
    W_(g,1)(x)<=N*B_q,
    B_q:=floor(q^2/4)/2.                          (2)

The identity floor(q/2)+floor((q-1)^2/4)=floor(q^2/4) combines them.
Floors may sharpen the finite result, but are not needed here. This is
a safe SAME-input upper, not an assertion that both separate bounds
can be attained together. It holds for every N, including unequal
chain lengths; no periodic approximation or finite-graph enumeration.

Standard comparison transfer also remains fully paid:

    C_(g,1)(x)<=N*B_q+(N-g)_++(N-1)_+.           (3)

Acquiring the entry q/(q+1) orders from an arbitrary original input is
NOT paid by(2)/(3). Those earlier fees must still be added on their
actual common history before any global claim can be made.

## Explicit signed credit at all q, with the actual target cubic

Use the same OLD modulus q for433. After g, target y holds k=q-1 and
k+1=q (and also q+1). Evaluate434's explicit smaller-endpoint cubic
H_k on the SAME physical LOW ideal, in its k-count coordinates. Its
verified safe target price is

    lambda_k=(k^2-1)/6=q(q-2)/6,
    D_k(f)=lambda_k+grad H_k(f)-G^-_1(f)>=0.

For each source edge let U_g be the actual acquisition move fee and
Phi_g the actual output edge. Define R_q=U_g-D_k after Phi_g. The
finite path identity433/434 gives

    sum_(e in gamma_x)R_q(e)
      =W_(g,1)(x)-lambda_k*N
         -H_k(phi(end gamma_x))+H_k(phi(start gamma_x)). (4)

For a complete finite input, target initial/final H_k values are equal
by its registered spatial/prefix invariance. Combining with(2) proves
the following explicit ALL-q finite occupation bound:

    sum_(e in gamma_x)R_q(e)<=E_q*N,
    E_q=B_q-lambda_k
       =[-q^2+8q-3*1{q odd}]/24.                 (5)

For every closed normalized source cycle Gamma (including cycles not
starting at the empty ideal), repeat that cycle in a real finite input
using430's finite prefix/return construction, apply(5), and let the
repetition count grow. The bounded bridge cancels in the limit. Thus

    sum_(e in Gamma)U_g(e)
        <=sum_(e in Gamma)D_k(Phi_g(e))+E_q*|Gamma|,
    eta_q:=maxcyclemean R_q<=E_q.                 (6)

This is the requested form of an acquisition-minus-EXPLICIT-target-
deficit occupation inequality for a growing parameter family; it uses
no full suffix optimizer or unknown target potential. It is not claimed
sharp. In particular E_8=0 and E_q<0 for ALL q>=9, with
E_q=-q^2/24+O(q). A uniform nonnegative-residual restriction would lose
this verified absorption. No contradiction with433: lambda_k is a
coarse target price on the stronger three-anchor entrance, not its
optimal price, so the optimal-target eta>=0 premise does not apply.

## A strict worst-input improvement for this conditional two-pass choice

287 proves that direct final1 on<q,q+1> has SHARP asymptotic move
density L_q=(q^2-1)/6, with actual finite witnesses. Since B_q<L_q
for every q>=3, (2) certifies a strict worst-input move improvement
when inserting q-1 before1 on this entrance. Its certified ratio is

    B_q/L_q=(3/4)*(q^2-1{q odd})/(q^2-1)
            <=4/5, tending3/4.                  (7)

This compares the new word's upper bound with the old word's PROVED
asymptotic optimum; it does not assert that B_q itself is attained.
For comparisons the new certified leading upper is B_q+2, while the
old final1's sharp density is L_q+1. Their difference is strictly
favorable for q>=6, despite paying the extra scan; q=5 ties this bound.
For each fixed q>=6 the old witness's finite boundary is dominated
for sufficiently large actual N. This is a local conditional guarantee,
not an unrestricted Shellsort improvement; conductor-Pratt432 already
has a much smaller O(log^2q) conditional price when many passes are used.

## Why these negative credits cannot simply be added across scales

Every D_k above is the explicit dual remainder for the SPECIFIC
suffix1. After planning another acquisition, the remaining suffix
has changed. Its correct inherited remainder is not D_k for final1.
433's chain rule requires the actual whole remaining suffix dual at
each step, including its map pullbacks and any additional residual
potential; it does not authorize mixing these one-connector remainders.

A concrete false inference would take the base final1 price L_2=1/2
and sum the bounds E_r for r=3,...,q as if each were the true backward
increment of the full descending suffix(q-1,...,1). At q=12 this gives

    L_2+sum_(r=3)^12 E_r=-2.                     (8)

The real contradiction has an ordinary retained entry: take TWO
consecutive12-position half-rotation blocks, with rank intervals0..11 and
12..23. It holds ALL gaps>=12, hence in particular12 and13. On the
actual fixed suffix(11,10,...,1), each block follows the classic full
descending orbit169 and costs floor(12^2/4)=36 moves, so total72>0.
The wrongly accumulated bound would be-48. The actual q=12 initial/
final cubic phases cancel, so this cannot be repaired by an omitted
finite endpoint constant. It is the WRONG remaining-suffix deficit.

More generally the false accumulation is negative for all q>=12,
since E_q<0 after8. The two-block family gives a positive actual cost
2floor(q^2/4) at every such q. These examples refute only that particular
composition rule, not433's exact chain rule,434's gauge conversion,
or the all-q local bound(5)/(6).

## Independent verification

The standalone new audit checks198 growing q parameters through200
by independent positive closure,19899 Apéry representatives,91667
complete small ordinary entrances and144 larger actual histories.
There are91875 actual same-input two-stage bounds in total,1312
explicit cubic target deficit edges on64 actual finite rank paths,
and7 complete actual false-composition witnesses. All pass. These
finite checks test arithmetic and implementations; the all-q proof
is the semigroup calculation plus the already proved304/287 and the
exact433/434 path identities.

Before registration, literal verification corrected an attempted
full-descending sharpness witness: full reverse is not the169 sharp
half-rotation input. The final witness above uses half rotations;
the q12 cost72 is independently replayed. No frozen prior claim or
verifier was changed, and no failed draft run is counted as evidence.

## Remaining goal

This advances from a finite residual-price calibration to a proved
uniform parameter inequality with an explicit structured target dual,
and exposes the actual boundary in composing those inequalities.
It does not control a complete growing schedule at the desired order.
One now needs structured duals for the ENTIRE remaining suffix, or
an explicit bound on their regeneration defect, rather than reuse
the terminal1 cubic after changing the planned tail. Initial prefix
acquisition, all divisor atoms, cross-scale Green/Carleson occupation,
arbitrary-n stitching and final matching moves/comparisons remain open.
The secondary uniform-random-INPUT TOTAL question remains separate;
worst conditional witnesses are not an expectation statement.
