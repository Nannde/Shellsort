# A growing spectral gain for the union of coherent actual scales

2026-10-19. Constructive continuation beyond fixed-coordinate charts.
This proves a multi-scale support property with a growing spectral
gain. The last section states the exact physical-cache transfer and
its residue-load limitation. No unrestricted ordinary worst-case
improvement is claimed, and no frozen note is changed.

## WF1. A globally stratified coherent word with a paid growing cutoff

For actual length N take a dyadic top modulus Q comparable with N.
Choose a sufficiently large fixed C_*, put

    L=ceil(C_*log(2N)), t=max(1,floor(L^(1/3))),
    M_0=2^ceil(log_2(8t)), D=M_0 ceil(L/M_0).

Then8t<=M_0<16t, D is a multiple of M_0, D=Theta(log(2N)), and
t=Theta(D^(1/3)), without a circular parameter definition. For
the bounded small N where M_0 exceeds Q, simply use the paid
finite first-moment sorting kernel; all asymptotic arguments begin
after one fixed cutoff. Take D independent initial
roots, with root i uniform among residues a modulo Q satisfying

    a == i modulo M_0.

Use the SAME D coherent ternary-wrap lineages at every active scale;
they are not thinned. All active q are divisible by M_0. At every
such q the coherent residues are independent and their prescribed
classes modulo M_0 run equally often over every residue class.
The class labels are permuted by multiplication by a power of3.

Use TC's exact truncated helper word with M=2^ceil(log_2D), so
anchors and all nonmatching boundaries cost O(NlogN). Choose an
active cutoff q_cut, a dyadic number between D^8 and2D^8, and
stop these stages there. The actual preceding Fourier checkpoint
has F<=CNq_cut. Finish by the literal finite first-moment short
Pratt kernel with K=1,m=ceil(Cq_cut), whose full moves, comparisons
and scans cost O(Nlog^2q_cut)=O(Nlog^2log(2N)). This is a PAID
growing cutoff, not an absolute-small-scale assertion.

The ordinary individual-stage Fourier and four-term gates can
coexist with this stratification. For Fourier, roots are independent,
and the sum of their conditional character means is exactly zero
for characters trivial on the high-bit subgroup, while every
other conditional mean is zero separately. Hoeffding gives the
usual O(q exp(-cD)) failure. For an integer four-term relation,
conditioning on all but one root leaves at most one allowed
integer current gap in its stratum, with probability at most
M_0/q. The total same-stage failure summed over q>=q_cut is at
most C M_0(DlogD)^4/q_cut=o(1). The top/vacuous and finite-small-N
cases are absorbed by increasing fixed constants.

## WF2. Exact common-modulus trajectory of one lineage

Fix a complete window of t successive active dyadic stages and
write q for its FINEST modulus. The coarser moduli are 2^s q.
In the common cyclic group Z/qZ, the actual gap of lineage i at
the s-th coarser stage has residue

    g_(i,s) ==3^s a_i modulo q,      0<=s<t,          WF1

where a_i is its finest coherent residue. This follows EXACTLY
from 3g_fine=g_coarse+m q_fine and divisibility of every modulus
by q. There are no independent-stage random samples here.

The a_i are independent; their prescribed classes modulo M_0
are uniformly repeated, and conditional on its class each is
uniform in the remaining high bits modulo q.

For a nontrivial character chi of exact order L (a power of two)
put

    S_i=sum_(s=0)^(t-1) chi(3^s a_i).

We will select roots so that simultaneously for EVERY complete
window and EVERY nontrivial character,

    |sum_i S_i| <= C D sqrt(t).                      WF2

Thus the empirical union of its Dt actual main gaps has Fourier
bias at most C/sqrt(t), a growing gain over a per-stage constant.

## WF3. Low orders vanish, and intermediate orders have a shared variance

If L<=M_0, the equally populated prescribed classes give
sum_i S_i=0 exactly. Now suppose L>M_0. Each individual S_i has
conditional mean zero. Moreover

    sum_i E |S_i|^2 =Dt.                             WF3

To prove this, expand cross terms with difference 3^u-3^v. A
conditional high-bit average can be nonzero only when L/M_0
divides that difference. Summing its remaining phase equally over
all M_0 prescribed classes kills it unless L divides the
difference. For powers of two L>=8, the multiplicative order of3
modulo L is L/4. Since L>M_0>=8t, no distinct u,v<t have this
property. Only the Dt diagonal terms survive. This is an aggregate
variance identity; individual strata need not have variance t.

Each real projection of S_i is bounded by t. Bernstein's inequality
for independent strata, using WF3, therefore gives

    P(|sum_iS_i|>rho Dt)
       <=4 exp[-c rho^2 Dt/(1+rho t)].               WF4

For intermediate orders M_0<L<=M_0*3^t, the total number of
characters is at most2M_0*3^t. Set rho=C/sqrt(t). The negative
exponent in WF4 is at least c_C D/sqrt(t), whereas the logarithm
of that character count is O(t+logt). With t=D^(1/3), the former
is of order D^(5/6) and dominates the latter D^(1/3). A union over
all O(logN)=O(D) complete windows still tends to zero.

## WF4. High orders have an elementary exact subgaussian estimate

Suppose L>M_0*3^t and put L'=L/M_0. Within a prescribed stratum,
the functions chi(3^s a_i) are characters of a uniform high-bit
variable modulo L', with arbitrary fixed phases. The frequencies
1,3,...,3^(t-1) are dissociated there: any signed sum with each
coefficient in {-1,0,1} has absolute value below3^t and is zero
only when all coefficients vanish. Balanced ternary uniqueness
gives the latter assertion. Hence it cannot vanish modulo L'.

For a real projection write X_s=cos(3^s theta+phase_s). For
|lambda|<=1/2, the pointwise bound

    exp(lambda X_s)<=(1+lambda X_s)exp(lambda^2)

holds. Expanding the product over s and averaging over the high-bit
variable leaves only its empty term, by the dissociation above.
Consequently, in EVERY prescribed stratum and every real direction,

    E exp(lambda Re(z S_i))<=exp(t lambda^2), |z|=1.

Independent root choices multiply these estimates. A four-direction
bound then gives, for0<rho<=1,

    P(|sum_iS_i|>rho Dt)<=4exp(-c rho^2 Dt).          WF5

With rho=C/sqrt(t), this is exp(-c C^2D). There are fewer than N
characters and O(logN) windows. A sufficiently large fixed C and
the fixed constant in D make their total failure less than1/8.

Combining WF3--WF5, the intermediate-order estimates and the
ordinary TC gates leaves positive probability for ONE root array
satisfying ALL gates at once. Its lexicographically first choice
defines a deterministic input-independent standard insertion word.
The union gain WF2 is therefore a real selectable support property,
not an expectation over input-dependent favorable words.

## WF5. Exact physical-cache consequence, with the necessary residue load

For an arbitrary fixed physical site set A and the finest modulus q
let f(r) count its sites congruent to r modulo q. The number of
physical edges inside A whose distances belong to the window's
Dt main gaps, with multiplicity of requests, is at most the cyclic
correlation sum

    sum_(i,s) sum_r f(r)f(r+g_(i,s)).

Discrete Fourier expansion and WF2 bound this by

    Dt |A|^2/q + C D sqrt(t) sum_r f(r)^2.            WF6

The zero frequency gives its first term, and Parseval gives the
second. Every actual physical edge is counted by the cyclic
correlation, even when A spans many q-periods; the inequality
allows overcounting rather than making a false residue injection.

For site pools of size |A|<=q/sqrt(t) and residue load
max_r f(r)<=Lambda, WF6 gives

    edge_count<=C(1+Lambda) D sqrt(t)|A|.             WF7

This saves a factor sqrt(t)=Theta(D^(1/6)) against the independent
tD|A| price on the ENTIRE common pool, without extracting a cube
or prescribing a fixed coordinate chart. Disjoint fixed pools share
sum|A|<=N. Existing moving-cache epochs can retain all actual
outside edits as hooks; pricing their load and residue multiplicity
is still required for arbitrary ordinary histories.

In particular q-heldness alone does NOT imply max f<=1 for a narrow
numeric-rank population: several of its keys may occupy one runner.
Nor can WF6 be applied to independently reset caches at different
stages or to helper layers without tracking their actual gaps and
edge multiplicity. Uniform Fourier control for a fixed power-of-two
helper layer follows by composing a character with that multiplier,
but characters made trivial by the multiplier contribute a new
main term and require the corresponding coarser residue load.
These actual cache and helper issues, and TC's full scan overhead,
remain before WF7 can yield an unrestricted final cost gain.

## WF6. Actual final-cut localization pays the residue load for fixed pools

Suppose a collection of DISJOINT physical pools A_l is fixed through
one actual window. At its finest complete checkpoint suppose all
keys occupying A_l belong to one original numeric interval I_l of
diameter K<=q/sqrt(t). Retain every original key label. Mark a key
bad if its displacement at that actual cut exceeds A q log(2D),
with A a sufficiently large fixed constant.

The checkpoint exponential moment bounds their total number by
C N D^(-cA). Mark their FINAL PHYSICAL SITES bad as well. There
are at most C D t logD lower matching gaps in the window, and
every actual physical edge at one such gap is used at most once.
A fixed physical site has at most C D t logD potential charged
incident edges. ALL matching events touching any bad FINAL SITE
therefore cost at most

    C N D^(1-cA)t logD.                              WF8

This is a physical support-degree payment, independent of which
original key occupies a bad final site earlier in the window.
It does not confuse key participation with physical membership.
Anchor and nonmatching boundary actions remain prepaid separately.
Choose cA sufficiently large, using t=D^(1/3), to make WF8 at most
CN/D^2. This payment is summable even if one window is charged at
each actual stage endpoint.

Every remaining site's final rank belongs to I_l and differs from
its position by at most A qlog(2D). Therefore the good final-site
set A_l^good lies in the literal physical interval

    I_l+[-Aqlog(2D),Aqlog(2D)],

whose length is at most K+2Aqlog(2D). Its residue load modulo q
is at most C_A log(2D), regardless of the window's much larger
coarsest physical scale. This replaces the false bound2^t obtained
by folding an arbitrary coarsest ambient interval.

After paying WF8, every remaining charged actual edge has both
endpoints in its corresponding GOOD FIXED pool. WF7 and disjointness
give the genuine joint edge count

    total <=C_A N D sqrt(t) log(2D),                 WF9

for main gaps, a growing saving sqrt(t)/logD against NtD. Within
a FIXED pool, arbitrary internal key permutations are allowed:
events at bad final sites were paid directly by support degree.
Actual changing rank caches still require an edit accounting before
their work can be assigned to disjoint fixed pools.

The same fixed-pool statement includes every lower helper layer
at a further factor J=O(logD). For a fixed multiplier2^j, split
each physical pool by its residue modulo2^j and divide those
positions by2^j. The actual helper distances become the main
g_s. A divided pool's residue load modulo q is at most
C_A log(2D), because its containing physical interval before
division had length at most K+2AqlogD. Summing Parseval estimates
over these classes gives main term at most Dt|A_l|^2/q, since
sum_class |A_class|^2<=|A_l|^2, and the same spectral term as
WF9. No assertion that the helper gaps are uniformly distributed
modulo2^j q is used. Summing the actual J helper layers yields

    total <=C_A N D sqrt(t) log^2(2D).               WF10

for fixed disjoint pools of size at most q/sqrt(t), with all charged
endpoints in their localized good subsets. This still saves a
growing factor D^(1/6)/log^2D. Every actual physical edge is charged
at most once in each helper layer: stage bands are disjoint at
fixed multiplier, and duplicate same-stage distances were excluded
by TC's four-term tests. Inert held passes do not create successes.

The remaining task is an arbitrary ordinary-history pool or cache
extraction retaining this localization and paying membership edits
or giant pool sizes. WF9--WF10 are actual common-pool estimates,
not an unrestricted bound for the giant mesoscopic core, and the
full helper scans still have their separate TC price.

## WF7. A complete actual subset is paid using END-rank physical colors

At the finest actual window checkpoint partition the original numeric
ranks into consecutive blocks of width

    K=floor(q/sqrt(t)),

using any fixed integer shift, with real boundary blocks truncated.
For each block I_l let A_l be its ACTUAL physical cache at that END
checkpoint. These physical site sets partition all N sites, each
has size at most K, and its end population has numeric diameter
at most K. Now freeze ONLY this accounting partition of physical
sites when counting earlier events in the same actual window.

There is no assumption that those sites held the same keys earlier,
no reset of the input, and no removal of events crossing the blocks.
WF8--WF10 therefore prove, for EVERY ordinary input,

    W_(window, both physical endpoints in one END block cache)
        <=C N D sqrt(t) log^2(2D)+C N/D^2.           WF11

This includes all actual lower helper events of that description.
All anchor and boundary events have their separate actual prepaid
bill. The partition is determined from the same actual end state;
using it as a retrospective accounting object does not change the
fixed sorting word.

For disjoint windows of length t covering the active stage range,
there are O(logN/t) windows, with a last short window paid by the
ordinary O(ND) per-stage bill if necessary. Thus the whole lower
matching subbill described in WF11 is at most

    C N D logN log^2(2D)/sqrt(t) + O(NDt)
      =O(N log^(11/6)(2N) log^2log(8N)),             WF12

using D=Theta(logN), t=Theta(D^(1/3)). The exponent11/6 is
strictly below2; this is a growing actual whole-history move
payment for the specified END-color-internal portion. Helpers,
outside updates, and the true end populations are all retained.

The complement consists of actual events whose PHYSICAL endpoint
sites have DIFFERENT END rank-block labels. Their current keys may
nevertheless lie in the SAME narrow original numeric interval and
have arbitrarily small numeric span; a reversed success does not
become an inverted sorting exchange. Consequently this complement
is not paid by the ordinary forward threshold-area bank merely
because the final physical colors differ. Its cross-color traffic,
and the helper scan count, remain required for an unrestricted
final asymptotic bound. WF12 is a positive whole-history subset
payment, not a claim that all work has been covered.

Fresh independent `scratch_joint_history_oct19b_union_fourier_probe.py`
finished with189 exact aggregate-variance cases and10 balanced-
ternary character sets, terminal0. It keeps roots of unity as formal
integer exponents and cancels opposite exponents exactly, rather
than relying on floating point equality. It checks the conditional
stratum covariance cancellation and all signed character sums in
the sampled finite high-order sets. The all-size variance, mgf,
selection and actual pool arguments are those above; no finite
probe is used as an asymptotic assertion.

## WF8. An integer major/minor-arc argument removes residue aliasing entirely

For this stronger variant raise the actual active cutoff to

    q_cut=next dyadic >=exp(C_1 t) D^8,

with a sufficiently large absolute C_1. The SAME actual first-moment
finishing kernel costs O(N(logq_cut)^2)=O(N[t^2+log^2D]), still
o(Nlog^2N). All previous Fourier and four-term existence estimates
remain valid. This is a paid model change.

Fix a complete t-window, write Q_w for its COARSEST modulus and
q_s=Q_w/2^s,0<=s<t. A single independent root has coarse residue
A, uniform in its prescribed class modulo M_0. Its actual integer
gap is

    g_s(A)=q_s+(3^(-s)A modulo q_s).

For any theta in R define S(A,theta)=sum_s exp(i theta g_s(A)).
We prove that one can select the root array so, simultaneously for
ALL complete windows and ALL real theta,

    |sum_i [S(A_i,theta)-E S(A_i,theta)]|
           <=C_2 D sqrt(t).                         WF13

These are the literal integer gaps, not their reductions modulo a
common q. Thus WF13 has no residue-fiber factor.

Put B=M_0 3^(t-1), and condition further, for ANALYSIS ONLY, on
A modulo B. This refines a root's prescribed class into at most
3^(t-1) classes; it does not add actual samples or require D>=B.
Each conditional class is an arithmetic progression A=A_0+B u
of length L>=Q_w/(2B), after the fixed active cutoff. For each s,
divisibility modulo3^s is now fixed, so

    3^(-s)A modulo q_s
       =(A/3^s+c_s modulo q_s)

with a fixed real c_s making the expression integral on that class.
Across A in [0,Q_w), its unwrapped variation is Q_w/3^s, at most
q_s since (2/3)^s<=1. Hence every g_s(A) has at most ONE wrap
discontinuity on this progression. The combined t functions have
at most t+1 affine pieces.

For a nonempty signed product of DISTINCT stage factors, its phase
on each piece has integer slope in u equal to

    h=sum_s epsilon_s B/3^s
       =M_0 sum_s epsilon_s 3^(t-1-s),
    epsilon_s in {-1,0,1}.

Balanced ternary uniqueness gives h!=0, and |h|<2B. A geometric
sum on each affine piece therefore proves, uniformly in the
conditional CRT class,

    |E exp(i theta sum_s epsilon_s g_s(A))|
       <=C_3 t B/[Q_w ||theta h/(2pi)||],            WF14

where ||.|| is distance to the nearest integer. Averaging over the
CRT classes preserves this bound for the ACTUAL prescribed
M_0-stratum root law. No continuous approximation or total-variation
replacement has been made.

Set eta=C_3 tB exp(4sqrt(t))/Q_w. The new paid cutoff ensures
eta<1/10. Call theta MAJOR if ||theta h/(2pi)||<eta for SOME
integer1<=h<2B, and MINOR otherwise. On a minor theta every
nonempty signed product in WF14 has magnitude at most exp(-4sqrt(t)).

For any real direction z with |z|=1 put X_s=Re[z exp(i theta g_s)].
The elementary product bound from WF4 gives, at lambda=1/(4sqrt(t)),

    E exp(lambda sum_s X_s)
       <=exp(t lambda^2)
           {1+exp(-4sqrt(t))[(1+lambda)^t-1]}.

Expanding products of cosines only uses the DISTINCT signed terms
already covered by WF14. Moreover |E sum_s X_s|<=t exp(-4sqrt(t)).
Centering therefore changes the last bound by a factor tending to1.
In particular its logarithm is bounded by an absolute constant,
uniformly in the actual root's prescribed stratum. Independent roots
multiply these estimates. Chernoff, and four real directions, show
that at a MINOR frequency the probability of violating C_2 Dsqrt(t)
is at most exp(-c C_2 D), after increasing C_2 absolutely.

It remains to pay ALL major frequencies without asserting any
lacunary moment theorem there. The centered integer kernel has
derivative bounded by C D t Q_w. A frequency grid with at most
C Q_w sqrt(t) equally spaced points controls its supremum to
within another C Dsqrt(t). On a grid of L_grid such points the
number lying in the major arcs is at most

    C B^2+C eta L_grid B
       <=exp(C_4 t+C_4 sqrt(t)+C_4 logt).            WF15

For each h there are h rational centers, their total interval
length is at most2eta, and the grid count is at most C h+
C eta L_grid. Summing over h<2B proves the first inequality;
Q_w cancels in the second. This cancellation is why the grid
uses the ACTUAL maximum gap Q_w rather than the whole N when
the window is much smaller than the array.

At a major grid frequency use only independence of roots and
|S|<=t. Hoeffding bounds a centered deviation C_2 Dsqrt(t) by
exp(-c C_2^2 D/t). With t=Theta(D^(1/3)), its negative exponent
has order D^(2/3), which dominates log of WF15, of order D^(1/3).
The union over all major points and O(logN)=O(D) windows tends
to zero. Minor grid points number at most C Nsqrt(t) per window;
their exp(-c C_2 D) failure is summable by the fixed constant in
D and C_2. The derivative estimate extends the selected bound
from the entire grid to ALL real frequencies.

Thus WF13 holds with positive probability simultaneously with
the actual TC checkpoint and four-term tests. Its lexicographically
first root array defines a deterministic input-independent word.
This closes the integer centered-kernel bridge and removes the
aliasing limitation of WF6; no unproved general lacunary theorem
or separately favorable stage samples are used.

## WF9. Every arbitrary fixed physical pool has a growing joint edge saving

Because all M_0 root strata are used equally often, their summed
expectation at stage s is EXACTLY

    sum_i E exp(i theta g_(i,s))
       =(D/q_s) sum_(g=q_s)^(2q_s-1) exp(i theta g).

For any finite physical site set A of size k, Plancherel on the
integer line and WF13 bound its main-gap induced edge count by

    e_window(A)<=D sum_s k^2/q_s+C Dsqrt(t)k
       <=2D k^2/q+C Dsqrt(t)k,                       WF16

where q is the window's finest modulus. In the mean term each
positive distance counts a subset of all ordered pairs in A;
the sum of1/q_s is less than2/q. The centered convolution
operator norm is the supremum in WF13. This proof applies to
EVERY physical set, with arbitrary ambient diameter and residue
multiplicity, selected after seeing the word and actual history.

In particular, for k<=q sqrt(t),

    e_window(A)<=C Dsqrt(t)k.                        WF17

No final-rank population, displacement tube, common chart or
residue-load assumption remains. A fixed power-of-two helper layer
has the same centered bound by composing theta with that multiplier.
Its mean contribution is still at most2Dk^2/q, since only a subset
of all pairs have distances lambda g. Summing J=O(logD) actual
lower helper layers therefore gives

    e_helper_window(A)<=C Dsqrt(t)log(2D) k,
    k<=q sqrt(t).                                   WF18

Each charged physical edge is used at most once within one layer;
potential duplicate descriptions can only overcount the positive
right side. Prepaid nonmatching anchors/boundaries remain outside
this matching edge count and stay in the actual history.

For disjoint retrospective physical pools whose sizes are at most
q sqrt(t), WF18 immediately pays ALL their internal lower matching
events by C N Dsqrt(t)logD. Summing disjoint windows yields
O(Nlog^(11/6)(2N)loglog(8N)), with the paid final kernel and a short
last window of smaller order. This is a stronger actual subset
payment than WF12, now with NO end-population condition and with
much larger pool sizes. Past-current or strictly-future component
pools may also be used by the ordinary laminar DSU accounting,
provided their ACTUAL size threshold respects q sqrt(t).

The general giant-component/dynamic-cache complement remains.
For example a moving rank-cache epoch with m edits has a union
of at most k+m sites; WF18 pays it when that union stays below
the stated size cap, but summing epochs still introduces the
actual membership-edit term. This is not a free erasure of that
recourse. Likewise the actual helper scans still retain their
separate TC price. WF13--WF18 are a genuinely stronger arbitrary-
pool multi-scale tool, not an assertion that the whole requested
worst-case asymptotic goal has been attained.

## WF10. Optimizing the closed major/minor proof gives t proportional to sqrt D

The earlier t=Theta(D^(1/3)) is a convenient conservative choice, not
a necessary restriction. Let L=ceil(C log(2N)), choose a sufficiently
small fixed c0>0, put

    t=max(1,floor(c0 sqrt L)),
    M0=next power of two >=8t,
    D=M0 ceil(L/M0).

Then D=Theta(L), t=Theta(sqrt D), and M0 is still an exact divisor
of D and every active dyadic q. The actual samples remain independent
within their prescribed M0 strata. No additional CRT sampling is used.

All minor-arc estimates are unchanged: their failure per grid point is
exp(-c C2 D), and the grid/window count is at most a fixed polynomial
in N. For the major arcs their TOTAL failure is bounded by

    C log(2N) exp(C4 t+O(log D)-c C2^2 D/t).

Choose the fixed c0 small enough (or increase the fixed C2) so the
negative term exceeds twice the positive C4 t. This is then
exp(-c' sqrt D) times a polynomial in D, which tends to0. The actual
large-q cutoff exp(C1t)D^8 still suffices for every CRT length, minor
threshold and short-relation selection estimate. The finitely many
small N may be absorbed into an absolute fallback cutoff.

The same paid FM finishing kernel now costs

    O(N[t^2+log^2D])=O(N log(2N)),

which remains lower order. Thus WF13--18 hold with this larger window
length, and every arbitrary fixed physical pool of size at most
q sqrt t=q Theta(D^(1/4)) has the same actual helper edge bound
C D sqrt t logD times its population.

Summing the previously stated disjoint/component-pool subbill over
O(logN/t) complete windows improves its order to

    O(N log^(7/4)(2N) loglog(8N)).                  WF19

A final incomplete window has fewer than t stages and its crude
matching participation bill O(N D t logD)=O(N log^(3/2)N loglogN)
is smaller. Anchors, honest nonmatching boundaries, and the paid FM
tail retain their separate actual lower-order bills. The same giant
dynamic-cache complement and actual scan issue remain; optimizing
this closed subset theorem does not resolve them by substitution.
