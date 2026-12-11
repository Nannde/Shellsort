# A finite genuine multiparent table prefix with input-independent viability

2026-10-27. New positive seed-prefix construction. It permits non-common-
coefficient seed tables and genuine multiple modular lift choices. Every
actual parent and the terminal use are paid. It does not yet give an
improved all-input ordinary bill or a final optimality theorem.

## PT1. State and exact allowed transitions

LetH=2^h,B=2^b,C=BH with realH-order and realoldtailC. A state is a table
p_v in{1,...,H-1}, v2(p_v)=v, v=0,...,h-1. There are finitely many tables
(2^(h(h-1)/2)). Row clockq_j=2^j+1, j=b-1,...,0, givesq_previous=2q-1.
The top row may use the UNIT tablep_v=2^v. Its passesqH+p_v are matching:
2parents come from current higher valuation+positiveH,3parents inoldtail.

Given a genuinely completed previous tablep, an allowed childr must obey

    r_(h-1)=H/2;
    2r_v=p_(v+1) moduloH forv<h-1;                         (PT1)
    (3r_v-p_v)modH belongs to{0} union{r_w:w>v}.            (PT2)

PT1 gives exactly two possible lifts at every non-topv. Determine them
top-down; keep only choices satisfyingPT2 after the higher entries have
been fixed. All these are finite exact integer tests independent of data.
For each accepted child executeqH+r_v in descendingv.

## PT2. Real matching parent proof, with no common coefficient assumption

Forv<h-1 write2r_v=p_(v+1)+kH, k in{0,1}. Then

    2(qH+r_v)=(q_previousH+p_(v+1))+(1+k)H.                (PT3)

The earlier-row higher seed is genuinely held. At the top2g=(2q+1)H.
ForPT2 choose its certified higher entryw (or residue0, interpreted as
qH). Write3r_v-p_v-r_w=aH. Because all residues lie in[0,H),a>=-1.
Then

    3(qH+r_v)=(q_previousH+p_v)+(qH+r_w)+(1+a)H.            (PT4)

The second seed is already completed in this row, or is a pureHmultiple.
Every coefficient is nonnegative, including the boundarya=-1. Therefore
every actual pass is matching. The modular tests are certificates of
POSITIVE held-order parents, not abstract free vector operations.

## PT3. Finite viability removes any unproved universal branching claim

Not every arbitrary table has an allowed child. The construction makes
NO assertion that it does. Before data are read, build the finite state
transition graph defined byPT1/PT2, and find a path with exactlyb rows
starting from the unit table. Such a path always exists: the unit table
has an allowed self-loop, witnessed by3r_v-p_v=r_(v+1), top residue0.

One can choose the lexicographically first path maximizing an explicit
numeric diversity objective (for example sum over adjacent rows of the
number of changed residue entries), with fixed tie-breaking. Dynamic
programming by remaining path length guarantees every chosen transition
has a valid completion. The objective and graph use onlyN/H andH, not
actual input values or measured sorting cost. This is a computable fixed
word; no efficient preprocessing bound is asserted. The trivial self-loop
is a fallback, so finite dead-end tables cause no incomplete execution.

The construction is more general than common-coefficient inverse-three
orMR2 branches: e.gH8 unit table(1,2,4) has valid child(5,6,4), which is
not(c,2c,4c)mod8 for any oddc. Thus its apparent modular degrees of freedom
are real actual parent choices, rather than ignored physical-phase aliases.
No independence or asymptotic mixing follows from this example alone.

## PT4. Terminal q2 table supplies actual cheap seeds during general stages

The final collective row isq2 with a genuine held gap2H+p_v at eachv.
DO NOT append an unjustified arbitrary-tableq1 row. Instead run the real
general valuation stages in descendingv. At the start ofstagev, all
higher-valuation distances>=H are truly held, as previous stages completed
their q1 residues. Define

    r_v^*=(3^(-1)p_v modH), f_v=H+r_v^*.

Then2f_v is truly higher-valuation and>=H. Also3r_v^*=p_v+jH withj>=0, so

    3f_v=(2H+p_v)+(1+j)H.                                (PT5)

The oldq2 seed provides its true3parent. Thus a SINGLE complete matching
f_v pass acquires the VS seed for this stage. VS2 supplies all later same-
valuation ordinary parents. Complete everyq1 representativeH+r and then
proceed downward. All old orders persist; final dense-tailH and the
actually paid gap1 cleanup are available exactly as inRS.

This terminal mechanism works forANY completedq2 table; no common odd
coefficient, hypothetical future seed, or fullhigher-order state at the
start of the collective prefix is required. It is the key actual bridge
from the more flexible table graph to the complete all-N sorter.

## PT5. Current costs and verification boundary

The collective prefix hashb actual requests and at mosthb successful
matching passes, plus one actual stage seed perv. Hence its present
safe seed upper isO(Nh(1+b)) forW,C,andscans. Ordinary general passes and
final cleanup retain their explicitRS bills. This does not yet meet the
RS5 sufficientTOTAL gate, and lower moves alone would not remove the
prefix scan bill.

Finite graph probes from the unit table for h=2,...,6 stabilize at
2^(h-1)(h-1)! reachable states (2,8,48,384,3840); early depthfrontiers
begin2,6,24,120,... . These are DIAGNOSTICS ONLY, not a proved all-h
count, entropy rate, spectral estimate, or optimality assertion. The legal
construction needs only its finite graph and the explicit unit self-loop.
The positive next task is a fixed viable path with a jointly paid ordinary
history, or a smaller support using the table transitions' actual structure.

## PT6. Independent complete actual verification

New scratch-agent-oct27-algebra-global-free-parent-table-check.py and
same-prefix audit.json complete46,976 original-input histories: all
permutations throughN8, new random sources throughN512, and actual common
bit-reversal tensor inputs throughN4096. The checker executes the initial
H-prefix, ALL parent-table rows, each direct terminal stage seed, every
ordinaryH+r request, and the final1 cleanup. It checks actual matching
parents before each claimed pass and verifies every final dense-tail
order. Totals:332,740 passes,477,680 parent checks,285,700 dense-tail
checks,95,342 direct seed finishes,2,105,238 moves,6,720,509 comparisons,
4,836,288 scans. Everything completed with exit0.

The implemented path selector is a deterministic32-state beam maximizing
the purely integer change-count objective and explicitly retains the unit
self-loop at EVERY depth. It therefore always emits a complete valid
fixed path, even though it is not the exact full-graph maximizingDP of
PT3. Either selector is legal; neither is claimed to optimize Shellsort's
worst actual move bill. Large tensor probes were limited toN4096 because
this independent check verifies the dense tail by explicitly testing all
physical distances, anO(N^2) verification cost. No finite rate is inferred.

## PT7. Paid larger terminal-q bridge, explicitly nonmatching

If the collective prefix stops early at q=Q>=2, its held seed isQH+p_v.
At the actual later stagev, pick a fixed oddL>=Q and set
r=(L^(-1)p_v modH), f=H+r. Then

    Lf=(QH+p_v)+(L-Q+j)H, j=floor(Lr/H)>=0.              (PT6)

The higher-valuation stages genuinely supply2f. Thus the SINGLE actual
completef pass has its true2f/Lf parents and costs

    W_f<=N(L-1)/4, C_f<=W_f+N-f, scans_f=N-f.             (PT7)

PT7 uses the2sorted/oddL source-sink inversion graph bound, not matching.
It permits omitting the last collective rows and paying an explicit real
nonmatching bridge. Keeping every generalstage and finalcleanup yields a
complete fixed word, with seed count at mosth[log_2(B/Q)+O(1)] and extra
worst moves at mostNh(L-1)/4. ChoosingL the least odd integer>=Q gives
a transparent scan/move tradeoff. The naive independent upper is minimized
at boundedQ, so this alone does not improve RS's completeTOTAL bound.
A useful improvement must share these bridge moves on the SAME history
instead of independently grantingNQ at every valuation. This identifies
the paid nonmatching escape from the matching support barrier.
