# Positive multiparent lifts and the actual acquisition cost

2026-10-19. Active construction work, not a completed asymptotic bound.
This note retains ordinary insertion passes, all scans, and actual held
orders. It records an alternative to the inverse-three single lineage.

## MP1. A single free parent gives a one dimensional tube

Suppose a complete ordinary input is already `p g` sorted, with fixed
integer p>=2. Choose an integer a>=2 coprime to p. Execute

    a^J g, a^(J-1) g, ..., a g, g,

where a^J g>=2R and the actual initial permutation has displacement at
most R. The first pass is vacuous as an inversion pass: an inverted
pair cannot have physical separation >=2R. Global hard displacement
does not increase under an inverted transposition.

At the entry to each later h-pass, both `a h` and `p h` are genuinely
held. The first follows from the preceding completed pass; the second
is a positive multiple of the originally held `p g`. Any normalized
runner distance belonging to the additive semigroup <a,p> is ordered.
Only its finitely many positive gaps can be entry inversion distances.
Each pair in the complete h-pass swaps at most once, so each key has at
most twice the number of semigroup gaps as successful partners. For
fixed a,p this pays every pass by O(N) moves AND comparisons, with
O(log(2+R/g)) passes. The literal block ends at the exact g-sort of its
actual entry, since all its gaps are multiples of g.

For (a,p)=(2,3), the only missing positive distance is 1. For (3,4),
the missing positive distances are 1,2,5, giving degree at most six.
Thus a free 4g parent has the same constant order of acquisition cost
as a free 3g parent, although the intermediate passes need not be
matchings. For variable p, the constant is not uniform: with a=3 it
can grow proportionally to p. A held large multiple cannot silently
be treated as a free small multiple.

## MP2. Two genuinely held parents permit several fresh lifts

Let q be divisible by four. Suppose q itself and two old gaps p_i,p_j
are held, with

    4q <= p_i,p_j < 6q,       p_i+p_j = 0 mod 4.

Let s=p_i+p_j. Choose any integer g in [3q,4q) satisfying

    4g = s mod q.

There are exactly four choices, spaced q/4 apart. Each satisfies

    4g = p_i+p_j+m q,         m>=1.

The nonnegative coefficient is a numerical fact: 4g>=12q>s.
Positive sums of held gaps are held, including in the finite array;
therefore 4g is truly held before acquiring g. MP1 with (a,p)=(3,4)
gives its exact complete g-sort in O(N log(2+R/q)) total work.

All four choices have exactly the same legal parent certificate. A
uniform choice among them supplies two independent bits conditional
on the old gaps. This is absent from the invertible inverse-three
recurrence. Pairing old gaps whose classes modulo four are opposite
can supply many such requests, with old parents allowed to be reused.
No independence or Fourier statement about an entire reused family
follows merely from these individual certificates.

The numerical intervals can be shifted by fixed absolute multiples
of q. More generally, held parents with sum s divisible by an integer
p dividing q give p lifts in any interval of length q, provided its
lower endpoint ensures p g>=s. Their true parent is p g. MP1 remains
constant cost only when p stays bounded.

## MP3. Two dimensional multiplicative sharing

For an odd held anchor K, write g(a)=K+a, 0<=a<K. If g(2a mod K) is
held, then

    2g(a)=g(2a mod K)+m K,     m>=1.

The same identity holds with 3 instead of 2 and nonnegative m. Thus a
rectangle a_(u,v)=2^u 3^v A mod K, 0<=u,v<b, can be acquired in reverse
coordinate order. Once its two outer strips have been acquired, each
interior g has both 2g and 3g already held, so its direct g-pass has
constant participation. The strips themselves need only the single
parent tube MP1; one corner can be obtained by the honest first moment
kernel at cost O(N log^2(2+R/K)). For D root rectangles and
t=log(2+R/K), this gives the actual upper bound

    O(N D [t^2+b t+b^2]).

All terms include scans. Repeated gaps can be omitted, and every
parent deadline is respected. The bound by itself gives no uniform
dispersal certificate for these multiplicatively related residues.

## MP4. The unresolved use of the fresh lift bits

The purpose of MP2 is not to label its D new requests independent.
They share parents and hence their high frequency characters can be
correlated. Any useful construction must prove a joint statement for
the actual reused parent graph. In particular, conditioning only on
old Fourier bounds need not control the conditional means within
classes modulo four.

Constant size parents also permit only a constant decrease in the
physical scale per layer. A weak Fourier certificate with
D~log(q)/loglog(q) may require polynomially logarithmic first moment
or hard cap over q; then MP1 has loglog(q) passes per request. Simply
multiplying these costs over logarithmically many scale layers still
returns the quadratic logarithm. A final improvement needs actual
shared service between requests or a sharper whole history admission,
not just the additional two bits in one request.

This note therefore preserves a legal source of new randomness and a
precise deadline respecting compiler, while leaving the necessary
whole history service bound explicitly open.

## MP5. Uniform logarithmic price for a growing odd parent multiplier

The direct <2,p> genus price in MP1 is unnecessarily large when p grows.
There is a uniform standard matching compiler with logarithmic p cost.
Assume an odd p>=3, genuinely held p g, and actual hard displacement R.
Let A be the least integer with 2^A g>=2R. The latter gap is held
vacuously on this actual state; infinity-norm nonexpansivity preserves
the same hard cap throughout.

Process h=2^(A-1)g,...,g in that order. At the entry to its subword,
2h was genuinely established by the preceding subword, and p h is
held as a positive multiple of the retained p g. Since <2,p> contains
every normalized integer >=p-1, choose B with 3^B>=p-1. Then 3^B h
is held. Execute

    3^(B-1)h, 3^(B-2)h, ..., h.

Each pass has its true double (a multiple of 2h) and its true triple
(the preceding held helper). All its successful comparisons are
therefore matching. The last pass is h itself, so the subword is an
exact complete h-sort, including its endpoint for arbitrary external
keys. No fresh input or intermediate optimization is used.

Every nonzero pass costs O(N) including its own scan. Hence the full
g acquisition has the uniform total upper

    O(N log(2+R/g) log(2+p)).

One may omit helpers already above the retained hard cap, giving the
smaller triangular rectangle with inner depth bounded by
O(log min(p,2R/h)+1). Independently taking the original short Pratt
compiler gives the combined uniform bound

    O(N log(2+R/g) min(log(2+p),log(2+R/g))).

This improves the overcoarse O(p) coefficient in an individual lifted
request. It does not remove the second logarithm when log p is itself
comparable to the remaining depth, or provide fresh independent Fourier
samples from shared parents. Root confirmed its scope before inclusion.
