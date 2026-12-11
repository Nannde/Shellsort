# Adjacent physical rows share actual digital parent acquisitions

2026-10-27. Positive complete-word construction. This gives an explicit
parent-sharing baseline and the exact growing-radix fee. It is not a new
sub-Pratt worst-case upper and does not assume prescribed generator
acquisition for free. No priority over known gap families is claimed.

## RG1. Full binary rows are single-pass matching acquisitions

Use0-based gap family g_(s,j)=2^s+2^j for0<=j<s, with dyadic anchors2^s.
Process physical rows s from floor(log_2(N-1)) down to0. First acquire the
anchor2^s by its SINGLE complete pass. Then execute g_(s,j) in descending
j=s-1,...,0, omitting gaps>=N. There is no independent finite kernel at
each core. The acquired row above is retained in the same input.

Every anchor is genuinely matching: its2-parent is the previous anchor,
and its3-parent is g_(s+1,s) from the previous row, or vacuous>=N. For every
nonanchor gap, the true parents are positive held gaps by

    2g_(s,j)=g_(s+1,j+1),
    3g_(s,j)=g_(s+1,j)+g_(s,j+1).                       (RG1)

At topj=s-1 use g_(s,s)=2^(s+1), an already held anchor. A row-above index
may be at or aboveN; its order is then vacuous rather than an unpaid real
pass. Initial top parents are also>=N. Complete passes retain all these
orders. Thus every actual nonzero pass is matching, with W<=N/2 and
C<=W+(N-g)_+. Final anchor1 sorts every original input.

The support consists of dyadic anchors and gaps with exactly two nonzero
binary digits. Each is executed once. There are O(log^2N) actual passes,
so W,C,scans andTOTAL are O(Nlog^2N). This is a concrete whole-word sharing
mechanism; it does not claim improved final order or pointwise equality
with a Pratt or ascending-digital trajectory.

## RG2. Growing radix skips rows but pays complete nonmatching passes

Let B>=2 be a fixed integer, possibly depending onN. Use g_(s,j)=B^s+B^j
for0<=j<s, process s descending and j descending, with anchorsK=B^s.
The same identities become

    B g_(s,j)=g_(s+1,j+1),
    (B+1)g_(s,j)=g_(s+1,j)+g_(s,j+1).                  (RG2)

For anchors, B K is the previous anchor and(B+1)K=g_(s+1,s). Therefore
EVERY actual pass has Bg and(B+1)g held. Those two coefficients are
coprime. Applying the full insertion semigroup-hole boundDS1 gives

    W_g<=N B(B-1)/2,
    C_g<=W_g+(N-g)_+,
    scans_g=(N-g)_+.                                  (RG3)

This includes long insertion chains; no matching claim is made forB>2.
There are at most (J+1)(J+2)/2 passes, J=floor(log_B(N-1)), hence

    W,C,TOTAL<=C N B^2(1+log_BN)^2,
    scans<=C N(1+log_BN)^2.                            (RG4)

ForB=2 useRG1's sharper matching bound. Choosing growingB improves the
scan count but the proved B^2 ordinary fee prevents a growing improvement
of the full worst-case bound. The unknown constructive opportunity is a
joint ordinary-history bound across a full row which is much smaller
than separately paying every Bg/(B+1)g class. The complete word itself,
its true parents, and its scan accounting are already legal for allN.

## RG3. Independent literal checks

A direct independent literal insertion probe exhausted all ordinary inputs
throughN=8. Every success inRG1 was matching. Worst moves forN=2,...,8
were1,2,5,6,10,12,19; these values are finite diagnostics, not asymptotic
extrapolation or a comparison with unrestricted optimal words. Its actual
word atN=8 was(4,6,5,2,3,1), demonstrating non-descending gap order.
The whole construction retains input-independent order and repeated gaps
are unnecessary. The long-term allword worst-case matching goal remains
open;RG supplies a reusable paid cross-phase parent interface.

## RG4. One-row original-key entropy, with actual external transport

Fix any subsetI ofk ORIGINAL keys at the entry to one binary row. Give
each currentI-slot its singleton original-key support. At an external
I/non-I success, transport its support with that same originalI-key. At
anI/I success, put the union of the two input supports at both outputs.
All other gates leave these supports unchanged.

At every internal success in this ROW, the two input supports are
disjoint. If one origin had paths to both gate inputs, joining its two
physical ancestry paths with the current edge yields a zero integer
relation among actual row gaps. Every prior row gap has larger2-adic
valuation than the currentg_(s,j), and the current gap appears with
coefficient+/-1. No other edge from the CURRENT pass occurs in those two ancestry paths:
the current gate input sites are untouched by all other edges of this
matching pass. Tracing backwards to that pass entry encounters no current
edge. Thus the closing edge is the ONLY current-gap occurrence and has
coefficient+/-1; one cannot merely assume this in a general cloning DAG.
Earlier keys can move0 or+/-one gap per matching pass;
arbitrary external transport remains among those increments. Thus the
unique least2-valuation term cannot cancel, a contradiction. The
anchor2^s has larger valuation and is included as background if it is
inside the chosen row timeline.

At a disjoint union gate of support sizesa,b, the potential
Phi=sum_(I-slots)log_2(supportsize) increases by
2log_2(a+b)-log_2a-log_2b>=2. External transports preservePhi, and
Phi<=klog_2k. Therefore all actualI/I successes of the ROW satisfy

    W_(I/I,row)<=klog_2k/2.                               (RG5)

This is the PG8 symbolic-origin argument with the new row's strictly
descending valuation order eliminating its separate narrow smooth bands.
It does not restart the actual input, remove external keys, or assert
that a compressedk-input follows the same trajectory. It also does not
carry singleton entropy into the next row for free: valuations restart
there and past origin supports can overlap. No global growing improvement
is inferred by summing independent worst rank paths.

Fresh independent row-origin checker
scratch-agent-oct27-algebra-global-row-origin-check.py completed46,232
ALL ordinary input histories throughN=8,138,662 row entries,5,198,130
fixed-original-subset ledgers,3,653,031 internal disjointness assertions,
and4,495,134 external support transports. ForN<=6 it checks all nonempty
subsets; atN7/8 it checks every numeric interval, full set and parity
sets. All actual passes independently assert matching. The same-prefix
audit.json stores the counts. No old checker or frozen output is called.

## RG5. Rank-offset transfer has NO external-arrival multiplier

RG5's symbolic-origin proof is stronger than a moving-cache epoch fee in
one row: for every FIXED original rankpacketP, all internal successes are
paid by|P|log_2|P|/2 even when arbitrary external events transportP keys.
No external arrival regenerates that row's symbolic singleton origins.
Partition ranks into widthd intervals under one uniform numeric offset.
For every offset, internal successes across all packets are therefore
<=Nlog_2d/2. A fixed success of original rank difference delta crosses
this partition with probabilitymin(1,delta/d)<=delta/d. Thus for the SAME
row history, lettingD_row=sum_actual successes delta,

    W_row<=Nlog_2d/2 + D_row/d.                            (RG6)

This is analysis randomness only; no word or input is randomized. It
retains arbitrary mixed external history and does not multiply coarse
events bylogd. d is a predetermined integer. The standard choices d=1
andd>=N remain valid, with the usual truncated rank interval packets.
For any direct use on the SS5 special rectangle, apply the formula
separately to its actual strict-valuation q-rows. A jointD_row estimate
small enough to beat the baseline has not yet been supplied. Merely
substituting the per-row hard-radius bound retains a logarithm of its
physical scale and does not prove a new final order.

The same fresh row-origin checker additionally performs1,088,512 exact
row/packet-width offset checks. It computes every offset's actual
external count and verifies the exact identity
sum_offsets external=sum_events min(d,delta), thenRG6 with both the
truncated-span andD/d right sides. All completed with exit0.
