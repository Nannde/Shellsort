# Uniform long-gap pruning of the ordinary TG word

2026-10-19. A new arithmetic simplification of the actual compiled
tail-band construction. This does not bound the mixed thin work and
does not claim a new global asymptotic order. No frozen file is changed.

Let H,C be powers of two, H<C. Start from any ordinary input retaining
every lag >=C and execute the reflected bit-reversed Gray restriction
to [H,C). Write

    T = {2^v,3*2^v : v>=0}
        union {2^v(2^k+3) : v>=0,k>=1}.

EVERY pass g>=2H with g outside T is already held before its turn.
Deleting all such complete passes preserves the array at every remaining
checkpoint for every original input. This is an arithmetic retained-order
statement, not a diagnosis of zero cost on sampled inputs.

## The earlier odd parent

For two distinct Gray colors, let j be their first differing LOW bit.
The earlier color is the one whose bit-prefix xor through j is zero.
This follows by induction from G(2m)=2G(m),2 reverse(G(m))+1.

Fix v=v_2(g), and normalize n=g/2^v. Before this odd-color layer, every
physical multiple of 2^(v+1) that is >=H is held: it either occurred in
an earlier higher-valuation layer or belongs to the old tail. If
2^v>=H, all positive normalized even lags are held. The odd layer has
3 first (if present), then 1 later; after 3 every odd >=3 is a sum of
3 and a held even lag. Only normalized 3 and 1 need remain, both in T.

Otherwise h=H/2^v=2^r>=2. We prove that an odd n>=2h outside the form
2^k+3 has an EARLIER odd color a satisfying

    h<=a<n,       n-a is even and >=h.              (LP1)

Then the actual retained orders 2^v a and 2^v(n-a) imply g held.

If n has at least two set bits at positions >=r, choose a set bit j
whose lower-bit population is even. Among two successive such set bits
the lower population parity flips, so one is available. Put a=n-2^j.
Another high bit remains, hence a>=h; n-a>=h. At the first differing
bit j, a has prefix xor zero and is earlier.

If n has exactly one high bit, write n=2^k+t with 0<t<h odd. Since
n>=2h, k>=r+1. If popcount(t) is odd, put a=2^(k-1)+t. At the first
differing bit k-1, the prefix xor of a is zero. Its difference from n
is 2^(k-1)>=h, proving LP1.

If popcount(t) is even, then t>=3. When t!=3, put a=2^(k-1)+3.
The odd color 3 precedes every other odd low-bit pattern: if the other
pattern is 1 mod4 the first differing bit is1 and 3 has prefix xor0;
otherwise the first additional set bit above bit1 has prefix xor0 on
the 3 side. That first difference occurs below k-1, so a is earlier
than n. Also n-a=2^(k-1)+t-3>=h. Only t=3 is left, exactly the allowed
form 2^k+3. For h=2 the even-popcount low case is empty.

All parents are inside the actual normalized band and smaller than n;
no negative generator or subtraction closure is used. LP1 uses
subtraction merely to specify the two POSITIVE true parents whose sum
is g. Deleting a certified-held pass inductively preserves these same
orders and therefore every later input array.

## Effect on the full compiled word

The TG5 exception replacement has gaps 2^v3^t only. Its exact checkpoint
map is the original complete exceptional pass, so the same pruning
remains valid in the compiled literal word. For B a power of two and
the full bands H=B^j, the support after pruning is contained in

    <2,3> union T union union_(j>=1)[B^j,2B^j).      (LP2)

The j=0 window contains only1, already smooth. The first two families
have O(log^2 t) elements <=t, uniformly in B and N. All dense support
has been confined to the short physical window [H,2H) of each band;
its long source-acquisition portion belongs to one fixed sparse family.

For B>=32 neither13 nor17 occurs in LP2. They are not smooth, their
odd parts minus3 are10 and14 rather than powers of two, and every dense
window starts at least at B. Thus the complete compiled/pruned word
omits the SAME two coprime gaps, uniformly in growing B.

As a genuine all-input calibration, if the ENTIRE actual compiled
history has numeric rank span1 at every success, the omitted 13 and17
orders already held at its original input: another unit exchange
cannot change a physical comparison at either omitted gap. Their
positive semigroup has conductor (13-1)(17-1)=192, so the input retained
all lags >=192. Every unit success deletes exactly one ordinary inversion,
and the complete word sorts; hence

    W_all-unit = Inv(entry) <= 191 N.               (LP3)

This pays the whole all-unit history, including source acquisition and
all bands, with no factor B or number of bands. It does NOT apply to a
selected unit subhistory inside a mixed history. A few nonunit events
can change omitted-gap comparisons and their regeneration must be paid.

In particular LP2 is NOT a uniformly sparse support: at the top of
each dense window its counting density is about1/2. The linear signed
initial capacity in root's sparse-support SS2 or general small-epsilon
additive-length bank cannot be inferred from the omitted pair alone.
The exact mixed correction/inside refund remains an unpaid whole-word
quantity. The next target remains that real mixed fee, not LP3 in
isolation.

The fresh companion checked 71481 explicit earlier-positive-parent
certificates through C4096, then 216 genuine ordinary compiled histories
with 2784 deleted zero passes and 13279 retained successful shifts.
Every remaining checkpoint array agreed exactly. These validate the
all-size proof and do not estimate the unpaid mixed cost.
