# A single whole-history budget for rank-bottleneck improvements

2026-10-27 solo continuation. Unregistered, not Lean verified.
This uses an elementary incremental minimum-spanning-tree argument;
no novelty is claimed for that graph algorithm or logarithmic charging.
It pays an explicit additional class of ACTUAL moves, not all moves.

Fix the original distinct numeric ranks0,...,N-1, N>=2. At every
successful microexchange of ranks a>b, insert an undirected edge
between these SAME numeric labels with weight delta=a-b. The graph
retains all earlier successful exchanges, across all bands, parent
compilations, and arbitrary complete insertion passes. Failed comparisons
do not insert edges. For disconnected pairs define bottleneck=N;
otherwise define

    b_t(a,b)=min_(earlier paths a~b) max_(edge e in path) weight(e).

In particular a long path of small-rank edges can have small bottleneck;
no bound on its length or confinement to [b,a] is implied.

## Exact paid potential

Start with an artificial spanning tree on all ranks, all its edges of
weightN. These edges are only analytical bookkeeping, never executed.
Maintain a minimum spanning tree T of the artificial tree plus all
actual historical edges. For the next edge of weightdelta, the maximum
tree-edge weight along its unique endpoint path equalsb_t(a,b).
If delta<b_t, replace a maximum-weight edge on that path by the new
edge. Otherwise retain T. The usual cycle-exchange proof shows the
updated tree is still minimum. Equivalently this can be proved directly
by comparing all cuts of the old tree. Artificial edges ensure the
maximum-path value isN exactly when the real historical graph disconnects.

With Phi(T)=sum_(e in T) ln(weight(e)), each actual event contributes
exactly ln(b_t/delta) ifdelta<b_t, otherwise0. The analytical initial
Phi=(N-1)lnN and terminalPhi>=0 give, for ANY actual exchange history,

    sum_actual_events max(0,ln(b_t/delta)) <=(N-1)lnN.   BRN1

For any fixed lambda>1, the number of events satisfying
b_t>=lambda*delta is therefore at most

    (N-1)lnN/lnlambda.                                BRN2

No matching hypothesis is required for BRN1--2. Every microexchange
is processed in the literal algorithm's order. Within-pass edges may
affect later events in that pass; pre-pass bottlenecks CANNOT be substituted
for these sequential bottlenecks in BRN1 without a separate argument.

## Consequence for the complete Gray family's unpaid term

Use CT1's actual compiled Gray word, and lambda=2. Let R*_H consist
only of original nonexceptional thin successes (delta<H) that were
inside one old component at whole-pass entry AND satisfyb_t<2delta
immediately before their microexchange. CT1's R_H outsideR*_H is
paid by BRN2 on the ONE global history. Thus

    W_compiled <= sum_H R*_H+N floor(log2N)+(N-1)log2N
                +(N/2)[B²+log2B ceil(log3B)]ceil(log_BN).  BRN3

All previous comparisons/scans and held-entry obligations remain.
The remaining event has an actual earlier numeric-key path whose
every edge has rank span<2delta. This is a stronger description than
arbitrary old connectivity. It does NOT prove that the event is local
in physical space or in one numeric interval, or bound repeat traffic
on that path. BRN3 is not a new global asymptotic upper until that
remaining class is bounded. The complete family's scans remainquadratic.

The exact computation below records products or rational ratios for
finite verification; floating logarithms are not needed to certify
the bound. The logarithmic inequality is an all-size proof, not an
extrapolation of observed bottleneck reductions.

## What remains at numerical span one

For delta=1, an unpaid event has integerb_t<2, henceb_t=1. Every
edge on its historical path joins adjacent numeric labels. The only
path of such edges between a and a-1 must contain that very pair.
Thus EVERY remaining unit-span event is a repeat of a directly
exchanged numeric pair. This conclusion is about original numeric
key identities; their physical positions may have changed arbitrarily.
For delta>1, bottleneck<2delta does not imply a direct repeated pair.

The same proof can be localized in WEIGHT without resetting history:
cap all historical/artificial edge weights at an integerK>=2. Then
the exact accumulated sum is
sum max(0,ln(min(b_t,K)/min(delta,K)))<=(N-1)lnK.
It is one capped historical tree budget, not one fresh budget perband.
This may be used to pay only improving events below a prescribed rank
scale; summing it independently over allK would generally lose a log.

## Fresh scope-specific checks

verify_root_oct27_historical_bottleneck.py replays all16saved complete
compiled Gray histories in literal microexchange order. It updates an
integer-weight tree, verifies the exact identity
tree_product * product_of_improvement_ratios = N^(N-1) at EVERYevent,
and checks2^(number_of_factor2_improvements)<=N^(N-1). For N<=64 it
independently maintains the ALL-PAIRS minimax distance matrix via an
edge-insertion recurrence and checks every returned bottleneck. Larger
N uses the tree certificate plus the all-size cycle proof.

AtN256 forB2,4,8,16 the old CT1 R values1073,991,865,644 reduce to
658,631,562,423 respectively. The newly paid counts415,360,303,221
are subsets of one whole-word BRN2 budget. This is finite calibration,
not a bound on arbitrary remaining traffic. Every remaining unit event
is also checked against a literal earlier occurrence of the same pair.
Saved scratch-root-oct27-historical-bottleneck-audit.json. The remaining
mixed-rank short-path recurrence still has no proved useful total bound.
