# A common independent-digit law has quadratic coupon service in column-local histories

2026-10-27. Positive quantitative lower-bound theorem on a clearly stated
history class. Unregistered and not Lean verified. This gives the exact
ONE-law coupon inequality requested by the common-source route, with
physical action amplification and a genuine scan branch. It does NOT yet
cover arbitrary non-affine gap histories; that export remains explicit.

The old two-sorted signed quotient count/CP2 and OB's finite periodic
locality are reused ingredients. The new step is to choose INDEPENDENT
random affine digit coefficients at ALL valuations and code the whole
original input law by its ACTUAL joint column actions, rather than
separately maximizing stage sources or averaging only a fixed-base curve.

## DC1. One common-N original-input distribution, with all scales present

FixK>=2,q=2^K and independent uniform integers

    E_j in{0,...,2^(K-j-1)-1}, 0<=j<K.

The last coordinate is necessarilyzero. Give SAME original numeric
keym=tq+sum_j e_j2^j its integer physical position

    P_E(m)=tq+sum_j e_j v_j,
    v_j=2^j(2E_j+1)>0.

Exact valuationsv2(v_j)=j imply an integer bijection by successive
mod2 reduction. Everyv_j<q, so both the position map and inverse have
absolute displacement at mostD=(K+1)q. Choose the SAME actual length

    N_K=64D(K²+1)

for EVERY parameter vector. Restrict the integer inverse to REAL sites
0,...,N_K-1 and rank-standardize once. This is the lawmu_K on ordinary
lengthN_K inputs. No stage or later pass resamples anyE_j. Its latent
parameter entropy is exactly

    H(E)=sum_jlog2(2^(K-j-1))=K(K-1)/2.               DC1

The law is chosen before the gapword. All comparisons use the resulting
ordinary original input. Integer labels only describe the same ordering
and the same actual comparator history during the proof.

## DC2. The column-local actual history hypothesis

Take an arbitrary FIXED complete insertion wordQ. Call it column-local
on this law if, on EVERY infinite periodic source in its support, at
each actual complete-pass boundary its key-position map is

    P_t(m)=tq+C_t+sum_j e_j v_(j,t),

and a gapg with exactvaluationj changes ONLY that coefficient by

    v_(j,t+1)=v_(j,t)-2g d_t,
    C_(t+1)=C_t+g d_t,   d_t anINTEGER.              DC2

All other coefficients stay the same. The actiond_t may depend on the
ENTIRE actual inherited source and previous passes, with all background
traffic retained. No independent input choice or coefficient snapshot
is substituted. A pass with no action hasd_t0. Every positive integerg
has a unique valuation, so one actual pass contributes to only ONE
column-action vector. The hypothesis asserts an ACTUAL output shape;
it cannot be inferred merely because the INITIAL source was affine.

The class is nonempty and includes the true high-to-low column merge
word using each2^j once, arbitrary complete odd-radix fold refinements
of a column after its upper digits have really normalized, and the odd-
base inherited orbit where its actual updates meetDC2. These may be
nonmatching and have large displacement quotients. Generic rough words
can violateDC2 and are NOT covered by the theorem as stated.

## DC3. Actions carry actual movement on all real copies

InDC2 each original key's physical NET displacement in this pass is
+g d_t if itsj-bit iszero and-g d_t otherwise. A completeg-pass may
execute MORE swaps than half the total absolute net movement; it never
executes fewer. Thus its true periodic move density is at least

    W_period/q>=|d_t|/2.                              DC3a

This avoids the false assertion that every key's movement has no
backtracking or that every such pass is matching. Only the necessary
net movement lower is used.

The original raw displacement boundD is retained under every actual
inverted exchange, finite or infinite. Every runner inversion spans
<2D, so a conservative4D input-locality radius suffices for its complete
sorted output. For a word with at mostK² effective passes, finite and
infinite histories agree throughout the common interior after removing
at most4DK² boundary sites on either side. With the declaredN_K this
leaves more than half the REAL sites, including whole periods. Count
the net movements of keys whose entry and exit sites both remain in
that interior. It follows, for EVERY original sampleE,

    W_Q(x_E)>= (N_K/4) sum_t|d_t(E)|.                DC3b

A gapg>=2D is inverted-pair-inert on every support input, throughout
both histories. It may be removed for this proof while ALL its actual
scans are still kept. Every effective gap therefore is<2D<N_K/2 and
has at leastN_K/2 original insertion scan positions. If there are more
thanK² such original occurrences, scans ALREADY give the desired
quadratic coupon comparison branch. Repetitions are counted in that
branch; actual repeated complete gap passes havezero action.

If the finite actual word sorts every source, its infinite periodic
output is an increasing translation: a whole central period agrees
with its finite sorted raw output, whose central integer key range has
no holes. Therefore its final coefficients arev_j=2^j. This justifies
the terminal coefficient relation used next; final sorting is not
assumed without executing the original word's true suffix.

## DC4. Exact joint entropy/coupon service, no independent scale maxima

LetP_j be the number of effective original requests of valuationj, and
writeA_j(E)=sum_(t:val(g_t)=j)|d_t(E)|. Telescoping the ACTUAL updates
from initialv_j=2^j(2E_j+1) to final2^j yields

    E_j=sum_(t:val(g_t)=j) [g_t/2^j]d_t(E).          DC4

Thus the entire vectorE is uniquely recoverable from the complete
signed action codeZ=(d_t)_t and the original fixed gapword, preserving
its coordinate order and every repeated request. A scalar code for a
single depth is not substituted for the joint original history.

For a signed integerz the probabilitypi(z)=2^(-|z|)/3 is normalized,
since1+2sum_(r>=1)2^(-r)=3. The product reference distribution onP
signed action coordinates has cross entropy

    P log2 3 + E_mu sum_t|d_t|.

Nonnegativity of relative entropy, and injectivityDC4, give the sharp
simple all-law inequality

    K(K-1)/2 <=P log2 3+E_mu sum_t|d_t|.             DC5

HereP=sumP_j and the expectation is the SINGLE original lawmu_K. The
codes need not have independent coordinates, and their action sizes
may depend on allE_j and all earlier actual states. This is the promised
coupon charge: each extra pass pays at mostlog2 3 code units, and the
remaining lost input coupons must be carried by real physical action.
It strengthens a max-code-count argument to the actual average action,
without selecting a new maximizing input at every column or scale.

CombiningDC3b andDC5, whenP<=K²,

    E_mu W_Q >=(N_K/4)[K(K-1)/2-P log2 3].          DC6

For a nonnegative form, sinceC>=W andC>=N_KP/2 pointwise,

    E_mu C_Q >= N_K K(K-1)/[8(1+2log2 3)].          DC7

Indeed letc=E C_Q/N_K; DC3b givesE sum|d_t|<=4c, the scan bound gives
P<=2c, andDC5 givesK(K-1)/2<=c(4+2log2 3). The displayedDC7 uses a
slightly looser safe constant. IfP>K², mandatory scans independently
implyDC7 too. ActualTOTAL is at least actualC, so the same order holds.
This is a matchingOmega(N_Klog²N_K) average comparison/TOTAL lower for
EVERY fixed word satisfying the column-local actual-history hypothesis.
It is not an unrestricted Shellsort lower.

## DC5. All-N real padding and the unresolved export gate

For arbitrary sufficiently large actualN choose the largestN_K<=N.
The ratioN_(K+1)/N_K is bounded by an absolute constant andlogN_K~K.
Put the same ordinaryx_E on the firstN_K real sites followed by larger
increasing ranks. Every cross comparison is ordered for EVERY gap and
remains so; all actual successful swaps stay inside the firstblock.
Hence the same law, with a real sortedtail, gives the sameOmega(Nlog²N)
comparison/TOTAL conclusion for column-local words on that block.
Nothing is imagined outside the original lengthN array; tail scans
remain actual. This is an upper-safe padding only in the lower-source
construction, not a change of the sorting problem's input size.

The remaining gate is precise: an arbitrary rough complete pass can
change SEVERAL affine digit coefficients or create a NONAFFINE position
residual. ThenDC4's uniquevaluation action encoding no longer follows.
It is incorrect to assign its effect only toval(g) because its physical
gap has that valuation. Any extension must charge the actual information
export into those cross-column/nonaffine residuals, with a joint bound
O(1+actualW/N) perpass or an honestly smaller loss. Neither initial
coefficient shape nor the old single-pass2CNF encoding supplies this.
This export theorem is still unproved; no final arbitrary-schedule
matching lower is claimed.

## Fresh exact actual verification

scratch-agent-oct27-joint-geometry-digit-coupon-law.py enumerates ALL
parameter vectors throughK5 under the SAME binary/ternary/quinary
column programs, totaling15 complete parameter laws,3297 actual
periodic histories and39795 full periodic passes. Each pass's actual
sorted-runner output is computed independently, then checked for affine
shape, unique changed coefficient, exact actiond, true periodic move
lower, full-code injectivity, recoveredE and the averageDC5 inequality.

It also runs12 actual finite ordinary source/word histories at the
COMMON lengthsN3=20480 andN4=87040, with all raw finite boundaries,
rank-standardized comparisons, exact costs, actual final sorting,
perpass action lower and raw interior agreement. Full finiteW/C/scans
and exact equalities are saved in
scratch-agent-oct27-joint-geometry-digit-coupon-law-audit.json.
The proofsDC1--7 do not depend on fitting these finite observations.

No frozen code/audit, shared handoff/index/goal, Lean source or school
guide was changed. The final unrestricted matching goal remains active;
the substantive new common-law service theorem has the stated history
hypothesis and exposes the exact actual-export obligation to remove it.

## DC8. Actual mixed-prefix information localization is not free

A separate same-law diagnostic
scratch-agent-oct27-joint-geometry-correlated-entropy-export.py follows
EVERY original parameter sample through the SAME fixed mixed gapword.
Its output law is the deterministic pushforward, with its original
multiplicities carried, never a fresh independent parameter draw. It
records exact state-multiplicity histograms and rational actual moves.
The comparison of entropy with moves is descriptive, not a conjectured
all-size rate or a proof of the missing export theorem.

ForK4, the64 original samples under prefix
(11,25,5,3,30,4,14,21,30) leave35 output states with Shannon entropy
4.647368358901741 bits. The REAL finalg1 then costs only235/512 moves
per site on average and erases all remaining bulk-state entropy. ForK5,
the1024 original samples under prefix(35,3,15,24,56) leave515 states
with entropy8.4598444408793, and finalg1 costs18401/16384 per site.
Thus a constant initial-state entropy-loss estimate cannot simply be
reapplied after every prefix: the actual prefix can localize information
without immediately losing global entropy. Any useful global argument
must pay that carried localization or bound it across the SAME history.

The exact integer multiplicities, original word and rational fees are
saved in
scratch-agent-oct27-joint-geometry-correlated-entropy-export-audit.json.
They do not refute the desired globalservice lower (their prior actual
fees remain present), and they do not weakenDC5 under its actual
column-local hypothesis. They identify precisely the extra transport
that a complete arbitrary-word proof must account for.

## DC9. Generic physical-projection information continuity, with exact initial atoms

For ANY actual stateX_t on the DC original parameter law, let

    Y_j(t)=F_(2^j)(X_t), 0<=j<=K.

These are real complete-sort projections on the SAME actual array,
used only as analysis variables, not unexecuted algorithmic passes.
F_d F_(2d)=F_d pointwise: both preserve eachd-runner multiset and the
finald-sort gives its unique increasing arrangement. Since originalq-
order holds and every real pass preserves it,Y_K=X_t;Y_0 isidentity.
ThusY_j is a deterministic function ofY_(j+1), and the exact chain rule
has no parity double-counting:

    H(X_t)=sum_(j=0)^(K-1) a_j(t),
    a_j(t)=H(Y_(j+1)(t)|Y_j(t))>=0.                 DC9a

On the INITIAL independent-digit law, after genuinely sorting2^j-
runners the free coefficient table retains ONLYE_0,...,E_(j-1); upper
coefficients normalize and their absorbed common translation is fixed
by centering. Every retainedE_l is recoverable from the actual lower-
coefficient table. Consequently

    H(Y_j(0))=sum_(l<j)(K-l-1),
    a_j(0)=K-j-1.                                   DC9b

Use centered original positionsP_E(m)-sum_l2^lE_l if one wishes to keep
zero mean displacement explicitly. Equivalently quotient the integer-
line output by its preserved common translation; the finite ordinary
input is unchanged in rank order. No artificially random translation
entropy is inserted. This centering choice is fixed for each ORIGINAL
sample, never chosen again after a prefix.

For an arbitrary ACTUAL complete gapg pass define

    Phi_j=H(Y_j(t+1))-H(Y_j(t)).

If2^j dividesg, the pass preserves every2^j-runner multiset, so
F_(2^j)F_g=F_(2^j). ThusPhi_j0 forj<=v2(g), exactly on actual sample
states. At the topPhi_K=H(X_(t+1))-H(X_t)<=0 because the actualpass is
a deterministic map. At every intermediate scale the EXACT continuity
identity is

    a_j(t+1)-a_j(t)=Phi_(j+1)-Phi_j.                 DC9c

In particular a roughodd pass can redistribute information across ALL
layers; its physical valuation does not license assigning its entire
loss to one original digit. Positive low-layerPhi is real coarse-
projection information localization, which may later be erased by a
cheapcleanup. SummingDC9c overt retains the true initial and final
profiles; no independently chosen rank/cut input is involved.

The new fresh checker
scratch-agent-oct27-joint-geometry-projection-information-flow.py carries
all original parameter sample multiplicities through the same actual
mixed words and computes every projection. It checks exact deterministic
projection nesting and exact fixed-low-projection sample equality,
then chain-rule atoms/flux with descriptive logarithms. Three complete
lawsK3/4/5 give132 checked projection/continuity identities. Initial
atoms are respectively(2,1,0),(3,2,1,0),(4,3,2,1,0). The separate audit is
scratch-agent-oct27-joint-geometry-projection-information-flow-audit.json.

DC9 is an exact analysis organization, not the remaining cost theorem.
To finish the arbitrary-word coupon gate, positive and negativePhi
must be priced by a genuine original-period migration code or another
shared actual transport bank. A generic full affine-runner inverse
permutation code still hasq-dimensional freedom and cannot be charged
as one scalar action at no cost. The invariant low-projection layers
and exact initialatoms remove the old parity ambiguity, but do not by
themselves yieldO(1+Wperiod/q) perpass. No final unrestricted lower
is inferred from the continuity identity or its finite audit.

### DC9 finite-boundary scope correction

DC9a andDC9c are exact for finite real arrays as stated. The explicit
initial formulaDC9b and the displayed132-check audit, however, concern
the PERIODIC BULK projections with their preserved common translation
removed. They must NOT be transferred verbatim to the distribution of
entire finite-arrayF_(2^j) outputs. Boundary residues may retain extra
information about higherE_l even after their bulk coefficients have
normalized. The finite real projection law can therefore have larger
H(Y_j) and different initialentropyatoms.

The original finiteDC3 move amplification is valid through its raw-site
locality argument; it does not automatically amplify a periodic entropy
identity into a full finite entropy identity. A complete finite generic
export theorem must either retain/price the boundarycode, or prove a
separate common-history bulk transfer that preserves the necessary
conditioning and counts. This is an actual outstanding obligation,
not a free common offset or a fresh choice of initialinput.
