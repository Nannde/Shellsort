# The exact tail reserve has linear drift under one genuine complete-pass move

2026-10-14. Root working alone, following §364. Not Lean-verified.
This identifies the boundary of composing the new certificate across
passes; it is not a new unrestricted complexity lower, nor a rejection
of the balanced candidate. The allowance measured by scans remains viable.

## A same-input all-k family

Let k>=4, N=4k, q=2k-1. Define a permutation x by

    x_0=4k-5;
    x_i=i-1 for 1<=i<=2k-2;
    x_(2k-1)=2k-2;
    x_(2k)=4k-4, x_(2k+1)=4k-3;
    x_(2k+2+2t)=2k-1+t, 0<=t<k-2;
    x_(2k+3+2t)=3k-3+t, 0<=t<k-2;
    x_(4k-2)=4k-2, x_(4k-1)=4k-1.                   (1)

The rank intervals partition 0,...,4k-1 exactly. Write A=4k-5 and B=2k-2.
All keys at sites 1,...,2k-2 are below B, and all keys right of site q
are above B. The particular sites 2k,2k+1,4k-2,4k-1 are above A.

Every old arc of gaps 2k and 2k+1 is increasing. For the arcs starting at
0, the target is one of the first two specified high sites. Other starting
sites in the first layer have keys <=B, whereas all their second-layer
targets have keys >B. Gap N-1 is also already sorted.

The q-chain at residue 0 is (A,B,4k-2), and at residue 1 it is
(0,4k-4,4k-1). Every other q-chain has one low key and one key >B, in
increasing order. Therefore the COMPLETE standard insertion pass q has
exactly one successful shift: it exchanges A and B at sites 0 and q.
Its output y equals x except for those two sites. The third chain element
4k-2>A prevents any additional shift. There are no unfinished microswaps
or ignored connectors in this calculation.

The same two old sortedness constraints hold for y: its site0 is now B,
and its last first-layer site has A, with its gap-2k target 4k-1>A. All
other old arcs are unchanged or made easier. Thus both x and y lie in
the exact domain of §364.

## Exact actual-tail calculation

Let R(z)=W_2(z), S(z)=Inv(F_2z), T(z)=R(z)+S(z). These are actual complete
insertion costs. Each gap-2 chain is sorted independently, so R is its
ordinary inversion count and S is the inversion count between the two
resulting sorted parity chains.

For x, the first even key A has k-1 lower first-layer successors and k-2
lower second-layer successors; the first second-layer even key 4k-4 has
k-2 lower successors. This gives even-chain cost 3k-5. The odd chain's
only inversions are its first second-layer key 4k-3 against its k-2 lower
successors, giving k-2. Hence R(x)=4k-7.

After the exchange, the even chain loses k-2 inversions and the odd chain
gains k-2. Therefore R(y)=R(x)=4k-7 exactly.

Read keys in increasing rank order and record their physical parity. For
x the parity word is

    (OE)^(k-1), O, E^(k-2), O^(k-2), E, E O E O.     (2)

For y, replace the singleton O after the initial block by E and the
singleton E before the final block by O. All other rank colors are the
same. With E/O prefix counts and delta=E-O, exact inversion credits for
the completed gap-2 output are (-delta)_+ for a selected even rank and
(delta-1)_+ for an odd rank, as independently established in §364.

For (2), the initial block contributes k-1; the next even block contributes
1; the middle odd block contributes (k-4)(k-3)/2; the singleton even rank
contributes 1; the final block contributes 0. Thus

    S(x)=(k^2-5k+14)/2.

For y, the initial block contributes k-1, its next singleton and even
block contribute 0, its middle odd block contributes (k-2)(k-1)/2, and
the remaining ranks contribute 0. Therefore

    S(y)=k(k-1)/2,
    T(x)=k(k+3)/2,
    T(y)=(k^2+7k-14)/2,
    T(y)-T(x)=2k-7.                                  (3)

This is an unbounded increase in the TRUE suffix move cost caused by one
complete pass with W_q=1. The effect is not merely the growth of a loose
upper potential or of a rank-span-weighted proxy.

## The retained loss stock is unchanged

Use the original definitions of §364 at each actual checkpoint:
L_A/L_B count within-layer same-parity ascending physical-index pairs,
C counts same-parity second-layer-before-first-layer rank pairs, and L0
counts even successors larger than their corresponding layer's leftmost
even anchor. Literal counts, identical before and after, are

    L_A=(k-1)^2,
    L_B=k^2-3k+4,
    C=k-2,
    L0=1.                                            (4)

For L_A, the two chains respectively have (k-1)(k-2)/2 and k(k-1)/2
ascending pairs. The two second-layer chains each have
(k-2)(k-3)/2+(k-2)+1 ascending pairs. C's k-2 pairs move from the even
class to the odd class under the exchange. The only L0 pair is between
the first and last even second-layer keys; neither first-layer anchor
has a larger even successor. These statements prove (4) directly.

Writing the §364 maximum as M_k=(7k^2-3k)/2, its actual tail deficiency
D_k(z)=M_k-T(z) therefore satisfies

    D_k(x)=3k(k-1),
    D_k(y)=3k^2-5k+7,
    D_k(x)-D_k(y)=2k-7.                               (5)

The layer-loss part L_A+L_B-L0 of the reserve is unchanged. The entire
change is in the shared-rank-path residual of the §364 potential:

    E_k(z)=(3k^2+k)/2-[S(z)+C(z)-L0(z)],
    E_k(x)=k^2+2k-4, E_k(y)=k^2+3.                    (6)

Both residuals are nonnegative. Nothing contradicts §364: each entry
path still satisfies its exact certificate. What fails is treating that
certificate as a constant-credit move-only Lyapunov function for a
different next pass, or charging its consumed slack to changes of (4).
For any fixed constant c, the same-source inequality

    T(F_qz)-T(z) <= c W_q(z)

fails for sufficiently large k even on this strong old fixed-image domain.
Adding the pass's move fee only increases the drift to 2k-6.

## Comparisons, scans, and the full word

The q pass has exactly N-q=2k+1 key comparisons. Its one shift is a new
chain-minimum record and has no failed comparison; every other insertion
has one failed comparison. Hence C_q=2k+1, not W_q+(N-q).
In particular,

    T(y)-T(x)=C_q-8.

Thus this family DOES NOT rule out an O(N-q) or O(C_q) allowance. It only
rules out the indicated move-only constant allowance and a payment from
the changes of the invariant layer-loss statistics. A rank-interval,
scan, or history-sensitive budget can still pay this example. Also, the
bounded backward movement of the anchor is not a bound on the number
of rank cuts whose residual changes.

The legal fixed sorting word Q=(2k+1,2k,2k-1,2,1) runs on x with its two
initial passes completely inert. Its actual total moves are

    W_Q(x)=1+T(y)=(k^2+7k-12)/2.                     (7)

The two initial comparison costs sum to 4k-1. At y, the gap-2 pass has
one nonroot minimum record and costs 8k-10 comparisons. Its gap-1 output
has its sole minimum record at site1, so that pass costs S(y)+4k-2.
Together,

    C_Q(x)=(k^2+35k-24)/2.                            (8)

All these fees occur on the SAME original input. However, extra gaps in
the balanced candidate's actual earlier prefix need not be inert on x;
this word is not that candidate. No all-word lower or candidate rejection
is claimed. The next global requirement is to control rank-path residual
drift together with scans/paid old history, rather than to reuse (4) as
if it were a conserved unit-cost credit at every scale.

## Independent verification

`verify_root_exact_tail_reserve_one_move_drift.py` independently constructs
the family and literally executes all passes. It imports no previous
constructor, potential laboratory, or verifier. It checks both old orders
at both checkpoints; exact moves, key comparisons, parity inversions,
layer loss counts, L0/C, tail deficiencies, and full-word fees. Closed
all-k identities above supply the proof; finite verification is additional
evidence, not extrapolation from a trend.

The completed independent run passed all 125 cases k=4,...,128, checking
66,000 old-order arcs and 66,000 original checkpoint positions, 625
literal full-word passes, 381,750 actual moves, and 496,500 key comparisons.
Its audit is `scratch-root-exact-tail-reserve-one-move-drift-audit.json`.
