# Actual recursive extra swaps need not stay in the first short gap interval

2026-10-11. Independent exact counterexamples; shared manuscript unchanged.
Uses the recursive rank assignment from
`scratch-agent-pratt-recursive-green-length-lower-61.md`.

Let A_h be a complete affine birth band, M_h its maximum, and pi_h
the recursive Green input. Write E_h for the actual nongreen swaps
in its descending Pratt trajectory, with gaps strictly greater than h.
The following precise support claims are false:

* Every extra swap has q<2h.
* Every extra swap has q<3h.
* For a pure power of 3, every extra swap whose gap is a power of 2
  uses the first power of 2 strictly greater than h.

These are counterexamples about actual successful comparisons, not
about eligible inventory, negative source gates, or incompatible
stage maxima.

## Two exact events

The columns a,b give the original ranks at physical endpoints u,v
immediately before the actual successful comparison; v-u=q and a>b.
The LCA and its child labels refer to the original recursive rank tree.

| h | M_h | q | u | v | a | b | LCA cutoff | child labels |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1024 | 20137 | 2187 | 2482 | 4669 | 251 | 246 | 1536 | 5832,0 |
| 19683 | 536203 | 65536 | 123267 | 188803 | 285 | 269 | 52488 | 110592,0 |

In the first row 2187>2(1024). In the second row
65536>3(19683)=59049. Also 19683=3^9 and the first power of 2
above it is 32768, so the second event uses the second connector.
Both edges are absent from the fixed geometric Green schedule.
Their nonzero child birth coins are strictly greater than q,
confirming the strict old-old case of the LCA criterion.

At both events q exceeds the LCA cutoff. Thus the LCA node is still
live, the nonzero child has already retired, and the other token is
the node's original anchor. These examples also illustrate why an
accounting scheme confined to swaps within already retired common
subtrees omits actual old-pool payments.

The complete trajectories have respectively (C_h,E_h)=(3862,144)
and (107271,9882). These totals certify execution of the exact
registered recursive input; they do not establish an asymptotic
extra-cost lower or upper.

## Reproducible execution certificate

`verify_agent_pratt_recursive_long_extra_61.py` reconstructs A_h
using its exact affine recurrence, recomputes the semigroup birth
function through M_h, and builds the recursive rank tree and its
fixed Green gate schedule. It then executes every descending Pratt
pass with q>h on the occupied band endpoints.

For every pass it checks that all adjacent-chain inversions form a
matching and that every scheduled Green gate is actually inverted.
It swaps exactly those actual inversions, then verifies all adjacent
q-chain pairs are sorted. Consequently the recorded events are
successful comparisons in the actual q-sort, rather than decisions
from a shadow permutation. The band-restricted execution is the
autonomous component of the global protected trajectory.

The verifier asserts each listed five-tuple (q,u,v,a,b), computes
the original-rank LCA and its child labels, and checks the strict
nongreen criterion q<min(nonzero child births). It audited 36 and
54 passes respectively and completed successfully on 2026-10-11.
No frozen earlier verifier was edited.

## Scope

The examples reject the three particular support restrictions
above. They do not reject every possible constant bound on q/h,
and they do not show an extra factor log S. The remaining useful
question is how much of the multiscale source is actually activated
and paid, or whether the actual affine dynamics admit a closed
recurrence. Advancing an unproved constant support restriction from
2h to 3h to a larger numerical threshold would not settle that
question.
