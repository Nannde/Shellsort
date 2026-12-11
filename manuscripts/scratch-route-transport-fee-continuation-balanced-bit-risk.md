# Balanced recursive word support and the remaining global risk task

2026-10-17, active unregistered research. This is a change of candidate
word law, not an obtained expected bound or deterministic extraction.

For a full2^J color interval, recursively split colors into even and odd
subsequences. Independently choose which parity is visited first, and
apply the same construction within both children. Every resulting leaf
word is a complete fixed permutation of the original color set, chosen
before the ordinary input is seen. There are2^(2^J-1) choices. A fixed
reflected Gray word is one supported leaf; uniform unrestricted color
permutations are not the law. On a static odd window the relevant color
coordinate is a=(g-1)/2 modulo d/2, retaining its physical gap offset.
All real2g,3g parent entry orders remain valid for every supported leaf,
so support changes do not require free input acquisition.

The restricted support removes the unrestricted lottery's arbitrary
numeric ascending prefixes. This matters because Root's
first-band-word-risk-boundary proves those rare unrestricted prefixes
already defeat the proposed exponential and qth-power constant-baseline
carry risk. It does NOT automatically prove a risk bound for the new
support: deterministic Gray hard inputs and hard words remain present.
In particular a phase with worst intrinsic densityTheta(logq), occurring
at one atom of mass at least exp(-O(q)), also precludes fixed-temperature
exp(O(q)) carry risk with a constant phase baseline. The intended target
must be the ENTIRE paid prefix with a shared baseline, allowing one hard
O(logq) phase without purchasing that baseline at every phase.

A new direct small calculation on the complete diagonal K_(m,m) graph
used the SAME hard numeric input and sampled200 balanced recursive words.
For total active size n=16,32,64,128,256, the observed mean swaps/n were
.508,.478,.480,.498,.539, while the fixed Gray hard price is(log2n+1)/4.
These are calibration only; neither an all-input mean nor a tail bound is
proved. The true random-COLOR complete-cover theorem cannot simply be
imported since its conditional next color is uniform among all remaining
colors, unlike this hierarchy. Exact all128 hierarchical words for
K_(4,4) on input(5,0,4,2|3,7,6,1) give E W/Phi=39/34>1, refuting the
naive claim that the old complete-cover Phi is already a supermartingale
under this new law. No registered verifier was rerun.

A useful positive theorem would give a same-input whole-prefix tail or
risk estimate with polynomially small input-description/rank-cycle
entropy, and then select ONE leaf word before the input. Merely improving
WORD expectation is not a final result: registered519 already proves
sup_INPUT E_WORD TOTAL=O(NlogN) for a different complete Shellsort law.
Nor may different leaves be picked for different ranks, components, or
phases after inspecting the input. The recursive support is considered
only as a possible way to control the common worst-word risk while
retaining the actual small child semigroups of the paid sweep.


## Low support entropy makes the common risk obligation explicit

For the full d-residue static sweep there are at most d-1 independent
binary support coins. Even if several coin assignments compile to the
same word, every supported atom therefore has probability>=2^(-(d-1)).
Fix any noncarry-admissible carry certificate with common ordinary
baseline b. A leaf of true cycle density rho has some carry residual
at least d(rho-b), independent of the choice of certificate. Consequently
for M carry edges,

    sum_e E exp(lambda R_leaf(e))
       >= exp(lambda*d*(rho-b)-(d-1)ln2).

Thus a uniform exp(A d) moment with fixed A forces EVERY supported leaf
rho<=b+(A+ln2)/lambda. The same argument is valid at a q-dependent
lambda. A small support does not turn an arbitrarily bad atom into an
irrelevant rare event; its entropy discount is only O(d), regardless
of how complicated its path is. To select a deterministic word by a
moment criterion at a sublog² baseline, the new support must itself have
controlled worst leaves, or one must use enough additional random bits
while excluding the unrestricted lottery's quadratic-cost ascending atoms.
This is a precise remaining design constraint, not a new no-go against
all balanced laws or the full Shellsort goal.

The independent pure constructor `balanced-window.py` verifies every
sampled word's genuine2g3g parents and c_post<=(q+1)log2q. On one fixed
hard numeric source and50 words/q, q16..512 mean densities were
.515,.710,.907,1.109,1.372,1.616. The global agent independently has the
same law in `random-trie-window.py`; use that canonical API going forward
rather than treating the two implementations as different algorithms.
