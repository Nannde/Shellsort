# Hard DA cap: zero boundary moves and one smooth anchor background

2026-10-19. Actual-history simplification for the HARD-displacement
DA version. This is not valid with only a smaller soft F/N radius.
It does not pay all remaining large-span matching traffic.

## HM1. Every nonzero helper can be made genuinely matching

Suppose phase entry has |position(key)-rank(key)|<=R for every key.
Then every gap G>=2R is held: for sites i<j with j-i>=2R,
x_i<=i+R<=j-R<=x_j (distinct ranks remove equality ambiguity).
Complete insertion passes preserve every already held gap, and also
contract maximum displacement. Thus these large gaps remain held.

Acquire each requested core g>=K by the descending finite smooth
word {h g: h<m}, with m>=6R/K, omitting gaps >=N as vacuous.
Every top multiplier h>=m/3 has
hg>=2R and hence makes ZERO actual moves. Each lower multiplier
h<m/3 has its true completed 2h and 3h parents within the word
(or trivially held parents of physical gap >=N), so
its actual complete pass is matching. Therefore ALL nonzero helper
passes are matching. Their exact Q_g endpoint is unchanged, and
P_m=O(log^2(2+R/K)) is unchanged up to constants. Scans of the zero
top boundary passes are still executed and counted.

The hard premise holds in the original DA conductor architecture.
If all gaps G>=C are held, a key displaced to the left by at least
C would have more lower keys to its right than fit in the first C-1
following sites; one lower key at distance >=C contradicts that held
order. The right-displacement case is symmetric. Hence a conductor
bound C gives a hard displacement bound C. Start with R=N and use
the explicit conductor bound as the next deterministic radius.

Optional soft-radius reductions may beat this hard radius. HM1 may
not use such a smaller R without a new hard-cap proof. The previous
nonmatching boundary payment remains valid for that separate variant.

## HM2. All power-two K acquisitions form one density background axis

Take B at every phase to be a power of two and K=B^t. Then every K
is itself a power of two. The actual finite Pratt helpers used by a
K-acquisition have form 2^a 3^b, where b<=C log(2+L0), L0=log(2+N),
because R/K is polynomial in log R. The exponent a can be as large
as O(L0); this does not affect the following density coefficient.

Predeclare the entire finite background of all gaps 2^a3^b<N with
0<=b<=C log(2+L0). It has O(L0 log(2+L0)) elements. Treat it as ONE
formal additive core, of base1, when excluding mixed signed relations
against newly selected unpaid rough cores. Internal relations within
this background are allowed. The old greedy count still works:
the total finite formal helper list remains O(L0^2), and any genuinely
mixed relation with nonzero new-core coefficient forbids at most one
new offset. A relation with zero new coefficient is handled by the
previous induction, exactly as in PD1.

For any integer vertex set A, the background's induced edges number
at most C log(2+L0) |A| log(2|A|). Split by b, then by residue modulo
3^b and apply the powers-of-two entropy proof. Thus it is a legitimate
single axis in the product-density tensorization. One must use the
number of allowed powers of THREE, not log of the largest background
gap; the latter would unnecessarily lose a factor L0/log L0.

HM1 makes all actual nonzero background passes matching. If a physical
gap is requested repeatedly by different K kernels, only its first
complete execution can move: the resulting held order persists.
Therefore every background physical edge has actual multiplicity at
most one. The selected relation property keeps every unpaid rough
gap distinct from this background and from other rough cores.

Consequently the global PD6 actual-history currency can include ALL
K-acquisition successes in U, using the SAME O(log(2+L0)) fiber
coefficient. Every unpaid early rough acquisition is also entirely
matching by HM1, including what were formerly paid top boundaries.
Only the reserved terminal rough kernels need remain H in this
variant, unless optional additional anchor families are acquired.

For the uniform ell~L0/log^3 L0 construction their whole move and
scan bill is O(N L0^2/log^2 L0). Their real cache edits remain in
PD6; multiplying that bill by the cache density factor is not free.
This simplification removes the larger boundary hook bill but does
not establish an improved final unweighted MOVES bound. The whole
actual scan count remains the honest O(NL0^2) baseline.

Fresh scratch_joint_acquisition_oct19b_hard_matching_check.py ran36
literal hard-cap phases with827 actual legal passes and11,464 actual
successes. Every success pass was matching; top-boundary moves and
repeated-anchor moves were both zero; every kernel equaled its direct
Q_g endpoint and every intermediate hard cap persisted. Exit code zero.
This checks the stated simplification, not a final Shellsort bound.
