# Decorated inverse matchings as a constrained monomer-dimer partition

2026-10-17. Positive exact capacity identity; not a wholeword fee bound.
This is intended for the live common-rank recording proof, not a new
single-pass scalar bank or a claimed complexity improvement.

Fix one actual output Y of a complete matching g-pass. Every genuine
inverse swaps a matching of adjacent sites on each g-chain. For any
selected inverse matching M give each successful swap one independent
binary decoration. The weighted fiber is therefore sum_M 2^|M|, with
additional true-entry retained-order restrictions imposed on M. Removing
those restrictions only increases this positive partition.

On one g-chain with m vertices, the unrestricted partition obeys

    P_0=P_1=1,       P_m=P_(m-1)+2 P_(m-2),
    P_m=(2^(m+1)+(-1)^m)/3 <=2^m.                       (IP1)

The recurrence chooses whether the last vertex is unmatched, or matched
to its neighbor with two possible decorations. Thus ALL inverse choices
AND the independent success bits together fit at most m bits of capacity.
This is the correct decorated object: one two-key comparator has three
decorated preimages of its ordered output (one inert, two active), so
ordinary swap/no-swap reversibility alone does not pay its active weight.
For a finite ordinary array, multiplying IP1 over the true g-chains gives

    sum_(all inverse adjacent matchings) 2^|M| <=2^N.     (IP2)

No matching parents are inferred from arbitrary M; IP2 deliberately
overcounts all matchings and thus safely bounds the actual inverse fiber.

There is an explicit local code behind IP1: parse each g-chain from its
left end, encode an unmatched vertex by0, and a selected adjacent dimer
with its two decoration choices by10 or11. The tile lengths equal the
number of physical vertices consumed, and the three codewords are prefix
free. Parsing from the left uniquely recovers the inverse matching and
all success decorations. Hence an m-vertex chain maps injectively into
binary words of length m. This code by itself cannot be reused at another
gap; its physical bit cells are specific to this pass's chain partition.
Reusing them across the global trie is the missing common recording step,
not a consequence of ordinary local reversibility.

Root's exact inverse-fiber 2CNF retains additional entry order R. An
inverse variable b_i can be1 only together with its required neighbors
under the corresponding implications, and certain pairs are excluded.
If the same output also holds g-R, unit propagation b_i=>b_(i+R) and
the finite boundary force every b_i=0. Then the decorated partition is
exactly1, not merely exp(O(N)). In the defective case a selected run can
terminate only at a true g-R inverse site; the numeric ranks along that
run must form an increasing list below the terminal key. These constraints
must be preserved when estimating the restricted monomer-dimer partition.

The missing wholeword step is a joint bound on how often real vertices
belong to nontrivial inverse components after reverse elimination through
the SAME global residue trie. Multiplying IP2 independently at every gap
would cost NP and lose the target. Likewise, bounding each defective run
by q ignores repeated terminal use. A viable encoding must let zero-fiber
regions propagate through parent-child retained constraints, while charging
the remaining components to one shared rank-row or trie record.

The weighted rank partition PC1 from partition-carry.md and IP1 are
complementary: PC1 sums coherent numeric input orders, while IP1 describes
the finite decorated ambiguity of one actual inverse checkpoint. It is
not legitimate to multiply unrelated worst-output IP partitions and call
the product the actual full-rank path partition. The common intermediate
outputs and the actual initial R constraints stay inside the summation.
