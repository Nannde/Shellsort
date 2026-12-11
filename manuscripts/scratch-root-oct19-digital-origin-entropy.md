# A shared original-origin entropy in the actual ascending digital phase

Latest continuation: the stronger ACTUAL population proof in
scratch-joint-history-oct19b-population-entropy.md PE1--6 supersedes
the overfull-reset price below: it gives sum k logmin(k,B)<=2DlogD
for EVERY D, with no reset. The subsequent matching-kernel origin-band
theorem PG8--10 in scratch-joint-acquisition-oct19b-pratt-pair-geometric-
recourse.md further improves actual phase I--I service to
C log(2m) Dlog(2D), including all external keys. In the hard-cap DA
variant this pays spans through exp(c logR/loglogR) at phase cost
O(NlogR). OE remains valid as an independent symbolic-origin proof;
do not treat its older narrower cutoff as the current best one.

2026-10-19 root, with the actual boundary accounting independently
identified by joint_acquisition_oct19b. This is a proved thin-span
fee on ONE whole actual phase, not an improved final worst-case order.
It requires no general theorem about arbitrary comparator networks.

Fix B>=2, K=B^t, and g_j=K+B^j c_j for j=0,...,t-1, where
1<=B^j c_j<K and gcd(c_j,B)=1. Each stage is any fixed word of
multiples of g_j ending with its complete insertion pass. Its exact
output is Q_(g_j), regardless of its internal helper history.
All later-stage gaps preserve physical residues modulo B^(j+1).

## OE1. The projected network and permanent separation of output slots

Fix an ORIGINAL contiguous numeric interval I with D<=B keys. Replace
all its labels by one common color, keeping every external label.
The coarse history, and hence all I-occupied sites at every complete
stage boundary, are independent of the ordering of the labels in I.
In a g_j-runner, the k keys of I end in k CONSECUTIVE normalized
runner positions. This follows from the actual exact Q_(g_j) endpoint,
including all external keys. Since k<=B and g_j/B^j is a unit modulo B,
those k output slots have DISTINCT residues modulo B^(j+1).

Thus at the stage boundaries the projected I-network consists of
sorting groups of actual I-slots and deterministic coarse routing.
This assertion concerns complete endpoints, not individual helpers.

## OE2. Symbolic origin supports, without an independent image prior

Attach a singleton original I-slot support to every initial I-slot.
When one group of k slots is sorted, give each output slot the UNION
of its input supports. These are symbolic overapproximations; no claim
that every routing or every union member is realizable is necessary.

Inductively, within EACH current frozen residue class modulo B^j,
the symbolic supports of all occupied I-slots are pairwise disjoint.
Initially j=0 and all supports are distinct singletons. At stage j,
each runner lies within one B^j-class, so its input supports are
disjoint. Different runners in that class have disjoint support unions.
The k outputs of any one runner lie in different finer classes by OE1.
This proves the induction at modulus B^(j+1). It is not an assumption
that individual helper exchanges freeze finer residues.

Set Phi=sum_(I-slots w) log |support(w)|. Deterministic routing leaves
Phi unchanged. For a group with disjoint input support sizes a_1,...,a_k,
S=sum a_i, its exact symbolic change is

    Delta Phi = k log S - sum_i log a_i >= k log k.       OE3

The inequality is AM--GM. Always 0<=Phi<=D log D. Consequently

    sum_(ALL phase runner groups) k log k <= D log D,
    sum_(groups with k>=2) k <= D log D / log 2.          OE4

This is a shared entropy over the actual whole phase. Neither the
number of stages nor separately maximized intermediate permutations
occurs on the right. It strengthens pair-population's quadratic price.
The endpoint separation, not the unproved general origin-overlap
conjecture for arbitrary sorter networks, is the proof mechanism.

## OE5. Literal matching helpers and ALL nonmatching boundaries paid

Implement each stage by the FM truncated Pratt word h*g_j, h<m,
in descending order, where m>=2 is fixed and P_m=O(log^2(2m)).
Every interior h<m/3 has true completed 2h and 3h parents and is
matching. In one actual g_j-runner with k I-keys, such a pass makes
at most k/2 I--I exchanges. For k=0,1 that count is zero. OE4 gives

    W_(I--I, interior, whole phase)
        <= P_m D log D / (2 log 2).                     OE5

The actual top boundary passes h>=m/3 may be nonmatching. KEEP
every such pass and all of its effects. If the phase entry footrule
F0<=NR, the convex-displacement invariant keeps F<=F0 throughout.
FM's direct bound W_(h*g_j)<=2F0/(h*g_j), with Q_m=O(log(2m))
boundary multipliers, pays ALL their moves, of every numeric span:

    W_boundary <= 6t F0 Q_m/(Km).                      OE6

For m>=R/K this is O(N t log(2m)). This separate real bill removes
the nonmatching issue without any selected-subbill localization.
One must NOT use the whole-cost IK/CB bridge to transfer OE5 alone.

## OE7. Random-shift analysis only, of one fixed actual word

Partition numeric ranks into consecutive blocks of size B, using a
uniform shift in {0,...,B-1}, truncated at 0,N. For any original pair
of span delta<=B/2 its chance of lying in the same block is at least
1/2. This randomness changes no algorithmic gap and no actual history.
For every partition OE5 summed over its blocks is at most
P_m N log B/(2 log 2). Averaging therefore gives

    W_(delta<=B/2, interior) <= P_m N log B/log 2,
    W_(delta<=B/2, all) <= P_m N log B/log 2
                              +6t F0 Q_m/(Km).         OE7

The boundary bill in OE6 may instead be retained globally without
charging it again to every selected span class. With L=log R,
B comparable to L, R/K a fixed power of L, the actual WHOLE phase
boundary cost is O(NL), and the thin interior fee is O(N log^3 L).
All larger-span interior exchanges and the t P_m scan bill remain
unpaid at the desired improved order. This is not a final asymptotic
Shellsort bound, an all-input derandomization, or a Lean-verified result.

Fresh scratch_root_oct19_digital_origin_entropy_check.py completed80
literal actual phases,6,495 nontrivial projected runner groups,53,259
boundary moves and9,242 interior moves. It verifies actual exact
endpoints, all symbolic support disjointness inductions, consecutive
output slots, entropy inequalities, matching interiors, and the SAME
global boundary bill. No frozen verifier was run. The proof above is
the all-size argument; these checks do not establish any final order.

The combinatorial argument itself needs only k<=B in EVERY actual
runner group for the chosen I, not D<=B. Thus OE3--5 also hold for a
larger I if that stronger actual occupancy premise is proved. A mere
first-moment displacement cap does not imply this premise for large I.

## OE8. A paid reset defect extends the bound to larger numeric intervals

For an arbitrary contiguous I of size D, the coarse runner groups and
consecutive endpoint slots still exist. Call a group overfull when k>B,
and put T_I=sum_overfull_groups k over the SAME actual whole phase.
At an overfull group replace all its output symbolic supports by fresh
distinct singleton symbols. This is analysis bookkeeping, not an actual
reset, key deletion, or algorithmic operation. The supports then again
satisfy the disjointness induction in OE2. At most D+T_I symbols are
ever introduced. Each overfull reset drops Phi by at most
k log(D+T_I); its actual interior service is at most P_m k/2.
Every other nontrivial group still has the OE3 entropy increment.
Consequently, with an absolute constant C,

    W_(I--I, interior)
       <= C P_m (D+T_I) log(2+D+T_I).                  OE8

T_I is actual coarse I-occupancy, not a maximum over independent
runner histories. It can be bounded without a new probability law.
The middle-rank depletion proof applies when two original I-keys
merely SHARE a stage runner, whether or not they exchange. Thus each
pair of numeric span delta shares a runner in at most
1+floor((delta-1)/(B-1)) stages. Double counting gives

    sum_groups binom(k,2)
       <= sum_(delta=1)^(D-1) (D-delta)
                              [1+floor((delta-1)/(B-1))].

For k>B, k<=2 binom(k,2)/B. Hence

    T_I <= C[D^2/B+D^3/B^2].                           OE9

Also T_I<=Dt, since a key is in one group per stage. Using the latter
only inside the logarithm, partitioning ranks into blocks of width D
and averaging their shifts as in OE7 proves the actual estimate

    W_(numeric span<=D/2, interior)
      <= C N P_m [1+D/B+(D/B)^2] log(2+D(t+1)).         OE10

The same global boundary bill OE6 remains separate. For B~L,
t=O(L/log L), P_m=O(log^2 L), choose
D=floor(c L^(3/2)/(log(2+L))^(3/2)), enlarged to at least B when
needed in the bounded regime. Then OE10 is O(NL) per actual phase.
This extends the genuinely paid numeric-span cutoff beyond B by a
growing factor. Larger-span interior matching traffic and scans are
still unresolved; neither the reset interface nor this cutoff is a
final wholeword improvement. No external-input distribution is used.
