# Selected full-spread digits with uniform codegree of ACTUAL helpers

2026-10-19. Constructive support milestone. It preserves the fully paid
DA completion and the original-middle-population law, and removes the
carry codegree of the exact-power helper grid. It does NOT prove the
mixed ordinary phase fee or reduce the actual scan count.

Use B a power of two comparable to L=logR, K=B^t rounded down near
R/L^4, and m=ceil(CR/K). Then m=L^O(1), P=#Pratt_<m=O(log^2L),
t=O(L/logL), and M=tP=O(LlogL). Let H be the finite set of smooth
multipliers h<m. At level j choose a_j=B^j c_j in [1,K), c_j odd,
and set g_j=K+a_j as in the full-spread basis note.

Process levels in ascending j. Stop the selective portion a fixed
number s=8 of levels before t (if t<8, the entire phase is a bounded
number of independent exact kernels). The last at most8 levels will
be acquired normally and paid O(Nlog^2L) each. They are not inserted
into the graph of early helper traffic.

At every early stage choose c_j to exclude every mixed signed relation
of at most FOUR terms from the actual support

    {h*g_i:h in H, i<=j},

after identical opposite signed terms have been cancelled. Relations
entirely within one core g_i are allowed. Each formal relation involving
the new core has the form

    A*(K+a_j)+C_old=0.

If it is genuinely mixed and has at most4 terms, A cannot be zero:
two new terms can sum to zero only by identical cancellation; three
new terms with zero total leave one nonzero old term; four new terms
are not mixed. Thus each formal mixed relation forbids at most ONE
integer a_j. The number of formal signed relations of length at most4
is at most C(M+P)^4=O(L^4log^4L).

The admissible odd coefficients number exactly K/(2B^j). For every
j<=t-8 this is at least B^8/2, exceeding the forbidden count for all
sufficiently large R. Hence the lexicographically first admissible
offset exists and is an explicit input-independent deterministic choice.
Changing the fixed terminal cutoff handles the finitely many small R.

The ACTUALLY executed early helper support therefore has no mixed
four-term relation, although its within-core smooth relations remain.
This implies a uniform physical codegree bound. Indeed a common
neighbor of two sites at difference D gives a signed representation

    D=epsilon_1*h_1*g_i+epsilon_2*h_2*g_j.

Comparing two genuinely different representations gives a four-term
relation. If one representation is cross-core, no second distinct
representation can exist unless identical terms cancel. Otherwise
all representations lie in ONE fixed core. In that core, divide by
g_i and apply the same uniform two-variable S-unit equation bound
already used by the project's smooth-support pool. Its rank is
uniform (including the arbitrary D scaling), so its solution count
is an absolute constant. Hence ALL early actual helper gaps together
have codegree bounded by one absolute constant, independent of N,
K,t,d and P.

A fixed finite family of already paid anchor cores, for example
K-1,K,K+1, may optionally be included as background. Their union has
uniform S-unit codegree because it adds only a fixed number of group
generators. Permit arbitrary relations entirely within that background
and exclude new mixed relations as above. The same argument still
works. Alternatively exclude all paid-prefix support from the early
traffic graph entirely.

All chosen a_j retain unit B-adic digits, so the exact triangular
residue bijection and conductor bound <=2K(B-1)t remain true after
the final at most8 ordinary digits are acquired. The exact-sort
endpoint also retains the original-middle depletion bound

    stages(pair of span delta)<=1+floor((delta-1)/(B-1)).

The early actual history now has a genuine uniform-codegree support;
therefore the existing forbidden-poset argument gives one O(N) pool
for every all-global-unit-only prefix on that support. Mixed nonunit
recourse is still unpaid. No independent uniform-image probability,
per-pass fresh pool, or bare-anchor dissociation is substituted for
that missing mixed-history fee. The helper scans still number tP and
remain at the prior TOTAL baseline.

## One globally selected unpaid support at a lower-order paid bill

There is an all-N strengthening. Put L0=log(2+N). The honest DA
baseline has O(L0^2) formal helper passes in the whole word. At a
phase with L=logR and B comparable to L, reserve

    s(L)=ceil(C log(2+L0)/log B)

terminal digit kernels as paid, instead of reserving the fixed8. If
s(L)>=t, simply pay the whole phase. Select every earlier digit
against ALL previously chosen unpaid helpers, including earlier
phases. At all times the total old support is O(L0^2), so at most
O(L0^8) formal mixed four-term equations need exclusion. Taking C
large enough gives B^s>=L0^C choices and the same greedy proof works.
Relations entirely within one new core remain allowed, while every
mixed relation among unpaid cores is excluded globally.

Hence the entire UNPAID actual support over all phases has one absolute
codegree bound, even though its gaps are on different scales. No paid
prefix/terminal kernels are inserted into that graph.

The reserved terminal bill is genuinely lower-order. Each exact kernel
costs O(Nlog^2L); at most s(L) are reserved in the phase. Thus its paid
bill is at most

    O(N log(2+L0) log(2+L)).

The paid DA scale decrease has logarithmic step at least c logL.
Summing gives a total reserved bill

    O(N L0 log(2+L0)),

including ALL scans of the reserved kernels. The bounded terminal
region contributes only a smaller term. In particular this is
o(NL0^2/logL0). All other actual scans retain their original baseline
cost, so this does not assert a TOTAL improvement.

As a conditional calibration, if all unpaid successes happened to be
global-unit, the graph pool could be reset once after each paid
complete pass. There are O(L0logL0) paid formal passes, so those unpaid
unit portions would have the same O(NL0logL0) price. This statement
does NOT delete unpaid nonunits from a mixed history: their recourse
remains the essential unpaid obligation.

## Exact whole-word remainder after digital origin entropy

Combine this selected-support construction with the actual origin
entropy proofs in scratch-root-oct19-digital-origin-entropy.md and
scratch-joint-history-oct19b-population-entropy.md. All
spans below refer to ORIGINAL numeric rank differences of exchanged
keys, independent of their current sites. In each sufficiently large
phase L=log R, take D_L=max(2,floor(exp(c L/log^2(2+L)))), clipped to
N, with a fixed small positive c. Define V_L to count precisely the successful
exchanges satisfying ALL of:

* the stage is one of the globally selected UNPAID early stages;
* its multiplier is an FM interior h<m/3, hence its actual pass is
  matching even though earlier boundary passes remain in the history;
* the exchanged original ranks have span delta>D_L/2.

Set V_large_matching=sum_L V_L. The following is a deterministic
accounting identity up to the explicitly bounded paid terms; it does
not replace the actual history by a restricted sorter. Reserved
terminal stages and optional fixed anchor acquisitions are paid whole.
Every other helper is either a top boundary or an interior. ALL top
boundary exchanges, including large spans, cost O(NL) per phase by
FM and the persistent actual footrule bound. The stronger actual
population entropy PE1--6 pays the remaining interiors of span
delta<=D_L/2 by O(NL) per phase. Its general thin price is

    C N P_m log(2D_L), valid for EVERY D_L,

which is O(NL) at this D_L. This uses concavity of the actual
balanced child-residue populations, and no overfull-group reset or
occupancy premise. The fixed small-L region is paid whole. This
supersedes both the earlier B_L/2 cutoff and the intervening
polynomial-logarithmic cutoff from OE8--10.

The DA logarithmic scale decreases by at least c log(2+L) outside its
fixed terminal region. Consequently the complete actual fixed word
obeys

    W_whole <= C N L0^2/log(2+L0) + V_large_matching.

Indeed the global boundary and thin-interior sums are both
O(N L0^2/log(2+L0)); and all reserved whole kernels
and fixed anchor kernels contribute O(N L0 log(2+L0)). Small scales
are absorbed into the same absolute constant. The word is still the
complete DA sorting word, with its exact endpoints and conductor.

The remainder uses ONE globally uniform-codegree physical support,
consists entirely of actual matching successes, and has its thin
numeric spans removed. This is a precise remaining obligation. It
does NOT yet bound that obligation by the displayed paid term. In
particular it is not an improved worst-MOVES theorem. All unpaid
interior scans are still executed, giving O(NL0^2) scans, so even a
future matching-move payment alone will not establish improved TOTAL.

The stronger selection in
scratch-joint-acquisition-oct19b-finite-helper-product-density.md
may replace the length-four version here. It reserves enough terminal
digits to exclude mixed relations up to one growing global ell, at
the additional paid O(N L0^2/log^2(2+L0)). Hence exactly the same
displayed remainder bound holds while its unpaid support also has
the proved small-set product density from that note.

For the hard-cap all-matching variant of
scratch-joint-acquisition-oct19b-hard-cap-matching-background.md,
the pair-recourse theorem in
scratch-joint-acquisition-oct19b-pratt-pair-geometric-recourse.md
first improves the actual thin fee by loglog m; its subsequent stronger
PG4--5 band-origin entropy improves it to C N log m log D. Thus in
that variant one can instead take

    D_L=max(2,floor(exp(c L/log(2+L)))),

clipped to N, in the SAME whole-word remainder bound. PG10 pays its
thin moves by O(NL); all boundary moves are zero. The remainder then
starts beyond this still wider deterministic numeric-span cutoff.
This is an improvement of the exactly localized remainder, not a
bound on its large-span complement or on the unchanged scan bill.

## Global thin-span ledger across all DA phases

The PE/PG phase estimate is uniform in the numerical cutoff D:

    W_phase(delta<=D/2)<=C N log(2m_phase) log(2D).  (G1)

This remains a bound on the SAME actual complete word; D is only an
analysis partition parameter and no phase is rerun. In the DA schedule
the next logarithmic scale drops by at least c log(2+L), while
log(2m_phase)=O(log(2+L)). Summing the latter over all phases gives

    sum_phase log(2m_phase)=O(L0),  L0=log(2+N).  (G2)

Therefore the complete hard-cap all-matching DA word obeys

    W_whole(delta<=D/2)<=C N L0 log(2D).             (G3)

Choose one global analysis cutoff

    D_global=exp(c L0/log(2+L0)),

clipped at N. Then every actual exchange whose original numeric span
is at most D_global/2 costs O(N L0^2/log(2+L0)) across the WHOLE
word. The remaining exchanges all have span above this single global
threshold and are exactly the large-span matching remainder. This
global ledger is sharper than separately selecting D_L per phase: it
does not reissue the rank-block bank at each phase and uses the actual
phase sum (G2). It still leaves the large-span complement and all
scans as live obligations.
