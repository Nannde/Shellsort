# Long negative activations also occur with both own anchor nodes retired

2026-10-11. Independent exact counterexamples and source audit. No
shared manuscript or frozen verifier edited.

The live-anchor budget in
`scratch-agent-pratt-live-anchor-budget-61.md` controls all swaps whose
lower original rank has its own node still live. The residual class
has both endpoint ranks' own anchor nodes retired. This note shows
that the residual class itself does not satisfy q<2h or q<3h.
The events are actual negative moving-wire activations, so they also
belong to the inversion-source side of the fixed Green certificate.

## Precise actual events

For each event, a>b are the actual original ranks immediately before
the successful nongreen comparator at physical positions u<v.
The cutoffs c_a,c_b refer to the original nodes anchored at ranks a,b.
The moving-wire labels i,j are read after the pass's predetermined
Green matching, as in
`scratch-agent-pratt-fixed-green-source-upper-61.md`.

| h | q | u | v | a | b | c_a | c_b | i | j |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1024 | 2187 | 2968 | 5155 | 259 | 252 | 7776 | 6561 | 259 | 252 |
| 19683 | 65536 | 128259 | 193795 | 290 | 286 | 98304 | 262144 | 290 | 286 |

In both rows q<=min(c_a,c_b), so both own anchor nodes have already
retired. Also i>j, so the successful comparator is negatively oriented
in the moving-wire order. The first gap exceeds 2h, and the second
exceeds 3h. The second is again the second power-of-2 connector above
h=3^9: the first is 32768 and the actual gap is 65536.

These events differ from the long-gap examples in
`scratch-agent-pratt-recursive-long-extra-counter-61.md`, whose lower
anchors are still live. Thus separating the live-anchor class does
not restore either rejected short-gap restriction for the remainder.
No general constant bound on q/h is asserted or rejected here.

## Actual activation rank span is a valid but still loose source

Let N^- be the number of successful negative nongreen comparisons,
and define the actual source

\[
 A_{\rm act}=\sum_{\substack{\text{successful negative}\\
                            \text{nongreen comparisons}}}(a-b).
                                                               \tag{1}
\]

At a successful negative comparator the ordinary moving-wire inversion
increase is

\[
 1+2\#\{k:j<k<i,\ b<y_k<a\}\le2(a-b)-1.        \tag{2}
\]

Positive successful nongreen comparators each decrease this inversion
count by at least one. Since the initial moving state is the identity,
the same exact telescope as the fixed-source certificate gives

\[
 E_h\le N^-+B_--I_{\rm fin}
      \le2A_{\rm act}-I_{\rm fin},               \tag{3}
\]

where B_- is the sum of actual negative inversion increases.
This source reads actual activation and actual rank spans; it is not
a deterministic source for arbitrary outcomes.

Equivalently, if N_r^- counts successful negative comparisons whose
endpoint ranks straddle the boundary r,r+1, then

\[
 A_{\rm act}=\sum_{r=0}^{h-2}N_r^-.              \tag{4}
\]

Threshold projection commutes with compare-exchange, so each N_r^-
can be read from the corresponding binary projected trajectory with
the same fixed moving-wire schedule. Formula (4) is an exact tail
interpretation, not a bound on its activation multiplicities.

The tempting finite bound A_act<=C_h is false. The exact h=243
trajectory has C_h=741, A_act=1023, N^-=51, final moving inversions
1713, and E_h=57. Thus (3) gives 333, while the actual extra count
is 57.

For the exact h=19683 trajectory, C_h=107271, A_act=11254434,
N^-=8733, I_fin=17863350, and E_h=9882. The large source and large
terminal stock are both real; their presence emphasizes that a
matching ceiling needs cancellation of surviving stock or a sharper
bound on paid uptake. These data reject the particular inequality
A_act<=C_h; they do not disprove an asymptotic O(C_h) statement with
an unspecified constant, and no growth rate is inferred.

## Verification and remaining issue

`verify_agent_pratt_retired_long_negative_counter_61.py` independently
reconstructs the complete bands, semigroup birth function, recursive
rank assignment, and fixed Green schedule. It executes Green gates
first within each pass, then all remaining adjacent-chain comparators.
It checks the original actual inversion set is a matching, all Green
gates are forced, and every pass output is sorted on its occupied
q-chains. Consequently it reproduces the actual trajectory.

It records both events with their own-node cutoffs and moving-wire
orientations, computes the actual source (1), verifies the boundary
identity (4), and counts final moving-wire inversions independently
with a Fenwick tree to check (3). The script completed successfully.

Neither N^-<=C_h nor a matching bound on the source that is consumed
before the terminal phase is proved here. Controlling negative
activation count and the subsequent paid uptake remains the analytic
task after the exact live-anchor ceiling.
