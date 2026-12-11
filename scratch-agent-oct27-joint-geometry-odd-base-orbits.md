# Odd-base coherent hard orbits and a single common-length source law

2026-10-27. Positive lower-bound continuation, unregistered and not Lean
verified. This extends the actual AW orbit to EVERY odd base a>=3,
including its nonmatching recurrent passes, and constructs one common-N
original-input law over bases/depths. It does not establish the final
unrestricted matching lower: actual rough-pass signed savings remain.

The a3 AW orbit, its all-parent-order proof, MR1's pointwise multiple-gap
refinement, and section342's actual rank-span savings are REUSED results,
not claimed anew. The extension below and its common-length quantifiers
are explicit so that independent scale maxima cannot be smuggled in.

## OB1. The actual odd-base input on the integer line

Fix odda>=3 andk>=1. Setq=2^k and

    w_j=2^j a^(k-j), 0<=j<k,
    A=sum_jw_j,
    X(tq+B)=tq+sum_jbit_j(B)w_j,
    R(X(tq+B))=tq+q-1-B.

Exact valuationsv2(w_j)=j makeX an integer bijection: determine the
numeric binary digits successively by reduction modulo2 and divide.
ThusR is a genuine integer permutation, not separately feasible cuts.
At every step of a parent-ready{2,a}-smooth word, track SAME original
numeric keym=tq+sum_j e_j2^j by

    P(m)=tq+C+sum_j e_jv_j.

InitiallyC=A andv_j=-w_j. Everycoefficient keeps exact valuationj,
so fixing lowerj bits gives a legitimate common residue class modulo2^j.
The input holds every smooth gap of totaldegree>=k+1. The usual positive
carry proof forAW extends: when a coefficient reaches2, replace it by
onebinary digit and carry a positive multiple of odda into the next
coordinate. Once a positive carry begins it remains positive until the
tq coordinate. Adding a degree(k+1) generator therefore increases the
key tile; its positive multiples remain ordered. This argument does not
requirea3 or a matching entry.

## OB2. First and recurrent column passes, with actual full insertion

Use ALL smooth gapsg=2^j a^b withj+b<=k in ANY order respecting the
TRUE parent precedences2g,ag beforeg. Higher-degree gaps may be placed
anywhere; their actual order is held from the original source and they
remain inert. Pure2^k is inert too.

The first gap in columnj hasv_j=-g. In each fixed lower-bit class it
reverses the paired numeric-bit positions; the actual2g-order makes the
surrounding same-bit streams increasing. The completeg-pass is a perfect
matching and updates

    v_j:-g ->g, C->C-g, fee/site=1/2.

For every LATER gapg in that column, the real previousag-pass gives
v_j=ag. Fix lowerj bits and divide physical positions by2^j. The same
actual parity classes have positions

    even key2n:2Z(n), odd key2n+1:2Z(n)+a d,
    d=g/2^j.

HereZ is a common integer bijection incorporating ALL earlier passes
and other columns. The genuinely held2g-order saysZ'sd-chain numeric
indices increase with physical position. Therefore a fulld-chain is a
merge of two increasing parity streams, offset by odda steps. Put
c=(a-1)/2. Each odd-class key has EXACTLYc larger even-class predecessors;
even-class keys havec smaller successors. Ordinary insertion performs
allc exchanges, not an imaginary one-edge matching. Its exact output
positions are

    even:2Z(n)+c d, odd:2Z(n)+(c+1)d.

Thus the complete originalg-pass updates only

    v_j:ag ->g, C->C+c g, fee/site=c/2=(a-1)/4.    OB2

For a>3 these passes ARE NONMATCHING. Their costs must not be replaced
byN/2 or hidden in a3-parent compiler. The proof uses only real2g-order
and the common parity streams. Arbitrary interleaving of columns is
allowed because these2g parents were really acquired and preserved.
All other coefficients and original keys remain in the same orbit.

There arek first column passes andk(k+1)/2 recurrent passes. At the end
v_j=2^j for allj, so the output is an increasing translation. The exact
infinite fee per original physical site is

    Lper(a,k)=k/2+(a-1)k(k+1)/8.                   OB3

The old AW5 is recovered ata3. No independently chosen next-layer input
appears, and no change of numerical labels occurs inside the word.

## OB3. Finite ordinary sources, real boundaries and arbitrary word order

LetD=A+q andp=k(k+3)/2. RestrictR to the REAL sites0,...,N-1 and rank-
standardize its distinct integer values. Assume the explicit safe size
condition

    N>=64D(p+1).                                    OB4

Initially every UNSTANDARDIZED value differs from its physical position
by at mostD. Every inverted transposition preserves that bound. Any
initial runner inversion consequently has physical separation<2D. A
key's complete runner-sort displacement depends only on its inverted
partners, all within2D; its new position differs by at most2D. Thus a
conservative output locality radius4D suffices. Aftert actual active
passes, finite and infinite outputs agree on sites at distance>=4Dt
from both boundaries. Inert higher-degree passes change nothing.

At any active pass, restrict its entry inverted-pair count to right
endpoints in the common interior with a further2D margin. First passes
have one inversion for each member of a half-density periodic class;
recurrent passes havec inversions for each member of that class. The
class period dividesq. ConditionOB4 leaves at leastN/4 such right
endpoints, and every counted pair has both actual finite endpoints.
A full insertion pass costs EXACTLY its entry runner inversions,
including all nonmatching boundary behavior. Hence the finite ordinary
sourceR_(a,k,N) satisfies

    W_ready(R_(a,k,N))
       >=N[k/4+(a-1)k(k+1)/16]=:N ell(a,k).         OB5

Now take ANY universally sorting word supported on{2,a}-smooth gaps,
allowing arbitrary order, repeated gaps and arbitrarily many passes.
It contains1. Saturate its missing smooth gaps before the first1 and
compile each request by acquire(2g),acquire(ag),g. MR1's runner-inversion
argument applies to ANY positive-multiple refinement, even nonmatching:
the whole replacement has identical actual output and no larger moves.
The result is a full parent-ready smooth word. ApplyOB5 to that SAME
original finite input to get

    W_original(R_(a,k,N))>=N ell(a,k).               OB6

This is a common-source lower against EVERY smooth-only ordering, not
merely a lower for one selected ready word. For each FIXED odda it gives
the expectedTheta_a(Nlog²N) smooth-only minimax order. Growingabase
retains the exact explicit constants and the size condition; constants
must not be silently asserted uniform after discarding a factors.

## OB4. ONE original-input law across bases and all certified depths

For a given common actualN choose ANY finite predetermined setT_N of
pairs(a,k) obeyingOB4. Define a lawmu_N by sampling ONE pair inT_N with
fixed probabilities and then taking the ONE actual lengthN source
R_(a,k,N). The law does not depend on later intermediate inputs and may
be fixed independently of the gapwordQ. There is no spatial direct-sum
mass loss: EVERY sampled array uses allN real positions. Differentbases
use different integer lifts but are rank-standardized on the SAME real
lengthN; no imaginary padding or different input sizes are averaged.

For the arbitrary complete wordQ, letQ_a delete precisely its non-
{2,a}-smooth requests while keeping the original relative order of all
retained requests and their repeats. It still contains1 and sorts.
ThusOB6 supplies the average counterfactual baseline

    E_(a,k~mu_N) W_(Q_a)(R_(a,k,N))
             >=N E_mu ell(a,k).                    OB7

This is NOT yet a lower on the actualQ. The real rough passes may save
substantial mixed-rank work; ignoring them would be exactly the old
smooth-support quantifier error.

## OB5. Actual coherent rough savings, with no deleted-prefix reset

Delete the rough requests in REVERSE chronological order. At deletionj,
its entire earlier prefix still equals the ORIGINALQ prefix, so its
entryx_j, outputy_j, actual movesw_j and original rank spansdelta_e are
those of the ONE actualQ-history on the sampled original input. Its
retained suffixT_j has all later rough requests already removed, and
all its remaining request order is preserved. No stages are reordered.
The exact signed saving of that deletion is

    Delta_j=W_(T_j)(x_j)-W_(T_j)(y_j)-w_j.

Telescoping over this actual reverse deletion gives

    W_(Q_a)(x)-W_Q(x)=sum_(rough requestsj)Delta_j.  OB8

Section342's existing adjacent-numeric-label Lipschitz bound, applied
to these SAME actual entries and fixed retained suffixes, gives

    Delta_j<=2sum_(e in actualj)(delta_e-1).

LetR_Q(a,k) be the right-hand sum over ALL actual rough-source successes.
AverageOB8 under the SINGLE lawmu_N to obtain the rigorous all-word
common-source tradeoff

    E_mu W_Q+2E_mu R_Q >=N E_mu ell(a,k).           OB9

The exact signedDelta_j may be used instead of its loose span capacity:

    E_mu W_Q >=N E_mu ell-E_mu sum_jDelta_j.        OB10

Every actual span uses original numeric ranks after finite global
standardization. Averages for differenta are not evaluated on one
chosen favorable prefix or on the unmodified source state. No conditional
maximizer is substituted into a deleted suffix. Section307's exact
first-collision/refund identities can compute the signedDeltas, but are
not re-proved here or assumed to cancel for free.

Mandatory scansB_Q=sum_(g inQ)(N-g)_+ remain the SAME for every sampled
input. Thus a many-pass comparison branch may add that genuine common
scan baseline, while the movement lower still needs a useful bound on
the real signed rough savings inOB10. Largepasscount alone does not
produce successful moves.

OB9--10 are a forward quantitative common-input interface for seeking
an unrestricted lower. The actual new task is to show that a fixedrough
word cannot cheaply save most of the quadratic-log baseline across a
GROWING set of bases/depths, or else already has the necessary cost.
Neither that average-saving theorem nor a final all-schedules rate is
proved here. A mixture of the separate smooth baselines withoutOB8 is
invalid; a bound on roughrank spans only at INITIAL states is invalid.

## Fresh exact orbit and finite ordinary validation

scratch-agent-oct27-joint-geometry-odd-base-orbits.py independently sorts
periodic affine runner multisets by counting their exact initial inverse
partners; it does not useOB2 to compute outputs or fees. It then compares
EVERY actual periodic checkpoint with the coefficient-update prediction,
actual2g/ag orders, exact first/recurrent costs and final translation.
168 common-source histories acrossa=3,5,7,9,11,15,21 andk1..6 include
arbitrary parent-respecting interleavings and2324 full passes. All pass.

The finite test fixesONE commonN65536. For bases3,5,7,9,11 it chooses
certified depths3,2,2,2,2 and executes FULL ordinary smooth words, including
all higher-degree inert gaps, nonmatching recurrent passes, actual raw
finite-boundary states and rank-standardized costs. The proved and
actual move fees are respectively

| base | depth | proved lower | actual moves |
|---:|---:|---:|---:|
|3|3|147456|294845|
|5|2|131072|262086|
|7|2|180224|360340|
|9|2|229376|458532|
|11|2|278528|556418|

There are2159088 actual raw-site finite/infinite agreement checks, all
passing. Comparisons/scans and full words remain in
scratch-agent-oct27-joint-geometry-odd-base-orbits-audit.json. The
finite tests are not asymptotic evidence for the missing rough-saving
theorem;OB1--10 have the explicit scopes above.

No old registered audit, shared handoff/index/goal, Lean source or
high-school guide was read or changed. Main final goal remains active.

### Explicit depth average, before any rough-savings estimate

For one fixed odda, take ALL certifieddepths1,...,K uniformly, using the
SAME actualN at every depth. The rigorous baseline inOB7 is exactly

    E ell(a,k)=(K+1)/8+(a-1)(K+1)(K+2)/48.

Thus the average quadratic-depth baseline is not lost by randomizing
the scale. A further fixed mixture over bases preserves this formula
base bybase. This is the concrete source-law feature intended to force
simultaneous service of many affine scales; it does not alone control
the actual signed rough savings inOB10. A word tailored to a single
depth must still be tested on the OTHER original samples of the same
law, with all its actual prefix swaps retained.

Additional finite boundary checks now cover unequal periods explicitly:
(N,a,k)=(10001,3,2),(20003,5,2),(60001,11,2), all withN not divisible by
2^k. Their exact raw-site check counts are57270,114402,338838, totaling510510. Their actualW are24986,79947,
509362 and their conservative integer lower certificates12501,40006,
255004. All original C/scans and true2g/ag orders pass. Together with the
common-N cases there are2669598 actual raw agreement checks.

The separate NEW script
scratch-agent-oct27-joint-geometry-odd-law-actual-words.py now testsONE
commonN65536 law on11 fixed(a,k) samples, witha3depths1/2/3 anda5/7/9/11
depths1/2. Every original sample runs the SAME outerword in each of
three tests: Pratt3, root's actual compiled recursive constructor, and
the fixedsource-specifica3depth3 repairword(27,18,12,8,4,10,2,13,1).
The latter is still a universally sorting word because its literal
final1 is executed, with all wrong-source work retained. It is not
chosen anew for different samples.

All33 complete actual histories satisfyOB9 using ORIGINAL microevent
rank spans; the deleted smooth baselines retain their original relative
request order. Full aggregate fees across the11 samples are

| common outerword | actualW | actualC | scans | proved baseline sum |
|---|---:|---:|---:|---:|
|Pratt3|1441370|58952810|57511685|1376256|
|recursive compiled|2260730|65199093|62938524|1376256|
|fixed depth3 repair|1933572|8420421|6487019|1376256|

These finite samples do NOT establish that the average signed savings
are small. In fact the SAME depth3repair lowers thea11depth2 smooth-
deleted baseline2193566 toactual229502, saving1964064. A fixed roughgap
can help more than its nominal targetbase; it cannot be assigned a
one-base service cap merely from its arithmetic label. The exact real
refund/transport term inOB10 is therefore indispensable. More uniform
depth/base service control is needed for the final all-word theorem.
The saved audit is
scratch-agent-oct27-joint-geometry-odd-law-actual-words-audit.json.

## OB6. A precise common-law target that would close comparison matching

For a FIXED finite odd-base set, e.g.{3,5,7,9,11}, letK_a(N) be the
largest certified depth inOB4. For largeN eachK_a isTheta(logN). Choose
abase uniformly and then adepth uniformly from1,...,K_a. This is an
explicit SINGLE original-input law independent ofQ, with the exact
average baseline from the preceding formula of orderNlog²N.

Letm_Q count ACTUAL original requests withgap<N/2, including repetitions.
Every input paysC_Q>=Nm_Q/2, andC_Q>=W_Q pointwise. Consequently an
all-word theorem of the following form would be SUFFICIENT to close
the universal comparison gap to Pratt:

    E_(this ONE original law) W_Q+N m_Q
                       >=c N(logN)².               TARGET, UNPROVED

IndeedE C_Q>=max(E W_Q,Nm_Q/2)>=(E W_Q+Nm_Q)/3. Thus the target would
produce one ordinary input withC>=cNlog²N/3, covering BOTH the few-pass
movement branch and the many-pass scan branch. It would say more than
a comparison of separate worst-case inputs. It would not by itself
prove the same lower for unrestricted successful moves, since its
m_Q contribution is genuine failed/successful comparison overhead.

OB7--10 and the new inherited odd-base orbit provide the common-input
baseline and exact actual rough-saving term for this target. They do
not prove the target. In particular fullsupportrandom-ready words can
have only linear-depth movement on this family while their actual scan
support already costs enough; replacing scan costs by movement there
would be invalid. Small laws or numerical service trends are not being
used to assert a universal distributional theorem.
