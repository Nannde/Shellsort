# An unweighted move lower from actual token-trace collision control

2026-10-28. A new sufficient interface for CT's diagonal lower. The
combinatorial implication is proved; the required universal collision
bound is NOT proved. Finite actual-history checks are explicitly separate.
The unrestricted main objective stays active and unresolved.

## TC1. Record actual token moves, not raw key-span energy

Take one genuine CT band on period R=2^m, with its ordered L gaps
g_1,...,g_L. Each pass is an actual matching. Label the R incoming key
orbits by their initial physical residue. For each token record a vector
in{-1,0,1}^L: +1 when it moves right by g_j, -1 when left,0 if unmoved.
One token participates at most once per pass because the swaps form a
matching. Let wt(t) be the number of nonzero coordinates in its trace.
If the band's actual periodic move fee is b, then exactly

    sum_(incoming tokens) wt(trace)=2b.              (TC1)

Period-wrap translations are retained in the signed travel. If a token
starts at i and has total signed travel d=sum_j trace_j*g_j, then it
ends at residue i+d modR and its final displacement is its initial
displacement minus d. The audit checks both identities. This does not
identify different traces that happen to have the same total travel.

Let f be the maximum number of incoming key orbits sharing ONE complete
trace. This is a property of the SAME actual band history, not the number
of theoretically possible outputs or independently selected residues.

## TC2. A finite exact bound, with no asymptotic constants

The number of length-L signed traces of weight at most t is

    V_L(t)=sum_(j=0)^min(t,L) binom(L,j)2^j.

At most f V_L(t) incoming tokens can use these traces. Every other token
has weight at least t+1. Thus for every integer0<=t<=L,

    b >= (t+1)/2 * max{0,R-f V_L(t)}.               (TC2)

This bound measures SUCCESSFUL MOVES directly, without a key-span factor
or repeated scale charges. It remains valid if one uses an upper bound
for f. It is a sufficient counting estimate, not an exact minimization
over traces realizable by the physical word.

## TC3. One explicit uniform collision statement would close this candidate lower

Consider the following candidate assertion on the REAL CT orbit from0:

    f_(m,k) <= max{2,2^(m-k)}, 1<=k<=m.             (TC3)

TC3 IS UNPROVED. It cannot be inferred from the affine source being a
bijection: different tokens may have equal motion traces. In particular
at the FIRST layer exactly half the tokens in the tested nontrivial
periods have the empty trace. Any proof must use the preceding actual
state and how its distinguishable trajectories build up across layers.

Here is a complete implication TC3=>the required diagonal move lower.
The fixed band has L<=3(m+3), hence L<=6m for m>=3. For z=1/128,
coefficient positivity gives

    V_L(t)<=z^(-t)(1+2z)^L=2^(7t)(65/64)^L.

The exact rational inequality(65/64)^24<2 implies, for
t=floor(m/128),

    V_L(t) <=2^(7m/128+m/4)=2^(39m/128)<2^(m/3).    (TC4)

For m>=128 and ceil(m/2)<=k<=m, TC3 gives f<=2^(m/2). Hence
fV_L(t)<=2^(5m/6)<=R/2. TC2 yields

    b_k >=(t+1)R/4 >=Rm/512.

There are at least m/2 such layers; CT's tail is nonnegative. Therefore

    E_(m,m)>=sum_(k=1)^m b_k >=R m²/1024.           (TC5)

If TC3 is established for all sufficiently large m, the already proved
RF finite transfer supplies an actual finite original for every large N
with Omega(Nlog²N) moves for THIS mixed priority family. Its existing
upper would then match. It would still be a result for this candidate,
not an all-word Shellsort lower. No completion is claimed from the
conditional implication alone.

TC3 is stronger than necessary: any proved collision estimate strong
enough to make fV_L(epsilon*m)<=R/2 on a positive fraction of the first
m layers would suffice. The precise displayed constants are not an
optimization objective.

## TC4. Exact finite evidence, and limits of the observation

The saved verifier executes all78 bands with1<=m<=12,1<=k<=m, totaling
336961 actual periodic moves. It checks token endpoint/displacement
identities, compares each state/fee with CT, audits2106 exact instances
of TC2 and tests TC3 on each of these78 cases. Every check passes.

At m=k12 there are4096 incoming token orbits and4008 distinct traces;
the largest collision fiber has size2. The band pays23497 moves. Its
exact counting lower TC2 is3946; a loose finite lower is compatible with
the stronger observed fee and does not prove asymptotic sharpness.
At m12,k1 there are only3 traces, including2048 empty traces. That case
illustrates why global trace injectivity would be false.

The collision statistics are FINITE evidence for TC3, not a proof of it.
The audit stores weight histograms, maximum fibers and a digest of the
complete trace-frequency table for each case. The script recomputes the
table from actual matching updates and labels, not from the conjectured
bound. No finite ordinary input is executed here; RF already supplies
the conditional finite transfer for a proved periodic bound.

## TC5. Remaining next action

The new exact interface avoids LE's conversion from weighted energy to
unweighted moves. Its unresolved obligation is actual-history collision
control. The raw source's residue permutation, child phases, and signed
runner charges may provide constraints on equal-trace fibers, but none
has yet been proved sufficient. Do not mark TC5 unconditional, replace
TC3 by its finite checks, or claim the main optimum is solved.
