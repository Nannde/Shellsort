# The actual two-bank word has a common finite scale energy ledger

2026-10-18. Positive all-size auxiliary estimate for the new executed word
in `scratch-route-global-positive-two-bank.md`. It pays a real subfee and
preserves the remaining moderate/small-span obligation explicitly. No
wholeword move improvement is claimed here.

Let S be a numerical semigroup containing R, and gcd(s,R)=1. Then

    c(<s S,R>) = s c(S)+(s-1)(R-1).                   (SL1)

For each class modulo s choose its unique representative kR, 0<=k<s.
The class is exactly kR+s S, because R in S lets every additional sR
be absorbed into S. Its largest missing integer is kR+s(c(S)-1).
Taking the maximum over k proves SL1, including c(S)=0.

At a physical two-bank node of stride s, the already executed child has
coordinate conductor at most2R. Therefore the SAME ordinary history
before the auxiliary bank genuinely holds

    <2s S_child,R>, with conductor <=6sR.

After the auxiliary bank its local even half semigroup E contains all
integers at least R, so c(E)<=R. The SAME history then holds

    <2s E,R>, with conductor <=4sR.

Here all strides are powers of2 and R=q+1 is odd, so SL1 applies to
the actual original array. Additional retained gaps can only strengthen
these barriers. These are global cofinite barriers, not merely the
orders on independent physical residue chains.

If an ordinary rank permutation x holds every positive gap at least C,
then every key has

    |x_i-i| <= C-1.                                  (SL2)

Indeed all keys smaller than x_i must occur before i+C, yielding the
upper inequality; the symmetric count of larger keys gives the lower.
The finite array endpoints only strengthen the counts. Hence at the
actual entry of either bank at stride s,

    Q(x)=sum_i(x_i-i)^2 <=36 N(sR)^2.                 (SL3)

Every gap in these banks is at least sR. For a genuine successful
ordinary inversion pair of gap g and rank span delta, the exact
quadratic drop contributes2g*delta. Therefore, for ANY fixed epsilon>0,
the total count of actual swaps in the TWO banks at this node that
satisfy delta>=epsilon*g obeys

    W_relative-large(node)
        <=sum_actual [DeltaQ/(2 epsilon*g^2)]
        <=18 N/epsilon.                             (SL4)

All node swaps use the SAME trajectory, Q only decreases, and the
denominator is at least(sR)^2. No new Q budget is bought per gap.
Summing over the O(log q) actual hierarchy levels gives

    W_relative-large(wholeword)=O(N log q/epsilon).   (SL5)

For example epsilon=(1+log q)^(-a), any fixed0<a<1, pays this true
subfee by O(N log^(1+a)q), below log squared. It does NOT pay the other
swaps, which have delta<epsilon*g.

In particular the earlier SP3 packet lemma using the original retained
anchor R requires delta*R<g. Since g is order sR, that covers only
delta of order s. One must not identify this with the much larger range
delta<epsilon*g, of order epsilon*sR. The intermediate range between
s and epsilon*sR is still real unpaid work. This scale ledger and the
unit-packet construction do not yet form an exhaustive cheap dichotomy.

The useful outcome is a uniform same-history scale reserve and its
strictly sub-log-squared relative-large subfee. Closing the moderate and
small-span common fee, possibly through the reverse-child-primary-minus2s
pairing or the simultaneous mask-boundary graph, remains necessary.
