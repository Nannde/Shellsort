# A complete growing-Gray word with only cyclic thin work unpaid

Continuation: scratch-root-oct27-historical-bottleneck-renewal.md
BRN1--3 pays a further whole-history O(NlogN) subset of R_H: events
whose original numeric-label span halves the previous historical
minimax connection weight. Remaining R*_H has an actual earlier path
of edges with spans<2delta; unit-span remaining events are direct
pair repeats. Neither condition yet bounds the remaining whole cost.

2026-10-27 solo continuation. Unregistered, not Lean verified.
This combines existing paid bounds on ONE actual compiled history;
it does not assert the missing bound or a new final complexity order.

Use the full tail-band word TG5--7 in
scratch-route-global-construction-oct19-tail-gray-exceptions.md.
Choose a power of two B>=2 from N alone, take the smallest B-power
C>=N, and process actual bands[H,BH) fromH=C/B down to1.
The reflected bit-reversed Gray priority and all exceptional3-power
compilations are unchanged. All actual gaps>=N are deleted. Every
pass is truly matching, every original Gray checkpoint is preserved
by the compilation, and the final array is sorted. All acquisition
is included in this one ordinary fixed word.

Immediately before EACH matching pass, use connected components of
the graph of all previously successful exchanges of fixed numeric
keys, including the inserted exceptional-compilation passes.
Call an original nonexceptional success at bandH unpaid precisely
when its numeric span is<H and both keys lie in the SAME old component.
Let R_H(x) be their number on this one compiled history.

All other successes have the following genuinely paid accounts:

1. Coalescing successes across ALL bands and compilations together
   cost at most N floor(log2N), by the existing smaller-component
   doubling argument. Matching prevents two charges to one key in
   the same pass. Its bank is not restarted at each band.
2. Every thick success in a band drops the actual squared-rank
   displacement by at least2H². The real oldtail gives initial
   Q<=N(BH-1)². Thus all thick successes cost at mostNB²/2 perband.
3. Every exceptional compilation, including its finalg request,
   is paid by N/2 times b*ceil(log3B), b=log2B, perband (TG6).

Consequently for EVERY ordinary original input x,

    W_compiled(x) <= sum_H R_H(x)+N floor(log2N)
              +(N/2)[B²+b ceil(log3B)] ceil(log_B N).  CT1

Overlap among the paid categories only overcounts and is harmless.
The new R_H must use the COMPILED success graph; it cannot be computed
on the original nonmatching history merely because their numerical
arrays agree at original pass boundaries. Their past key-pair edges
may differ. This distinction is retained in CT1.

For example take B the largest power of two at most(log2N)^(1/4),
with B=2 for the finite small range. All paid terms are then
O(Nlog^(3/2)N/loglogN)+O(NlogN). If a uniform all-history bound
R_H<=K Nlog(2H) with absoluteK were established for this explicit
family, CT1 would give O(Nlog²N/loglogN) moves. That estimate is OPEN.
The full-support word still has quadratic scans, so this route does
not by itself improve comparisons or TOTAL. The full goal remains
the simultaneous arbitrary-schedule matching problem.

## Same-input lower witnesses, not purported upper bounds

New scratch_root_oct27_gray_wholeword_adversary.cpp searches actual
ordinary inputs for the ORIGINAL full Gray word, maximizing thin
traffic; it never independently maximizes band inputs. Every output
input is saved in scratch-root-oct27-gray-wholeword-witnesses.jsonl.
The objective is a finite lower witness only. No exhaustive maximum,
asymptotic growth law or failure certificate is asserted.

Independent Python replay in
verify_root_oct27_gray_wholeword_witnesses.py uses a different Gray
generation formula, literal adjacent runner swaps, actual tail/parent
checks, and key-component tracking at whole-pass entry. It verified
16complete histories,N32/64/128/256 andB2/4/8/16. ForN256,B4 the
input has1565moves,1256thin,991cyclicthin and267unitthin, with33824
actual comparisons and32640scans. B4 has no exceptional compilation,
so that example is also the literal compiled history. ForB8/16 the
saved ORIGINAL DSU counts are NOT used as CT1's compiled R_H.

These data show what the search is actually trying to pay: mixed-rank
traffic inside already formed components. They do not establish an
upper for that traffic. Existing all-unit Gray bounds and fresh
coalescing budgets cannot be used as if they already paid it.

Fresh verify_root_oct27_gray_compiled_cyclic_bill.py independently
replays the TG5 expansions and compares EVERY original Gray endpoint
with the direct pass. It checks true2g/3g parents, disjoint successes,
all microenergy drops, whole-pass-entry DSU, TG6 and CT1. All16complete
histories passed. AtN256,B8, compiled coalescing count312 differs
from original280 despite equal complete wordmoves1644; atB16 it is
512ratherthan418. This confirms why checkpoint equality is insufficient
to reuse historical graph accounting. Compiled R values are1073,991,
865,644forB2,4,8,16 in this sample. These remain attained finite
traffic values, not upper bounds for arbitrary inputs. Saved
scratch-root-oct27-gray-compiled-cyclic-audit.json.

## Literature scope

Knuth's analysis of data movement in Batcher odd-even networks studies
successful exchanges separately from comparator counts:
https://epubs.siam.org/doi/abs/10.1137/0207022 . Its abstract reports
worst-case swap/comparison ratio tending to1 for that network family.
That result does not transfer to Gray gap words or arbitrary Shellsort;
it is a reason to retain complete actual histories rather than assume
most scheduled comparisons are automatically free in a move bound.
