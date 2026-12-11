# Irregular clean-anchor inventory has a same-input move price

2026-10-14. Root continuation after§345. This generalizes the coherent
ramp to arbitrary extra-gap placements in a descending dyadic/minus-one
backbone, rather than periodic bursts. It reuses§345's all-time numerical
core transfer and exact ramp fold. No Lean verification or priority claim.
It is not an unrestricted all-word optimum theorem.

## A precise local condition on the entire actual old word

LetQ be any distinct descending word of legal gaps belowN, containing
every legal2^a and2^a-1 and ending in1. Call all other gaps EXTRA. For a
power of twod>=2, defineC_d as the dyadicm satisfying

    d <=m <=N/(8d),
    every extra gapg>m-1 satisfiesg>=2dm.

Equivalently the interval[m,2dm) has noextra old gap; older extras farther
away are retained. Positive and negative backbone gaps are not treated as
extras even when a sampled description also names them. The criterion
depends on the actual gap SET and actual descending old prefix, without
assuming a regular number of samples or their residues.

LetM=|C_d|. IfM=0 there is no lower claimed. Order its elements
m_1>...>m_M, putq_t=m_t-1 and

    A_(M+1)=0, A_t=2q_t-A_(t+1),
    X_i=i+A_1*((i mod d)-(d-1)/2),0<=i<N.

Allm_t multiplesofd and consecutive selectedm have ratio at least2;
thereforeq_t<A_t<=2q_t. EachA_t even andA_t+1 odd, hence the infinite
raw lift is an integerZbijection. Rank-compress the one finite restriction.
Its initial capV<=Vbar=m_1d<=N/8.

## Entire word, one actual input

Beforeq_1, positive backbone gaps are multiplesofd, negative ones have
length>=2m_1-1>A_1, and everyextra satisfiesg>=2dm_1>range(v). They
are truly inert on the infinite trajectory. The actualq_1 fold charges
d(d-1)/2pairs per period and changes slopeA_1 toA_2, by§345.

Betweenq_t andq_(t+1), positive backbone gaps are still multiplesofd;
negative ones are>=2m_(t+1)-1>A_(t+1). EVERYextra beforeq_(t+1), including
ones located afterq_t, is>=2dm_(t+1) by the defining criterion ofC_d.
The actual current range isA_(t+1)(d-1)<2dm_(t+1). Alltheseextras are
therefore inert, independently oftheir residues, number or spacing.
The next fold charges the same period fee and changes slope as prescribed.
Afterq_M the infinite output is identity. This is one full original orbit,
not a sum of separately initialized clean-anchor sources.

## Exact finite lower and inventory constraint

Use the same numerical labels in[Vbar,N-Vbar) for the all-time core
transfer. At each selected stage, roots with keys in[2Vbar,N-Vbar) have
all theira smaller partners protected; their spans are <=dq_1<Vbar.
The root interval has lengthN-3Vbar>=5N/8. It contains at least
floor((N-3Vbar)/d)>=N/(2d) keys ofeach numerical residue, because
N>=8d follows from the nonempty definition. Consequently on the SAME
finite actualhistory,

    W_(q_t)>=N(d-1)/4>=Nd/8,
    W_Q(X)>=NdM/8, C_Q(X)>=W_Q(X).

Boundary keys may add fees; infinite inactivity never asserts that a finite
boundary pass haszero cost. Everyprotectedpair is a finite q-chain inversion
at its true checkpoint. No pass-count margin is required.

For a family seekingmaxW<=CN*P withP actualpasses, a necessary condition
is

    d*|C_d| <=8C*P forEVERYpower-of-twod withC_d nonempty.

We maymaximize this expression over d, because each d supplies a legitimate
original input lower. We mayNOTsum it across different d without a separate
common-source construction. This is an irregular-placement inventory
constraint, not the final matching lower over words lacking the backbone,
nonmonotone orders or other operations.

It contains the pure-backbone high price and the periodicburst mechanism
up to harmless endpoint/count constants, while allowing arbitraryextra
clusters and arbitrarynumbersof samples. The balancedcandidate is still
unproved: satisfying this necessary inventory condition is not sufficient.

## Verification scope

Standalone verification constructs irregular gapsets, computesC_d directly
from the actual old gaps, reconstructs the one recursive source, checks
the exact infinityfold net displacements by partner enumeration, and
literally executes the entirefiniteword with original central numeric
positions and protected inversion endpoints checked at every checkpoint.
Uniform quantifiers follow from the argumentabove, not finite search.

Completed standalone audit:46 literal complete finite histories,1078passes,
779007 successful insertion shifts,3700288 actual key comparisons,2779065
central original-key positions and510803 protected inversion endpoints.
12496 wrapping lag checks and253 actual old-extra admission checks also
pass. No candidate, affine kernel, discovery or old-verifier import. Final
process exited0. Registered§345 provides the analytic all-time finite
transfer; this audit verifies its use on irregular extra placements.
