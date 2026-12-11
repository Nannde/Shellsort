# Actual washed-parent witnesses and scale-separated reuse

2026-10-17, active unregistered research. This records an exact dynamic
version of the pure-phase contradiction and a real physical witness.
It does not assert that the witnesses have a small wholeword total.

Consider ONE actual legal marked key on a consecutive segment of matching
passes, retaining q,q+1 throughout. Assume the key never moves right in
the segment; the lower binary ideal B_t may change. Index its successful
left actions by i, with physical pre-position p_i and gap g_i. Its final
position is p_f=p_i-g_i-H_i, H_i=sum of later selected left gaps.
The upper-threshold 2g_i order makes c_i=p_i-2g_i LOW just before event i.

At the final checkpoint every gap executed on this segment is genuinely
held, as are q,q+1. Write S_f for their generated semigroup. Call event i
good if c_i is STILL LOW at this final checkpoint. If selected good-event
subsets had equal sums, cancel common indices and choose their earliest
i. As in pure-phase dissociation, H_i-g_i=2A+R in S_f, where R includes
all unused later left gaps, good OR bad. Since p_f is HIGH at the final
threshold, the final S_f-upset would make c_i=p_f+H_i-g_i HIGH. This
contradicts goodness. Hence all good-event subset sums are distinct and

    #good <= floor(log2(1+sum_good g_i)).               (DP1)

In particular #all-left <= log2(1+total physical left distance)+#bad.
There is in fact ONE common physical fund across the changing background.
Let p_(t,r)=r+q a_(t,r), and mu=(1/q)sum_r p_(t,r). Every complete binary
gap pass preserves sum_r a_(t,r), so mu is constant. The genuinely held
q+1 inequalities give p_(t,r)-p_(t,r-1)<=q+1 on the cyclic q runners.
For any k=0,...,q-1, reverse traversal gives
p_(t,r-k)>=p_(t,r)-k(q+1). Summing gives p_(t,r)-mu<=(q虏-1)/2.
Forward traversal gives the reverse bound. Thus at ALL times

    mu-(q虏-1)/2 <= p_(t,r) <= mu+(q虏-1)/2.             (DP0)

Every legal marked key is a genuine q-frontier at its actual checkpoint.
Hence a no-right segment has total left distance <=q虏-1 even when B_t
moves. DP1 therefore yields the uniform dynamic statement

    #left <= floor(2log2 q)+#bad.                      (DP1a)

The fund is the common conserved frontier mean, not the initial vector's
possibly narrower range. This is an analytic all-history fact, with no
per-pass reset and no periodic averaging assumption.

A bad event has a canonical actual witness: choose the first later
checkpoint at which its site c_i changes from LOW to HIGH. The matching
pass that causes this sends the LOW formerly at c_i to c_i-h for its
actual gap h; this is a real smaller-endpoint LOW transport, not a
virtual entropy loss or a separately chosen input. Subsequent refilling
of c_i is immaterial to this first-loss witness.

For any two events i<j on this no-right segment that use the SAME physical
parent site c_i=c_j=c, we have

    p_i=c+2g_i,  post_i=c+g_i,  p_j=c+2g_j.

Monotonicity of the marked physical path gives p_j<=post_i, and therefore

    2g_j<=g_i.                                        (DP2)

Thus, for fixed c, all repeated accusations have geometrically decreasing
gaps. There is at most one accusation in each half-open dyadic interval
[H,2H). In a matching prefix where q<=g<q(q-1), there are at most
1+ceil(log2(q-1)) such accusations at one site within a no-right segment.
This remains true when the same LOW-loss pass witnesses several events;
its multiplicity then carries actual gap-scale separation.

The surviving difficulty is right-motion renewal: a later right move
can revisit a higher frontier, allowing the same parent site to be
accused again at an old scale. The all-hole numeric-descending example
has quadratic many true marker left fees, strictly alternating R,L;
it has no long no-right runs at all. Therefore DP1--2 cannot alone prove
a generic or selected-word fee bound. The weighted-degree word gives
exact lower-degree corridors for R(g) followed by L(g') within one layer,
recorded in degree-corridor.md. The active question is whether those
corridors constrain renewed same-scale accusations with bounded total
multiplicity on ONE actual smooth/Gray history.


Parent's exact dynamic counter usefully shows that the bad term is real:
q16, counts (6,6,7,0,1,2,2,1,2,1,2,3,4,3,4,5), marker runner0,
word(37,19,18), has all three actual actions LEFT, at positions
96 ->59 ->40 ->22, with all marker underloads0. Both adjacent thresholds
really hold16,17 and the relevant2g,3g parents at each checkpoint.
Here37=19+18, so all selected subset sums are NOT distinct. The first
parent site96-74=22 was initially LOW and is HIGH at the final marked
position. The last two parents remain LOW. Thus DP1 correctly counts
two good and one bad event; removing bad from the theorem is invalid.
This is an exact root witness, independently replayed in this note's
new dynamic-parent-check.py, not another search or a stopping result.

The same new checker passed1440 actual random legal whole histories,
77520 matching passes,2020 no-right segments, and697 good left events
throughq19. The random sample happened to have no washed-parent lefts;
the explicit counter ensures the new bad-event branch is also exercised.
It checks common conserved frontier mean, actual q/q+1 legality,
all good-event subset sums, and scale-separated repeated parent sites.
