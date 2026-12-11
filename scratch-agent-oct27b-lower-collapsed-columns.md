# Collapsed sign columns: the CB bank survives, but service fails

2026-10-27. This is a boundary counterexample to a proposed service
lemma, not a counterexample to the original CB law and not a Shellsort
lower bound. It records why the coupled L1 bank and generic activation
machinery cannot yield a K-squared fee without independent Walsh columns.

QUANTIFIER CORRECTION: the later
scratch-agent-oct27b-lower-common-law-quantifier-correction.md reuses the
existing 519.1 random-word theorem to rule out the universal fixed-law
K-squared actual-fee target EVEN FOR the original full-joint Walsh law.
The “must use full joint independence” diagnostics below are necessary
structural restrictions, not a sufficient repair of that impossible
target. The next lower law must depend on the prescribed fixed schedule.

## CC1. The collapsed law

Fix K>=2, q=2^K, and retain the original CB parameter ranges

    E_j in {0,...,2^(K-j-1)-1}, 0<=j<K.

Replace every residue Walsh column by one sign column chi(r)=(-1)^r.
On the integer line set

    A_E(tq+r)=tq+r+q chi(r) S_E,
    S_E=sum_j E_j, 0<=r<q.                         CC1

This remains a genuine integer bijection: each residue class is translated
by a multiple of q, and different residues remain different modulo q.
Since sum_j E_j < q-1, every raw displacement is below D=q^2. Same-parity
residues differ by exactly their physical distance, so A_E is 2-sorted on
the whole line. Rank-standardizing a finite restriction preserves this
order relation and gives an ordinary permutation that is genuinely
2-sorted.

## CC2. The original coupled bank is unchanged

For every original bit matching E <-> F=E+2^ell e_j,

    A_F(i)-A_E(i)=q 2^ell chi(i mod q),

so the exact initial pair L1 distance is N q 2^ell, exactly as in CB2.
All complete insertion passes contract pairwise raw L1 distance by the
same min/max uncrossing inequality. Thus this collapsed law has the same
initial bank K(K-1)/2 and monotone all-history contraction.

For finite N divisible by q, the periodic sign column has zero mean. The
raw sorted endpoint equals the physical index on the common interior:
each residue class contributes equally and the total column translation
is zero. The usual boundary estimate therefore leaves terminal normalized
bank at most 1/(8K) for CB's N=64 K^2 q^3 choice.

The two-site AK arithmetic estimate also holds (the active directions are
parallel, so the largest-width anti-concentration bound is no larger than
the general <6 estimate). It is therefore insufficient as a service
theorem.

## CC3. A legal O(NK) fixed schedule

Let a be least with H=3^a >= 2D and use

    Q_K=(3^a,3^(a-1),...,3,1).

The top pass is inert on every sample: every raw inverted pair has
physical displacement below 2D and cannot lie at distance H. The original
array is also 3H-sorted because 3H>=2D and the same displacement envelope
forbids an inverted pair at that distance; this handles the top pass
without assuming a previous 3H pass. Initial 2-sortedness persists
through every pass. Before each later g=3^u pass, the previous 3g pass
has made the array 3g-sorted (or 3g>=N is vacuous), while 2-sortedness
gives 2g-sortedness by transitivity. Every multiple
kg with k>=2 is a nonnegative combination of 2g and 3g, so only the
one-step distance g can contain an entry inversion. Complete insertion
therefore performs at most one successful shift per key:

    W_g(E)<=N, C_g(E)<=W_g(E)+N<=2N, scans_g=N-g<=N. CC2

Since a=ceil(log_3(2q^2))=O(K), every input in this collapsed law obeys

    W_Q(E)=O(NK), C_Q(E)+scans_Q(E)=O(NK).           CC3

This does not refute the ALL-input Shellsort lower; it is a different
original input law. It refutes only the implication

    CB-style K^2 L1 bank + generic AK/KP activation
      => K^2 actual fee

when independent Walsh geometry is discarded. A valid service lemma must
use the original orthogonal columns, or an equally strong immutable
randomized-residue condition that rules out this collapse.

## CC4. Independent literal audit

The companion checker generates rank-standardized finite ordinary inputs,
executes every real insertion pass in Q_K, and verifies raw displacement,
2-sortedness, top-pass inertness, 2g/3g parent sortedness, W_g<=N,
C_g<=2N, exact scans, complete final sorting, and exact coupled-bank
values. Declared CB lengths are checked in full for K=2,3. K=4 uses a
separate reduced literal run and periodic endpoint calculation; no reduced
run is substituted for the all-K proof of CC1--3.

No frozen registration, old audit, goal/index/shared handoff, or Lean
source is modified.

## CC5. Even pairwise-orthogonal columns can collapse to a short period

The same boundary extends beyond one collapsed sign column, and it still
survives pairwise orthogonality. Let d=2^r and choose K distinct nonzero
Walsh characters of the group F_2^r, with K<=d-1. Repeat each character
periodically over the q=2^K residue positions, and retain the original
parameter ranges and widths. Every chosen column is balanced and every
two chosen columns are orthogonal over one d-period, yet all columns have
the common physical period d. The displacement envelope remains D=q^2.
The initial input is d-sorted. Use the truncated Pratt grid

    {2^a 3^b < 2D : 0<=a<r, b>=0}

in decreasing order, followed by 1. At a gap g, 2g is either an earlier
grid gap or, when a=r-1, a multiple of d and is already d-sorted. Also
3g is either earlier or at least 2D and therefore inert by the raw
displacement envelope. Thus every grid pass has the same 2g/3g parent
certificate as CC3, and its standard parent argument gives at most N
moves per input. (The d-scale is only used to certify the exceptional
a=r-1 case for 2g.) The grid has O(r log D)=O(rK) passes, so the whole
fixed word costs O(N r K) per input.
Taking r=ceil(log_2(K+1)) gives d in [K+1,2K+2), so one can choose K
distinct nonzero pairwise-orthogonal columns while the resulting fixed
schedule costs O(N K log K)=o(NK^2). The initial coupled bank is still
K(K-1)/2 because every bit width is unchanged, and the same finite
boundary estimate applies. Thus even pairwise-orthogonal rows do not
suffice: a valid service theorem must use the full joint Walsh pattern
independence (the original 2^K joint residue patterns), or another
equally strong K-scale condition. An immutable random permutation of the
full 2^K patterns preserves that joint condition and is not covered by
this short-period boundary family.
