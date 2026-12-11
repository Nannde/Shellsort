# A common rank-span-band fee would close the actual two-bank prefix

2026-10-18. Explicit positive target and proved paid large-span tail. The
span-band target below is not proved. It keeps one ordinary input across
every real bank and gives a useful weaker-than-marker obligation.

Execute the complete genuine two-bank prefix at q=2^J,R=q+1 on any
ordinary finite input holding q,R. Its entry conductor is q(q-1), so
every key has displacement less than q(q-1). At an actual inversion
swap with physical gap g and ranks A>B,

    delta=A-B=(A-i)-(B-j)-g <2q(q-1).

Orders persist and the original cofinite barrier remains, so this
maximum bound applies to every actual swap throughout the word.
Hence there are O(log q) nonempty dyadic GLOBAL numerical rank-span
bands, independently of the ordinary array length N.

Define on this ONE actual wholeword history

    M_l(x)=#{successful shifts with 2^l<=delta<2^(l+1)}.

A sufficient all-input theorem would be

    M_l(x) <= C N (1+loglog(q+3))^a                  (SB1)

uniformly in l,N,x, for any fixed finite a. It would yield the paid
prefix fee O(N log q (loglog q)^a)=o(N log^2 q), with actual conductor
O(q), and hence a global moves order improvement through the existing
paid-prefix bootstrap. The still stronger M_l<=CN is suggested only as
a target, not asserted. Unlike a per-key maximum, SB1 allows a few
individual ranks to have long paths in the same span band.

One can also allow C N log^b q uniformly in l for any fixed b<1;
this would give the log^(1+b) paid prefix bound. SB1 is deliberately a
wholeword, common-input sum. It cannot be replaced by separately worst
rank cuts, stages, or periodic sources.

## Already paid part of one fixed span band

At stride s all bank gaps satisfy g>=sR and the true entry energy is
Q<=36N(sR)^2. For L=2^l, actual swaps in that node with delta>=L obey

    count <=DeltaQ/(2sR L)<=18 N sR/L.              (SB2)

For all physical levels sR<=L, the strides s are distinct powers of2.
Their geometric sum is at most2L/R. Summing SB2 on these real nodes
therefore gives

    #{wholeword swaps with delta>=L and stride sR<=L}
        <=36N.                                    (SB3)

This is an all-N, same-input theorem: the rank-span band tail occurring
at SMALLER physical scales is paid by a convergent geometric sum of
the actual cofinite scale reserves. There is no extra log q factor.

Thus SB1 only needs a common bound for swaps in the opposite region

    delta in[L,2L),   physical stride sR>L.          (SB4)

These are numerical small-span actions compared with their physical
scale. MA1 amplifies their actual post-pass predecessor defect burden
when many smaller anchors are genuinely present. The unresolved task
is to pay that common defect occupation across the geometrically
larger physical levels, without separately buying a new rank-row
fund at every level.

## New literal calibration, with exact scope

`scratch-route-actual-positive-two-bank-span-profile.py` measures delta
bands on the SAME genuine integer q-periodic source throughout the
whole word. Nine sources per q include the canonical affine input and
fixed sparse/fractal profiles. At q1024 the largest total density among
these sources was6.9365234375; its largest single delta-band density was
.8603515625, while its delta1 density was.0107421875. The canonical
source had constant .25 density in each of its principal bands.

These are only calibration for SB1, and do not transfer periodic average
fees to all ordinary arrays. The source-space reduction remains the
separate named-key theorem, which cannot replace an ordinary average
by a favorable periodic average. The positive all-size progress here
is SB3 and its exact residual region SB4, not a new global upper bound.
