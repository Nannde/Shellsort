# Full spatial-gradient convex order along an ordinary Shellsort history

Research scratch, 2026-10-17. This is an all-input structural theorem, not a
claim of an improved asymptotic sorting bound. Registered files are untouched.

Let `x` be an ordinary permutation of `0,...,n-1`. Extend it to the integers
by `X(i+n)=X(i)+n`, and put `v(i)=X(i)-i`. For an integer spatial shift `a`,
write

    d_a(i)=v(i)-v(i+a),     i modulo n.

The extension is a real rank-separated repetition of the original input.
An actual standard insertion gap-sort acts independently within its copies:
keys from an earlier copy are all smaller than keys from a later copy. Hence
its infinite output is exactly the same rank-separated repetition of the
actual ordinary output. No artificial periodic worst-case reduction is used.

## Theorem 1: simultaneous gradient convex order

After any actual gap-sort, the new vector `d'_a` is majorized by `d_a`, for
every integer `a`. Thus, simultaneously for every convex real function `phi`,

    sum_i phi(d'_a(i)) <= sum_i phi(d_a(i)).

In particular, every signed stop-loss inventory

    G[a,t](x) = sum_(i mod n) max(v(i)-v(i+a)-t,0)

is nonincreasing, for every real strike `t` and every spatial period/shift.
The theorem includes arbitrary actual input length and is not restricted to
the retained-modulus-periodic affine subfamily.

Proof. For any two finite sequences, sorting both by the same chain partition
does not increase `sum phi(A(i)-B(i))`. This is the convex Monge rearrangement
inequality: if `A(i)>A(j)` and `B(i)<=B(j)`, uncrossing these two entries of
`A` cannot increase the sum; repeated uncrossing yields equally sorted chains.

Apply this with `A(i)=X(i)` and `B(i)=X(i+a)-a` on an interval containing many
whole periods, sorting each of its residue chains modulo the actual gap.
Both arrays have uniformly bounded displacement from `i`. Consequently,
finite-chain sorting differs from infinite-chain sorting only in a bounded
number of sites at the two interval ends. The number of exceptional sites
and all their values relative to `i` are bounded independently of the number
of periods. On the interior, sorting commutes with integer translation, so
the two outputs are `X'(i)` and `X'(i+a)-a`. Divide the rearrangement inequality
by the number of periods and let it tend to infinity. The bounded boundary
error vanishes. This proves the convex inequality. Both gradient vectors sum
to zero; the equivalent partial-sum criterion proves majorization. QED.

For each fixed shift this also supplies a doubly stochastic transfer from
the old gradient vector to the new one, simultaneously witnessing all
strikes. A different shift may require a different transfer; no common
coupling across shifts is asserted.

## Theorem 2: exact ordinary successful-move occupation

For an actual gap `g`, let `I[a](x)` count `i mod n` such that
`X(i)>X(i+a)`. Then

    W_g(x) = sum_(k>=1) I[kg](x).

These are exactly the inversions in the actual `g`-chains. No inversion
crosses between the rank-separated copies. Only finitely many terms are
nonzero, and terms with `a>=n` vanish for an ordinary input.

All `X(i)-X(i+a)` are nonzero integers for `a>0`. Therefore two exact signed
representations are available:

    I[a] = G[a,a]-G[a,a+1]
         = G[a,a-1]-G[a,a].

After the gap-sort, `X'(i)<X'(i+kg)` for every positive `k`. Both inventories
in either representation vanish. Writing `Delta G=G(before)-G(after)`,

    W_g = sum_(k>=1) (Delta G[kg,kg]-Delta G[kg,kg+1])
        = sum_(k>=1) (Delta G[kg,kg-1]-Delta G[kg,kg]).

Every individual `Delta G` is nonnegative by Theorem 1. For each physical lag
`a`, its first executed divisor gap makes these inventories zero permanently;
no later actual pass can repurchase them. This is an exact positive/negative
common-inventory accounting of the successful moves of the whole word.

The signed refunds cannot presently be discarded: replacing them by zero
returns a potentially large initial hinge bank. The cross-shift compatibility
needed for a small all-input bank, or a uniform leading merger bound, is not
proved here. The present result is a stronger structural input for that task.

## Finite independent check

The companion new script exhausts all ordinary permutations through length
7, all legal single gaps, all spatial shifts modulo the actual input length,
and every majorization partial sum. It also checks both exact signed move
identities and permanent zero for all multiples of each executed gap. These
checks illustrate the theorem; the proof above is independent of their size.

## A q-chain spacing entropy with a uniform leading initial bound

Assume the actual input holds q-sortedness. Put

    d_i = X(i+q)-X(i) > 0,
    E_q(x) = (1/q) sum_(i mod n) d_i log(d_i/q).

The average spacing is q, since the displacement is periodic. Jensen gives
`E_q>=0`. Theorem 1 applied at shift q, to the convex function
`t -> (q-t) log((q-t)/q)` on `t<q`, proves that `E_q` is nonincreasing
under every actual complete pass. q-sortedness is retained throughout.

If the input also holds R-sortedness and gcd(q,R)=1, let
`c=(q-1)(R-1)` be the conductor of `<q,R>`. Every inversion has physical
span less than c. Thus `|v(i)|<=c-1` when c>0, and

    d_i/q <= 1+2c/q <= 1+2R.

Using positivity and `sum d_i=nq`, this gives the ALL-length bound

    0 <= E_q(x) <= n log(1+2R).

Its coefficient of log R is independent of q. The q=1 or R=1 case is
already sorted and has zero entropy. The conductor estimate intentionally
uses a safe bound; no sharp displacement constant is needed.

The entropy vanishes on a q-periodic affine displacement. It can therefore
measure spatial variation omitted by a q-periodic displacement model while
retaining an initial budget of the right size for an asymmetric merger.
There is currently no proof that it pays the additional successful moves.

Strict equality in a complete-pass convex rearrangement has a useful
interpretation. For strictly convex spacing cost, zero production requires
the order comparisons of `X(i)` and `X(i+q)` to agree along every g-chain.
Otherwise one discordant pair per repeated period incurs a strictly
positive Monge uncrossing loss. The canonical zero-charge sorting maps of
these two arrays must then coincide, so the actual old-position to
new-position transport sigma obeys

    sigma(i+q)=sigma(i)+q.

Conversely, this equivariance merely permutes the spacing multiset and
gives zero entropy production. This equality case concerns the motion;
it does not assert that the original input itself has period q. A
quantitative stability estimate strong enough to pay defect motions is
still missing. In particular, the equality case alone supplies no move
bound and is not an asymptotic breakthrough.
