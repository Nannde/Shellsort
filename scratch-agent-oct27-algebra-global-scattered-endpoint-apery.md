# Exact endpoint digit cost for paid scattered seed compilers

Date: 2026-10-27. Arithmetic tool for root's genuinely paid recursive
2/3-parent scattered-seed acquisition. This is not a pass-count saving
theorem or a new general Apéry principle; exact digit basis/positive
carrying is reused from the earlier aged-digital-basis result.

## SE1. Two actual near-H endpoints

Let H=2^h and suppose the actual gaps H, H+2^a, H+2^b are retained,
0<=a<b<h. Put d=2^a, K=H/d, E=2^(b-a). After dividing the subsemigroup
by d it is

    T=<K,K+1,K+E>,     E divides K.

For every 0<=s<K its exact Apéry entry modulo K is

    A_s=K[floor(s/E)+(s mod E)]+s.                   (SE1)

To prove it, write any positive representation modulo K in the coins
1,E. For a prescribed nonnegative total x, the minimum coin number is
floor(x/E)+(x mod E), by carrying E unit coins into one E coin. If
x=s+lK with l>=0, this number increases by lK/E, so the cheapest possible
nonnegative total is s. Every coin incurs an extra K, proving SE1.

For the in-between target g=H+2^v, a<v<b, let u=v-a. A positive multiple
z g is in the endpoint subsemigroup if and only if

    z+floor(z 2^u/K)
      >=floor(s/E)+(s mod E),
    s=(z 2^u mod K).                                (SE2)

Thus one can check each recursive helper 2^i3^j g by an integer digit
test rather than replacing its whole entry by the coarse conductor.
The exact normalized conductor is max_s A_s-K+1; SE1 gives it without
any shortest-path run. Full actual old semigroup membership can be
better, since it retains every previous paid helper as well.

## SE2. A higher endpoint together with the original PST unit

In the true PST entry, H+1 is always retained. If the most recent paid
higher endpoint is H+2^b, the same formula applies directly with
a=0,K=H,E=2^b. For the next lower endpoint H+2^a (0<a<b), define

    u=z mod 2^(h-a).

Then its multiple z(H+2^a) is already held in
<H,H+1,H+2^b> exactly when

    z+floor(z/2^(h-a))
       >=floor(u/2^(b-a))+2^a[u mod 2^(b-a)].       (SE3)

This separates the large physical quotient z from the short lower
digit modulo 2^(b-a). In particular helpers whose power-of-two exponent
is at least b-a lose this lower-digit cost. Helpers at each smaller
power-of-two exponent may still need many odd-3 levels. Counting that
lattice-point region by its bounding rectangle generally returns a
cell cost of order a(b-a); it does not on its own prove the desired
whole O(h^2/log h) bound. Root's exact semigroup skip has the additional
earlier helpers available, so this rectangular estimate is not a lower
bound on the real shared acquisition.

## SE3. Why this remains a constructive interface

The candidate recursion acquire(g) first checks membership in the actual
retained semigroup, recursively acquires 2g and 3g when missing, and then
executes one real matching g-pass. Formula SE3 supplies a closed-form
subset of those no-op tests using only the two known endpoint gaps.
Its use cannot skip an unpaid parent or omit an actual scan. Every
non-skipped helper continues to be charged by the real compiler.

The open counting problem is to exploit the current target's ADDITIONAL
smooth helpers jointly across the cell, beyond SE3. Merely citing the old
independent MP5 compiler yields an h(b-a) fee per endpoint and sums to
the quadratic logarithm; merely noting small finite counts does not
prove that exact shared positive closure removes that factor.

## SE4. Exact symbolic membership throughout a target's DFS

Let the completed endpoint valuations, together with the initial unit
valuation 0, be 0=v_0<v_1<...<v_l<h; adjoin the formal boundary h.
The actual entry semigroup is EXACTLY

    S_old=<H, H+2^(v_0),...,H+2^(v_l)>.

Every helper from a completed target was a positive integer multiple
of that target's final gap, so retaining these helpers adds no generator
to this entry semigroup. Old completed-target smooth helpers therefore
provide no extra final arithmetic beyond their endpoints.

For residue 0<=s<H, perform greedy division in descending order by the
denominations 2^(v_l),...,2^(v_0), and let D(s) be the total number of
coins. Positive carrying between denominations proves

    A_s=H D(s)+s.

Thus x is old-held exactly when floor(x/H)>=D(x mod H). This test takes
O(number of anchors) integer operations, with no H-dimensional table.

During the recursion for one current target g=H+2^a, its newly executed
helpers are m_1 g,...,m_q g. Let b be the nearest higher completed anchor
and M=2^(b-a). The true distance Mg is old-held. Compute the coin Apéry
distances d_r of <M,m_1,...,m_q> modulo M. Then the CURRENT full positive
semigroup membership test is exactly

    z g is held iff there exists 0<=r<M such that
         d_r<=z and (z-d_r)g is old-held.            (SE4)

For necessity, an arbitrary helper combination has multiplier
c=d_r+lM with l>=0. Its old remainder can absorb lMg because Mg is
old-held. Sufficiency is immediate. An infinite d_r is ignored. Thus
SE4 retains ALL positive combinations of current helpers; it is stronger
than checking whether one previous helper divides z or testing the old
entry alone. Each newly executed helper updates this one-dimensional
coin Apéry table by ordinary min-plus closure.

The independent driver scattered-digital-count-probe implements this
exact test. Every complete executed gap word agrees with root's full
physical-residue Apéry recursion for h=3..12 and spacings 2..6. It then
counts larger finite h without an exponential-size physical table.
For spacing h.bit_length(), counts at h=24,32,48,64,96 are respectively
159,279,657,1181,2742. These finite counts do not prove a quadratic
asymptotic lower bound. They provide a faithful compact arithmetic
interface on which a counting proof or a changed nonmultiple-parent
compiler can be developed. All actual helper passes remain paid.
