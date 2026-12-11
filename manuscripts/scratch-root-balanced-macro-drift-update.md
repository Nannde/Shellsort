# Real balanced-word histories and a normalized block potential laboratory

2026-10-14. Unregistered follow-up to §366. Goal ACTIVE; work alone.
All jobs below completed exit0, including literal session7987. No Lean
verification or asymptotic candidate upper/rejection is claimed.

## What §366 changed

The general constant scan gate for the UNNORMALIZED actual (2,1) tail is
now FALSE on the stated two-old-gap domain, with a closed all-t counterfamily.
Do not keep seeking a proof of that rejected gate. It remains possible
that a different future-word-dependent reserve or a whole-block reprice
works on the actual balanced candidate's reachable images.

## Eleven genuine whole balanced histories, with every older sample paid

Use the period-eight group pattern

    first groups:  (2,0,8,1,12,4,3,6),
    second groups: (7,11,9,10,13,14,5,15).

For N=16t, each physical row a carries group*t+a. All input ranks appear
once. Discovery checked the isolated q=N/2-1 tail drift against 3t²-t at
the tested t; this formula is diagnostic here and has not been separately
registered as an all-t theorem. The input is initialized ONCE, and the
ENTIRE frozen §347 candidate executes in its actual descending order.
No prefix is removed or reset, including earlier sampled gaps.

`scratch-root-balanced-macro-drift-probe.py/json` contains H4..14,
N16..16384, eleven full histories. At the q checkpoint it records actual
paid-prefix W/C/scans, true tail before/after and actual q fees, followed
by all remaining passes to completion. All eleven sort correctly.

`verify_root_balanced_macro_drift_probe.py` independently reconstructs the
fixed-seed word without importing its constructor. It computes each actual
pass by chain inversion counts, nonroot minimum records and chain sorting,
rather than the discovery insertion implementation. It also computes T
with independent exact Fenwick inversions. It checks EVERY stage of every
history, all source ranks and isolated/actual-prefix target values.

Audit: eleven complete words,422completepasses,1965968actual checkpoint
coordinates,192098totalmoves,1823458totalcomparisons. Dataset SHA256:
1ae8c2e7057b09b3d95f65ee8a3fe63219146babaf83a39f1056f24e6a8423b3.
Audit `scratch-root-balanced-macro-drift-audit.json`.

Two examples keep the scope clear:

| N | full moves | full comparisons | full scans | actual q-tail growth |
|---:|---:|---:|---:|---:|
|8192|53430|466753|417516|358472|
|16384|97064|1022552|933572|239984|

The q pass itself has respectively 938/566 moves and 4098/8193 comparisons.
Even after the TRUE earlier prefix, large unnormalized tail growth remains
in these examples. But at the q output the proposed (2,1) tail costs are
6868876 and21441322, whereas the ACTUAL remaining candidate words cost
only51894 and94276moves. Thus the last-two-pass tail is a very loose reserve
for this specific remaining word; its quadratic growth is not a lower on
the future candidate cost. Finite total costs do not establish a uniform
upper, and the source has not rejected the candidate.

## Same-input later cancellation is visible in actual blocks

`scratch-root-balanced-macro-tail-ledger.py/json` replays H10/13/14 using
the separately audited chain implementation read-only and computes T at
EVERY checkpoint, together with exact remaining actual W/C. It does not
import a frozen mathematical verifier or overwrite its evidence.

In all three histories, the first repair of the large q-tail growth is
the genuine three-pass block (m-1,m/2,m/2-1), m=N/2. The positive anchor
m/2 is inert on these inputs; the next NEGATIVE anchor supplies the large
drop. The block's same-input exact totals are:

| N | block moves | block comparisons | net unnormalized T drift |
|---:|---:|---:|---:|
|1024|463|2315|-47125|
|8192|4212|18894|-3309296|
|16384|4719|35388|-8932001|

This is finite evidence about these histories, not a universal three-pass
contraction. It identifies an actual later cancellation that independent
per-pass positive-drift prices would discard.

## A concrete sufficient global gate, NOT YET PROVED

Set T(z)=W2(z)+W1(F2z), and propose Phi_m(z)=T(z)/m at dyadic scale m.
Start at m0=2^ceil(log2N), a conceptual vacuous positive anchor. Partition
the actual word into consecutive blocks ending at positive dyadic anchors
m/2. Include EVERY sampled gap and negative anchor between them. The last
block ends at gap1. Let P_B be the actual number of passes in the block.

The needed uniform gate is: for every N, each actual candidate prefix
image and each actual same-input block transition z->z',

    W_B(z) + T(z')/(m/2) - T(z)/m <= c N P_B          (G)

with a single absolute c. It must hold on all genuine reachable states,
including arbitrary original inputs in the first block. No free building
of earlier known chains is allowed; those passes are in preceding blocks.

This is an explicit candidate inequality, not a proven gate. If proved,
it would genuinely connect to the unrestricted objective: T(x)<=Inv(x)
(every actual gap2 inverted exchange drops ordinary inversions by >=1),
so Phi_m0<=N(N-1)/(2m0)<N/2. The terminal sorted state has Phi_1=0.
Same-input telescoping of (G) gives max W<=cNP+N/2. Actual comparisons
are at most W+sum(N-g)<=W+NP, hence O(NP). The §347 pass-count theorem
P=Theta((logN/loglogN)^2) would then match the known Poonen comparison
lower. The move optimum would still require its own matching lower/upper.
This conditional algebra is standard; it does NOT supply the missing (G).

`scratch-root-balanced-normalized-tail-block-probe.py/json` uses exact
Fractions on the three full same-input ledgers. For every positive-anchor
block it checks the exact reprice and verifies the WHOLE telescoping sum
equals whole_moves-T(initial)/N. The maximum observed ratio
of the left side of (G) to NP_B is0.187943/0.270550/0.197128 for
H10/13/14. Floats merely display exact rational results; there is no
analytic bound inferred from these values. These are three sources,
not all inputs or all N. The candidate may be falsified by another source.

Next: test (G) on the already-known coherent/irregular actual sources and
search for a true full-history counterexample; if it survives, prove a
small signed block message using the actual older constraints and rank
labels. The failed unnormalized single-pass gate cannot be revived as
part of that proof. Nor should one replace (G) with a tautological future
cost oracle and call it a solution.
