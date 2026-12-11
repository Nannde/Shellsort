# Exact expansion of a paid full-chain acquisition

Let S be the exact retained additive semigroup before a pass of gap g, with
finite complement. Set

    M_g = { k >= 0 : k g belongs to S },
    H_g = N_0 minus M_g, and G_S(g) = |H_g|.

Every inversion along a physical g-chain has separation k in H_g. Counting
the larger endpoint and then its possible separation gives the valid bound

    W(Q_g on x) <= N G_S(g).

This is a bound on the complete literal insertion pass. It requires neither
2g sortedness nor a matching interpretation. Scans cost O(N) in addition.
The rough conductor substitute is G_S(g) <= floor((C(S)-1)/g).

There is an exact semigroup compilation of this price. Execute k g for the
members k of H_g, in decreasing order. Immediately before acquiring k g,
both 2 k g and 3 k g are retained: either their multipliers originally
belonged to M_g, or they occurred earlier in this decreasing list. Thus each
listed acquisition is fundamental and costs at most N shifts. No listed
target can become redundant: all generators added earlier in this
decreasing list are larger than the target, and nonnegative sums using
them cannot represent it. At the end g itself is held, and the final
semigroup is exactly S + g N_0. In particular the compilation uses
exactly G_S(g) fundamental acquisitions.

The 2026-10-28 refinement in scratch-root-oct28-weighted-ray-compiler.md
also preserves the complete ray-incidence vector. With finite physical
prices, its exact scan bill is sum_(kg<N,kg notin S)(N-kg), not merely
the bound N G_S(g). It proves equality of the corresponding minimum
weighted certificate prices without identifying actual scan costs of
the original and expanded words.

Consequently, a full sorting word with total exact genus price o(log^2 N)
would yield a fundamental sorting word of at most that many passes, starting
from the ordinary ideal {0} union [N,infinity). Conversely, the price of a
nonredundant fundamental acquisition is exactly 1. At the level of minimum
semigroup prices, general full-chain acquisitions and fundamental words are
therefore equivalent. This is a constructive reduction, not a lower bound.

The original full-chain word can have fewer scans than its expansion, and
its actual numeric shifts can be much smaller than this genus bound.
Improving a whole-history numeric bound remains strictly more flexible.

## Exact ordinary-ideal implementation

`scratch-route-global-positive-weighted-conductor.py` represents S below N
as a bitset and performs the full closure S + g N_0 by binary doubling of
the shift. No residue modulus is fixed. The fee counts missing multiples
of g exactly. Policies are explicitly exploratory; the script asserts no
asymptotic behavior. A conductor-only greedy score chooses nearly all
descending gaps. Restricting to the currently cheapest exact genus also
does not by itself discover the shared 2,3 dependency grid: its initial
choices populate a long top interval before its first useful division.

The next constructive object to optimize is the shared acquisition DAG,
with additive implications as well as the obligatory already-held 2g and
3g dependencies. Independent per-target genus expansions discard this
sharing and can reproduce the full quadratic logarithm.
