# A paid prime-fold strip and the joint row sharing it still needs

2026-10-19. Positive actual construction, with its whole strip paid.
This supplies a simpler uniform alternative to the p-factor dyadic
complete-fold bill. It does not improve the global log-squared order.

Suppose an ordinary input genuinely holds p and R, p odd, R>=2, and
gcd(p,R)=1. Let H be a power of two at least (p-1)(R-1), so H and
every larger integer are old-held.

Start at h=H/2, then use h=H/4,...,1. At each dyadic h, use the genuinely
held 2h and p h orders. At the first row, 2h=H is old-held; at each
later row it is the preceding row's final actual order. Their
multiplier semigroup <2,p> has conductor
p-1. Before acquiring h, execute descending odd multipliers

    a_0=p,
    a_(t+1)=the least odd integer >=a_t/3,

until1, skipping held multipliers. For a_(t+1), its double is held
by2h and its triple is >=a_t, odd, and hence held by <2,a_t>:
3a_(t+1)-a_t is a nonnegative even integer.
There are O(log p) genuine matching acquisitions. All are real
passes and preserve the input's p order and every previous fold
order. A skip is determined from the actual retained semigroup,
so this is one fixed word independent of the numerical input.

In fact a_t is exactly the least positive odd integer >=p/3^t.
To see the induction,3a_t is itself odd, so3a_t>=a_(t-1) is
equivalent to3a_t>=p/3^(t-1). Therefore the exact row length is
L=ceil(log_3 p). Writing T=ceil(log_2((p-1)(R-1))), the finite
formal word has exactly LT passes, with no rounding constant:

    W <= (N/2) L T,
    C <= (3N/2) L T,
    scans <= N L T.

Vacuous passes may be deleted on each original length. These
finite bounds still pay all undeleted passes and use the real N.

This yields a valid complete ordinary fold with

    passes=O(log p log(pR)),
    W=O(N log p log(pR)),
    C+scans=O(N log p log(pR)).

The parameter-uniform constants are absolute. This rounded odd
anchor is necessary in this direct proof: a finite rectangle of
unrounded2,3 powers cannot silently declare its top3-parent held
merely from p-sortedness. Across dyadic rows
many gaps can coincide or become redundant and may be skipped;
the displayed bound pays every remaining actual acquisition, with
no worst-input reset. In a primorial CRT construction, summing
these independent paid digit folds still gives O(log^2 q) per key:
sum_i log p_i=log q. A strict gain would have to use actual shared
history between rows or digits; replacing this with a sublog(p)
matching pass count would contradict the modulus-two minimum-gap
floor, absent new cross-digit orders. This is the concrete shared
strip edge problem rather than an unpaid finite Pratt rectangle.

The standalone fresh ordinary validation
`scratch-route-global-construction-oct19-prime-fold-strip.py`
checked288 complete real histories,7452 genuine2g/3g-parent passes
and97947 actual successful shifts. It checked both true parents
before every pass, matching cardinality and final complete sorting.
The diagnostic is not an all-size asymptotic inference.
