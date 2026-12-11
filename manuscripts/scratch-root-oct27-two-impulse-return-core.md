# A shared whole-word reduction to two-impulse unit returns

2026-10-27, solo continuation of CT1 -> BRN3 -> UG -> UR5.
Unregistered, not Lean verified. This is an exact reduction on an
ordinary complete history, not an asserted final asymptotic bound.

## PR1. Disjoint return intervals and shared incidence

In one actual valuation block, put a return interval between each two
consecutive unit exchanges of the same adjacent numeric pair k+1,k.
All intervals for one k have disjoint interiors. A unit event can supply
an impulse only to k one below or one above its own pair index. Hence
it lies in at most TWO return intervals as an impulse, across the entire
block. Matching excludes simultaneous neighboring unit events; within
a pass literal microexchange order causes no endpoint ambiguity.

Call a return forced if a nonunit event touches one of its two numeric
keys in the interval, even if its signed forcing happens to cancel.
Assign each forced return to its first such event. A nonunit event A>b
touches only adjacent-pair indices A-1,A,b-1,b. Each index has at most
one interval containing it. Thus the assignment has load at most FOUR.
This bound does not restart at each scale: every event belongs to one
actual valuation block, and the total forced-return count is <=4M,
where M is the number of nonunit events in the whole compiled word.

## PR2. All higher-arity returns can be eliminated together

For one block let:

* U be its unit-event count and M its nonunit-event count;
* S be first unit services of numeric pairs in the block, S<=N-1;
* F be forced returns;
* D be unforced returns with exactly two neighbor impulses;
* Q be unforced returns with at least four neighbor impulses.

UR5's exact displacement equation and common gap valuation prove that
every unforced return has a positive EVEN number of impulses. Thus

    U=S+F+D+Q.

PR1 bounds the total impulse incidence of the UNFORCED intervals by2U.
Consequently

    2D+4Q <= 2U,
    Q <= S+F,
    U <= 2S+D+2F <= 2(N-1)+D+8M.                  PR2

The coefficient is independent of B. Using the individual UR5 upper
bound2B-2 for every packet instead would lose this useful feature.
No claim is made that M is already paid. It includes genuine remaining
mixed-rank traffic and must not be replaced by an O(N log N) budget.

## PR3. Explicit complete-word first-service cost

Let B=2^b, T=ceil(log_B N), with the actual compiled bands descending
from C=B^T. At most log2 C valuation blocks occur in one band. Therefore
the number K of blocks in the complete word satisfies

    K <= b T(T+1)/2.

Exceptional helpers remain in the valuation block of their original
gap and are included, not charged to a second hypothetical history.
Summing PR2 once gives the explicit ALL-INPUT inequality

    U_total <= (N-1)bT(T+1) + D_total + 8M_total,
    W_total <= (N-1)bT(T+1) + D_total + 9M_total.     PR3

In particular the first-service term is O(N log^2 N/log B + N log N).
For the growing B used in CT1, this has the desired loglog denominator.
This does not finish the bound: D_total and the unpaid part of M_total
still need a joint estimate. Nor does this full-support moves reduction
improve its quadratic scan count or establish comparisons transfer.

The nonunit coefficient in PR3 is constant; it is not a valid recursive
induction on numeric rank span by itself. Coarsening ranks does not
automatically produce another ordinary permutation history. Any use
of rank decomposition must prove that interface separately.

## Fresh actual-history implementation

scratch_root_oct27_return_packet_core.py traces the literal compiled
word, records every packet, signed forcing, and impulse event identity.
It verifies the UR5 equation per interval, load2 per unit impulse,
load4 per assigned nonunit event, PR2 per block, and PR3 on the whole
input. It writes only scratch-root-oct27-return-packet-core-audit.json.

All16 saved whole-word witnesses plus the N64 unforced-return witness
passed. The N64 input has U58,M110,S57,D1,F0,Q0: its sole repeated
service within a valuation block is the genuine packet19+25=23+21.
The N256B4 witness has U462,M1103 and S462: its earlier observed
repeated numeric pairs mostly repeat across different valuation blocks,
which PR3's explicitly summed first-service bank handles. This is why
the current division must retain valuation blocks rather than identify
all global pair repetitions as the same unpaid mechanism.

The next arithmetic object is D: its four actual gap occurrences obey
f+h=g1+g2 and the true Gray chronology, with two shared neighbor impulses.
External nonunit events remain in the underlying array history. A free
four-number equation or an independently realizable rectangle is not
an adequate substitute for this actual packet.

## PR4. Remove compiled exceptions and retain the real Gray split

Mark a two-impulse packet exceptional if either endpoint service or
either impulse is an event from an exceptional compilation, including
that compilation's final original-gap pass. A unit event is an endpoint
of at most two consecutive return intervals and an impulse of at most
two others. Assign each exceptional packet to its earliest marked event.
The load is at most FOUR. If E is the number of exceptional unit events,
and D0 is the number of remaining original-only two-impulse packets,

    D_total <= D0+4E.

E is covered by the genuinely paid TG6 exceptional budget. In particular
with l=ceil(log3 B), E <= (N/2)b l T, so PR3 becomes

    W_total <= (N-1)bT(T+1) + D0 + 9M_total + 2N b l T.

The coefficient9 on M remains only a transfer, not a paid upper bound.

For an unforced packet containing ONLY original nonexceptional events,
write its endpoint gaps f,h, common valuation v, impulse count m, and

    k=v2(f xor h)=v2(abs(f-h)) > v.

The restricted reflected bit-reversed Gray order visits a low-bit prefix
as one contiguous block. Thus every original impulse between f and h
shares their common bits below k. All those gaps are congruent to f
modulo2^k. The exact UR5 equation then gives

    (m-2)f = 0 mod2^k,
    m = 2 mod2^(k-v).                              PR4a

In particular an original-only higher-arity packet has
m>=2+2^(k-v). This statement is about the actual times, not a numerical
rearrangement of its impulses. It must not be applied to inserted
helpers as if they occupied their own original Gray positions.

For m=2 let g1,g2 be the impulses in chronological order. The two
endpoint gaps are in different bit-k children of the common prefix.
Their sum, after subtracting2f's common residue, has an odd quotient
at bit k. Consequently g1,g2 lie in opposite children as well. Since
the earlier child is completed before the later one,

    f = g1 mod2^(k+1),
    h = g2 mod2^(k+1),
    v2(abs(f-g1)) >= k+1,
    v2(abs(f-g2)) = k.                             PR4b

All four gaps are distinct: original successful gaps occur once, and
g1,g2 occupy different children. Thus each remaining packet has a
specified Gray split and genuinely unequal dyadic side scales. This
is a usable chronological restriction on D0, not yet a bound on how
many packets share a split, a numeric pair, or a physical residue class.

The verifier now checks original/helper provenance, the global load4
exception assignment, PR4a for original-only packets, and both PR4b
congruences. All17 literal histories pass. No new all-input order is
claimed from the small number of observed packets.

## PR5. Actual held chains eliminate every quotient-only return split

For an original-only two-impulse packet let Q=2^(k+1), where k is its
PR4 split. At the actual cut between the two Gray children, the first
service and first impulse have happened, the second impulse and final
service have not. No other unit event touches either parent key in this
interval, and by definition no nonunit event touches them. Therefore
their actual signed separation is exactly

    r_pair=f-g1, a nonzero multiple of Q.             PR5a

This is one real intermediate array, not a free population at the cut.
Throughout a valuation-v block the step

    a0=max(H,2^(v+1))

is genuinely held. Both parameters are powers of two. If Q>=a0 then
Q is a multiple of a0, and the two adjacent GLOBAL numeric ranks lie
in the same a0-chain. That chain is sorted. Their signed separation
must be positive and cannot exceed a0: any intervening chain position
would have a numeric rank strictly between them. Thus

    Q>=a0 implies f-g1=a0 and Q=a0.

But k>v gives Q>=2^(v+2). Hence a0 cannot equal2^(v+1) in this case.
If Q>H then Q>a0 or the last equality is impossible. We obtain

    Q<=H, equivalently v<k<log2 H.                   PR5b

At the boundary Q=H the exact additional equalities are

    f-g1=H,  g2-h=H.                               PR5c

In particular f and h can never be congruent modulo H. There are NO
original-only two-impulse packets at all in bands H1 or H2. At larger
H, the uncharged core branches only in low bits below log2 H; extra
quotient bits from the growing width B cannot generate a new split
level. This conclusion uses adjacent numerical ranks and true held
orders. It is not an assertion for the mixed-rank remainder M.

PR5 removes the quotient-only part of D0, not all of D0. The observed
N64 packet has k1,Q4<H16 and is deliberately retained by the theorem.
The remaining target is shared occupation of these LOW-bit splits by
actual adjacent-rank pairs, together with the unpaid nonunit traffic.
Counting each possible residue independently would still be too large.

The packet verifier also checks PR5b and the exact PR5c boundary on the
same17 actual histories. The proof is the sorted-chain argument above,
not the finite sample.

## PR6. Every remaining return is serviced in a constant-width bottom window

Continue with the same actual original-only two-impulse packet. Set
Q=2^(k+1)<=H and rho=f modQ. Since k>v, rho is nonzero and has
valuation v. The earlier Gray child contains the genuine gap

    a=H+rho,  H<a<H+Q<=2H.

Here H is a multiple of Q, so a has exactly the child's low bits and
lies in the actual band. The complete original a-pass (with its paid
compilation if needed) is finished before the second impulse g2 in
the later child. If a>=N the inequality below is automatic because
g2<N. Otherwise its a-order was genuinely acquired on the same input.

The difference g2-a has valuation k>v: the two children agree below
bit k and differ there. If g2-a>=H, this positive difference is also
held, either by the earlier higher-valuation block or by the old tail.
Positive addition of these two true held orders would make g2 already
sorted before its purported successful impulse. This is impossible.
Consequently

    g2 < a+H = 2H+rho < 2H+Q <= 3H.                PR6a

At the actual split, r=f-g1 is nonzero with valuation at least k+1>v.
If r<=-H it would be an inverted pair at a genuinely held distance
at least H, again impossible. Thus r>-H. The exact packet equation
h=g2-r now yields

    H <= h < 3H+Q <= 4H.                            PR6b

This conclusion is independent of B and does not remove any real
background events. It holds even if a itself is an exceptional original
gap, because the actual compilation establishes precisely its order.
It does NOT say the full array has become4H-local, that the old service
f was small, or that nonunit events are confined to the bottom window.

Let U_bottom count unit events at original nonexceptional gaps
H<=g<min(4H,BH) on the complete actual history, summing over its bands.
Each D0 packet has a distinct final event, so D0<=U_bottom. A more useful
description retains D0 as the subset with the exact shared impulse
and low-bit split conditions, rather than replacing it by all bottom
events. PR3--6 give a genuine B-uniform reduction of the unit-return
obligation to this constant-width lower window. The mixed-rank term9M
and congestion inside that window are still unbounded as required for
the final theorem; scans remain quadratic in this full-support family.

The fresh verifier checks PR6a and PR6b on every eligible actual packet.
All17 histories pass. Separate exact finite synthesis attempts for one
Q=H four-gap template were UNSAT; these are not used to strengthen PR5
to a strict inequality or to claim the entire boundary impossible.

## PR7. All four actual packet events lie in [H,3H)

Use the newly proved GR2 in
scratch-root-oct27-gray-residue-record-pruning.md. Its necessary quotient
record condition applies to every original successful event, including
all four events of D0. We can sharpen PR6 to

    H<=f<2H,  H<=g2<2H,
    H<=g1<3H, H<=h<3H.                             PR7a

First show g2<2H. If g2>=2H, PR6a and Q<=H force
g2=2H+rho2 with0<rho2<rho1<Q, where rho1=f modQ andrho2=h modQ.
The earlier Gray child is therefore the higher bit-k child1; the later
child is0. The Gray rule then forces the common lower-bit parity to be
odd. Since rho2 has bitk=0, popcount(rho2) is odd. But g2 has quotient2
and H-residue rho2, contrary to GR2. Thus g2<2H. Since f-g1>-H,
h=g2-(f-g1)<3H follows. At Q=H, PR5c would give h=g2-H<H, impossible.
Thus PR5 can now be strengthened by PROOF to Q<H; no packet is possible
in bands H1,H2,H4. The earlier finite UNSAT attempts are not the proof.

It remains to show f<2H. Suppose f>=2H. Its nonzero H-residue rho has
even popcount and its quotient q>=2 is a power of two, by GR2. The gap
t=f-H=(q-1)H+rho is an actual request in the same H-residue block and
occurs strictly after f, because q is a decreasing quotient record.

Immediately after the unit f-service, write the lower parent key k at
position p and upper key k+1 at p+f. Before the next contact with either
key they stay there. True H-order gives

    x_(p+H)>k+1,   x_(p+f-H)<k.

Both inequalities are strict: the adjacent global ranks k,k+1 already
occupy p,p+f. Since f>2H (its residue is nonzero), the two inverted
t-edges (p+H,p+f) and(p,p+f-H) have distinct endpoints. Therefore the
complete t-request must contact both parent keys if they have not been
contacted earlier. An earlier helper contact would already be an
exceptional impulse or nonunit interference, excluded from D0.

If g1 has a different H-residue from f, the contiguous residue block
finishes its t-request before g1: contradiction to g1 being the first
parent-key contact. If g1 has the same H-residue, the actual signed
separation f-g1 at the Gray split is a nonzero multiple of H. Adjacent
global ranks on a truly sorted H-chain must be consecutive, so f-g1=H
and g1=t. Both parent contacts then occur at that same original gap.
They are either nonunit interference or two unit impulses at the same
gap; both contradict D0 and PR4's distinct-child impulse times.
Thus f<2H. Finally g1=f-(f-g1)<f+H<3H proves PR7a.

This preserves the entire actual large-gap background. It does not
claim that deleting those background events preserves the packet, or
that its cut array can be selected independently. It DOES place every
event in the remaining unforced two-impulse core in one constant-width
window, independent of B, not merely its final service.

The literal packet checker now checks PR7a on the17saved histories and
an additional deterministic1600random full histories (seed271029), which
contained3original-only two-impulse packets. No frequency or maximum
claim is inferred from these samples. The proof uses actual H-order,
two forced parent contacts, and the quotient-record lemma.

## PR8. Exceptional blocks have no unforced unit returns at all

Let a=2^v and consider any block with2a>=H. GR2--3 and actual retention
show that its SUCCESSFUL gap values, including helpers, form a strictly
decreasing subsequence of a,3a,9a,... read in descending order. For
a>=H these are the helper expansion of3a followed possibly by a; all
other original odd multiples are already held after3a. For2a=H only
the H-residue a occurs, with odd popcount, so its sole original retained
request is3a and its helper expansion supplies the same decreasing chain.
Repeated held helper requests cannot succeed. Throughout this block,
the actual2a-order is retained by the higher-valuation prefix or old tail.

Suppose an unforced return had initial service f and first neighbor
impulse g1. Just after this impulse the parent's signed distance is
f-g1, a positive even multiple of a, since successful gaps decrease.
Both global adjacent numeric ranks lie in the sorted2a-chain, hence
f-g1=2a. Among powers of3 times a the only such pair is f=3a,g1=a.
There is then no later successful gap in this block, so a second
impulse and return cannot exist. The common parity argument requires
at least two impulses. This excludes every unforced return, of any
arity, in these blocks.

Every exceptional compilation has v>=log2H-1. Therefore D contains
NO exceptional event and D=D0. The previous conservative4E allowance
can be removed entirely. The bounded-load forced return estimate still
includes any actual nonunit events from those blocks.

## PR9. A uniform all-n reduction eliminates the separate unit obligation

Use the next-dyadic top of GR4 and actual band widths at most2^b. Put
L=ceil(log2N), C0=2^L. Let K be the actual count of valuation blocks;
K<=L ceil(L/b). Since PR7 places each D endpoint at an original gap
in [H,3H), at most2H passes can contain such endpoints, each matching.
Thus D_band<=NH. This is crude but now independent of the large widthB.
PR2, PR8 and the geometric sum of actual lower endpoints give

    U <= 2(N-1)K + N[C0/(B-1)+1] + 8M,
    W <= 2(N-1)K + N[C0/(B-1)+1] + 9M.             PR9a

Choose, from N alone, for N>=2,

    b=max(1,L-ceil(log2L)), B=2^b.

Then b>=L/3, ceil(L/b)<=3, and C0/(B-1)<=4L. Consequently this
explicit ordinary all-n schedule, with the exact zero-pass deletion,
satisfies on EVERY original input

    U <= (10L+1)N + 8M,
    W <= (10L+1)N + 9M.                            PR9b

The schedule's pass count from GR4 is at most4(L+1)^2. Hence its
scans are at most4N(L+1)^2 and comparisons at most6N(L+1)^2. These
last bounds recover the known quadratic-logarithm order; no improvement
of the optimal comparison order is claimed. All zero deletions preserve
the successful history, so PR9b applies to the executed compact word.

PR9b does not assume M is small. Its constructive content is that the
unit-return question is no longer a SEPARATE missing theorem for this
explicit family: any actual same-input bound on its nonunit events
transfers with absolute factor9 and additiveO(NlogN). M still includes
unpaid mixed-rank cyclic traffic. This is not induction by simply
coarsening numeric ranks, and not an assertion that the construction
already has O(NlogN) moves or improved comparisons.

Fresh checks verify the descending ternary success chain and absence
of ALL unforced returns in high-valuation blocks on17saved histories
and2000additional random histories (seed271031). The literal analyzer
also supports the next-dyadic top;41additional all-n histories with
17012moves passed the complete packet and uniform-transfer checks.
Saved scratch-root-oct27-dyadic-top-packet-transfer-audit.json.
