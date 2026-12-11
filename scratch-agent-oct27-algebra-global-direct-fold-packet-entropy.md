# Packet entropy for complete two-sorted folds in a strict valuation row

Date: 2026-10-27. A positive extension of the existing matching row
packet argument to actual nonmatching complete-insertion folds. It pays
repeated partners by a genuine degree factor and does not claim the
whole ordinary row fee is settled. No frozen audit or shared index changes.

## FP1. Actual word and fixed original packet

Take one actual row of complete-insertion gap passes with STRICTLY
decreasing 2-adic valuations. Each pass g is genuinely 2g-sorted on its
actual entry. Suppose its entry g-runner inversion graph has maximum
degree at most U, uniformly over the row. For example true 2g and odd
ell*g orders imply U<=(ell-1)/2. Every pass is the full ordinary g-sort,
not an arbitrary comparator layer or a freely substituted merge network.

Fix ANY set I of k original named keys at the row's actual entry. Let
W_II count actual swaps in this row whose two named keys both belong
to I. Then

    W_II <= (U/2) k log_2 k,                       (FP1)

with value 0 for k=0 or 1. All I/outside and outside/outside swaps in
the real passes are retained in the proof. No independent packet entry
or separate per-pass worst input is introduced.

This does not authorize unrelated outside transport between folds. The
strict valuation premise is a property of the whole actual row. Such
extra transport would need its own paid reset/import argument.

## FP2. A complete fold is a bipartite bounded-degree interaction graph

Standard g-insertion is adjacent insertion along each original g-runner.
It swaps each entry runner inversion pair exactly once and swaps no
other named pair. True 2g-order means entry pairs at even runner distance
are ordered. Therefore the whole fold's named-key swap graph is
bipartite, its two colors being the two ENTRY parity classes in that
runner. Equivalently every edge's entry positions have opposite bit v,
where v=v_2(g), and agree in all lower bits. The graph degree is at
most U. This holds even if an individual key moves through U partners.

This whole-fold graph is used instead of applying the old matching
single-gate ancestry lemma. During a nonmatching fold, current supports
can overlap, so that old lemma cannot simply be reused gate by gate.

For the stated odd-parent example, a key cannot have both an incoming
and an outgoing entry inversion: composing them would yield an even
runner-distance inversion, forbidden by 2g-order. Every key is a source
or sink. Only odd distances less than ell can be missing, so its total
degree is at most (ell-1)/2, not twice that number.

## FP3. Safe over-union supports and the doubling payment

At row entry assign each I-key its own singleton origin label, including
its original physical position; assign every other key the empty set.
At a complete fold, form each connected component C of its ACTUAL
named-key swap graph. Replace every key support in C by the union S_C
of all entry supports in C. This is an analytical over-union, not an
executed operation, paid gap, or substituted output. It can only add
ancestry information. It preserves containment of every I-key's own
origin and never decreases any support size.

Inductively, immediately before a valuation-v fold, every support origin
has the same residue modulo 2^(v+1) as its carrying key's entry physical
position. Earlier folds had valuation strictly greater than v. All
positions and all support origins in one of their interaction components
agree modulo that earlier gap's 2-adic divisor, which is divisible by
2^(v+1). Assigning a union to the component therefore preserves the
required lower residue for this fold. Real key motion also preserves it.

Consequently, within C, the two entry color unions S_0 and S_1 are
disjoint. Choose a color alpha with |S_alpha|<=|S_(1-alpha)|. Every
I-key of that color has its old support contained in S_alpha. If this
color contains an I-key, its support is nonempty, and its new support
S_C=S_0 union S_1 has at least twice its old size. Its logarithmic
potential therefore rises by at least 1.

The number of actual I/I edges in C is at most U times the number of
I-keys of color alpha: every I/I edge has an endpoint in that color,
and its total graph degree is at most U. If no I-key has that color,
there are no I/I edges. Thus

    W_II(C) <= U * increase of
                    sum_(named key in I) log_2 |support(key)|.

This doubling argument already proves the U k log_2 k version. For the
stated sharper factor 1/2, let n_0,n_1 be the I-key counts of the two
colors and m=min(n_0,n_1). Choose m I-keys from each color and pair them.
Writing a=|S_0|,b=|S_1|, each chosen pair's support-size product increases
by a factor at least (a+b)^2/(ab)>=4. Thus their combined logarithmic
potential rises by at least 2m. All other I-key supports have nonnegative
increase. The component's I/I edge count is at most U m, so in fact it
is at most (U/2) times the total logarithmic increase. If m=0 there are
no I/I edges and no division by a zero union is used. Sum over real
components and folds. Initial potential is 0 and final potential is at
most k log_2 k, proving FP1 with its sharper constant.

## FP4. Immediate ordinary rank-packet consequence and remaining fee

Partition the original named ranks into consecutive packets of at most
d keys, using ANY one offset chosen only for analysis. Summing FP1
over these fixed original packets gives

    W_internal <= (U/2) n log_2 d.                  (FP2)

This bound includes arbitrary actual outside-key participation WITHIN
the stated strict-valuation row. If D_row is the sum of original rank
spans of ALL actual swaps in that row, averaging a packet offset gives
the usual coarse count <=D_row/d. Since FP2 holds for every offset,

    W_row <= (U/2) n log_2 d + D_row/d.             (FP3)

The rankspan sum is the real common-history quantity. In fact the
ordinary squared-displacement drop at a swap of physical gap g and
rank span delta is exactly 2g*delta. Thus if every gap in the row is at
least G,

    D_row <= actual_Q_drop/(2G).

For OP, U=(ell-1)/2; choosing d polynomial in h makes the internal term
O(n ell log h), the desired n t ell scale when t is of order log h.
The coarse term is NOT free. No bound proving it can be absorbed for
the complete OP ordinary row is asserted. A common paid potential,
rank-neighbor import estimate, or larger actually affordable packet is
still needed before FP3 becomes a complete PST price theorem.

FP1--3 are all-size actual-input statements; they do not substitute
binary-only moves for ordinary moves, reset a later row's input, or
combine kernel move prices with direct-word scans. Comparisons and
scans for a later full-word application must still be added from its
real gap list. A row of h direct folds has scans<=nh and C<=W+nh.

In particular the full actual row certificate, under the displayed
gap lower bound G, is

    TOTAL_row <=U n log_2 d+actual_Q_drop/(Gd)+2nh.

This writes the missing coarse payer explicitly in the TOTAL bound.

If individual fold degree caps are U_i, the proof also yields the
weighted statement sum_i W_II(i)/U_i<=(k/2) log_2 k (zero-degree folds have
zero swaps). Since each charged I-key doubles at most floor(log_2 k)
times, its unweighted price is at most the sum of the largest
floor(log_2 k) caps U_i. Hence the row packet bound may be sharpened to
k times that top-cap sum. The latter bound uses the original individual
doubling payment rather than the sharper paired-product constant. It
retains genuine variation of old
semigroup hole counts across the row instead of replacing them all by
the single worst ell/2 cap. It still does not pay the coarse term.

## FP5. Fresh actual nonmatching verification

The companion independent literal driver enumerates every ordinary
input of lengths 2 through 7 and samples further lengths through 64.
It executes complete direct dyadic folds, verifies true 2g-order at each
entry, reconstructs the actual named-key entry-inversion graph, checks
its bipartition and degree, and verifies the exact support over-unions
and every charged doubling with integer bitsets. It also verifies the
sharper paired-product inequality with exact integers. All original subsets
are checked at the exhaustive small lengths. No implementation of the
old matching RG audit or frozen verifier is invoked.

The completed audit contains 6,122 actual histories, 18,692 direct
folds, 693,978 packet histories, 10,517,580 component-packet checks,
and 1,170,654 actual packet swaps. These checks include genuinely
nonmatching folds and compare the complete actual event graphs. The
all-size proof remains the component/doubling argument above, rather
than an extrapolation from the audit counts.

## FP6. Entropy measured relative to the true degree scale

The same actual whole-fold support proof admits another useful potential.
For a uniform integer degree cap U>=1 define, for s>0,

    phi_U(s)=s                         if s<=U,
             U[1+ln(s/U)]             if s>=U.

Then a fixed original packet satisfies the all-size bound

    W_II <= k[phi_U(k)-1].                          (FP4)

For k>=U this is k U[1+ln(k/U)]-k. One may take the minimum of FP4,
the sharper-logarithmic FP1, and the usual quadratic packet bound. In
particular it is not necessary to pay log U before obtaining a useful
degree-scale logarithm.

Proof uses the same real fold components and safe over-unions. Write
a=|S_0|,b=|S_1|,S=a+b, and n_0,n_1 for its I-key counts. Since each
named I-key retains its own distinct origin, n_0<=a,n_1<=b. Its I/I
edge count is at most min(U min(n_0,n_1),n_0 n_1). Replacing each key's
support by the component union increases the potential by at least

    n_0[phi_U(S)-phi_U(a)]
       +n_1[phi_U(S)-phi_U(b)].

If one color has no I-key, there are no charged edges and no value at
zero is needed. Otherwise a,b>0. For S<=U, the displayed increase is
n_0 b+n_1 a>=2n_0 n_1, enough for every edge. For S>=U, throughout the
interval (0,S] the derivative of phi_U is at least U/S. The increase is
therefore at least

    U(n_0 b+n_1 a)/S >= U min(n_0,n_1),

again enough for every edge. Thus each fold's packet swaps are at most
its phi-potential increase. Initially each of the k keys has phi(1)=1;
at the end each support has size at most k. Telescope to get FP4.

For fixed rank packets of size at most d this gives, with the SAME
coarse rankspan bill,

    W_row <= n[phi_U(d)-1]+D_row/d,
    TOTAL_row <=2n[phi_U(d)-1]+actual_Q_drop/(Gd)+2nh.

When d is only U times a polynomial in log h, the internal bill is
O(n U loglog h), rather than O(n U log h). This is an actual positive
packet bound, not a proof that OP's coarse term can be paid at that d.
The remaining coarse potential and actual scans are explicit above.

## FP7. Locality of the exact fold endpoint, for future import accounting

The following classical two-sorted consequence is useful when moving
beyond fixed original packets. Measure positions in one g-runner. If
its entry inversion graph has maximum degree U, any entry inverted pair
has odd distance at most 2U-1. Indeed an inversion at distance 2m+1
forces the left, larger key to exceed all m+1 intermediate keys in the
opposite sorted parity chain, so its degree is at least m+1.

For a named entry key at runner position i, the exact final position is

    i + #{smaller entry keys to its right}
      - #{larger entry keys to its left}.

The two counts are its actual inversion partners. Thus its net motion
is at most U slots and its destination is determined by its entry
window of radius 2U-1. A fixed OUTPUT slot can only receive a key from
radius U; applying the preceding formula to those candidates shows that
the complete output value at that slot is determined by the entry
window of radius 3U. Unequal finite runner lengths only truncate these
windows; no periodic boundary assumption is needed.

This is locality of the complete exact F_g endpoint on the stated
two-sorted bounded-degree class. It does not execute a comparator
network for free, assert locality of the literal insertion gate trace,
or change its real fee. It suggests a bounded-window dependency model
for actual imported origins. The FP3 whole-component over-union is
deliberately coarser: a bounded-degree bipartite inversion graph can
have a long connected component. Consequently one cannot use that
over-union as a dynamic cache and assume imports cost only log U.
Such a logarithmic or summable import payment remains to be proved.
