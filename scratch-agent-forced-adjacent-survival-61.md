# A positive forced-survival lemma for actual adjacent-rank episodes

2026-10-11. Independent follow-up; shared manuscript and registered files
unchanged. This proves a verifiable conditional routing lower and an
active complete-pass construction. It does not show every dense full-gap
ordering meets the condition or establish a universal super-N-log-N bound.

## 1. Check the input inversion graph, not intermediate prefix orders

For a complete stage j of gap q_j, define its actual entry cap

    rho_j=max{a-b: (a,b) is an inverted pair in an input q_j-chain},

with rho_j=0 if the pass is inert. The earlier static prefix cap R_j is
a proved upper on rho_j. A complete chain insertion exchanges each
input inverted rank pair exactly once and exchanges no other rank pair.
Therefore rho_j<=1 implies EVERY successful swap in the stage has
endpoint rank span one. This does not require preservation of previous
orders in elementary intermediate states.

The condition can be verified either from a proved static R_j<=1, or
from a closed actual entry state. Using the actual rho_j is important:
the static all-input R_j condition can be much stronger than the concrete
routing property needed here.

## 2. Exact full-pass survival and payment

Let e_t=(t+1,t) be an inverted adjacent-rank edge at stage entry.

**Theorem FS1 (one-pass routing law).** If rho_j<=1, then e_t dies in
the complete q_j-sort if and only if its two entry positions are
congruent modulo q_j. If they are not congruent, it remains inverted
throughout the entire pass.

Proof. In an adjacent-endpoint successful swap, the exact AL1 death set
contains only that endpoint edge; indirect deaths need a rank span
strictly greater than one. If e_t's entry endpoints are in different
q_j-chains, they stay in those different chains throughout the pass and
cannot be the endpoints of one comparator. Hence they cannot die.
If they are in the same chain, they form an input inverted pair, so
complete insertion exchanges them exactly once. That direct swap kills
e_t. No other swap can kill it, and their corrected relative chain order
cannot become inverted again within the same complete sort. QED.

This is not merely a pass-end reserve inequality. It prevents the
pass-internal fast indirect-kill mechanism exhibited in the OT family.

**Theorem FS2 (cross-window protected episode).** Suppose every complete
pass in a window has rho_j<=1 and every used gap is divisible by d>=2.
If e_t is inverted at entry and its endpoints occupy different residues
modulo d, it survives the whole window.

Proof. Every physical swap in the window preserves the residue modulo
d of each labeled rank token. Its endpoints therefore remain in different
d-residues, hence in different q_j-residues for each gap divisible by d.
Apply FS1 at each pass, including its within-pass survival. QED.

At an exit complete pass with rho_exit<=1, if the surviving episode's
actual entry endpoints occupy the same exit-gap chain, it dies by its
own rank-pair comparator and pays one actual successful move. Distinct
selected edges dying in this exit pass pay distinct swaps. A newly born
episode can be selected later only after its actual birth; no initial
reserve is copied across windows.

More generally, choose any number of episode records (edge, actual
birth or entry, survival window, death stage) satisfying FS1/FS2 and the
exit condition. If records identify distinct actual episodes, then

    total actual moves >= number of selected episodes. (FS3)

The same rank edge may appear repeatedly only after actual death and
regeneration. This is a same-input multiwindow reserve theorem. Its
missing universal ingredient is a construction forcing enough records.

## 3. A broader small-rank-span depletion condition

If a window only has rho_j<=K, every swap has at most K-1 intermediate
ranks. Its ordinary inversion reduction is

    1+2#{physical interior ranks strictly between endpoints}
      <=2K-1.

Therefore for the actual entry and exit states x,y,

    W_window >=[Inv(x)-Inv(y)]/(2K-1).                 (FS4)

For K=1 this is exact: W_window=Inv(x)-Inv(y). This cannot be used with
a hypothetical entry reserve that earlier routing may already destroy.
If the entry state is proved or actual, however, it legitimately pays
all its ordinary-inversion reserves, not only the adjacent edges.
The statement is a rank-span specialization of the established inversion
flux; its use here is a checkable sufficient condition forbidding large
indirect depletion.

## 4. An active analytic family with surviving and newborn reserves

Take N=6m and divide physical positions and ranks into m successive
blocks of six. In block r use the local permutation

    (1,0,3,4,2,5)+6r.

Execute any prefix of even gaps >=4, then the complete gap-2 pass, then
gap 1. Every prefix pass is inert: inside a six-position block the only
inversions have spans 1 or 2, and all cross-block ranks are ordered.
The gap-2 pass is active. In each block its even chain (1,3,2) makes
one adjacent-rank swap (3,2) at local positions 2,4; its odd chain
(0,4,5) is sorted. All cross-block chain transitions are increasing.
Thus rho_2=1 and the exact output block is

    (1,0,2,4,3,5)+6r.

For each block the incoming episode (6r+1,6r) has endpoints of opposite
parity. FS2 guarantees it survives the whole even-gap window, including
the active gap-2 pass. That pass destroys episode (6r+3,6r+2), and
creates the new episode (6r+4,6r+3), because rank 6r+4 occupies the
interior local position 3 of the swap interval (2,4).

At final gap 1, exactly the incoming protected episode and the newborn
episode remain inverted in each block; rho_1=1. FS1 forces both direct
deaths and pays two swaps per block. Hence the actual trajectory has

    prefix cost 0, gap-2 cost m, final cost 2m, total 3m.

The episode ledger pays all 3m moves using m direct deaths at gap 2,
m protected incoming deaths at gap 1, and m actual regenerated deaths
at gap 1. These are distinct actual episode records, not independent
rank assignments. The window is active and produces births, so the
survival condition is not an empty no-op assumption.

All omitted gaps can be appended after gap 1 in any order as inert
passes, giving a dense all-gap word if desired. This does not claim the
chosen input forces superlinear cost, or that the word's worst cost is
3m. The family demonstrates a nonempty, scalable routing condition and
an exact shared-input two-generation reserve payment.

## 5. Consecutive-rank realization of one protected matching

**Theorem FS5 (contracted-block realization).** Let K be a finite set
of physical positions, q>0, and M a matching of pairs (u,u+q) in K.
Impose any collection of forward rank constraints x_u<x_v whose
physical increments v-u are strictly greater than q. There is a rank
assignment satisfying every forward constraint such that, for each
(u,u+q) in M, x_u=x_(u+q)+1. Thus every selected inversion uses
consecutive ranks. The assignment can use one consecutive rank interval
for all of K.

Proof. Contract each selected pair to a block of two vertices; each
unmatched vertex is a singleton block. Keep every forward constraint
as a directed arc between blocks. No constraint is inside a pair block,
since its increment is greater than q. If the quotient had a directed
cycle with k arcs, lift those arcs to their physical endpoints. Between
two successive arcs the endpoints lie in the same block, so the needed
within-block transport has displacement at least -q (and is zero in a
singleton). Each forward arc has displacement strictly greater than q.
The total displacement around the lifted closed walk would therefore
be strictly positive, contradicting its return to the initial endpoint.
The quotient is a DAG.

Order the blocks topologically and give each block its own consecutive
rank interval, with earlier blocks entirely below later blocks. In a
pair block, place the lower rank at the right physical endpoint and the
upper rank at the left endpoint. Every forward constraint is respected,
and every selected pair has rank span exactly one. Translation of the
whole interval preserves these facts. QED.

Apply this to the larger-gap forward constraints of the protected band
in manuscript section 170. All selected target-q matching edges can
then have consecutive ranks, and every larger-gap prefix pass is a
no-op. Under the birth-compatible consecutive-interval packing already
proved there, these are consecutive GLOBAL ranks as well.

To conclude that the complete target pass has rho_q=1, one further
condition is needed: at target entry its q-chain inversions must be
restricted to adjacent physical q-edges and form a matching. In section
170 this follows from its run-contiguity and completed 2q,3q parent
orders. Take M to be the alternating maximum matching in each contiguous
q-run, of total size

    T=sum_r floor(L_r/2).

The target inversion matching already contains all T selected pairs;
the matching ceiling is T, so there are no additional inversions. Each
selected input rank pair is exchanged exactly once in the actual
complete pass, and every such pair has rank span one. Hence target
cost is exactly T and rho_q=1 when T>0 (rho_q=0 when T=0).

This strengthens the single-target reachability certificate by making
its successful pairs consecutive in rank. It supplies a concrete
entry realization to which FS1 applies. The forward-constraint lemma
alone does not ensure that unselected q-edges are ordered; the matching
ceiling is essential to that conclusion. It also does not establish
many births at this target or compatible extremizers for several
targets in one band. A later FS2 window still needs its own actual
rank-span-one caps and residue protection.

## 6. Scope of the positive result

FS1 turns a completed pass's input inversion graph into a strict
survival law; FS2 makes that law persist through a residue-protected
window. It explicitly blocks indirect deaths, the missing condition
in the preceding OT counterfamily. Entry rank-span caps from chronological
additive support can certify it uniformly, while proved actual state
formulas can certify a less restrictive rho<=1 on one input.

A universal lower would have to force many such low-rank-span windows
with large actual entry or newborn reserves, or extend the law to a
controlled bounded-rank-span leakage. No such forced-window theorem is
proved here. The positive theorem supplies a mathematical condition and
an active construction rather than simply observing that measured B
is large on an expensive orbit.

## 7. Exact audit

Run `python verify_agent_forced_adjacent_survival_61.py`.
The verifier enumerates small permutation/pass entries satisfying rho<=1,
checks that every incoming adjacent edge follows FS1 throughout the
actual insertion pass, checks FS4, and checks the six-block closed
construction and its episode payment. It does not infer asymptotic
universal growth from finite data.

The same script enumerates physical subsets of [0,8), their length-q
matchings, and all forward constraints of increment greater than q.
It checks quotient acyclicity, all assigned forward orders, and the
consecutive ranks of every selected pair. For maximum matchings it
checks that the q-chain inversion set is exactly the selected matching.
For a full physical interval it additionally executes actual complete
larger-gap passes and the target pass, checking prefix cost zero,
target cost T, and rho_q<=1. Sparse-set graph checks do not substitute
for the manuscript's protected-band autonomy/run-contiguity proof.
