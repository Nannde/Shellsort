# Actual frozen-residue population entropy, with no occupancy reset

2026-10-19. Constructive continuation of the actual ascending digital
phase in `scratch-root-oct19-digital-origin-entropy.md`. This replaces
the overfull-group reset bill there by a stronger direct entropy. It
does not claim that the remaining large-span traffic has been paid.

## PE1. The literal phase and its actual interval populations

Fix integers B>=2, t>=1, K=B^t. Let

    g_j=K+B^j c_j, 0<=j<t,
    1<=B^j c_j<K, gcd(c_j,B)=1.

At stage j execute any input-independent legal word of multiples of
g_j whose exact endpoint is the complete insertion sort Q_(g_j).
The FM truncated Pratt kernel is one such actual implementation.
Every later stage preserves every physical residue modulo B^(j+1).

Fix ONE original contiguous numeric interval I of D keys. At the
start of stage j an old residue class c modulo B^j contains D_c keys
of I. Partition those keys by their actual g_j-runners, with group
sizes k_r. A runner's I-output slots at the exact stage endpoint are
consecutive normalized runner positions. Since g_j/B^j is a unit
modulo B, those slots visit the B child residues modulo B^(j+1)
cyclically. Its child-count vector n_r=(n_(r,0),...,n_(r,B-1)) is
therefore balanced: every count is floor(k_r/B) or ceil(k_r/B).

This is actual coarse history, including all external keys and all
actual helpers. It does not assert permanent separation at individual
helper endpoints, and it never replaces original ranks by local ranks.

## PE2. Concavity gives one shared all-group entropy

Put p_r=n_r/k_r for a nonempty group, and let H be Shannon entropy
with natural logarithms. The actual child distribution of the whole
old class is the weighted mixture

    p_c=sum_r (k_r/D_c) p_r.

Entropy concavity gives the exact stage inequality

    D_c H(p_c)>=sum_r k_r H(p_r).                 PE1

For k_r<=B, H(p_r)=log k_r. For k_r>B its maximum atom is at most
2/(B+1): writing k_r=aB+b proves that the maximum ratio
ceil(k_r/B)/k_r occurs at k_r=B+1. Hence

    H(p_r)>=log((B+1)/2)>=(1/2)log B.

Consequently, for all groups,

    H(p_r)>=(1/2)log min(k_r,B).                  PE2

The left side of PE1 telescopes over the ACTUAL whole phase. Indeed
the old-class populations at stage j are the child populations at
the preceding endpoint, and all intervening/later gaps preserve those
already frozen classes. Initially there is one mod1 class containing
D keys; at the end the entropy of the populations among modK classes
is at most log D. Therefore

    sum_(ALL phase groups) k_r H(p_r)<=D log D,
    sum_groups k_r log min(k_r,B)<=2D log D,
    sum_(groups k_r>=2) k_r <=(2/log2)D log D.    PE3

These bounds hold for EVERY D, including D>B and D much larger than
B^2. No symbolic origin supports, fresh symbols, reset mass, pair
depletion, independently optimized histories or occupancy assumption
are needed. The actual class populations are the state variable.

## PE3. Actual matching interior and honest nonmatching boundary

Use the actual FM truncated Pratt implementation with multipliers
h<m and P_m=O(log^2(2m)) passes per stage. Its h<m/3 interior passes
have their true completed 2h and 3h parents and are matching.
Within one coarse g_j-runner having k_r I-keys, an interior matching
pass makes at most k_r/2 I--I exchanges, and makes none when k_r<2.
All its helpers preserve that coarse runner and its actual population.
Thus PE3 yields

    W_(I--I, matching interior, whole phase)
       <=(P_m/log2)D log D.                      PE4

Retain all nonmatching boundary passes. With actual phase-entry
footrule F0<=NR, and Q_m=O(log(2m)) boundary multipliers, the live FM
bound pays their WHOLE original numeric-span bill separately:

    W_boundary<=6t F0 Q_m/(Km).                  PE5

In particular m>=R/K gives O(N t log(2m)). This includes boundary
changes of the I-sites; they are part of the literal history used in
PE1--4. No whole-cost bridge is applied to a selected interior bill.

For an analysis-only uniformly shifted partition of original ranks
into blocks of size D, any original pair of numeric span delta<=D/2
lies in one block with probability at least1/2. Sum PE4 over those
actual intervals and average, changing no gap and no actual state:

    W_(delta<=D/2, matching interior, whole phase)
       <=C N P_m log(2D), for EVERY D>=2.         PE6

The one boundary bill PE5 remains outside this selected-span bound.

## PE4. A much wider genuinely paid span cutoff

In the root phase regime L=log R, B comparable to L, R/K a fixed
power of L, one has P_m=O(log^2(2L)), t=O(L/log(2L)), and PE5=O(NL).
Choose, with a sufficiently small fixed absolute c>0,

    D=max(2, floor(exp(c L/log^2(2L)))),

clipped to N where appropriate. PE6 is O(NL). Thus the actual
matching-interior span cutoff paid at the same whole-phase price
is superpolylogarithmic in R. This strictly improves the earlier
overfull-reset cutoff; the old reset inequalities remain valid but
are unnecessary for this conclusion.

The large-span interior traffic and the actual scan count are still
separate obligations. PE6 is a whole-phase shared actual-history
payment, not a complete growing-N worst-case Shellsort bound.

## Fresh literal check

`scratch_joint_history_oct19b_population_entropy_check.py` executed
100 new literal actual phases, 3,598 original numeric intervals,
330,969 nontrivial runner groups and 73,114 overfull groups. It checks
exact Q_g endpoints including all helpers, actual old-class population
conservation, balanced child counts, Shannon concavity at every old
class, the telescoped population bound, and actual matching-interior
service. It completed with exit code0. No frozen verifier was run,
and these finite checks are not the proof of PE1--6.
