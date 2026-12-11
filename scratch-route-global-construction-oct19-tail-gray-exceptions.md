# A growing-B ordinary tail band: every nonmatching exception is paid

2026-10-19. A positive component of the nonrecursive ordinary construction.
The matching exchanges still need a joint numerical estimate. In
particular this note does not prove a new global moves or comparison
order. No frozen registration/source or old verifier was touched.

Let H and B be powers of two, B>=2, C=BH. The actual ordinary length-N
entry holds every gap >=C. Execute each integer g in [H,C) once, in
the reflected bit-reversed Gray order restricted from [0,C):

    Gray(1)=(0),
    Gray(2n)=2 Gray(n), followed by 2 reverse(Gray(n))+1.

All passes are literal complete chain insertion on the same input.
After this band the actual retained orders include every gap >=H.
The construction thus iterates over powers of B from a top C>=N down
to H=1, without a recursive source-acquisition assumption. Its formal
all-integer scans are quadratic; this is presently a moves candidate.

## Most of the band passes have both true matching parents

Every g has its 2g order already held: either 2g>=C or its higher
2-adic valuation puts it earlier in the Gray order.

Except possibly at gaps g=3*2^v, its 3g order is also already held.
When 3g>=C this is immediate. Suppose 3g<C.

If g=2^v, the Gray order puts 3g before g: their first differing
low bit is v+1, and the common lower-bit parity is odd.

Otherwise write v=v_2(g). Unless g=3*2^v there is a bit position k>v,
with d=2^k<=g, such that the parity of bits 0,...,k of g is odd.
Indeed if bit v+1 is zero, use k=v+1; if that bit is one, use the
first higher one bit. Failure of this second choice says exactly
g=3*2^v.

The Gray rank comparison has the following exact form: the first
different LOW bit k is compared after taking the parity of the common
lower bits and that bit. Hence the stated odd prefix parity makes
g+d occur before g. Addition can carry above k but cannot change this
first differing bit. Also 2g-d has strictly larger 2-adic valuation
than g, so it occurs before g. Both ordinary gaps lie in the real band:

    H<=g<=2g-d<2g<C,
    H<g+d<=2g<C.

Thus 3g=(g+d)+(2g-d) is retained by addition of two TRUE earlier
orders. No subtraction of a held order is used.

It follows that every nonexceptional complete pass is genuinely
2g,3g-held and therefore a disjoint matching of successful exchanges.
This assertion uses actual retained orders, not a numerical matching
relaxation and not merely the direct priority of the gap 3g itself.

## All exceptional full-chain costs have one finite growing-B price

Charge only the potential exceptional gaps g=3*2^v with 3g<C; if such
a pass turns out to be matching or inert anyway the same upper remains
valid. The retained tail C bounds the missing g-multipliers by
floor((C-1)/g). Therefore its literal full insertion cost satisfies

    W_g <= N floor((C-1)/g).

This remains true on its real input because every earlier complete
pass preserves the old tail. It pays every successful insertion shift.

For H>=2 the smallest possible exceptional gap in [H,C) is 3H/2.
All subsequent possibilities double, and consequently

    sum_exceptional W_g
      <= N C sum_(g=3*2^v>=H) 1/g
      <= (4/3) N B.                                  (TG1)

For H=1 the smallest positive such gap is 3 and the same upper is
conservative. There are at most O(log(B+1)) exceptional passes, but
TG1 is a geometric sum, without an extra log B factor. If B<=4 no
exception with 3g<C can occur: its smallest possible g is already
at least 3H/2 (or is 3 when H=1).

For fixed B repeated down the actual original length, this gives a
whole-word paid bound for ALL nonmatching exceptional work:

    W_exceptional <= (4/3) N B ceil(log_B N).         (TG2)

The previous band supplies the next tail; top vacuous passes may be
deleted. There is no separately reset worst source at a new scale.

## The remaining real numerical bill

TG1 is useful because its dependence on B is additive and computable,
and contains no log H. It does not pay the remaining matching gaps.
In particular a separate N/2 bound on each matching pass is far too
large: the band must acquire every g in [H,2H) individually, since
none is a sum of two positive band generators.

The same-history large-rank-span budget also remains valid. Since
tail C gives |x_i-i|<=C-1, its entry Q=sum_i(x_i-i)^2 is at most
N(C-1)^2. Every actual inverted gap exchange of numerical span delta
decreases Q by exactly 2g delta. Hence the number of successes in
this band with delta>=epsilon H is at most

    N B^2/(2 epsilon),  epsilon>0.                   (TG3)

TG1/TG3 do not make the surviving small-span matching exchanges free.
Their common population and actual regeneration still need a joint
bound. No such growing-B bound is asserted here. Formal scans and
failed comparisons have not been bounded below quadratic by this
construction.

There is therefore an actual growing-parameter whole-word inequality.
Let T=ceil(log_B N) and let U_H be the number of actual matching
successes in the H band whose numerical span is strictly less than H.
For the ONE original input and the whole band word,

    W_whole <= sum_bands U_H
                 + N[(B^2)/2+(4B)/3] T.            (TG4)

The possibly overlapping exceptional/thick charges only overcount, so
no disjointness premise is required. The terminal H=1 band has U_H=0.
In particular B can be the power of two nearest below (log N)^(1/4),
with small N handled by a fixed finite choice. The fully PAID second
term of TG4 is then O(N log^(3/2) N/loglog N). All source acquisition,
every nonmatching full insertion and the terminal band are included.

For clarity about the remaining target, a uniform thin-matching
estimate U_H<=K N log(2H), if proved on these actual band histories,
would give O(N log^2 N/loglog N) whole-word moves from this explicit
B(N), since the band logarithms form an arithmetic progression.
That thin estimate is OPEN; TG4 alone is not the displayed improved
bound. It is now the sole unpaid part of this particular construction,
without a separate growing-base acquisition or terminal condition.

## An exact matching compilation, with only polylog(B) exceptional work

There is a stronger implementation of the same ordinary checkpoint
maps. At a potential exceptional g, its true 2g order already holds.
Let t be the least nonnegative integer with 3^t g>=C. In place of
the single complete g-pass, execute

    3^(t-1)g, 3^(t-2)g, ..., g.                    (TG5)

Every such pass h is genuinely matching: 2h is a multiple of the
retained 2g; 3h is either in the old tail C or the preceding actual
pass. ALL passes in TG5 are >=g>=H. Each also preserves every
individual original g-chain multiset. The final g-pass sorts those
multisets, so the final array is EXACTLY the output of the original
single complete g-pass. Consequently every subsequent original Gray
checkpoint is numerically unchanged, for the same original input.
This is stronger than merely obtaining the same retained semigroup.

All other Gray passes are already matching by the earlier proof. Thus
TG5 turns the whole ordinary tail word into a genuine fundamental
word, with only a few inserted passes per band. Repetitions may be
left in the fixed word, or removed once their order is known held.

There are at most b=log_2 B possible exceptional g=3*2^v in a band,
and each TG5 has at most ceil(log_3 B) passes. Hence their ENTIRE
compiled work is at most

    (N/2) b ceil(log_3 B),                           (TG6)

independent of H. This bound pays the final g in each compilation too;
no original exceptional shift bill is additionally needed.

Let U'_H count the thin (delta<H) successes of the ORIGINAL
nonexceptional matching passes. Their inputs are exactly unchanged by
TG5. The compiled full word then has the sharper actual bound

    W_compiled <= sum_bands U'_H
              +(N/2)[B^2+b ceil(log_3 B)] T.        (TG7)

The thick part here is paid using Q on the NEW complete literal
history, not by reusing its old trajectory: every inserted h>=H, so
TG3 applies unchanged. The compiled exceptional work is paid by TG6.
Overlap between these two charges is harmless. The terminal U'_1 is
zero. This leaves precisely the same small-span matching target on
the unchanged ordinary Gray checkpoints, while removing nonmatching
passes entirely. No new asymptotic order follows without paying it.

The fresh standalone
`scratch-route-global-construction-oct19-tail-gray-exceptions.py` constructs
ordinary tail-C positional linear extensions, executes every literal
pass, checks the real parents and matching prices, retains the old tail,
and checks the exact microexchange Q-drop and final new tail. Its
completed run checked 600 ordinary histories, 15630 literal passes,
38517 successful shifts, including 5870 paid exceptional shifts. These
are validation of the all-size arguments above, not experimental
evidence for the unpaid matching estimate.
Its expanded completed run also executed 16320 compiled literal passes
and 38475 compiled successful shifts, verified EVERY original Gray
checkpoint array exactly, every inserted matching parent, TG6/TG7,
and the Q budget on the separate new microhistory. The small numerical
cost difference here is not used to estimate an asymptotic gain.
