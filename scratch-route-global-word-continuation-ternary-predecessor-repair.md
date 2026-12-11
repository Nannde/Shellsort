# Actual one-parent repair of earlier ternary gap predecessors

2026-10-17. Strict arithmetic lifetime property of the genuine family in
`scratch-route-global-word-continuation-ternary-window.py`. It is useful
for a common-history fee proof; it is not itself a bound on numeric fees.

Throughout d is a power of3, R=bd+1 with b>=1. Write C_d for the actual
output conductor, K_d=ceil((3C_(d/3)+2R)/2), and m_d for the smallest
compiled physical gap in that local word. R is unchanged down the true
child recursion. Physical gaps of the child are multiplied by3.

The following statements hold uniformly, independently of every ordering
chosen inside any static window:

    C_3=R-1,             C_9=3R-5,
    C_d>=R-1             (d>=3),
    C_d>=2R-2            (d>=9),
    m_d>=K_d             (d>=3).

For C_3, the output Apéry entries are (0,R,R+1). For C_9 the entry
Apéry entries are

    (0,R,2R,3R,4R,5R,3R+3,4R+3,5R+3).

Since K_9=ceil((5R-3)/2) and R>=10, its nonzero-mod3 window entries
are at most3R+3. The zero-mod3 output entries remain3R and3R+3 by
the clipping formula; thus max Apéry=3R+3 and C_9=3R-5.

No compiled new generator is below R. Hence the old gap R-2, which is
not divisible by d, stays a gap and gives C_d>=R-1. For d>=9 this implies
K_d>=ceil((5R-3)/2). The entry gap2R-3 has class2 modulo3, below the
smallest entry member2R in that class, and is below K_d. It remains a
gap, proving C_d>=2R-2.

To prove m_d>=K_d, the case d3 is immediate and d9 follows from
3(R+1)>=K_9. For d>=27 let K=K_(d/3). The child conductor obeys
C_(d/3)<=K+R, so

    K_d <= (3/2)K+(5/2)R+1/2.

Also K>=ceil((5R-3)/2), making3K>=K_d. All new local gaps are at
least K_d and all scaled child gaps are at least3K. This proves the
induction. It keeps the entire earlier word, not just its last phase.

Now let d>=27 and g be ANY gap of the true scaled child prefix at this
node. At the END of this one parent phase,

    g-R >= C_d.                                      (PR1)

For d27, the exact child values give

    g-R >= 3 ceil((5R-3)/2)-R
         >= ceil((11R-15)/2)+R >= C_27.

For d>=81 put D=C_(d/9)>=2R-2. Since ceiling(x)<=x+1/2 for these
half-integer expressions,

    C_d <= (9/4)D+5R+5/4,
    g   >= 3K_(d/3) >= (9/2)D+3R.

Therefore

    g-R-C_d >= (9/4)D-3R-5/4
               >= (3/2)R-23/4 >0.

The conductor is for the TRUE acquired parent output. Thus PR1 proves
that all predecessor gaps g-R have actually become held in that very
same ordinary history. It does not impose a new side-order on entry,
replace the numerical input, or allow a different word per rank cut.

More generally, with the actual compiled m_(d/3) and C_d, all earlier
gaps obey

    g-jR held after this parent phase
        whenever 1<=j<=floor((3m_(d/3)-C_d)/R).       (PR2)

This follows directly from the same conductor bound. The allowable j
can grow with the level. PR1 treats the lowest two scales separately:
their predecessors need not be held after their own immediate parent,
but are held by the d27 output. No repair is claimed for the CURRENT
last phase itself. A fee argument must still connect these actual
finite-lifetime repairs to numerical rank-span or shared row records.

## The SAME global anchor survives every physical stride

At physical stride s=3^v the node's coordinate R is still the original
global R, but its directly acquired gaps are multiplied by s. It would
be incorrect simply to rename the global anchor as sR in SP3. The true
global retained set includes <s S_d,R>. Since R belongs to S_d, this set
has the exact decomposition

    <s S_d,R>_(class kR modulo s)=kR+s S_d, 0<=k<s.

For g=s u and any j>=1, put k=(-j mod s). Direct substitution gives

    g-jR in <s S_d,R>
        iff u-ceil(j/s)R in S_d.                    (PR3)

Thus PR2 at the local node gives actual GLOBAL-anchor predecessor repair
for every 1<=j<=s E, E=floor((3m_(d/3)-C_d)/R). PR1 in particular gives
g-R held at every physical node d>=27. The same original R can be used
for all SP3 packets; no anchor switch, new input, or unproved physical
coarsening is needed. Prior ancestor acquisitions can only enlarge this
true retained set. The s factor makes the repair range stronger down the
physical hierarchy, while preserving the one-parent deadline.

## A uniform fraction of the SP3 small-span range has this deadline

For every node d>=27, in fact

    C_d <= (9/10) (3m_(d/3)).                       (PR4)

For d27 substitute C_9=3R-5, K_9=ceil((5R-3)/2). The right side minus
the upper bound K_27+R is at least R/4+59/20>0. For d>=81, put
D=C_(d/9)>=2R-2 as above. The same difference is at least

    (9/10)((9/2)D+3R)-((9/4)D+5R+5/4)
       =(9/5)D-(23/10)R-5/4 >=(13/10)R-97/20>0.

Let u be ANY local gap in the scaled child word, and g=s u its global
physical lift. PR1 implies x=(u-C_d)/R>=1; PR4 implies x>=u/(10R).
Since floor(x)>=x/2 for x>=1, PR3 proves

    g-jR is held at this parent deadline
        for every integer 1<=j<=g/(20R).             (PR5)

R in PR5 is the original globally held anchor, uniformly over all
physical classes. For an actual earlier successful comparison of rank
span delta<g/(20R), the fixed-original-rank SP3 packet from transport's
`small-span-packets.md` uses j<=delta, so its original predecessor lag
is guaranteed genuinely held by this one parent deadline. All other
successes have delta>=g/(20R), and their count is bounded separately by
20R DeltaQ/(2g^2), using the exact same-input quadratic-energy drop.
This is a strict uniform packet/large-span dichotomy. It does NOT pay
the common deadline congestion, the terminal phase, or the initial Q
bill, so it is not yet the required sub-log-squared wholeword price.
