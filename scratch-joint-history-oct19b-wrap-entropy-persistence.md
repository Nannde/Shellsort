# Coherent wrap digits consume entropy of persistent thin coordinate populations

2026-10-19. Positive cross-scale continuation of the actual truncated
wrap word TC. This supplies a jointly selectable multi-scale property
of its retained lineages. It concerns the SAME original keys at actual
checkpoints when they admit the specified common coordinate charts.
An extraction or chart-change payment for arbitrary successful giant
cores is not yet proved. Consequently this is not a final ordinary
worst-case improvement, and it does not resolve TC5's scan issue.

## WE1. The wrap innovations are exactly independent in reverse scale

Let q_s=q_0/2^s and write one coherent lineage as

    3g_s=g_(s-1)+m_s q_s,
    g_s in [q_s,2q_s),       m_s in {0,1,2,3}.         WE1

Given the finer-scale integer g_s, its possible parents are

    g_(s-1)=3g_s-m_s q_s in [2q_s,4q_s).

The allowed m_s lie in the half-open interval

    3g_s/q_s-4 < m_s <= 3g_s/q_s-2,

which has length exactly two. Hence they are TWO CONSECUTIVE
integers. A uniform parent in [2q_s,4q_s) maps to a uniform g_s,
and conditional on that g_s its two preimages are equiprobable.

It follows by induction that a uniform coarse root can be sampled by
first taking its finest descendant uniformly, then independently
choosing one fair preimage bit at every preceding scale. For d
independent roots all these bits are independent across lineages too.
In particular, conditional on ALL finer-scale data, the next wrap
row has the exact form

    m_s(i)=u_s(i)+b_s(i),
    b_s(i) independent Bernoulli(1/2),                WE2

where u_s(i) is an integer fixed by the revealed finer data. No claim
that forward-scale rows are independent is needed or made.

## WE2. Joint anti-concentration for every fixed pair of bit coordinates

Fix e,f in {0,1}^d independently of the sampled roots and put
h=Hamming(e,f)>0. Conditional on finer data,

    m_s dot(e-f)=constant+sum_(h coordinates) +/- b_s(i).

After replacing a negative Bernoulli bit by its complement, its
random part is a translated Binomial(h,1/2). The central binomial
coefficient bound therefore gives, for any fixed H>=0,

    P(|m_s dot(e-f)|<=H | finer data)
        <= min(1, C(1+H)/sqrt(h)).

For t successive wrap rows, reveal them from the finest end to the
coarsest and condition successively. The tower property gives

    P(all s: |m_s dot(e-f)|<=H)
        <= min(1, C(1+H)/sqrt(h))^t.                 WE3

Thus a genuine t-scale gain is available even though the forward
digits and the actual gap labels are strongly dependent.

## WE3. Uniform narrow-fiber bound, allowing input-dependent populations

For a realized t-by-d wrap matrix define

    A(d,t,H)=max over real intervals I_s of length H
       #{e in {0,1}^d: m_s dot e in I_s for every s}.

The maximizing subset may depend arbitrarily on the entire realized
matrix; this is not a bound merely for a preselected population.
Fix h_0 between1 and d and let B(d,h_0) be the number of bit vectors
at distance less than h_0 from one vector. If M>=2B(d,h_0), then
any subset of size M has at least M^2/2 ORDERED pairs at distance
at least h_0. If it belongs to one of the boxes above, every such
pair has |m_s dot(e-f)|<=H for all s.

Let Z count all these high-distance pairs in the full hypercube.
WE3 and linearity of expectation give

    E Z <=4^d [C(1+H)/sqrt(h_0)]^t.

Markov's inequality consequently proves the explicit uniform bound

    P(A(d,t,H)>=M)
      <=(2*4^d/M^2)[C(1+H)/sqrt(h_0)]^t,
    whenever M>=2B(d,h_0).                           WE4

No union bound over all subsets or all boxes was taken; their
input-dependent choice is handled by the single ordered-pair count.

For example choose h_0=floor(d/32), take H<=C_0 log(2d) with fixed
C_0, and put M=ceil(2^d d^(-t/8)). For all sufficiently large d,
uniformly in 1<=t<=d/log_2 d, the Hamming-ball condition holds and

    P(A(d,t,H)>=M)<=2d^(-t/8).                       WE5

Indeed B(d,h_0)<=2^(d/4) eventually, while M>=2^(7d/8). After
substitution in WE4 its probability is bounded by
2[C'(1+log d)d^(-1/4)]^t, which is at most2d^(-t/8)
after one absolute cutoff depending on C_0.

## WE4. This gate can be selected simultaneously with the actual TC word

For each active finer endpoint q choose d=D(q) coherent retained
lineages and t=floor(d/log_2 d), provided the window of t coarser
scales exists below the chosen top modulus. The SAME first d indices
are retained throughout this window because TC dictionaries grow
toward coarser scales. Fix H=ceil(C_0 log(2d)).

Require the finite test A(d,t,H)<ceil(2^d d^(-t/8)) for that window.
For large d, WE5 bounds its failure by exp(-c d), since
t log d is a positive constant times d. With D(q)=C log(8q), its
failure is q^(-cC) up to absolute constants. Increasing the fixed
sampling constant and the fixed active cutoff makes the sum over
all dyadic endpoints less than1/4. There is only one such window
per endpoint in this statement; no unproved union over arbitrary
coordinate subsets is included.

The Fourier failures and same-stage four-term failures in TC6 can
each be given probability less than1/4 as well. Hence the positive
probability intersection defines one initial root array satisfying
ALL three classes of tests. The same lexicographic selection gives
a deterministic input-independent whole word. This entropy gate
adds no gaps, passes, scans, or acquisition obligations. Its exact
finite test can enumerate bit vectors and their integer row sums;
computational efficiency of selecting the nonuniform dictionary is
not being counted as array sorting operations.

## WE5. An actual persistent thin coordinate population must pay the gate

Suppose the SAME original numeric keys are indexed by a subset
E of {0,1}^d at t+1 actual scale checkpoints. Let their ORIGINAL
global numeric ranks be Y(e), of diameter at most K. Suppose their
ACTUAL positions have common positive-coordinate charts

    P_s(e)=c_s+sum_i e_i g_s(i),     s=0,...,t,       WE6

with the same e coordinates and the same coherent lineages at
every checkpoint. This is a substantive condition: an arbitrary
successful component or a newly relabeled cube is not asserted to
have these charts. Assume additionally

    |P_s(e)-Y(e)|<=A q_s log(2d) for all s,e,
    K<=epsilon q_t,

with fixed A,epsilon. The exact retained-parent identities give

    q_s m_s dot e=3P_s(e)-P_(s-1)(e)+constant_s.

Write P_s(e)=Y(e)+err_s(e), retaining the original global ranks.
Then the nonconstant part on the right is

    2Y(e)+3err_s(e)-err_(s-1)(e).

Because q_(s-1)=2q_s, its range divided by q_s is at most

    2K/q_s+10A log(2d)
       <=2epsilon+10A log(2d).                       WE7

Thus E lies in one of the simultaneous narrow boxes tested in
WE4--WE5, with one fixed C_0 depending only on A,epsilon. On the
selected actual word it follows that

    |E|<ceil(2^d d^(-t/8))                            WE8

over the full length t~d/log d window. More generally WE4 gives
the explicit shorter-window probability needed for other finite
selection laws. The logarithm of WE8 loses at least (t/8)log d
from the full d-bit population, which is a shared cross-scale
entropy loss rather than a fresh stage displacement price.

The condition WE6 explains the intended scope and limitation.
Homogeneous wrap digits on one central Hamming layer can be
absorbed into c_s, so a one-stage argument cannot force a gain.
The independent reverse innovations make simultaneous absorption
over many actual scales expensive for a fixed coordinate population.
The pure Apery recurrence's zero-wrap relation has no such entropy
source. For a general actual ordinary history, however, keys may
change coordinate charts, enter a population from elsewhere, or
only expose partial pieces at different checkpoints. A bounded-load
extraction retaining the original Y(e), or a payment for those
changes and injections, is still required before WE8 yields a move
bound for the remaining giant core. No such extraction is asserted
here, and no improved final asymptotic order is claimed.

## WE6. The displacement tube can be made actual at a whole-history price

In the actual TC word, the Fourier checkpoint moment has fixed
constants c,A_0 such that

    sum_keys exp(c |position-rank|/q_s)<=A_0 N

at each complete scale checkpoint. Consider one WE window and its
t+1 cuts, with d=D(q_t), t=O(d/logd). Mark an ORIGINAL key if it
violates |position-rank|<=A q_s log(2d) at ANY of those cuts.
The exponential moment and a union bound over these actual cuts give

    #marked keys <= C N d^(1-cA).                    WE9

All dictionaries in the window have size O(d): their logarithmic
scales differ by only O(t), so D(q_0)=d+O(t). Each block has
O(logd) helper passes. Thus the complete window has
O(t d logd)=O(d^2) lower matching passes. A fixed key participates
at most once in each such pass. Consequently ALL actual lower-tube
successes incident to any marked key cost at most

    C N d^(3-cA).                                    WE10

Choose the fixed A so cA>=5. Then this whole marked-key fee is at
most C N/d^2 for the window. Anchor and boundary events are already
prepaid by TC and remain in its trajectory; they need not satisfy a
matching participation assertion here. One may take disjoint WE
windows, or even sum this bound over one window per dyadic endpoint:
the latter has only O(logN) windows, so gives an acceptable
O(NlogN) whole-history fee. No independent input or stage maximum
is summed.

After this payment, every unmarked original key satisfies the hard
displacement condition in WE5 SIMULTANEOUSLY at every cut of the
chosen window. Therefore that hard tube is not an extra free input
assumption for the remaining matching traffic. The substantive
unresolved condition is the extraction of common coordinate charts
WE6, together with fixed narrow original numeric populations and a
bound on the cost of changing those charts. This refinement supplies
the actual displacement part of that extraction without purchasing
a new stock for each candidate cube or each checkpoint.

## WE7. Fixed coordinate signs and arbitrary whole-chart reflections are allowed

The common-positive chart in WE5 can be broadened without assuming
new independence. Allow one sign sigma_i in {-1,1} per lineage,
chosen AFTER the root matrix is known, provided that it stays fixed
through the window. At each checkpoint also allow an arbitrary
whole-chart reflection eta_s in {-1,1}:

    P_s(e)=c_s+eta_s sum_i sigma_i e_i g_s(i).        WE11

The original key indexing e and original ranks Y(e) remain fixed.
Multiplying the chart by eta_s before using WE1 gives

    q_s sum_i sigma_i m_s(i)e_i
       =3eta_s P_s(e)-eta_(s-1)P_(s-1)(e)+constant.

Its original-rank term has coefficient 3eta_s-eta_(s-1), of absolute
value at most4. Under the same actual displacement tube, each signed
row therefore has range at most

    4epsilon+10A log(2d).                            WE12

There is no union cost for the eta_s: every choice yields the SAME
narrow signed-row condition WE12. In particular, flipping ALL cube
coordinates together between checkpoints does not evade the gate.

In fact there is ZERO probability cost for all fixed sigma choices.
Define f_i=e_i when sigma_i=1 and f_i=1-e_i when sigma_i=-1. This is
one fixed bijection of the bit cube, and

    sum_i sigma_i m_s(i)e_i
        =sum_i m_s(i)f_i-sum_(sigma_i=-1) m_s(i).     WE13

The final term is absorbed by the arbitrary center of that row's
interval. Hence the maximal narrow-fiber size A(d,t,H) is EXACTLY
invariant under every fixed sign choice, even when the choice is
made after seeing all roots. Relabeling the bit coordinates once
does not change any original numeric rank Y(e) or actual position.
WE5 and its simultaneous selection therefore apply to WE11
directly, without a 2^d union bound or a longer window.

This version covers fixed signed coordinate charts and arbitrary
common reflections across actual stages. It still does not cover
independent reassignments of individual coordinates or arbitrary
new charts; those changes remain a real extraction/payment obligation.

## WE8. Polynomial-density slabs cannot persist for even a fixed number of scales

Fix an arbitrary positive constant B. Put

    M=ceil(2^d/d^B),       t_B=ceil(4B+12).

Use WE4 with h_0=floor(d/32) and H<=C_0 log(2d). Its Hamming-ball
condition holds for all sufficiently large d, and it gives

    P(A(d,t_B,H)>=M)
       <=2d^(2B)[C(1+logd)]^t_B d^(-t_B/2)
       <=d^(-3)                                      WE14

after an absolute cutoff depending on B,C_0. The last inequality
uses 2B-t_B/2<=-6, so the fixed power of logd is absorbed into d^3.

For dyadic q=2^k one has d=D(q)=Theta(k). Therefore the sum of WE14
over all sufficiently large stage endpoints is bounded by a constant
times sum_k k^(-3), whose tail tends to zero. One can impose this
fixed-length gate at EVERY complete stage window, with total failure
probability below any chosen positive budget. It coexists with TC's
Fourier gates, four-term gates, and WE4's longer-window gates, after
enlarging the fixed active cutoff. For finitely many chosen constants
B the same statement holds by dividing the probability budget.

On the resulting deterministic word, an actual narrow original
numeric population obeying the signed persistent chart WE11 and
the paid displacement tube can contain fewer than2^d/d^B keys over
t_B scales. This specifically attacks the polynomial-density
middle-layer slabs that defeat a one-stage geometric price: they
cannot preserve that SAME signed coordinate chart and population
for even a sufficiently long fixed number of consecutive scales.
No fresh worst input or independently sampled scale is used. The
remaining constructive obligation is to charge changes of charts,
coordinate populations, and injections in the full ordinary giant
core, or extract enough persistent pieces with bounded load.

Fresh independent `scratch_joint_history_oct19b_wrap_entropy_probe.py`
finished with36,868 coherent-root histories and254 full fixed-sign
charts, terminal0. It verifies conditional equal-multiplicity
preimages given all finer rows and exact translation of the complete
joint row-sum multiset under every tested fixed sign pattern. It does
not replace the all-size probability and actual-history arguments,
test astronomical dictionaries, or assert a final asymptotic bound.

## WE9. Arbitrary positive-fraction inherited coordinate subsets

Fix constants alpha,theta in (0,1). Allow the d chart coordinates
to be an adaptively chosen subset I of a larger inherited prefix
of d_0 lineages, with d>=alpha d_0. The SAME prefix and subset are
retained at every cut of the window. For each fixed I the independent
reverse innovations and WE4 apply. There are at most

    binom(d_0,d)<=(e d_0/d)^d

choices of I. Fixed signs cost zero by WE13; whole-chart reflections
likewise impose only the same row-width condition.

Choose a fixed delta>0 so the binary entropy H_2(delta)<theta/2.
Put h_0=floor(delta d), M=ceil(2^(theta d)), and

    t=ceil(C_* d/log_2 d),
    C_*>4(1-theta)+2log_2(e/alpha)+10.                WE15

The Hamming-ball condition in WE4 holds after an absolute cutoff.
For H<=C_0 log(2d), its logarithmic failure bound, after union over
the possible coordinate subsets of this dimension, is at most

    d log(e/alpha)+2(1-theta)d log2
      +t log[C_delta(1+logd)]-(t/2)logd+O(1)
        <=-4d log2                                   WE16

for all sufficiently large d. The strict margin in C_* pays the
o(d) contribution t loglogd. Union over the at most d_0 dimensions
adds only log d_0 and preserves exp(-c_alpha d_0) decay. There is
NO upper restriction on C_* here: the target M=2^(theta d) was
chosen independently of t, unlike the special parameter laws WE5
and WE8. This distinction permits arbitrarily small FIXED alpha.

With d_0=D(q)=Theta(logq), the failure probabilities are summable
over dyadic q. If a larger summability exponent is needed, simply
increase the fixed C_*, leaving M unchanged. The windows have
length O(d/logd)=o(logq), so all complete such windows can be
included in the initial root selection without adding a pass.

This resolves a real applicability limitation of using the full
Fourier prefix dimension. The sampling constant in D(q) may be
large, making2^(theta D(q)) exceed the actual array length and
render a full-prefix population bound vacuous. Instead take, for
example, actual chart dimensions near d=(1/2)log_2q, which form a
small but fixed fraction alpha of D(q). Their entire coordinate
cube has size about sqrt(q), and the selected bound2^(theta d)
is about q^(theta/2), below that actual population. WE16 applies
uniformly to ANY adaptively selected such subset of the retained
dictionary, with the SAME original keys and coordinates through
the actual window. No independent optimal subset is resampled
at different cuts.

This does not assert the fixed-length polynomial-density WE8 gate
simultaneously over exponentially many coordinate subsets: WE8 has
only polynomially small per-subset failure, so that extension would
be invalid. WE16 pays that freedom by a longer O(d/logd) window and
an exponential population loss. Actual time-dependent changes of
coordinate basis, population, or key indexing remain unpaid.

## WE10. The actual short helper multipliers can be retained

Allow one fixed positive integer lambda_i per coordinate through
the actual window, so the chart is

    P_s(e)=c_s+eta_s sum_i sigma_i lambda_i e_i g_s(i).

For a fixed coordinate pair e,f at Hamming distance h, the reverse
innovation is now a translated sum of h independent Bernoulli bits
with NONZERO integer coefficients +/-lambda_i. Complement the bits
with negative coefficients. Every exact level set of the resulting
positive-weight subset sum is an antichain in the Boolean lattice:
adding any nonempty set of coordinates strictly increases the sum.
Sperner's counting argument bounds that level set by
binom(h,floor(h/2)). One elementary proof counts its intersections
with every maximal permutation chain; each chain contains at most
one member, and a size-k member belongs to k!(h-k)! chains. Thus the
sum over the antichain of1/binom(h,k) is at most1, giving the stated
bound by the largest binomial coefficient.

An interval of length H contains at most floor(H)+1 integer values.
The conditional row probability is therefore at most

    C(1+H)/sqrt(h),                                  WE17

with the SAME constant as WE2, independently of the magnitudes or
common factors of the positive integer weights. The reverse tower
argument, pair count, and fixed-sign translation continue unchanged.

In the actual TC lower tubes, lambda_i can be chosen from the
J powers of two {1,2,...,2^(J-1)}, with J=O(loglogq). In one O(d)-
stage window all these possibilities fit in a common list of at
most J_max=O(loglogq) choices. Allow the subset and its lambda
choices to depend on the full realized root array and actual input,
but keep them FIXED THROUGH THE WINDOW. For fixed dimension d
there are at most

    (e d_0/d)^d J_max^d

such choices. With M=ceil(2^(theta d)), h_0=floor(delta d) and
H_2(delta)<theta/2, choose

    t=ceil(C_* d[1+log_2 J_max]/log_2 d),             WE18

where the fixed C_* is sufficiently large in terms of theta and
the lower fraction alpha<=d/d_0. Taking logarithms in WE4 shows
that -(t/2)logd pays BOTH the dlogJ_max selection cost and the
ordinary dlog(e/alpha)+2(1-theta)dlog2 terms, with a remaining
negative margin of order d. The term tloglogd is smaller because
logJ_max=O(logloglogq) and logd=Theta(loglogq).

Hence the total failure after all subset, multiplier and dimension
choices is at most exp(-c d_0), with an arbitrarily large fixed c
available by increasing C_*. These tests are summable over all
dyadic endpoints and coexist with the actual TC selection. Since
d=Theta(logq) for fixed alpha and J_max=O(loglogq),

    t=O(logq * logloglogq/loglogq)=o(logq).            WE19

The actual hard-tube payment WE6 remains available with the same
large fixed A: these windows have t<=C d eventually, and at most
O(d^2logd) matching passes. By choosing cA>=7 the marked-key fee
is at most C N/d^2. The finitely many smaller parameters are again
absorbed into an absolute active cutoff.

The position identity still cancels the fixed lambda_i exactly,
giving row coefficients lambda_i m_s(i); its original-rank term
and displacement errors retain the SAME bound WE12. Thus this
extension applies to the actual one-dimensional helper tubes, with
their original numeric labels and adaptive but persistent helper
multipliers included. Time-dependent choices of those multipliers,
coordinate basis, or population are not inferred cheap by WE18.

## WE11. Sublinear-dimensional integer lattice charts, on a sublinear window

The Bernoulli argument is not restricted to binary coordinate sets.
For a fixed alphabet b>=2 let e range over {0,...,b-1}^d. A pair
at coordinate Hamming distance h again has a translated reverse
innovation sum with h NONZERO integer coefficients
lambda_i(e_i-f_i). WE17 therefore applies unchanged. The total pair
universe now has size b^(2d), and a coordinate Hamming ball of radius
less than delta d has at most

    sum_(j<delta d) binom(d,j)(b-1)^j
       <=exp[d H(delta)+delta d log b+O(logd)]

points. For any fixed theta in (0,1), choose fixed delta<theta/4;
when b grows, this is eventually smaller than b^(theta d)/2.
With M=ceil(b^(theta d)), the uniform fiber argument gives

    P(max narrow fiber>=M)
       <=2 b^(2(1-theta)d)
             [C_delta(1+H)/sqrt d]^t.                WE20

Fixed individual signs are still absorbed by the coordinate
reflection e_i -> (b-1)-e_i, and whole-chart reflections work as
before. Retain actual helper weights lambda_i if desired.

Here is a useful parameter law that does not require a positive
fraction of the large Fourier prefix. Put L=log_2q, fix any small
constant a>0, and choose

    d=floor(a L/log_2(2+L)),      b=ceil(d),
    t=ceil(C_a d),               H=C_0 log(2D(q)).    WE21

Use ANY adaptively selected d lineages from the inherited prefix
D(q)=Theta(L), with any persistent helper multipliers from the
J_max=O(logL) choices. The selection cost is at most

    d log(eD(q)/d)+d log J_max=O(d loglog L).

By contrast log b=log d+O(1)=Theta(logL), and the negative row
term in WE20 is -(t/2)logd. For C_a sufficiently large it pays
the positive 2(1-theta)dlogb term, all the selection costs above,
and tlog[C_delta(1+H)], leaving

    log(total failure)<=-c C_a dlogd<=-c' C_a a L.    WE22

Choosing C_a larger makes the exponent in q arbitrarily large,
so these tests are summable at EVERY dyadic endpoint and can be
included in the same deterministic TC root selection. All choices
are fixed before the ordinary input is seen. Their complete window
length satisfies

    t=O(logq/loglogq)=o(logq),
    M=b^(theta d)=q^(theta a+o(1)).                  WE23

For a<1/theta this is a population bound below q, with no dependence
on the possibly large constant in the Fourier dictionary size.
The inherited lineages need only be a vanishing fraction of that
dictionary. The actual displacement tube of WE6 is paid on these
windows as well: t<=D(q) eventually and there are O(D(q)^2logD(q))
matching passes, so a sufficiently large fixed cA still gives a
summable marked-key fee.

The actual-position conclusion uses the chart

    P_s(e)=c_s+eta_s sum_i sigma_i lambda_i e_i g_s(i)

for the SAME original keys, integer coordinates, selected lineages
and helper multipliers through the window. A narrow original-rank
population and the paid hard tube imply the same row-width bound
WE12, so its population is less than M. Thus persistent bounded-
alphabet lattice charts are also obstructed at a window length of
order logq/loglogq, rather than requiring the exponentially complete
binary cube or a positive fraction of all lineages. Extracting such
charts from arbitrary actual large success balls, and paying changes
of charts and injected keys, remains required; WE20--WE23 do not
assert that extraction or a final whole-word cost improvement.

## WE12. Internal key permutations do NOT destroy the occupancy gate

There is a stronger actual interpretation of the position argument
which removes an unnecessary token-affinity condition in WE5. Keep
the SAME coordinate domain E, lineages, fixed signs/multipliers and
allowed whole reflections in the position charts. At each actual
checkpoint let the chart site P_s(e) be occupied by an arbitrary
original numeric rank Y_s(e) from ONE fixed global rank interval I
of diameter K. Keys may be permuted freely among the chart sites,
and the key occupying coordinate e may even enter or leave between
cuts. The only requirements are that each occupied chart site has
its actual rank in I and obeys the already paid displacement tube.

For each row the exact physical chart identity still gives

    q_s sum_i sigma_i lambda_i m_s(i)e_i
        =3eta_s P_s(e)-eta_(s-1)P_(s-1)(e)+constant.

Write P_s(e)=Y_s(e)+err_s(e). Although Y_s and Y_(s-1) need NOT
agree at e, the range of

    3eta_s Y_s(e)-eta_(s-1)Y_(s-1)(e)

over E is at most4K, since both rank functions take their values
in the SAME original interval I. Consequently the SAME WE12 row
bound 4epsilon+10Alog(2d) holds whenever K<=epsilon q_t.
Every selected fiber bound WE5, WE8, WE16, WE18 and WE23 therefore
applies to these actual OCCUPANCY charts too. In particular arbitrary
internal comparisons and permutations of the I-keys do not by
themselves invalidate the gate. No fresh local numeric ranks or
independent optimizing inputs are being introduced.

There is also an explicit robustness statement. Suppose at cut s
the good I-occupied coordinates form E_s in a fixed master domain
E_master, and let

    R=sum_(s=0)^t |E_master minus E_s|.

Their common intersection E has size at least |E_master|-R. On
that common E the exact argument above applies. Hence on a word
whose selected fiber cap for this window is M,

    |E_master| <= M+R.                               WE24

Thus a large persistent geometric chart must have a corresponding
amount of actual wrong-population or bad-displacement occupancy
over its checkpoints. Bad-displacement keys can be paid by WE6.
Wrong-population occupancy is a genuine cache-membership defect,
rather than a charge for internal key reordering. Charging its
total R with bounded load still requires an actual extraction and
time-multiplicity argument: one outside key left at a chart site
can be counted at several cuts, and charts selected independently
at different scales need not have a common coordinate domain.

The hard remaining condition is therefore geometric chart
persistence/extraction with controlled occupancy defects. Fixed
original-token affinity and payment for every internal permutation
are NOT needed for this gate. This is a substantive relaxation for
the ordinary-history problem, while not yet an unrestricted move
bound or a final asymptotic improvement.

The numerical interval center may in fact change with the cut. If
at cut s all Y_s(e) belong to ANY interval I_s of diameter K_s,
then the rank-term range is at most3K_s+K_(s-1). Its center is
absorbed into that row's arbitrary constant. If K_s<=epsilon q_s
at every cut, this is at most5epsilon q_s. Thus the same gate
holds with a changed absolute C_0 even for independently centered
narrow numeric populations at different cuts, provided the SAME
geometric coordinate domain and lineages persist. Equivalently,
one can state the gate directly for chart sites lying in a
physical interval of width C q_s log(2d) at every cut. This broader
geometric form supplies no new occupancy-defect or injection
payment by itself; it clarifies precisely which persistence is
essential and which original-key affinity is unnecessary.
