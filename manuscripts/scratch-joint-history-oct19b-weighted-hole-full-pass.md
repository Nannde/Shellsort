# Weighted missing multiples price one complete ordinary acquisition

2026-10-19. Positive extension of the genuine packing service rule to
nonmatching complete insertion passes. The objective is an arithmetic
whole-word construction with fewer scans, rather than a new free
parent certificate.

## WH1. A single entry inversion distance needs no matching assumption

Let S be a genuinely held additive semigroup at the entry of an
ordinary g-pass. For every L>=1 let E_L be the physical starting sites
i whose entry keys obey x_i>x_(i+L). If L belongs to S, E_L is empty.

Suppose S contains all L-d and L+d for a<=d<=b, where
1<=a<=b<=L, and zero is allowed as the reflexive relation. If i and
i+d both belonged to E_L, their two reversed length-L comparisons,
together with the genuinely held L-d and L+d forward relations,
would give a strict cycle of four numeric inequalities. Thus E_L
has no two points at a difference in [a,b].

The circular interval packing proof from
scratch-route-all-n-packing-compression.md therefore applies directly:
in every block of a+b sites there are at most a points of E_L.
Using the same rank-separated repetition argument removes the finite
endpoint term and gives

    |E_L|<=N a/(a+b).                               WH1

This counts ENTRY inversions of ONE fixed physical length. It does
not require the complete g-pass to be matching or even L itself to
have a held multiple. All constraints in the strict cycle refer to
the common actual pass entry, so there is no use of an independently
optimized intermediate state.

## WH2. Sum weighted missing multiples, but scan only once

Define rho_S(L) to be the best WH1 density among all certified
intervals [a,b], with the harmless default rho=1. More general
translate-clique packing bounds can also replace rho when proved.
Set rho_S(L)=0 for L in S.

A complete ordinary insertion sort along each g-runner swaps each
ENTRY inverted pair once. Its unweighted successful exchange count
is exactly that runner's entry inversion number, regardless of the
intermediate physical distances between the pair's original keys.
Consequently

    W_g(x)=sum_(k>=1) |E_(kg)|
          <=N sum_(k>=1) rho_S(kg).                 WH2

Only finitely many terms can be nonzero when S is cofinite. This is
an exact ordinary full-pass bound, and comparisons satisfy

    C_g<=N+N sum_(k>=1) rho_S(kg).

In particular every such full acquisition has ONE insertion scan,
even when it has many missing multiples. Calling those inversion
counts actual-distance counts inside the already moving pass would
be incorrect; their entry interpretation is essential to WH2.

## WH3. Relation to the unweighted fundamental expansion

The previous exact genus price G_S(g)=#{k:kg notin S} can be
compiled into at most G_S(g) fundamental acquisitions by processing
the missing k in descending order. The current semigroup before
each such k g contains S, so its WH1 packing certificate is at least
as strong as the original rho_S(kg). The total successful move price
of this expansion is no larger than the right side of WH2.

This equivalence for moves does not identify the scans. The original
g-pass has one scan; the expansion may have G_S(g) scans. Therefore
the constructive whole-word objective is

    number_of_actual_full_passes
      +sum_passes sum_(k>=1) rho_(actual_entry_S)(k g).

A bound o(log^2 N) for this quantity would give a genuine deterministic
ordinary worst-comparison improvement after every required acquisition
is paid. The unweighted reduction to fundamental step count alone
does not preserve this weighted objective.

## WH4. The nontrivial remaining construction

For an almost fundamental gap, the few missing multiples can have
wide genuinely held neighborhoods and hence densities much smaller
than one. This can pay nonmatching passes such as <3,4>-ready
acquisitions without falsely granting a <2,3> matching certificate.
It still requires a coherent growing semigroup profile in which these
cheap acquisitions generate the later required parents.

No assertion is made here that arbitrary dense semigroups, arbitrary
low Apéry mass, or the current finite greedy policies satisfy that
profile. The intended next proof must control the weighted holes and
their actual shift-overlap under the successively chosen paid full
acquisitions. WH2 supplies a legal objective for that proof, including
scans and all original keys.

## WH5. Exact full-pass profile update for constructive search

The fresh constructor
`scratch_joint_history_oct19b_full_weighted_profile.py` permits every
current hole g, rather than only a least fundamental representative.
For a genuinely held q and its current Apéry vector w, its exact update is

    w'_r = min_(k>=0) [k g + w_(r-k g mod q)].

There is a linear-time orbit formula. Put h=gcd(q,g), m=q/h. On an
orbit r_j=r_0+jg mod q, j=0,...,m-1, define z_j=w_(r_j)-jg.
Since going once around the orbit adds the positive cost mg, no
minimizer requires more than one wrap. Therefore

    w'_(r_j) = jg + min(min_(i<=j) z_i,
                         mg + min_(i>j) z_i).

Prefix and suffix minima compute this in O(m), hence O(q) over all
orbits. Unlike the single-fundamental-shift update, this includes
arbitrarily many newly retained multiples in the SAME real pass.

The current price implementation finds every maximal run [a,b] of
true held cross pairs L-a,L+a through L-b,L+b. Within a run,
a/(a+b) increases with a and decreases with b, so its full endpoints
give its best interval certificate. Summing these prices only at
missing kg, then adding one scan, is WH2's legal constructive score.

Fresh independent Dijkstra shortest paths checked33 full updates, and
an independent double enumeration of EVERY interval checked439
individual rho prices. A larger unnecessarily expensive interval
crosscheck was stopped; it is not counted as completed evidence.

For starting <q,q+1> and target conductor at most q^1.35, one finite
log-genus-per-price policy gave:

    q      passes     weighted moves/N    scans+moves/N
    64        9           9.441871             18.441871
    128      13          11.988372             24.988372
    256      15          19.031422             34.031422

At q128 several actual selected passes had respectively4,3,2 missing
multiples; thus the engine really uses the one-scan multihole option.
These finite totals divided by ln(q)^2 remain about1.06--1.11 and do
not support an asymptotic saving. Acquiring the initial <q,q+1> and
the all-N bootstrap also remain separate paid obligations.

The optional fresh small exact graph probe
`scratch_joint_history_oct19b_cayley_profile_probe.py` uses the genuinely
held q-window graph from root's
`scratch-root-oct19-weighted-hole-cayley-price.md`. It computes exact
finite independence, rather than trusting an uncertified FFT lower
eigenvalue. Its small conductor-greedy data likewise establish no
growing improvement; the large q32 dynamic search was stopped rather
than recorded as a completed check. The uniform task is still a paid
low-profile/shift-overlap invariant, not a finite optimization result.
