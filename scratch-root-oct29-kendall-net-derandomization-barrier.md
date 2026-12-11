# Quantitative barrier for Kendall-net derandomization

2026-10-29. This note quantifies one specific failed route from the
Theta(N log N) randomized minimax result to a deterministic fixed word. It
uses the already proved rank-label Lipschitz fact: for a fixed word w, one
adjacent numeric-label transposition changes each of W and C by at most one,
so TOTAL changes by at most two.

## K1. What a finite net would need to prove

Let F subset S_N be a Kendall-distance R-net. If a selected word satisfies
TOTAL(w,y)<=K on every y in F, then the Lipschitz transfer gives

    max_x TOTAL(w,x) <= K+2R.                         (K1)

Thus an O(N log N) randomized/finite-family certificate could transfer to
all inputs by this route only if R=O(N log N).

## K2. Volume of a Kendall ball

Relative to a fixed center, every permutation is represented by its inversion
vector (e_1,...,e_N), 0<=e_i<=i-1, and Kendall distance is sum e_i. Dropping
the upper bounds gives

    |Ball_R| <= #{e_i>=0: sum e_i<=R} = binom(N+R,N).   (K2)

Therefore every R-net has size

    |F| >= N! / binom(N+R,N).                          (K3)

For R<=c N log N with fixed c, the standard binomial estimate gives

    log binom(N+R,N)
      <= N log(1+R/N)+R log(1+N/R)
      = O(N log log N).

Stirling's lower bound log(N!)=N log N-O(N) then yields

    log |F| >= N log N-N log log N-O(N).               (K4)

Consequently a net with the radius needed by (K1) has almost factorial
cardinality. A finite-family selection whose failure probability is driven
by a union bound over such a net needs q=Omega(N log N) moments/constraints,
which is precisely the regime where the tunable word law falls back to its
Pratt-type small-base cost. This is a quantitative obstruction, not merely
an assertion that the cover is "large".

## K3. Scope

K1--K4 rule out the simple strategy "select one randomized word that is good
on a Kendall net, then use rank Lipschitzness" as an O(N log N) deterministic
worst-case proof. They do not rule out a nonlinear cover, a source-specific
history argument, an adaptive derandomization that is still input-independent,
or a direct whole-history deterministic construction. The main objective
therefore remains open; this note closes only the finite-net interface.

No frozen verifier was modified. The estimates are elementary and all-N.
