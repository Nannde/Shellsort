# Whole odd-phase fees on the actual fixed-window residue sweep

2026-10-17. Unregistered ongoing positive compression research. No
all-input fee upper or asymptotic Shellsort gain is asserted here.
The conductor postcondition is already proved by Root; this note keeps
the remaining quantitative obligation tied to the true word/source.

## One paid word with a proved small output conductor

Use `scratch-route-entropy-fee-continuation-window-sweep.py`:
recursively execute twice the child sweep on <d/2,R>, where R=bd+1;
if its actual output conductor is C, set K=max(C,R) and traverse the
ODD representatives in[K,K+d) by reflected Gray residue order, skipping
only truly held gaps. All selected gaps have real2g,3g parents already
at this odd-phase entry. Root's recurrence gives c_post<=Rlog2d.
Every odd-phase gap lies in one COMMON physical interval, unlike the
least-fundamental constructor whose representatives jump during a phase.
There are d-1 or fewer actual passes, with scans/comparisons separately
payable. This word therefore offers a real paid-prefix target, not a
free entry restriction or an unexecuted semigroup.

The positive fee task is uniform subquadratic-in-log total successful
moves on this ONE word. A pointwise per-key constant per phase is
stronger than necessary and is not assumed. A common ordinary rank
average or shared bank is required. Sources with spatial period d are
only a useful pressure class: the single-cut completion preserves a
pointwise key, not the average across all real ranks.

## Correct scale-local bank and enough room in the target

At original q-periodic numeric source X_t, a phase of physical stride
h=2^j has an exact same-history local bank E_h: average over ALL original
numeric rankcuts of the spatial chip window of length h, using xlogx/h.
The wrap is literal X(r-h), including its q translations. Its exact
projection is

    E_h=(1/(qh))sum_r psi((hq+X(r)-X(r-h))/q).

Here psi linearly interpolates nlogn at integer n. Every E_h is monotone
under the actual matching passes. The smaller anchor q+1 reverse-log
spacing bank F_(q+1) is also measured at its real physical spacing.
Old all-rank rank-window occupancy Psi is zero on these periodic sources;
it is not substituted for either spatial bank.

The previously proved dyadic atom transport supplies nonnegative atoms
C_j=E_(2^j)-E_(2^(j+1)) with O(N) capacity per level. On the descending
stride order, an atom can cross each scale boundary once. Consequently
sum_phase Delta E_(h_phase) has the safe bound O(Nlog²q), even though a
single original unweighted bank would only have O(Nlogq) capacity.
Therefore a true whole-phase estimate

    W_phase/N <= A + B sqrt(Delta E_h/N)                 (WP1)

with uniform constants would ALREADY yield total O(Nlog^(3/2)q), by
Cauchy over O(logq) phases. Multiplying the square root by a fixed power
of loglogq would still give a strict log-power gain in Root's paid
compression bootstrap. There is no need to pretend that all scale-local
losses are bounded by O(Nlogq), or to buy a new O(Nlogq) bank independently
at each phase. WP1 is currently unproved; arithmetic cap alone does not
establish its fee bridge.

## New same-history numeric pressure tools

`scratch-route-transport-fee-continuation-window-scaled-bank.py` constructs
true q,q+1 affine integer permutations using a randomized topological
rank order on one legal chip source. It then literally executes the
actual fixed-window word, checking distinct numeric residues and real
2g,3g parents. Thirty random sources plus explicit motifs and the entropy
agent's genuine hard_source are used per q. All quantities at a phase's
start/end come from the SAME trajectory. It measures ordinary total
phase fee, not maxmarker or an independently maximized threshold.
At q128/256/512/1024/2048 the observed largest ordinary phase densities
were .977/1.328/1.387/1.548/1.828. For the tentative A=1 residual, the
largest (rho-1)_+²/DeltaE_h was0/.244/.381/.914/2.137. These finite values
are calibration, not an all-q theorem or numerical proof of WP1.

The genuine firstband-hard source under block dilation gives different
behavior on the least and fixed-window sweeps. On least-fundamental
sweep, base16 dilated by64 at q1024 has one phase rho1.43457 with
Delta(B+F)=.00179286; by256 at q4096 another phase has rho1.81543 with
Delta(B+F)=.00120657. Their residual1 ratio divided bylnq grows15.20 to
66.25. This is a concrete dilution warning for the unscaled B/F bridge,
not a proved impossibility for every constant residual or every word.
On the regular fixed-window word, the same base16 dilation by64 and256
is COMPLETELY INERT: W_whole=0. Those micro-scale inversions already
lie below the genuinely acquired cutoff, so the fixed representative
window does not gratuitously service them. New scripts
`...-sweep-dilution.py` and `...-window-dilution.py` preserve the ordinary
numeric input and all its actual checkpoints while measuring this.

## Precise geometric obligation now being pursued

At a true odd-phase entry the array holds every even distance>=2C and
every odd distance>=2C+R. Its active odd window is[K,K+d), with
C/R<=log2d. All two-gap sums in the window are already held. Ordered-edge permanence
also needs the TRUE three-gap constraints: simultaneous endpoint updates
can compare original sites at h+2g, a three-odd-gap sum. Here3K>=2C+R,
so those odd distances are genuinely held as well. The resulting
fixed-role band is therefore valid on the original numeric source. Old first-band
hard examples only had C/R of order d, and cannot be transplanted with
those new entry constraints omitted. The useful route is a real
coarse-cell or conditional rank account using the small ratio C/R;
merely counting the q-wide window or resetting each component's price
would reproduce the old logarithm.

Root's generalized short-ramp hard source shows that only R and dense
conductor barriers cannot supply a temperature bound: ramp height about
logq still admits a genuine Gray hard biclique. The ENTIRE actual even
child semigroup, including its small retained generators, must remain in
the premise. A claim based only on C/R is therefore insufficient.

The next proof must control the true cross-segment record debt by the
same-scale E_h loss or another common account, on ONE word and ONE actual
rank path, retaining all the real small child orders. Long marker trajectories and pair repetitions can
concentrate on a few ranks; an independent per-key maximum loses that
information. No such uniform bridge has yet been established. The
ongoing research must close it or find another paid fixed word; it does
not stop at these banks, finite values, or local conditional statements.


## Exact rich-child frontier completion for aligned hard families

The new `window-hard-periodic.py` exposes
complete(d,gens,w,positions,rankperm,oddword). The entry Apéry vector w
is exact and includes d,R and EVERY actually completed doubled child
generator. Requiring each selected physical p to be a first-HIGH frontier
means p-d is LOW, p is HIGH. Their common lowest legal counts are

    a_r=max_selected_p [1+floor((p-d-w_((p-d-r)modd))/d)].

If any a_(pmodd) differs from floor(p/d), no single true d-periodic cut
packs those frontiers. Otherwise the selected frontiers are compatible.
For every retained g write p_r+g=p_t+ell*d; ell>=0 follows from the
actual ideal. Only ell=0 constrains their numeric residue order, so a
DAG with those edges and the requested selected rank order either detects
a genuine numeric cycle or produces a topological residue permutation
sigma. Then X_r=sigma_r-d a_r is a genuine integer d-periodic permutation
holding ALL retained entry orders. The constructor then literally replays
the full odd phase, asserting2g,3g at every step, residue disjointness,
and true ordinary move density.

Simple hardrank orders on the largest step2 hole run do extend through
d1024, but their shifted Gray restriction is not the original reflected
hard order; numeric phase densities stay below.44 in those tests. One
cannot declare the original hard formula valid on an arbitrary shifted
color list. The entropy agent is adapting the hard ranks to a genuinely
dyadic aligned subblock of the actual Gray priority; the public completion
will retain the whole child ideal and establish the resulting exact
pressure class. This finite and analytic source construction is ongoing
support for the wholeword fee argument, not a final complexity result.


## Isolation is feasible: the apparent preemption refund is optional

The first minimal-frontier completion of an aligned hard biclique had all
its selected sink-rank families preempted at the first odd pass. New
`window-preemption.py` records literal physical lifts and numeric ranks:
this is real behavior of that input, but its outside keys have NO direct
retained-poset comparison forcing them above the selected keys. It is
invalid to promote this chosen completion to an all-input refund lemma.

`window-isolation.py` now adds ALL outside-neighbor requirements to the
SAME exact entry ideal. For each selected sink t and real odd gap g,
source t-g outside the selected S must have rank<0; for each selected
source s, sink s+g outside T must have rank>=d. In the threshold0 ideal
these mean t-g LOW and s+g-d HIGH. Together with selected p-d LOW,p HIGH,
we take the exact Apéry downward closure. If LOW y forces any requested
HIGH x to become LOW, the code returns the genuine held difference y-x
and its Apéry witness. If consistent, the numeric residue DAG retains
EVERY completed child generator, then actually replays the odd phase.

For aligned hole blocks with n=d/8, d32,...,2048, all isolation constraints
are consistent, and the numeric rank completion succeeds. The abstract
hard Gray charge is n(log2n+1)/4; the actual periodic fees are exactly
abstract+2 in these tests: d512 gives114, d1024 gives258, d2048 gives578.
Their numeric phase densities are .22265625,.251953125,.2822265625.
Thus rich-child reachability does not automatically force preemption.
The source already holds every even-child generator, so executing that
actual child prefix is inert; these are genuinely reachable odd-phase
entries, with no free acquisition discrepancy.

At the SAME source/output the unweighted spatialB drops at d128/256/
512/1024/2048 are .003757/.001777/.000863/.000428/.000213, while F_(d+1)
drops .04428/.02563/.01494/.008929/.005574. The growing logarithmic hard
fee therefore comes with extremely small raw spatial/spacing losses.
An all-parameter version, being developed with the entropy agent, must
be reconciled with WP1 before that tentative local fee bridge is used.
These finite values DO NOT alone establish an asymptotic counterexample
or a final Shellsort lower. They direct the positive task toward one
cross-phase rank-order fund: this isolated hard source only buys one
O(Nlogq) phase, and does not demonstrate log² total on one whole input.

The fixed-word random-COLOR local-cover theorem pays a complete biclique
linearly in WORD expectation, so the deterministic Gray hard family does
not refute a random-word geometric estimate. However registered519
already gives a stronger global random-WORD TOTAL NlogN mean result.
A new expectation estimate alone is not the final objective: it must
supply common risk control, deterministic fixed-word extraction, or a
wholeword dual that advances the main all-input complexity question.
