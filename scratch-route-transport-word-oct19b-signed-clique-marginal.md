# Signed maximal-rectangle Phi and its exact two-way curl

2026-10-19. New candidate for the actual Ferrers ordinary-color bank.
The formulas below are exact. SC5 now proves linear initial capacity;
conditional whole-color drift remains UNPROVED. No final Shellsort
upper follows.

Let available source/sink edges be (k,j), k<=j. All ordinary keys are
distinct. The actual q-held subclass has L_i<R_i, but the identities
below do not require this inequality. For two endpoint sets A,B define
the complete Phi of registered395:

    Phi(A,B)=sum_(a in A,b in B,a>b) 1/max(rank_A^desc(a),rank_B^asc(b)).

Its complete proper-color linear service is already registered; we do
not rerun that verifier or claim a new complete-host theorem.

## SC1. A signed difference of overlapping maximal rectangles

Write A_j={L_0,...,L_j}, B_j={R_j,...,R_(q-1)}, and B_q=empty. Define

    Pi(L,R)=sum_(j=0)^(q-1) [Phi(A_j,B_j)-Phi(A_j,B_(j+1))].  SC1

The positive rectangles are Ferrers maximal rectangles; the negative
ones are their neighboring intersections. This is not a nonnegative
fractional rectangle cover, and therefore the old static-cover price
does not evaluate it. The terms at different rectangles are evaluated
on the SAME actual keys.

## SC2. Exact nonnegative marginal formula

Fix j and insert R_j into the already present B_(j+1). For an actual
left key a in A_j with a>R_j, let p be its descending index in A_j,
d=#{b in B_(j+1):b<a}, and let t be the insertion index of R_j among
the right keys. The new key contributes 1/max(p,t); old inverted
right keys at indices t,...,d shift by one. Their total difference
telescopes to

    1/max(p,t)+sum_(u=t)^d[1/max(p,u+1)-1/max(p,u)]
       =1/max(p,d+1).

Left keys below R_j contribute zero. Therefore each bracket in SC1
is nonnegative, and

    Pi=sum_(k<=j,L_k>R_j)
          1/max(P_j(L_k),D_j(L_k)+1),                SC2

where

    P_j(v)=#{h<=j:L_h>=v},  D_j(v)=#{h>j:R_h<v}.

The second rank is a FUTURE right count below the SOURCE value. This
differs from the failed local-rank-max candidate whose second count
was the rank of the SINK value in the SOURCE's suffix.

## SC3. A second exact representation by the opposite marginal

Start from (all L,empty R). For j=q-1,...,0, first add R_j with current
left set A_j and then remove L_j. Both initial and terminal complete
Phi are zero. The sum of all add-right increments thus equals the
sum of all remove-left decrements. By the reflected insertion formula,

    Pi=sum_(k<=j,L_k>R_j)
          1/max(1+#{h<k:L_h>R_j},#{h>=k:R_h<=R_j}).  SC3

SC2 and SC3 hold jointly for one entry, not after independently
maximizing source and sink expressions. Their equality is a signed
telescoping relation along the rectangle path.

## SC4. Calibration and the remaining payment

For the half-rotation L_k=q+k,R_j=j, SC2 becomes

    Pi=sum_(k<=j) 1/max(j-k+1,q-j).

For each fixed source k the terms sum to less than 2, by pairing the
two sides of the midpoint and comparing the harmonic interval with
the integral of 1/t from half the length to the length. Thus this
source has Pi<2q, while every nonnegative fixed rectangle cover has
the known Theta(q log q) price. This is a genuine distinction between
the signed candidate and that static-cover ceiling; it is not a
proof of a general initial bound.

An actual full color simultaneously changes many rectangles and their
reciprocal ranks. The negative intersections in SC1 must remain in
the generator. No individual monotonicity, favorable batch rebate,
linear initial bank for all inputs, or all-input choice of priority
is asserted. Those are the current research obligations.

## SC5. Linear initial capacity on every q-held ordinary entry

Assume L_i<R_i. Use the independently proved balanced field t_j:
the j-th zero-based order statistic of prefix L strictly before j
and suffix R starting at j, with the cut immediately below that key.
Its exact balance is

    m_j=#{h>=j:R_h<t_j}=#{h<j:L_h>=t_j}.

The joint initial-bank theorem's interval proof also gives a DIRECT
harmonic bound q per side. For an HL interval of length l, earlier
active population b=m, and d-m<=l, its harmonic fee is at most
sum_(u=1)^l 1/(b+u). At its u-th time step the actual active population
is at most b+u, so this fee is at most the sum of reciprocals of the
actual active population over that interval. Summing all intervals
charges at most one per time step. For an LR reverse interval the
earlier active population is b=m-1 and d-m<=l-1, giving the still
smaller harmonic range sum_(u=1)^(l-1)1/(b+1+u), which the same timeline
sum pays. Therefore its balanced LR harmonic fee is at most q.
We show that each summand of SC1
is at most one plus its own balanced LR harmonic fee.

First suppose R_j>=t_j. Every inverse source contributing to SC2
has L_k>R_j>=t_j. There are at most m_j+1 such prefix sources, since
the prefix includes column j itself. All m_j low right keys lie
strictly after j. Thus D_j(L_k)+1>=m_j+1 for every such source,
and the whole j-th marginal is at most one.

Now suppose R_j<t_j. Its own L_j<R_j is below the cut, so exactly
m_j prefix sources are at least t_j. Exactly m_j-1 future right keys
are below t_j. For these high sources, D_j(L_k)+1>=m_j, and their
total contribution is again at most one (if m_j=0 this case cannot
occur). The remaining inverse sources satisfy R_j<L_k<t_j. Their
descending indices p in prefix A_j are exactly m_j+1,...,d_j, where
d_j=#{k<=j:L_k>R_j}. Since their SC2 weight is at most 1/p, their
sum is at most H_(d_j)-H_(m_j), precisely that sink's balanced LR
harmonic fee. Therefore, for EVERY finite ordinary q-held entry,

    0<=Pi<=q+sum_LR(H_d-H_m)<=2q.                    SC5

This proof uses one actual balanced field and its already proved
one-sided interval-arc estimate. It does not optimize different source
states, reset a field after a pass, or assert a drift. It makes the
signed clique sum a rigorously linear initial bank, while retaining
the genuinely new obligation of its whole-color dynamics.

## SC6. An exact double-star calibration for the generator constant

Let q=2m+2, m>=1. Choose active endpoint values and positions

    L_0=2m+2,
    L_(q-1-s)=2m+2+s,  1<=s<=m,
    R_s=m+s,            1<=s<=m,
    R_(q-1)=2m+1.

Fill the remaining left slots with 0,...,m and remaining right slots
with 3m+3,...,4m+3. These ranges are disjoint and together give every
rank 0,...,2q-1. Every vertical pair is ordered: at an active low right
slot the left dummy is low; at an active high left slot its right
dummy is high; column 0 and the last column obey the same rule.

The inverse graph is exactly two stars sharing their bridge
(L_0,R_(q-1)). Color d=1,...,m has precisely two successes, namely
(L_0,R_d) and (L_(q-1-d),R_(q-1)). Color q-1 has just the bridge;
other colors are inert. All these are separate alternatives applied
to the SAME entry, as needed for a conditional generator.

SC2 evaluates the entry and actual single-color outputs exactly:

    Pi_entry=2 H_(m+1)-1,
    Pi_after_d=H_(d-1)+H_(m-d),         1<=d<=m,
    Pi_after_bridge=2 H_m.

For the two-success colors the active remainder consists of disjoint
stars of degrees d-1 and m-d. The bridge removes neither of the
outer stars and makes the two remaining stars disjoint, each degree m.
The dummy values stay inert throughout. Summing the harmonic identities
gives

    sum_colors W_color=2m+1,
    sum_colors [Pi_entry-Pi_after_color]=m+1.          SC6

The ratio tends to 1/2. Therefore any universal conditional inequality
sum DeltaPi>=c sum W must have c<=1/2. This is a sharp calibration
for a possible 1/2 inequality, not its proof. In particular the bridge
alone has negative drop 2/(m+1)-1 for m>1, so individual monotonicity
is false. Both star populations and the real bridge must remain in
the shared generator; they cannot be separately charged at new entry
states.

## SC7. The denominator witnesses automatically stay in current components

For any current inverse edge (k,j), every source h counted by P_j(L_k)
satisfies h<=j and L_h>=L_k>R_j. It is therefore joined by a current
available inverse edge to sink j. Every sink h counted by D_j(L_k)
satisfies h>j>=k and R_h<L_k, and is joined to source k. All SC2
denominator witnesses thus belong to the SAME current inverse connected
component as (k,j). Isolated slots and other current components never
enter its normalization.

Consequently Pi is exactly the sum of its component-restricted edge
formulas, evaluated with the original physical comparisons. This is
an identity of the single global definition, not a new normalization
after each split. It does not itself price a split or prove a drift,
but it prevents the outside-pool poisoning that affects global complete
Phi on sparse active components. No new componentwise random color
law is assumed: all components still share one actual next color.

## SC8. General Ferrers initial capacity needs no vertical order

The same method gives Pi<=4q for ANY distinct left/right entry, with
no assumption L_i<R_i. The balanced order-statistic field is still
nondecreasing: changing one pool key can add at most one member below
the old cut t_i, so the statistic of rank i+1 in the new pool cannot
fall below the old statistic of rank i. Its exact balance remains B1.

The imbalance phi_k(v)=#{h<k:L_h>=v}-#{h>=k:R_h<v} now has increments
c_k+r_k in {0,1,2}. For an HL column the same forward interval has
earlier active count b=m and excess d-m<=2l. For an LR column put

    n=m+1_(L_i>=t_i),   b_reverse=m-1.

If c=#{h>=i:R_h<R_i}, then m>=c+1. Also
phi_i(R_i)=d-1_(L_i>R_i)-c, so d-n<=phi_i(R_i)<=2l on its reverse
interval. Here the comparator at its own column may itself be inverted;
the displayed indicator is retained. In both directions the harmonic
range is bounded by twice the interval-timeline charge, using

    H_(b+2l)-H_b <= 2 sum_(u=1)^l 1/(b+u).

Thus each side's harmonic fee is at most 2q, on one common field.

For SC2 at a sink R_j>=t_j, the high prefix contains at most m_j+1
sources and the future suffix contains m_j low right keys, so its
marginal remains at most one. If R_j<t_j, its high prefix contains
n_j=m_j+1_(L_j>=t_j) sources, while the future suffix contains m_j-1
low right keys. The high-source part is at most n_j/m_j<=2. Its low
source part is at most H_(d_j)-H_(n_j), the actual LR harmonic fee.
Summing gives the all-entry bound

    0<=Pi<=2q+sum_LR(H_d-H_n)<=4q.                   SC8

This is a static capacity theorem for the signed candidate. It does
not acquire any missing gap order or turn a physical nonmatching pass
into a matching. A two-row macrobank itself already has matching
passes for every input, but its actual conditional dynamics remain
the separate unresolved obligation.

## SC9. Smooth sum-kernel comparator count

For analysis define the related static quantity

    Xi=sum_inverse(k,j) 1/[P_j(L_k)+D_j(L_k)+1].

Since P>=1,D+1>=1, Pi/2<=Xi<=Pi. This compares static values only;
it does not transfer a drift inequality. The summand is also
integral_0^1 z^(P_j(L_k)+D_j(L_k)) dz. Equivalently it is the probability
that R_j has the smallest auxiliary iid continuous priority among
the disjoint current-key witness sets

    {L_h:h<=j,L_h>=L_k}, {R_h:h>j,R_h<L_k}, {R_j}.

These priorities are an exact static integration device; no new
physical edge or independent actual gap priority is introduced.

For a fixed NUMERICAL cut v put N_j(v)=P_j(v)+D_j(v). An actual
successful comparator (p,l), p<=l, whose span crosses v decreases
N_j by one outside the index interval [p,l) and by two inside it.
A success not crossing v leaves these binary counts unchanged.
Consequently one whole matching color satisfies exactly

    N'_j(v)=N_j(v)-F_v-F_v,cross(j),                 SC9

where F_v is its actual binary success count and F_v,cross(j) counts
those successful edges p<=j<l. All cuts share the SAME actual matching.
The formula applies to a fixed v. If evaluating Xi at a source key
which itself moved in that color, its numeric argument changes too;
that own-key effect must be retained separately. SC9 does not discard
that additional effect or assert a favorable generator.

## SC10. Xi is an exact harmonic variation of the physical binary walk

Assume the actual entry is vertically ordered. Fix an original source
value v=L_k and put z_j(v)=P_j(v)+D_j(v), for j>=k. A physical column
has indicators c_j=1_(L_j>=v), r_j=1_(R_j<v). Vertical order implies
c_j+r_j<=1, and

    z_j-z_(j-1)=c_j-r_j.

At every inverse sink j>k the walk takes a down step, and its Xi term
1/(z_j+1) is exactly H_(z_(j-1))-H_(z_j). At a high-source up step
the upward harmonic increment is 1/z_j. The source's entire Xi row
therefore equals

    H_(z_k(L_k))-H_(z_(q-1)(L_k))
       +sum_(h>k,L_h>L_k) 1/z_h(L_k).

The endpoint z_(q-1)(L_k) is the descending rank of L_k among ALL
left keys. Those ranks are exactly 1,...,q, so the full identity is

    Xi = sum_k H_(z_k(L_k))
           +sum_(k<h,L_h>L_k) 1/z_h(L_k)
           -sum_(p=1)^q H_p.                       SC10

The last term is a fixed constant throughout the actual bank. The
two positive terms can individually have order q log q, so neither
may be independently maximized or bounded and then combined with
that constant. SC10 retains their common-input cancellation.

Under a real successful comparison L_p=A>R_l=B, every unchanged left
value C with B<C<A has its entire z_j(C) walk lowered by one, with
one further unit lowering on p<=j<l (SC9). The own source changes
from argument A to B and must be evaluated at that new argument.
Relative to left keys C between B and A, this own change creates
ascending left pairs (p,h) for h>p, and removes ascending pairs (k,p)
for k<p. This is an exact decomposition of the unresolved dynamics,
not a sign claim for the harmonic term or pair term separately.

Fresh module scratch_route_transport_oct19b_signed_clique_phi.py
implements both the complete-rectangle definition and the O(q^2)
SC2 evaluation. It does not import a frozen verifier. Finite random
checks have not been substituted for the remaining drift obligation.


## SC11. Exact numerical-adjacency curl, for either complete kernel

Both signed constructions admit a common numerical-order calculus.
Put w(a,b)=1/max(a,b) for Pi, or w(a,b)=1/(a+b) for Xi. In the
second case use the complete rectangular kernel sum_inverse w(p,j).
Inserting a right key has marginal 1/(p+d+1), by the same telescoping
as SC2, so its signed maximal-clique sum is exactly Xi.

Swapping two NUMERICALLY ADJACENT left labels changes neither signed
potential. Indeed a complete rectangle containing both sees unchanged
left multiset; a rectangle containing just one has no right value in
the crossed numerical interval, so its inversion rows, including all
rank weights, are unchanged. The analogous statement holds for two
adjacent right labels. This is an exact cancellation of the own-row
change against remote same-side rank changes, not a monotonicity
claim about either part.

Now consider numerically adjacent opposite labels, L_p immediately
above R_l, with p<=l. At the cut between them let

    c_h=1_(L_h is at or above L_p),
    r_h=1_(R_h is at or below R_l),
    a_i=sum_(h<=i)c_h, b_i=sum_(h>=i)r_h.

All rectangles containing this pair have a_i,b_i>=1. Swapping these
two adjacent labels removes just their inverse edge in each rectangle,
without changing either internal side rank. Its exact signed-potential
decrease is therefore the physical path curl

    K_w(p,l;c,r)
      =sum_(i=p)^l w(a_i,b_i)
          -sum_(i=p)^(l-1) w(a_i,b_(i+1)).           SC11

For p>l the curl is zero because no signed rectangle contains both.
In particular, for the sum kernel,

    K_sum = 1/(a_l+b_l)
       -sum_(p<=i<l,r_i=1) 1/[(a_i+b_i)*(a_i+b_i-1)].

The symmetric expression is its initial positive endpoint minus the
increments caused by high-left labels. Individual curls can be
negative; no universal service bound is asserted here.

Any actual successful comparison L_p=A>R_l=B can now be expanded
EXACTLY: move the label L_p left through the numeric word from A to
B, then move the original R_l right through the remaining interval
from B to A. All same-side adjacent crossings contribute zero. The
first part sums K_w(p,j) over right labels B<=R_j<A, evaluated at the
ENTRY cut immediately above R_j. The second part sums K_w(k,l) over
left labels B<L_k<A, evaluated at the ENTRY cut immediately below
L_k after deleting the high indicator c_p. The cut counts otherwise
remain the entry counts. This keeps the source already lowered in
the second half, and so does not mistake the two halves for independent
entry updates.

Consequently the sum of ISOLATED-comparison decreases over all entry
inverse edges has the following exact two-term form. Write

    d_p(v)=#{j>=p:R_j<=v}, M_l(v)=#{k<=l:L_k>=v}.

Its source half is

    sum_inverse(p,j) d_p(R_j) K_w(p,j; cut above R_j).

For its sink half, fix inverse (k,l), use the cut below L_k, and set
M=M_l(L_k). Replace the kernel in SC11 by

    Q_M(a,b)=(a-1) w(a-1,b)+(M-a) w(a,b),

where the first term is zero when a=1. The resulting curl, summed
over all inverse (k,l), is the exact sink half. To verify this, among
the possible other source endpoints p<=l with L_p>L_k, exactly a_i-1
lie at p<=i and remove one from a_i; the other M-a_i leave a_i
unchanged. This derives the coefficient rather than dropping the
remote rank regeneration.

SC11 applies to every individual actual successful gate in a history,
using its then-current state. Its isolated generator is not silently
substituted for a simultaneous full-color generator: later disjoint
gates still see changed numerical cuts. The root's exact batch ledger
retains that interaction. The remaining target is a positive joint
bound for these curls or their whole-color counterpart.


## SC12. A positive all-pair curl identity at one common binary cut

Fix ONE binary cut of a vertically ordered input, so c_i*r_i=0.
For every available high-left/low-right pair p<=l use the SAME c,r
in SC11. Unlike an ordinary isolated swap, these are formal adjacent
crossing curls at that common cut; the cut is not independently
resampled for each pair. Their exact sum is

    sum_(p<=l,c_p=r_l=1) K_w(p,l)
      =sum_i a_i [b_i w(a_i,b_i)
                   -(b_i-r_i)w(a_i,b_i-r_i)].       SC12

Terms with a=0 or b=0 are zero. This follows simply by counting the
a_i*b_i pairs in a positive clique and a_i*(b_i-r_i) in its negative
intersection. Hence, for the max kernel,

    sum K_max = #{i:r_i=1 and b_i<=a_i}.

For the sum kernel it is

    sum K_sum = sum_(i:r_i=1)
                  a_i^2/[(a_i+b_i)*(a_i+b_i-1)].

These identities are nonnegative even though individual curls can
be negative. More quantitatively let nu be the maximum matching size
in the binary Ferrers inverse graph. Put x=#{i:r_i=1,b_i<=a_i}.
Use physical boundary counts A_i=#{h<i:c_h=1} and B_i=b_i.
Their difference increases by c_i+r_i<=1 when column i is processed.
At a low-right column a_i=A_i, so the x condition is B_i<=A_i.
At the first boundary with A_i>=B_i, equality holds. Every low-right
label in its suffix is counted and no earlier low-right label is,
so B_i=x. The physical boundary has a vertex cover of size A_i+B_i:
take all earlier high-left vertices and all later low-right vertices.
It thus has size 2x. If there are no low-right labels the graph is
empty. Thus nu<=2x.
Consequently

    sum K_max >= nu/2,
    sum K_sum >= nu/8.

For the smooth kernel each of the x counted low-right steps has
b_i<=a_i and hence a_i^2/[(a_i+b_i)*(a_i+b_i-1)]>=1/4.

This is a common-cut positive curl theorem. It does not replace the
ordinary generator, whose own-source and own-sink crossings occur at
different entry numeric cuts and carry the SC11 multiplicities.
Establishing an honest coupling or summation of those multiplicities
remains necessary. In particular SC12 has not changed the actual
next-color probability law or supplied an input-uniform priority.


## SC13. Harmonic-rank factorizations of the isolated generator

The SC11 source half has an exact opposite regrouping. At a cut just
above right key R_j, put a_i=#prefix high-left and b_i=#suffix low-right.
Let b_p be the low-right suffix count at source p. Counting sources
in every signed rectangle turns its weighted-curl coefficient into

    W_i=sum_(p<=i,c_p=1) b_p.

Thus the source half associated with this ONE numerical endpoint is

    S_j=W_j w(a_j,b_j)
          -sum_(i<j,r_i=1) W_i
             [w(a_i,b_i-1)-w(a_i,b_i)].             SC13a

The sign is not favorable term by term; W_i retains the true common
cut's high/low history. Summing SC13a over actual right endpoints,
then taking numerical telescoping rather than replacing W_i by an
independent maximum, remains necessary.

For the smooth kernel, the sink-half replacement kernel simplifies
without approximation to

    Q_M(a,b)=(M-1)/(a+b)+ (a-1)/[(a+b)*(a+b-1)].

Consequently its curl separates into (M-1) times the common-cut
smooth curl plus the curl of the second rational kernel. The first
part is governed by SC12 only when it is jointly summed at the same
cut; M depends on the sink's physical position, and cannot be pulled
out of an all-pair sum. The second part records exactly the source
already lowered before the sink is raised. Omitting it changes the
actual isolated gate and can lose a common order-q contribution.

These formulas retain all actual multiplicities. They are algebraic
reductions of SC11, not a positive service assertion. In particular
source-half S_j can be negative for a single numeric right endpoint.


## SC14. Common-cut source multiplicities are a weighted balanced walk

At one cut write S for the set of high-left positions and T for the
set of low-right positions. For p in S let b_p=#{l in T:l>=p} and
for l in T let a_l=#{p in S:p<=l}. The SC11 source-half weights obey

    d_p(R_j)=#{l in T:l>=p}=b_p

at the cut above endpoint R_j. Thus the apparently numerical
multiplicity is simply the binary suffix-degree of that source in
the common chain graph. Its exact physical-prefix sum is

    W_i=sum_(p<=i,p in S) b_p
       =a_i b_(i+1)+E_i,

where E_i=#{(p,l):p<=l<=i,p in S,l in T}. The identity counts, for
each prefix source, its low sinks before versus after the boundary.
Equivalently E_i is the area accumulated by the source-prefix
population at the low-right steps. It is nondecreasing in i and
satisfies E_i-E_(i-1)=a_i r_i.

Substituting in SC13a separates an explicit endpoint-degree term
from the common physical area E. This area is not an independent
state: it is built from the same numeric cut, and any potential
payment must keep that shared construction. The identity may be
useful for summation by parts across both numeric and physical
boundaries; no absolute bound on E is substituted for it.


## SC15. The Hall-capacity walk along numerical rank

Write nu(v)=min_boundary [prefix-high+suffix-low], with the literal
physical availability. When the numerical cut rises across a source
key, it removes one prefix-high indicator on a suffix of physical
boundaries, hence nu drops by zero or one. When it rises across a
sink key, it adds one suffix-low indicator on a prefix of boundaries,
hence nu rises by zero or one. It starts and ends at zero. Therefore
its positive excursions are integer Dyck paths after zero steps are
removed. This is the SAME current input's Hall path, not independent
threshold matching choices.

Let a low sink endpoint be a birth when it raises nu and a high source
endpoint be a death when it lowers nu. A canonical numeric stack can
pair each birth with the first later death returning to its prior
height. The resulting rank intervals are nested or disjoint. Since
the rightmost physical mincut is monotone along numerical rank, birth
and death tests refer to one shared physical staircase as well.

This gives a laminar organization for the precise capacity-jump
locations that can increase an own-source Hall fee while its numeric
cut moves downward (and for the reflected sink fee moving upward).
It does not bound the total ordinary fees: the non-jump degree
changes, the jump heights, and the actual simultaneous comparator
updates must still be retained. In particular multiplying independently
worst cut charges by the excursion count is not justified.


## SC16. Exact area coefficients before numerical telescoping

The weighted source-curl coefficient E_i in SC14 has a useful numeric
update rule. At a source endpoint L_p, raising the numeric cut removes
that source's binary inverse pairs with every low right endpoint at
or after p. Thus E_i loses exactly

    1_(p<=i) * #{p<=l<=i:R_l<L_p}.

At a sink endpoint R_l, raising the numeric cut adds its inverse
pairs with every currently high source before it, so E_i gains

    1_(l<=i) * #{p<=l:L_p>R_l}.

The total gain over all sink endpoints equals the total loss over all
source endpoints: both enumerate each actual entry inverse edge once.
The rule holds simultaneously at every physical prefix i. Hence the
array E_i(v) is a common rank/position transport surface whose source
and sink boundary multiplicities are the two endpoint degrees of
ONE ordinary inverse graph. It is not a family of unrelated rankcut
areas. The additional kernel factors in SC13 are precisely what must
be kept when using this equality; discarding them would supply only
an unweighted edge count, not the desired service reserve.


## SC17. Exact sink-half aggregation and the common total inverse area

At the numeric cut immediately below source L_k, use a_i=prefix-high,
b_i=suffix-low (including i), and put

    V_i=sum_(l>=i,r_l=1) a_l,    n_i=a_i+b_i.

The complete SC11 sink half of that endpoint, summed over its actual
available low sinks, equals a sum over LOW columns i>=k only. Its
summand is

    a_i/(n_i-1) - V_i/[n_i*(n_i-1)]
      +(b_i-1)^2/[(n_i-1)*(n_i-2)]
      -b_i^2/[n_i*(n_i-1)].                         SC17

The zero numerator at n_i=2,b_i=1 is interpreted through the original
Q kernel as zero, rather than as division by zero. Here a_i>=1 since
source k is high and k<=i.

For verification, sum Q_M(a,b) over low endpoints l>=i, where M=a_l.
It is exactly F(a,b,V)=V/(a+b)-b^2/[(a+b)*(a+b-1)]. A low column
removes its own endpoint with M=a, changing (b,V) to (b-1,V-a).
Every non-low column cancels from the physical curl. Thus SC17 is
F(a,b,V)-F(a,b-1,V-a), expanded exactly.

At the SAME cut define W_i=sum_(p<=i,c_p=1)b_p as in SC14 and E the
TOTAL binary inverse-edge count. The two endpoint areas satisfy

    W_i+V_i=E+a_i*b_i.                              SC17b

To see this, partition the binary inverse edges into those ending
before i, those crossing i, and those starting after i. W and V each
contain the common crossing rectangle, whereas their remaining
parts partition all other edges. When i is low, the shared rectangle
includes that endpoint consistently on both sides. The same identity
holds at a high or empty column with the literal definitions.

Consequently source and sink physical-area terms can be merged into
one total inverse area before numerical summation. It is not valid
to bound W and V independently; SC17b retains their exact cancellation
with the shared rectangle. No favorable sign has yet been asserted
for the resulting numeric-boundary terms.


## SC18. Isolated smooth generator with only one common inverse area

Here is a further exact numerical summation by parts. It is for the
sum kernel Xi and the sum of ISOLATED actual inverse-gate decreases,
not the simultaneous-color generator. Write G for that sum. At a
source endpoint A=L_k evaluate immediately below A:

    a_i=#high sources at or before i,
    b_i=#low sinks at or after i,
    n_i=a_i+b_i, E=total binary inverse edges,
    b_k=#{j>=k:R_j<A}.

Then

    G = sum_k sum_(i>=k,R_i<L_k)
          [ b_k/(n_i-1) - E/[n_i*(n_i-1)]
             +(a_i-1)^2/[(n_i-1)*(n_i-2)] ] - B,    SC18

where the last rational term is zero at a_i=b_i=1. The same E at
this numeric cut occurs for EVERY physical i; it has not been
independently maximized. The nonnegative explicit right-pair term is

    B=sum_(R_i<R_j,i<j) a_i(v_j)/(a_i(v_j)+b_i(v_j))
       +sum_(R_i<R_j,i>j) a_j(v_j)/(a_i(v_j)+b_i(v_j)),

with v_j immediately BELOW R_j. A numerator zero gives zero. In the
first sum b_i does not yet include R_j. Its denominator is positive
since the lower sink R_i is already low; the second sum has the same
literal convention.

Proof of the numerical step: fix physical i after its sink R_i has
become low and put U_i(v)=W_i(v)/(a_i(v)+b_i(v)). Its value ends at
zero after all sources cease to be high. A future sink birth R_j,
j>i, increments both denominator and W, with W increment a_i.
Its source-half debit is exactly a_i/n_before minus Delta U_i. A
sink birth j<i increments U_i by a_j/n_i. A source death k<=i has

    -Delta U_i=b_k/(n_i-1)-W_i/[n_i*(n_i-1)].

All other deaths leave U_i unchanged. Telescoping after R_i gives
the source half as these death terms minus B. Add SC17's sink half
at the SAME source endpoints. Substitute W_i+V_i=E+a_i*b_i. The
remaining rational terms simplify exactly because

    (a-b)/(n-1)+(b-1)^2/[(n-1)*(n-2)]
       =(a-1)^2/[(n-1)*(n-2)].

This eliminates both separate endpoint areas in favor of ONE common
binary inverse area. The two negative terms E and B remain real;
SC18 does not discard them or infer a favorable drift. It supplies a
reduced joint target for the all-size numerical transport argument.


## SC19. The SC6 family excludes constant isolated Pi drift

The actual same-input double-star family SC6 also resolves the
isolated-gate direction negatively. After ONLY source-star gate
(0,s), 1<=s<=m, its available inverse graph splits into stars of
sizes s-1 and m. Therefore its potential is H_(s-1)+H_m. After ONLY
the other-star gate indexed s the star sizes are m and m-s, giving
H_m+H_(m-s). The bridge-alone output remains 2H_m.

Using sum_(r=0)^(m-1) H_r=m(H_m-1), the complete isolated generator is

    sum_all_inverse_e [Pi(entry)-Pi(T_e entry)]
      = 3-2/(m+1),        |E|=2m+1.                 SC19

Thus no universal positive constant c can make the isolated Pi
generator at least c|E|, even on these actual vertically held
Ferrers entries. This is an all-size exact counter, not numerical
evidence. In contrast the TRUE matching colors on exactly this input
have the SC6 total decrease m+1. The additional positive contribution
from pairing the two star updates in one actual diagonal is order m.

Accordingly the live Pi route must exploit the actual diagonal
coupling or a full-history service comparison; isolated constant
conditional drift is no longer an open candidate. SC11--18 remain
exact analytical identities (including the distinct smooth-kernel
identity), but they do not supply the unavailable Pi isolated payer.
No registration or frozen verifier was changed.


## SC20. Exact isolated max-kernel export consists of weighted P4s

For Pi the complete-rectangle EDGE Bellman identity is exact: summing
its isolated decreases over all its currently inverted internal edges
gives that rectangle's inverse-edge count (registered395). Gates with
only a source inside or only a sink inside contribute their true
external monotone service. Taking the signed clique difference and
summing the internal edge counts yields the full actual inverse count
E. The two external remainders can be evaluated exactly:

    G_Pi = E-D_L-D_R.                               SC20

Here D_R is the physical-and-numeric reflection of D_L. For D_L sweep
each right endpoint t at the numeric cut immediately ABOVE R_t. Put
c_j=1_(L_j>R_t), r_j=1_(R_j<=R_t), a_j=sum_(h<=j)c_h,
b_j=sum_(h>=j)r_h, and

    e_j=#{(u,v):u<=v<j,c_u=r_v=1}.

Then

    D_L=sum_t sum_(j<t,c_j=1,a_j>b_j)
                     e_j/[a_j*(a_j-1)].            SC20a

Terms with e_j=0 are zero; every nonzero term has a_j>=2. Vertical
order gives c_j*r_j=0. Thus every summand corresponds to the SAME
cut's available P4: u<=v<j<t with R_v<R_t<min(L_u,L_j). Its three
inverse edges are (u,v),(u,t),(j,t); (j,v) is physically unavailable.
The denominator is the common high-prefix rank, not an independently
chosen rank for each of those three edges.

For the proof, fix numeric endpoint t. Let e be the prefix inverse
area along the physical scan. Regrouping source-external services
first gives

    e_t w(a_t,b_t)
      -sum_(j<t,r_j=1)
          [e_(j+1) w(a_j,b_j-1)-e_j w(a_j,b_j)].

At low columns e rises by a_j; at high columns a rises by one and e
is unchanged. Physical summation by parts cancels the endpoint and
all low steps, leaving

    -sum_(j<t,c_j=1) e_j
                  [w(a_j-1,b_j)-w(a_j,b_j)].

With w=1/max, the difference is 1/[a_j(a_j-1)] exactly when a_j>b_j,
and zero otherwise. This is -D_L. Reflect for -D_R. No same-color
independence is used; this identity simply concerns the distinct
isolated generator. A fresh 1,470 vertically held states confirmed
its equality to the literal isolated Pi changes, max error 4.2e-13.

## SC21. Dense P4 export cannot all be assigned to endpoint exits

For m>=1 take q=2m columns, indexed a=0,...,m-1:

    L_(2a)=2m+a,   R_(2a)=3m+a,
    L_(2a+1)=a,    R_(2a+1)=m+a.

All ranks 0,...,4m-1 occur once and every column is vertically ordered.
Its active graph has just high-left even a to low-right odd b with
a<=b, so E=m(m+1)/2 and V=2m nonisolated vertices.

At right endpoint b, every high prefix j=2a with a<=b has

    e_j=a(a+1)/2, a_j=a+1, b_j=b-a+1.

SC20a therefore contributes 1/2 exactly for 2a>b, and zero otherwise.
The endpoint's total is ceil(b/2)/2. Summing gives

    D_L=D_R=floor(m^2/4)/2,
    G_Pi=m(m+1)/2-floor(m^2/4).                     SC21

Thus D_L+D_R cannot be bounded by a fixed multiple of V. Its ratio
to E tends to 1/2. A live sufficient target could instead be
D_L+D_R<=E/2+C V, or another inequality retaining a positive fixed
fraction of E; that target has not been proved here. Adding an
active-vertex exit stock may pay the remaining boundary term, but
it cannot be used to erase the dense half-E export exhibited above.
The true same-color batch contributions remain a separate obligation.


## SC22. Blowup excludes even Pi plus active count as isolated payer

The distinction between isolated edge law and actual diagonal colors
is essential even after adding the monotone active-vertex reserve.
Let m>=1, b>=2, n=(m+1)b and q=2n. Arrange four PHYSICAL blocks:

    b high-left sites,
    mb low-right sites,
    mb high-left sites,
    b low-right sites.

At every high-left site put a distinct dummy right key in [3n,4n).
At every low-right site put a distinct dummy left key in [0,n).
The active numeric key ranges, in increasing order, are

    first low-right block: [n,n+mb),
    last low-right block:  [n+mb,2n),
    first high-left block:[2n,2n+b),
    later high-left block:[2n+b,3n).

Every rank 0,...,4n-1 occurs once; each column is vertically ordered.
The active inverse graph is a pair of complete rectangles: first b
sources to all (m+1)b sinks, and the later mb sources to the last b
sinks. In particular

    E=(2m+1)b^2,       V=2(m+1)b.

For a last-block right endpoint, its cut has all mb first-block right
keys low and all active sources high. At a later high-left prefix
rank a=b+1,...,(m+1)b the prior inverse area is b*mb. Its low-future
count is r<=b, so every such a satisfies a>r. SC20 telescopes exactly:

    D_L at this endpoint
      =mb^2 * [1/b-1/((m+1)b)]
      =m^2 b/(m+1).

The earlier right endpoints contribute zero. Reflection gives the
same value for D_R, hence

    D_L=D_R=m^2 b^2/(m+1),
    G_Pi=[3-2/(m+1)]b^2.                            SC22

Now let A(x) denote the number of nonisolated inverse vertices. For
ANY fixed-role graph and one isolated successful gate, the source
endpoint exits precisely when its chosen sink is its minimum current
neighbor; the sink endpoint exits precisely when its chosen source
is its maximum current neighbor. Every endpoint therefore has one
such eligible gate. In this particular graph all active degrees are
at least b>=2, so an isolated gate cannot make an UNTOUCHED vertex
exit: it changes only one of that vertex's at least two neighbors.
Consequently the complete isolated generator satisfies exactly

    sum_inverse_e [A(x)-A(T_e x)]=V.

For every fixed constant C, take m and then b sufficiently large.
The ratio

    [G_Pi+C V]/E
      = [3-2/(m+1)]/(2m+1)
          +2C(m+1)/[(2m+1)b]

then tends to zero. Thus Pi+C*active cannot have any universal positive
ISOLATED constant conditional drift, for any fixed C. This also
excludes the weaker proposed isolated bound G_Pi>=cE-CV, for every
fixed c>0,C, not merely its coefficient-one special case.

This is not a failure of a whole-color payer. One actual diagonal can
update many of a neighbor bank's vertices at once, so untouched
vertices may genuinely exit in that color. That mechanism was removed
by isolating the gates and is exactly what SC6 already exhibits. The
live constructive route therefore retains whole diagonals and their
shared endpoint depletion, or a full-history coupling. No conclusion
about a universal ordinary whole-color upper is drawn from SC22.


## SC23. Genuine private-bank saturation gives endpoint exits

Here is a positive WHOLE-matching lemma, independent of the isolated
counter. Suppose a current actual inverse biclique S times T satisfies
all L_S>all R_T, and each vertex of T has no current inverse neighbor
outside S. Suppose one actual matching color matches EVERY source of
S to a distinct target in T. Then every such matched target in T
becomes isolated in the post-color inverse graph.

Indeed all sources of S receive old keys from T, below every old
source key of S. Each matched target receives an old source key.
Therefore no source of S remains inverted with any matched target.
Initially ordered pairs involving sources outside S remain ordered
under real left decreases/right increases. This proves true endpoint
exit, and the number of such exits is at least |S|. Reflecting gives
the dual lemma when a private source bank is served by saturating its
entire neighbor sink bank. This uses the WHOLE actual matching: an
isolated gate need not have this effect.

For a partial service matching r of the |S| sources into T, the matched
targets can have post-inverse neighbors only among the |S|-r unserved
sources. The served sources cannot block them, and no outside source
can become a new blocker. Thus the unsaturated part is an explicit
residual bank, rather than a free ignored remainder. No constant
bound for this residual bank is asserted.

Apply the full-saturation lemma to SC22, allowing any number G>=0 of
low-left/high-right dummy columns immediately before the final right
bank. The first arm has central colors d in [b,mb]. Each covers all
b first sources by b targets in the private first right bank, so those
b targets truly exit. The second arm has central colors in
[b+G,mb+G]. Each covers all b final sinks with sources in the private
second left bank, so those b matched sources truly exit. If the color
intervals overlap, the two exit sets are disjoint and both counts
apply to the same actual color; if they separate, each still applies.
Consequently, for the single current input,

    sum_all_colors Delta(active)
       >=2b*((m-1)b+1).                             SC23

The total ordinary inverse count is still (2m+1)b^2. Thus for large m
the actual whole-color exit sum pays an asymptotically full fraction
of these inversions, even after desynchronizing the two arm color
ranges. This is a genuine same-input saturation effect, not a new
hypothesis of equal arm colors. It does not prove that arbitrary
Ferrers graphs admit enough such private-bank saturations; sparse
physical twin classes can have no fully saturating translation.
The general missing saturation or residual-bank bill remains open.


## SC24. Active count alone does not pay whole colors

Take one complete active component with equal sides of size a>=2,
occupying source interval [0,a) and sink interval [a,2a). Put all
its source keys above all its sink keys, and fill other roles with
extreme dummy keys to make the 2a columns vertically ordered. Place
the two greatest source keys at the two ends of the source interval,
and the two least sink keys at the two ends of the sink interval.

For a source of descending numeric rank k, its matched sink exits
exactly when that color covers all top k source positions. The set
of colors covering a physical source set X into T has cardinality
|intersection_(x in X)(T-x)|. For k=1 this is a; for every k>=2 the
two extreme positions already span a-1, so the intersection consists
of the sole full-matching color. Consequently the sum of sink exits
over all actual colors is a+(a-1)=2a-1. The reflected statement for
the lowest sink keys gives the same 2a-1 source exits. Untouched
vertices cannot exit in a partial color because an untouched vertex
on the other side remains inverted with them. Hence exactly

    sum_all_colors Delta(active)=4a-2,  E=a^2.       SC24

Thus active count alone has no universal positive whole-color drift
fraction, even on an actual complete component with interval sides.
This does not reject a joint Pi-plus-active payer: the complete
component's Pi service is the already registered402 baseline.

## SC25. Separated interval-bank calibration, within complete baseline

For clarity SC23's unbalanced saturation mechanism also combines with
an elementary complete-Phi estimate on a fully separated complete
component. This is a calibration within the stronger registered402
complete-component service, not a new general theorem or asymptotic
advance.

Let interval sides have sizes a<=b. A diagonal with r successful pairs
can leave a complete-side inverse matrix no larger than the full a by b
matrix minus its bottom-right r by r corner. The original complete
Phi therefore drops by at least r^2/b. Across the trapezoidal diagonal
sizes,

    sum_colors r^2=a^2 b-(a^3-a)/3.

There are b-a+1 colors saturating the short side, and SC23 guarantees
a(b-a+1) genuine opposite endpoint exits. Therefore the elementary
joint estimate is

    sum_colors Delta(Pi+active)
      >=ab+a-(a^3-a)/(3b) >=(2/3)ab.                SC25

Here Pi is exactly complete Phi: the component has full physical
availability and SC1 telescopes. Registered402 already supplies the
stronger complete-component service for arbitrary numeric sidewords.
The unresolved obligation is overlapping, nonprivate bicliques in the
full Ferrers host. SC25 is not reused as a claimed solution to that
obligation. An updated outside neighbor that can block a nonprivate
bank's endpoint is a real remaining inverse edge and must be paid.


## SC26. Argmin cells along numeric rank are intervals

For two physical boundaries h<k, the Hall cover difference is

    c_k(v)-c_h(v)
      =#{h<p<=k:L_p>=v}-#{h<j<=k:R_j<v}.

It is nonincreasing as the numerical cut v rises. Therefore, for a
fixed k, each inequality c_k<=c_h with h<k imposes a numeric suffix,
and each inequality with h>k imposes a numeric prefix. The set C_k of
numeric cuts at which k is SOME global minimizer is an interval,
possibly empty.

Moreover the union of C_k over a contiguous physical range [p,j) is
one numeric interval. Suppose cuts v1<v3 admit minimizers k1,k3 in
that range, and v1<v2<v3. Choose a global minimizer k2 at v2. If
k2<p, single crossing for k2<k1 gives
c_k1(v2)-c_k2(v2)<=c_k1(v1)-c_k2(v1)<=0. Thus k1 is also a global
minimizer at v2. If k2>=j, single crossing for k3<k2, read backwards
from v3, gives c_k2(v2)-c_k3(v2)>=c_k2(v3)-c_k3(v3)>=0. Thus k3
is a global minimizer at v2. In either case an inside minimizer exists.

This repairs a useful distinction: the physical minimizer set at ONE
numeric cut may be disconnected, so testing only its extreme points
can be wrong. Its intersection with a fixed physical interval has a
CONTIGUOUS SET OF NUMERIC CUTS, which is the property needed for the
actual Hall update's second-unit interval. The companion Hall-birth
note applies this to one actual inverse swap. This lemma itself is
an actual-entry structural fact, not yet a move-service bound.
