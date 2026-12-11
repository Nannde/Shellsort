# A pointwise paid divisibility normal form for complete Shellsort words

2026-10-17. Unregistered forward result. This is a reduction of the ALL-word
optimization domain, with actual successful moves W, key comparisons C and
scan count B. It does not settle their asymptotic optimum.

## The two-pass inequality

Let g divide h, g<h. For every distinct-key input x of length N,

    F_g F_h x = F_g x,
    W_(h,g)(x) <= W_g(x),
    C_(h,g)(x) <= C_g(x)+(N-h)_+.

Here pass order in a subscript is chronological. The state identity follows
because h-sorting acts within g-chains and preserves each chain's multiset.
The move inequality is the ordinary inversion potential separately in each
g-chain. The comparison inequality pays the entire extra h scan.

For a self-contained comparison proof, restrict to one g-chain of length m,
and write k=h/g. Let I be its ordinary inversion number and R its number of
strict prefix minima after the first position. Ordinary insertion costs

    C_1 = I+(m-1)-R.

For the k-pass write W_k for successful swaps and R_k for the total number
of insertions that reach their k-chain root. Thus

    C_k = W_k+(m-k)_+-R_k.

Consider one successful k-swap, exchanging a>b at positions i,i+k.
If t intermediate entries have value strictly between b and a, this swap
reduces I by exactly 1+2t. Its decrease in R is at most t+delta, where delta
is 1 only if a itself was a prefix minimum. To see the latter bound, any
prefix minimum lost strictly between the endpoints has value in (b,a),
and the prefix-minimum status of b is relocated from the right endpoint to
the left endpoint without a net loss. All other indices retain their status.

During insertion into an already sorted k-chain prefix, a at a nonroot
position has a smaller predecessor k positions earlier. Consequently delta
can occur only at a root swap. There are exactly R_k root swaps. Summing,

    R(x)-R(F_k x) <= sum t + R_k,
    I(x)-I(F_k x)-W_k = 2 sum t.

Substitution into the exact comparison identities gives the stronger bound

    C_k(x)+C_1(F_k x)
       <= C_1(x)+(m-k)_+ - sum t
       <= C_1(x)+(m-k)_+.

Empty/short chains contribute zero. Summing all g-chains proves the stated
N-h bound, since their k-pass scan counts total (N-h)_+.

## Compiling the whole word

A completed g-pass makes every later h-pass with g|h inert: every Shellsort
pass preserves held g-sortedness. Such an inert h-pass costs W=0 and
C=B=(N-h)_+.

Suppose h occurs after a proper divisor g in a word. Move that h immediately
before the earliest prior divisor g. At the new location the two-pass
inequality pays it out of the old g cost and the old inert h comparison cost.
The state after g is exactly the same as before the rewrite. Every intervening
and subsequent pass therefore sees its previous state. Thus the entire
rewrite decreases W and C pointwise and leaves B unchanged.

First remove repeated gaps after their first appearance; they are inert, so
this decreases C and B and leaves W and the output state unchanged. Then
process retained gaps h in decreasing numerical order, moving h as above
when necessary. This terminates and produces a linear extension of

    h precedes g whenever g is a proper divisor of h.

No previously repaired multiple k of h can be crossed: since k is also a
multiple of the target divisor g, its repaired position is before g already.
Moving h left only repairs its relations with smaller divisors. Other
relations with processed gaps are unaffected. This proves the normal form.

For arbitrary support the output state is identical, so the theorem applies
to intermediate macros as well as complete sorting words. A complete word
has gap 1 and can be cut immediately after its first 1 before normalization.
The normalized word still ends in 1. Gaps >=N can first be discarded.

For every fixed nonnegative alpha,beta,gamma, the compiler is pointwise
nonincreasing for J=alpha W+beta C+gamma B. Therefore the optimal worst-input
cost and the optimal expected cost under ANY fixed original-input law may be
minimized over repeat-free words respecting this divisibility partial order.
The same selected word simultaneously dominates the original on W,C,B;
there is no separately chosen maximizing input or word in the argument.

This is a partial order, not a numerical descending-order reduction. In
particular incomparable gaps can retain arbitrary order. Full support may
be assumed for moves alone by the existing insertion-before-final-1 theorem;
adding full support is not asserted free for comparison or scan objectives.

## Verification

The companion module implements literal insertion comparisons and the
compiler. The verifier exhausts the two-pass inequality at all sizes 2..8,
and every full-support permutation ending in 1 and every input at sizes
2..6. It also checks random arbitrary-support/repeated words at larger N.
All checks include actual output equality and simultaneous W,C,B monotonicity.
This finite check supplements the proof; it is not an asymptotic argument.
