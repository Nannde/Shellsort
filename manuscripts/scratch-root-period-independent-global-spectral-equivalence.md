# Period-independent finite certificates and global/cofinite spectral equivalence

2026-10-15. Root alone. Continues439's periodic completeness toward the
ACTUAL unrestricted optimum, not another local extremizer table. Uses
301's finite displacement/locality lemma,430/431 conditional spectral
minimax,439's explicit periodic critical sources and432's lower bridge.
No priority claim for localization or variational equivalence. Not
Lean-verified. No matching asymptotic bound is solved by this reduction.

## A conductor bounds displacement independently of the critical period

Let S be a cofinite retained semigroup, conductor c>=2, and q=minS.
Fix ANY whole word Q of t positive gaps, arbitrary order/repetitions.
For length n write B_Q(n)=max_(FixS,n) W_Q. Let rho_Q be430's complete
conditional cycle price. Periods of critical sources can be long439.
Nevertheless for EVERY n>8c(t+1),

    rho_Q <= B_Q(n)/[n-8c(t+1)].                 (1)

The finite worst-input cost here is on the entire REAL Q trajectory.
It is not a sum of separately maximized stages, and the denominator
does not contain the source period or exponential graph-state count.

Proof first takes ANY mean-zero S-sorted affine periodic bijection X.
Every inversion has physical span<c, since all gaps>=c are held.
The usual affine rank-displacement identity is

    X_i-i=#(j>i:X_j<X_i)-#(j<i:X_j>X_i).

Both counts are finite and at most c-1, so |X_i-i|<=c-1<c.
For completeness, the identity follows by comparing the LOW set
{j:X_j<a} with{j:j<a}. Their finite signed cardinality is independent
of the integer threshold a, since both gain exactly one site per step.
Its constant is minus the mean period displacement, hence0 under
centering. Evaluating at a=X_i proves the identity. Thus the SAME
bound is independent of the period, its residue permutation, and Q.

301 proves that each complete insertion pass preserves a coordinate
envelope |x_i-i|<=c, and finite/infinite arrays agreeing on[B,n-B)
agree after a pass on[B+4c,n-B-4c). This applies to the raw finite
restriction of X, before rank compression, and to all moving affine
checkpoints, without assuming their restricted outputs are equal.

Charge actual moves to their smaller rank at its ORIGINAL position.
A key at original site i stays within2c of i at every completed
checkpoint (both its original/current site are within c of its fixed
raw value). Its before-pass larger inversion partners lie within2c
of that current position. Therefore if

    4c(t+1)<=i<n-4c(t+1),

the key and every partner determining its insertion fee lie inside
the guaranteed agreement interval at EVERY one of the t passes.
Its entire finite marked charge equals the infinite periodic charge.
This proves a literal protected-core fee equality, not just output
agreement or a periodic inversion-inventory approximation.

Let h_i>=0 be X's complete Q fee attributed to the key originally at
i. It is periodic, with average lambda_X. Shift the original source
by each of its spatial phases (and translate raw keys by the phase).
All are still S-sorted. Averaging their finite protected-core fees
gives EXACTLY[n-8c(t+1)]lambda_X. Each total finite Q fee is at least
its protected-core fee and at most B_Q(n). Thus lambda_X satisfies(1).
439 supplies a periodic source attaining rho_Q, completing the proof.
No short period or period dividing a gap lcm is assumed.

## A genuine finite comparison certificate also pays the pass count

Delete all S-retained gaps, repetitions and the tail after first1 from
a full-sorting word, as431. All remaining canonical gaps are<c.
If a finite comparison budget B at length n holds on ALL retained
inputs (or ALL ordinary inputs), then on EVERY retained input each
surviving pass pays at least n-c comparisons. Consequently

    t<=B/(n-c),
    rho_Q+t <= B/[n-8c(t+1)] + B/(n-c),          (2)

when the protected core is positive. Here B is used as a valid upper
on finite moves as well; actual deletion decreases comparison costs
pointwise and changes no moves on retained entries. This counts all
scans of the chosen suffix. For n>=16c(t+1), in particular n>=2c,

    rho_Q<=2B/n,
    rho_Q+t<=4B/n.                              (3)

The helper module only checks arithmetic/premises of this certificate.
It does NOT claim to prove a caller's finite worst-input budget by
testing a few inputs. If there is no protected core it returns UNKNOWN.

## Reduction of the ORIGINAL unrestricted optimum

Let T_W(n),T_C(n) be the unrestricted standard insertion Shellsort
minima over ALL legal fixed gap words at length n, allowing arbitrary
order/repetitions/pass counts, of worst moves/key comparisons. Let

    mu(q)=min_(Q sorts Fix(q,q+1)) rho_Q,
    nu(q)=min_(same Q)[rho_Q+|Q|], q>=2,

the fixed-image optimal spectral coefficients431. For c=q(q-1),
all holes are<c and their number is q(q-1)/2. Take

    n_q=16c^2.

A move-optimal ORIGINAL word at n_q exists in once-only normal form
ending1 (Report13). Apply it to the retained class, delete all gaps
in<q,q+1>, and keep its order. The remaining word Q is universal on
the retained class at all lengths because it still ends1. It has
t<=#holes<=c-1, hence n_q>=16c(t+1). Its REAL retained-input finite
cost is at most T_W(n_q). Equations(1)/(3) give the NEW reverse bridge

    T_W(q)/q <= mu(q) <= 2*T_W(n_q)/n_q.         (4)

The left inequality is432's same-input direct-sum lower; it is reused,
not newly strengthened here. The right does not pay an artificial
prefix: it restricts a genuine globally valid ORIGINAL word to a
smaller retained input class and then proves its all-length price.

For comparisons take a comparison-optimal ORIGINAL word at n_q.
Its canonical retained restriction has finite comparison bound
B=T_C(n_q) and t<=B/(n_q-c). Classical Pratt gives the already audited
B=O(n_q log^2 n_q), so for all sufficiently large q the condition
n_q>=16c(t+1) holds (since c~q^2 dominates log^2q). Thus

    T_C(q)/q <= nu(q) <= 4*T_C(n_q)/n_q
                                    for sufficiently large q. (5)

No unproved short-word property of a move optimum is used in(4);
its pass count is bounded by the finite retained hole alphabet. In(5)
the genuine comparison budget itself bounds surviving pass count.
Large deleted gaps and repeated scans are not silently charged zero
on arbitrary ORIGINAL inputs: deletion is used ONLY after restricting
to the retained class, where those passes are truly inert.

There is a constructive forward bridge too. Given a fixed full
retained-sorting word Q for<q,q+1> and a proved price, at ORIGINAL
length N=q ALL its retained orders are vacuous. Delete gaps>=N to
obtain a legal ordinary q-input sorter.430's closed-endpoint bound
and per-pass transfer give

    T_W(q)<=q*rho_Q,
    T_C(q)<=q*(rho_Q+|Q|).                       (6)

Thus an explicit spectral-upper word family immediately produces
an actual fixed legal ORIGINAL family at each size, without acquiring
nonvacuous constraints for free. This is an existence/construction
transfer, not an efficient algorithm to find the minimizing Q.

## Independent verification

The new standalone verifier checks1350 affine index/envelope identities,
535006 original-key protected whole-word fees,4616431 literal finite/
infinite protected checkpoint sites and4050 actual finite phase words.
Seventy-two exact phase-average identities test periods of critical
and much longer noncritical cycles with the SAME conductor margin.
It independently enumerates48854 original input/schedule histories
over89 complete small canonical sorting words,758 pointwise retained
deletions and7856 original-size forward spectral bounds. There are
302 large-parameter certificate/window checks and3 honest UNKNOWN
returns when the core is empty. All pass. No sampled finite maximum
is promoted to an all-input certificate. Earlier frozen drivers are
not imported or modified. The all-size transfer follows from the
proved locality and phase averaging, not finite extrapolation.

## What equivalence does and does not settle

For eventually positive nondecreasing target scales f(n) with
f(n^4)=Theta(f(n)), for example
logn, log^2n or(logn/loglogn)^2, (4)/(5)/(6) prove equivalence up to
constant factors between

    T_W(n)=O(n f(n)) and mu(q)=O(f(q)),
    T_C(n)=O(n f(n)) and nu(q)=O(f(q)).            (7)

Polynomial argument n_q=Theta(q^4) and constant-size exceptions do
not change these asymptotic statements. The analogous Theta statements
require matching lower bounds, which are NOT supplied by this transfer.
This shows the cofinite whole-word spectral problem is faithful to
the original optimum, rather than a substantially easier local goal.
In particular solving mu(q)=O(logq) would settle ORIGINAL O(nlogn)
moves, while such a comparison conclusion for nu is already ruled
out by164Poonen. Improving the comparison scale to the matching target
still requires an actual bound/construction, not this equivalence.

The reverse bridge is nontraditional but rigorous: a finite cost
certificate plus a conductor-locality estimate controls ALL critical
periods, including439's non-gap-lcm ones. It avoids paying an exponential
rank-graph transient just to establish an upper. It does not make
finite verification alone prove the finite all-input certificate B.

The secondary uniform-random-INPUT expected TOTAL question is NOT
equivalent by this proof: maximizing over source phases and selecting
worst inputs cannot replace its actual uniform-input probability law.
Main/secondary remain OPEN and goal ACTIVE. Initial-prefix/whole-tail
occupation proofs remain needed for whichever spectral word family
is actually proposed. All divisor atoms/Green transport/stitching are
not claimed complete, and no new best asymptotic bound is announced.
