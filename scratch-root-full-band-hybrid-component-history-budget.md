# A same-input full-band hybrid budget, with a reachable linear bad-mass boundary

2026-10-14. Root alone. All-size full-history conditional bound combining
387's literal insertion reduction,405's fixed-component local-cover
budget and194's harmonic bound. Not Lean-verified. No general O(NlogN)
bound or deterministic all-input word is claimed.

## A measurable classification at each ACTUAL dyadic entry

Use387's full-support word law: gaps1,...,N−1, arranged in descending
dyadic bands [m,min(2m−1,N−1)], m a power of2, with independently
uniform permutations inside each band. The entire word is sampled
before the fixed input. At an actual entry, all gaps>=2m were completed;
the retained span barrier makes the whole band an EXACT properly
colored fixed-role min/max process on its initially inverted edges.
Long insertion chains are included by387's proved reduction, not
assumed to have at most two keys.

Let E_m be that current band-entry graph, L_m its source vertices
and R_m its sink vertices. They are disjoint. Fix its nontrivial
entry components C for the duration of this band. Call C GOOD if
every numeric source>sinking-key cross pair within C is already
an edge of E_m. Otherwise call it BAD. This is405's local cover
condition applied to actual physical source/sink roles, which need
not be contiguous left and right halves.

For good C use its joint local Phi_C with actual local rank indices.
For bad C use the valid conditional harmonic budget

    H_C=min(sum_(u in C sources)h_(deg_E(u)),
            sum_(v in C sinks)h_(deg_E(v))).

All degrees are at most m. Define the entry certificate

    F_m(x)=sum_(good C)Phi_C(x)+sum_(bad C)H_C(x).

Its groups and values are determined by this ONE actual entry state.
The groups do not choose new inputs and share the same global color
word. Taking a component's inherited uniform relative color order
is valid for expectation, without asserting component independence.

405 supplies the good bound,194 the bad bound. Hence conditional on
the ENTIRE actual prior history,

    E_WORD[W_band | entry history] <= F_m(x_entry).

Let A_m^g and A_m^b count the good and bad active endpoints, and
B_m=A_m^b. Then

    F_m <= A_m^g + (h_m/2) B_m.

The first term uses the complete rectangular local ceiling, and
min(number sources,number sinks)<=|C|/2 gives the second. No current
component splitting is repriced during the band. Empty graphs have
zero certificate.

## Full-word same-history bound and the new quantitative gate

For K=floor(log2(N−1)) and the original fixed input x, let X_m be
the RANDOM actual entry resulting from its sampled preceding bands.
Conditional expectation and real accumulated cost give

    E_WORD W_Q(x) <= sum_(m=2^k,k=0..K) E F_m(X_m)
      <= N(K+1)+(1/2) sum_m h_m E B_m(X_m).

This is a single original input through a single actual history, not
a sum of independently maximized entry states. It does not improve
387's unconditional O(Nlog²N) until the bad component term is bounded.
It does identify a sufficient history-sensitive gate for removing
the extra logarithm:

    sup_(fixed initial x) sum_m h_m E_WORD B_m(X_m) = O(NlogN).

That gate is UNPROVED. It is sufficient, not asserted necessary:
194's harmonic budget may overprice a bad component's true mean,
and signed internal cancellation from405 might prove a better result
without making B_m small. The sharper sum E F_m can also be used
instead of this endpoint relaxation.

A proof would yield O(NlogN) random-WORD expected MOVES for every
fixed input in this full-support architecture. It still would NOT
choose one word with that worst-case cost on all inputs;386's risk
obstruction remains. It would also NOT solve the secondary uniform-
INPUT expected TOTAL target: full support alone forces at least
sum_(g=1)^(N−1)(N−g)=N(N−1)/2 comparisons on every input.

## Completed long orders do not force small bad mass

The following family is a real reachable entry, not an arbitrary
graph incompatible with its older passes. Use406's H20 numerical
input t=(t_L|t_R) on ranks0,...,39. Its initially available inverse
graph has ONE bad component with37 active endpoints; the other
three participants are isolated. All421 length<=2 color prefixes
still have at least6 bad endpoints (minimum6 occurs at prefix10,4).
These finite facts are independently checked in the new audit.

Fix k>=1, set m=20k and N=4m. For block b=0,...,k−1 put

    x_(20b+i)=40b+t_L[i],
    x_(m+20b+j)=40b+t_R[j],    0<=i,j<20.

Fill the remaining positions [2m,N) with increasing ranks2m,...,N−1.
All initial inverse pairs have physical span<2m: participants lie
in [0,2m), and the high tail is numerically ordered after them.
Therefore EVERY older gap>=2m pass is actually move-inert in ANY
order. The source reaches band m after the full older support with
unchanged numerical values and with all those old orders truly held.
They still pay their scanning comparisons.

Within this band, any inverse edge is between matching rank block b
on the two participant sides. An earlier left block has lower ranks
than a later right block; a later left block versus an earlier right
block has physical gap<m and is not a band edge. Matching blocks
use colors d=0,...,19, comparing Li,R_(i+d) exactly as the base input.
All d>=20 are inert. Filler chains cannot create additional success:
for g=m+d a successful right participant's predecessor must be in its
same block; a predecessor in an earlier rank block is smaller and
ordered. Subsequent chain keys are higher ascending tail values.
More generally387's
span barrier supplies the matching identity at every prefix.

The k base copies therefore run with the SAME restricted color order,
not independent orders. Their available inversion components are
disjoint. Numeric ranks outside each component do not enter local
cover decisions, so initially

    B_m(x)=37k=(37/80)N.

After ANY at-most-two band passes, each copy still has at least6 bad
endpoints, so B_m>=6k=(3/40)N. Inert band colors merely leave the
state unchanged; repeated active colors are inert after completion.
Thus real long-span retained orders and even an arbitrary one/two
pass prefix do not imply o(N) bad mass at entry or immediately after.

## Dyadic adaptation with the same base witness

For a dyadic m>=32 take k=floor(m/20)>=1. Use the same k ordered
rank blocks at left coordinates0,...,20k−1 and right coordinates
m,...,m+20k−1; let a=20k. Keep participant ranks0,...,2a−1. Fill ALL
unoccupied positions, including [a,m), with higher ranks2a,...,N−1
in increasing physical order, N=4m.

Every filler gate in the band is ordered: a filler preceding a right
participant lies at position>=a, and its physical gap to that
participant is at most m−1. All other possible filler interactions
are high values versus a participant on the left or higher ascending
fillers on the right. Thus the SAME k base copies are the only band
successes, and all older gaps>=2m are initially sorted/move-inert.
The maximal possible inversion span between middle fillers and right
participants is m−1, so the older span condition remains valid.

Initially B_m=37 floor(m/20)=Theta(N) along every growing dyadic m,
and any length<=2 prefix leaves B_m>=6 floor(m/20)=Theta(N).
This adapts the family to an actual lower band of the full-support
word. It does not prove a large bad mass at MANY scales on the same
input: smaller-band entries are changed by real preceding work.
No Omega(Nlog²N) move lower or failure of the weighted history gate
follows by summing these independently parameterized witnesses.

The actual degree-based certificate in this family is much smaller
than the endpoint relaxation. Each copy has degree at most20, and
the exact base harmonic price is55559641/1361360. Thus F_m equals
floor(m/20) times that fixed rational, only O(N), even though h_m B_m
is Theta(Nlogm). The family rigorously exhibits a logarithmic loss
from replacing its real degrees by the band width. It is another
reason the weighted-endpoint gate is only sufficient and need not
be the most faithful analytic route.

## Independent verification and remaining research

The verifier uses direct ordinary insertion on full arrays, direct
entry graphs/source/sink roles, local Phi and degree-harmonic sums.
It checks complete bounded band laws under the actual span condition
and complete small full-word laws, keeping their actual entries.
The replicated source is replayed through genuinely completed older
passes and its shared band prefixes. Dyadic and non-dyadic embeddings
are checked separately. No old kernel, optimizer or frozen verifier
is imported.

Completed audit:6571 complete long-span entry states and33124 band
orders;4248 all-good states and2323 states with bad mass;5912 complete
small full-word inputs over6577 actual-history recursion states.
The base421 short prefixes have minimum6 bad endpoints. Six reachable
replicated families execute728 genuinely older move-inert passes,
paying60172 key comparisons, and926 same-word shared-copy prefixes.
All checks passed. All-size transfer and reachability follow from
the fixed-role reduction and explicit rank-block construction above.

The theorem reconnects405 to ALL-input full insertion history; its
remaining weighted bad mass or sharper signed internal transport is
explicit. Main matching bounds and secondary average TOTAL NlogN
remain OPEN/ACTIVE. No comparison overhead or all-input word choice
is discarded from the final objective.
