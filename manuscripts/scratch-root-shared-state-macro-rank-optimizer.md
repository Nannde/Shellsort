# Shared current-state evaluation extends compatible macro optimization through H10

2026-10-14. Root alone. Exact bounded algorithm using392's proved
state law; not an all-size complexity upper and not Lean-verified.
The SAME-input rank-path optimizer is retained from306/388. This
removes color-word enumeration, not the exponential vertex-state cost.

## What is shared, and what is still maximized jointly

For one H-macro state let I be its LOW mask and z its unique marked
rank position, not in I.392 proves that the exact expected remaining
larger-endpoint credit f(I,z) depends only on this current state:
the next GLOBAL active color is uniform, all inactive colors stay
inert, and the sum of unmatched counts in the two adjacent-threshold
greedy matchings strictly decreases at each active transition.
Full background swaps remain present. No remaining-color mask is needed.

Cache f(I,z) across ALL initial LOW masks and markers. For a color d,
split I into its left and right bit masks L,R. Its lower-threshold
successful left positions are computed in one bit operation as

    S=(not L) and (R shifted right by d) and ((1<<(H−d))−1).

Compute the upper-threshold S' in the same manner using I union{z}.
The complete matching sends I to I xor S xor(S shifted by H+d),
and likewise for the upper threshold. Their unique differing bit is
the new marker. The alpha fee is popcount(S minus S'), at most1,
because this color is a matching and has only one marker endpoint.
These are simultaneous threshold transitions, not numeric side sorts.

Every state also has an interpretation as an INITIAL ternary input
under a uniform permutation of all H colors. Thus H! f(I,z) is an
integer: it is the sum of that state's actual credits over H! words.
The implementation uses that integer scale, exact arithmetic and an
assertion that every active-color averaging division is integral.
This explanation does not enumerate H! words in the algorithm.

Once these SAME-law marginal fees are available, define

    V(I)=max_(z notin I) [f(I,z)+V(I union{z})], V(all)=0.

Each path from the empty mask to the full mask assigns all ranks to
ONE original numeric input. Hence V(empty)=max_INPUT E_WORD W.
There is no independent per-rank maximum added to a whole-input cost,
nor any interchange of input supremum and word expectation.

The number of admissible (I,z) states is2H·2^(2H−1)=H·4^H. Each
tests H colors in constant-width bit arithmetic, giving O(H²4^H)
state-transition work and O(H4^H) cached cells in this bounded regime.
The numeric rank-path optimizer adds O(H4^H) work and O(4^H) cells.
The general method is still exponential; the concrete C++ version
enforces1<=H<=10 and32-bit marginal-cell capacity. It uses64-bit
accumulators and an explicit wall-time limit. A limit returns UNKNOWN
without a claimed objective or maximizing input. Larger machines or
different arithmetic would require a separate implementation change.

## Bounded results, with the independent validation scope kept explicit

The evaluator recovers388's reported H1..7 values and gives:

| H | reported exact max_INPUT E_WORD W | sorted-half maximum198 | attaining excess |
|---|---|---|---|
| 7 | 4463/420 | 85/8 | 1/840 |
| 8 | 1581/128 | 1581/128 | 0 |
| 9 | 1703903/120960 | 901/64 | 1013/120960 |
| 10 | 960803/60480 | 4053/256 | 13127/241920 |

H8/9/10 visit524288/2359296/10485760 marginal states and
2962316/15479914/78539408 active-color transitions respectively.
These are complete optimizer computations, not local searches.
The exact algorithmic report is distinguished from a SECOND independent
global upper: the latter is supplied only through H4 in this audit.
At H5..10, independent full-word numeric replay checks the attaining
input, proving its LOWER value but not independently redoing the
all-input optimization. The unbounded recursion's correctness follows
from392 and the rank-path argument; small checks test this implementation.

The H9 attaining input is

    (8,9,12,10,13,14,15,16,17 |0,1,2,3,4,5,6,11,7),

and the H10 attaining input is

    (10,6,11,14,12,15,16,17,18,19 |0,1,2,3,4,7,5,8,13,9).

Their direct ordinary complete-insertion ALL-word sums are5111709
over9! and57648180 over10! respectively. These independent witnesses
reject the sorted-half exact envelope without relying on the global
optimizer upper. H8 returning to the envelope does not imply a parity
rule; H10 has a strictly positive attaining excess too.

Nothing here proves that the excess grows, that it is bounded, that
the general expectation is linear, or that its leading constant is2.
All finite values remain below2H, while396 independently proved a
closed family with expectation(2−o(1))H. This is a calibration of the
unresolved general joint potential, not a proof by extrapolation.

## Reproduction and research use

The NEW optimizer source, numeric reference, verifier, lab JSON and
audit JSON are recorded together. The verifier compiles both C++ files
into a temporary directory. Its reference runs literal standard
insertion on distinct keys, using no binary-state optimizer code.
Complete global input enumeration through H4 checks972050 input-word
histories over41066 distinct inputs. Independently replaying all
reported witnesses through H10 checks4037913 color-word histories.
There are84 direct ternary marginal cases over10508 words, and40
independent SAME-input rank paths over1224 numeric words. A forced
limit verifies UNKNOWN with no value. All ten optimizer runs complete.

After registration, do not rerun the standalone verifier merely to
refresh a summary: it rewrites the frozen lab and audit files. New
experiments should use separate output files and preserve unknowns.

The next analytic task remains397's joint missing-edge export/batch
rebate/terminal-reserve amortization, or an alternative geometry-aware
potential. The finite evaluator can disprove candidate inequalities
without selecting a different worst input at each rank. It does not
choose one deterministic word against all inputs or cover general
full-band entry constraints and cross-band compatibility. The main
matching objective and secondary uniform-INPUT expected TOTAL NlogN
existence question remain OPEN/ACTIVE. Every expectation above is
over WORDS;400's quadratic uniform-INPUT calculation is separate.
