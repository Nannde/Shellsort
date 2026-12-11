# Scan-paid continuation after the exact tail reserve drift

2026-10-14. Unregistered laboratory. Registered state is §365, ledger216.
All jobs completed exit0. Work alone. No new Lean verification.
The full all-fixed-word complexity objective remains open.

## Finite signed-drift search, with independent replay

`scratch-root-tail-reserve-regeneration-lab.py` generates genuine linear
extensions of the old gaps 2k and 2k+1, then changes adjacent numerical
ranks only when the old poset remains satisfied. It optimizes the TRUE
complete-pass drift of T=W2+W1 after q=2k-1, rather than a weighted stock.
Four restarts with 1600 mutation attempts each give these finite witnesses:

| k | N | tail gain | N-q scans | moves | actual comparisons |
|---:|---:|---:|---:|---:|---:|
|4|16|6|9|2|9|
|8|32|21|17|5|18|
|16|64|58|33|6|34|
|32|128|43|65|15|65|

This search does NOT give finite maxima. The witnesses at k8/k16 disprove
the coefficient-one gates gain<=scans and gain<=actual comparisons.
They do NOT rule out any fixed sufficiently large multiplier of scans,
nor give an asymptotic counterfamily. The smaller k32 value is merely
the local search outcome, not evidence of decreasing worst-case drift.

`verify_root_tail_scan_gate_search.py` independently traverses the chains
by residue, checking genuine permutations, both old orders before/after,
completed-pass outputs and W/C, and literal tail values. All four passed.
Dataset `scratch-root-tail-scan-gate-search.json` SHA256:
f4efeb0f43317d8013536a4810d6a9397b87c0eef09a8f56ea2eca729adc06eb.
The audit is `scratch-root-tail-scan-gate-search-audit.json`.

## Unsigned numerical-rank distance can be quadratic while the pass is linear

A separate CLOSED family exposes a tempting but too costly proof route.
For t>=1, N=8t, m=4t, q=m-1, concatenate these two physical layers:

    first layer:  (a,t+a,5t+a,3t+a), a=0,...,t-1;
    second layer: (4t+a,2t+a,6t+a,7t+a), a=0,...,t-1.

All ranks 0,...,8t-1 occur once. Old m and m+1 sortedness holds: for each
site the same-index and next-index second-layer keys exceed their required
first-layer keys. The q pass swaps exactly the t pairs at sites
4a+2 and m+4a+1, exchanging ranks 5t+a and 2t+a. Both exceptional length3
chains are already sorted; every other chain is either one active pair
or an inert increasing pair. Consequently Wq=t and Cq=4t+1.

As a map on original numerical ranks, this transformation exchanges the
two increasing rank blocks [2t,3t) and [5t,6t), leaving the intervening
2t ranks fixed. Its adjacent-numerical-rank Cayley distance is exactly

    dist_rank(x,y)=t²+2t²+2t²=5t².

The three terms respectively count inversions between the exchanged blocks
and their two sets of crossings with the intermediate ranks. Thus using
the whole-word rank-Lipschitz bound |T(y)-T(x)|<=dist_rank(x,y) cannot by
itself give a uniform O(scans) price on this domain.

This unsigned distance is very loose in the direction that matters here.
The original parity rank word is E^t O^(3t) E^(3t) O^t; the output word
is (E^t O^t)^4. Direct parity-chain and rank-credit counts give

    R(x)=4t²-2t, S(x)=3t², T(x)=7t²-2t;
    R(y)=2t²-2t, S(y)=2t²-2t, T(y)=4t²-4t;
    T(y)-T(x)=-3t²-2t.

So the true tail decreases quadratically while an unsigned sensitivity
certificate charges a quadratic positive amount to a linear-cost pass.
This does NOT disprove a scan-paid bound on the POSITIVE drift. It shows
why the proof must retain the sign and the joint R/S changes rather than
pay the entire numerical transportation distance.

`scratch-root-tail-rank-distance-gate-lab.py` independently constructs and
replays this family, with no constructor/lab/verifier import. Its completed
run checked t=1,...,64, both old orders at both checkpoints, exact W/C,
numerical permutation inversion count, and independent S inversion/rank
counts. The dataset is `scratch-root-tail-rank-distance-gate-lab.json`.
The formulas above are elementary all-t counts; this has NOT been registered
as §366, and should be audited separately before doing so.

## Specific remaining gate

Investigate whether, for true x in Fix(2k) intersect Fix(2k+1) and the
complete q=2k-1 pass, the POSITIVE drift T(Fqx)-T(x) is uniformly O(N),
or find an honest all-k counterfamily exceeding every constant scan price.
This would only be one history-sensitive transition gate, not the global
balanced upper; it must eventually be composed on a single actual word.

The q-residue interactions of these two old gaps translate by 1 and 2,
so this particular natural local constraint graph has bounded width.
The §310 general two-old-gap grid obstruction does not apply automatically
to these fixed offsets. Existing §310/311 already supply exact fixed-output
fiber methods; the missing piece is a small SIGNED message allowance on
the common rank path, not another definition of a fiber oracle.

Do not assert that all inversion rank intervals are globally disjoint from
the old q+1/q+2 constraints. These constrain starts separated by 1 or 2;
inactive intervening sites break any assumed chaining. The closed family
above has t heavily overlapping active rank intervals and is a concrete
counterexample to that proposed shortcut.
