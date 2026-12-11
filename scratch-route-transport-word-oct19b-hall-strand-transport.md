# Actual Hall birth and death strands move inward in numeric rank

2026-10-19. Live whole-transport branch. Uses the all-size mincut
single-crossing lemma SC26 and the actual Hall-update proof in the
joint Hall-birth note. No registration or frozen file is changed.
No final Shellsort bound or ordinary-move admission is claimed.

## HT1. One actual gate has a monotone injection of birth tokens

Use the complete fixed-role Ferrers host p<=j, distinct fixed numeric
ranks, and one successful actual gate L_p=A>R_j=B. Let nu(v) be the
current binary matching rank. It is a walk whose source atoms have
steps 0 or -1 and sink atoms steps 0 or +1. A birth token is one +1
atom. The birth population is at most q.

The exact same-entry update is

    nu'=nu-1_I-1_J,  I=(B,A], J subset I an interval,

where J is the set of cuts whose old minimum physical cover occurs
somewhere in [p,j). SC26 proves the contiguity actually needed here;
it does not assume the physical argmin set is contiguous at one cut.
The boundary convention means subtracting an interval changes only
the walk's steps at its two numerical endpoints.

If J is empty, at least one own endpoint is essential. Subtracting I
can remove a birth at B, and can create a birth at A only when A was
not a death. Hence if a new birth is created at A, the old birth at B
is necessarily removed and can be moved to A>B. All other surviving
births retain their numeric positions. When both endpoints are
essential the old birth at B is simply deleted. When only the source
is essential, birth positions do not change.

If J is nonempty, both own endpoints are essential. Subtracting I
therefore first deletes the birth at B and introduces no new birth.
Subtracting the inner interval J can remove at most one other birth
at its left endpoint and introduce at most one new birth at its right
endpoint U. Since U>=B, reuse the removed B token for that new birth.
Every other remaining token stays put; any unneeded old tokens die.
This is a monotone injection from NEW births into OLD births, with
new numeric position at least the old position. If J starts at B or
ends at A, combine the endpoint changes before classifying atoms;
the same injection holds. In particular if I=J, the old +1 at B becomes -1 and the old -1
at A becomes +1; the birth label simply moves from B to A. Those
endpoint role changes are allowed and are retained in the injection.

Thus, under EVERY actual successful gate, surviving birth tokens can
be labelled so that each label's numeric rank only increases and
no new label is acquired. Token labels may die. This holds along an
arbitrary full matching and arbitrary actual word: choose any order
of the disjoint matching gates and compose the monotone injections.
The endpoint rank set is the unchanged global set of actual keys.

## HT2. Every numeric prefix birth count is permanently nonincreasing

For any fixed original numeric threshold t let

    B_le(t)=#{birth atoms at numeric rank <=t}.

HT1 implies B_le(t) never increases through the complete actual
history. This is stronger than just total B nonincrease. Equivalently,
after padding the sorted birth-rank list with +infinity up to its
initial length, each order statistic is nondecreasing.

Reflect numeric ranks and reverse source/sink roles for death tokens.
Surviving death labels move only toward lower numeric rank, labels
may die, and every fixed suffix death count is permanently
nonincreasing. For any nonnegative nonincreasing numeric weight f,

    sum_birth f(rank)

is a permanent nonincreasing stock. The reflected statement holds
for deaths with nondecreasing weights. These are ONE actual path's
birth/death populations, rather than independent threshold maxima.

## HT3. Remaining service obligation

The token count is initially linear, but monotone rank travel alone
can have quadratic total distance. Nor has each ordinary comparison
been shown to consume a constant token-weight drop. A token can move
by a small amount inside a long numeric interval; births may persist
through many comparisons. A useful whole-word admission must exploit
actual partner selection, birth/death interval contraction, or share
these rank-strand stocks across changing physical gap banks. No such
payment is assumed here. The point of HT1--2 is a precise history
interface on which those additional arguments can be built.


## HT4. One gate either kills a label or covers its full numeric span

Choose the monotone birth injection in HT1 together with its reflected
death injection. For a gate A>B, if only B is essential, its birth
label travels B to A. If only A is essential, its death label travels
A to B. In both cases the entire open rank interval (B,A) is covered
by an actual monotone strand segment.

If both endpoints are essential and J is empty, at least one birth
and one death label permanently disappear. If J is nonempty, write
its endpoints T<=U inside [B,A]. The outer subtraction first removes
the birth at B and death at A. Its inner subtraction can create at
most a birth at U and a death at T. If either removed endpoint label
is not reused, there is a permanent label death. Otherwise reuse
B for U and A for T. Their two strand segments cover [B,U] and [T,A],
whose union contains [B,A] since T<=U. Their total rank travel is

    (U-B)+(A-T)=(A-B)+(U-T) >= A-B.

This covers coincident endpoint cases, including J=I. Other old
labels may disappear but are never acquired. Therefore along an
arbitrary genuine fixed-role history every successful ordinary gate
can be classified as either consuming a permanently disappearing
birth/death label, or admitting its whole original numeric rank span
into the union of monotone travel of those labels. At most 2q gates
can be charged by selecting a distinct permanently disappearing label.

The total unweighted strand travel can still be order q^2; HT4 is
not a linear ordinary-service theorem. Its exact value is that no
comparison's rank interval is missing from the proposed history
currency: the remaining task is to exploit partner selection or a
shared normalized stock to improve that quadratic upper. Passing to
a new host/role partition can acquire new labels and must be paid.

## HT5. The same construction is not free across changing role banks

If both source and sink roles are replaced by all positions of a
single array, an inverted transposition changes binary physical
cover counts only inside its positional interval (by two), rather
than by one everywhere plus an inner arch. The fixed-role argument
no longer applies. Even a complete legal pass can increase the
analogous global birth count: the permutation (1,2,3,0) has rank walk
(0,1,1,1,0), birth count one. Its literal complete gap-two sort is
(1,0,3,2), with rank walk (0,1,0,1,0), birth count two. Thus the
cross-bank acquisition bill is real. This example is a precise
boundary on HT, not a refutation of its fixed-role actual history.


## HT6. Future-configuration volume is a linear permanent bank

For a fixed resident-key reference set K of size n, let b be its sorted
Hall-birth ranks and B=|b|. Define

    Omega_B(K,b)=#{X subset K : for every original numeric t,
                         |X intersect(-infinity,t]|<=|b intersect(-infinity,t]|}.

This is exactly the number of sorted finite tuples x with x_i>=b_i,
allowing fewer than B entries and padding with +infinity. In particular
1<=Omega_B<=sum_(k=0)^B binom(n,k)<=2^n. Define Omega_D identically
for REFLECTED death ranks, so it describes subsets whose suffix counts
are bounded by the current death suffix counts. HT1--2 imply that
both configuration families shrink by inclusion under an actual gate,
provided the resident-key reference set is fixed. Therefore

    H_K=log Omega_B+log Omega_D

is a nonnegative permanent stock, initially at most 2n log2. More
precisely it is O(B log(e n/B)); birth and death populations are equal.
No distributional assumption about the actual keys is used in defining
this finite count.

## HT7. CURRENT inverse components can be repriced for free

Use the CURRENT ordinary inverse graph on the fixed source/sink roles.
Its edges only delete under actual successful gates. Take one old
component C, with resident-key set K. No key enters or leaves K during
that gate: its two endpoints belong to C. First evaluate the post-gate
Hall births and deaths on this OLD reference set. HT6 gives
H_K(post)<=H_K(entry).

Now let the actual post-gate inverse components be C_1,...,C_r, including
isolated vertices, with their disjoint resident-key sets K_1,...,K_r.
At every numerical cut, binary matching rank is additive over these
ordinary components:

    nu_K(v)=sum_i nu_(K_i)(v).

Each numeric atom is the key of exactly one resident vertex, so only
one summand can change at that atom. Consequently the parent birth
set is exactly the disjoint union of the child birth sets; the same
is true of deaths. This does not assume disjoint numeric spans.

Choose an allowed future-birth subset X_i inside each K_i. Their union
X has, at every numeric threshold t,

    |X intersect(-infinity,t]|
       =sum_i |X_i intersect(-infinity,t]|
       <=sum_i |birth_i intersect(-infinity,t]|
       =|birth_parent intersect(-infinity,t]|.

Thus union embeds the Cartesian product of all CHILD configuration
families into the PARENT family. The map is injective, since the fixed
K_i are disjoint and recover each X_i by intersection. Hence

    product_i Omega_B(K_i)<=Omega_B(K),
    product_i Omega_D(K_i)<=Omega_D(K).

Taking logs proves the genuine free-repricing inequality

    sum_i H_(K_i)(post)<=H_K(post)<=H_K(entry).      HT7

Therefore the sum of H over CURRENT inverse components, dynamically
normalizing ranks to each component's own resident keys, is permanently
nonincreasing along the entire actual fixed-role word. Its initial
capacity is at most 2V log2, where V is the original number of active
vertices. Empty components contribute zero. No frozen-component or
dynamic-normalization debt remains for THIS configuration-volume bank.

This property distinguishes the volume from a reciprocal-rank formula
whose normalization can regenerate at a split. The proof is an exact
finite injection, not a claim that a conditional key law is uniform
on these configurations. The unresolved move admission must still be
proved using the actual color law and the actual same input.


## HT8. The exact volume is comparable to matching entropy

For one component with n resident keys let B be its common number of
births and deaths. Sort birth and death ranks increasingly as b_i,d_i.
Nonnegativity of the rank walk implies b_i<d_i for every i: the i-th
upward step occurs before the i-th downward step.

For ANY B-subset x_1<...<x_B of the n ranks form

    c_i=max(x_i,b_i),       z_i=min(x_i,d_i).

Both c and z remain strictly increasing. The first is an allowed
future-birth configuration of full size B; the second is an allowed
future-death configuration. The pair determines x uniquely: if
c_i>b_i, then x_i=c_i; otherwise x_i=z_i, since b_i<d_i. Hence

    binom(n,B)<=Omega_B*Omega_D
       <=[sum_(k=0)^B binom(n,k)]^2.                HT8a

Since B<=n/2 this gives universal constants

    H=Theta(B log(e n/B)),                           HT8b

with H=0 at B=0. This is an exact finite injection, not an assumption
that the actual key ordering is sampled uniformly from either family.

There is a second useful graph interpretation. Let mu be the maximum
matching size of this component's ENTIRE ordinary inverse graph. Then

    B<=mu<=2B.                                     HT8c

The upper bound follows from the Hall-essential endpoint cover: every
ordinary inverse edge has either a sink birth endpoint or a source
death endpoint (HB1), and these two sets together have size 2B.

For the lower bound introduce a matrix over the rational-function field
with one distinct indeterminate in every ordinary inverse-edge entry,
and zero elsewhere. Its rank is mu: a matching supplies a nonzero
minor with a distinct permutation monomial, while a larger minor has
no matching term and is zero. The numerical Hall sweep restricts this
ONE matrix by deleting source rows and adding sink columns. At each
threshold its rank equals the threshold matching rank nu.

If an added column were in the span of the earlier columns when ALL
original rows are retained, the same linear dependence would remain
valid after any row deletions. Such a column cannot cause a Hall birth.
Thus every birth column is one of the rank-increasing columns in the
full-row sweep. There are exactly mu such columns, proving B<=mu.

Combining HT8b--c yields the componentwise comparison

    H=Theta(mu log(e n/mu)).                         HT8d

This identifies the permanent volume as matching entropy, with current
component normalization already paid by HT7. The comparison alone is
not an ordinary-move admission: for arbitrary sparse properly colored
graphs, matching number and vertex count do not prevent the known
synchronized-record lower bounds. The full Ferrers physical structure
and actual whole-history law still have to supply the service theorem.


## HT9. A whole-history stopping-frontier reduction

Assume the actual next-color law is a uniform random permutation of
all proper matching colors of this fixed full host. Fix epsilon>0.
Whenever an unassigned current component C first satisfies
mu_C<=n_C^(1-epsilon), assign its ENTIRE future history to its current
minimum vertex cover and remove it from the unassigned pool.
Components can only split, so assignments never overlap in vertices
and no future success can cross between an assigned and unassigned
component. Conditioning on this genuine stopping history leaves a
uniform permutation of the unprocessed colors.

The chosen cover has mu_C vertices and covers every later inverse
edge, since edges only delete. The source/sink harmonic record bound
therefore gives the conditional whole-future estimate

    E[future W_C | current history] <=mu_C H_(n_C).

HT8 yields H_C>=c mu_C log(e n_C/mu_C), so the sparsity condition
implies this is at most C/epsilon times H_C. HT7 gives the pathwise
frontier inequality

    sum_(assigned components at their actual entry times) H_C
         <=H_initial.

To see this, keep the sum of all unassigned component stocks plus the
already assigned entry stocks. Actual gates in unassigned components
only decrease it; an assignment transfers a summand from one part to
the other without changing the total. Gates in assigned components
do not affect the accounting. Conditional expectation and summation
therefore prove

    E[all assigned future moves] <=(C/epsilon)H_initial.

This is a whole-history estimate, not a repeated per-state price.
The coarser O(N/epsilon) bound also follows from generic disjoint
vertex frontiers and mu log n<=C_epsilon n; it is not claimed as a new
asymptotic order. The additional content here is the bound by the ONE
initial matching-entropy stock H_initial, which can be much smaller
than the active vertex count.

One may also assign any current component with E_C<=K n_C directly:
its entire future has at most E_C successes, so disjoint assigned
vertex sets give total at most K N. Consequently all unassigned
service can be confined honestly to components with BOTH

    mu_C>n_C^(1-epsilon),    E_C>K n_C.

The remaining dense-matching dense-edge core still requires actual
service, shared biclique recombination, or a suitable priority design.
This reduction alone is not a complete word construction and does
not remove the separate deterministic all-input selection obligation.

## HT10. Vertex import has only a polynomial configuration price

Here the host is ONE fixed physical source/sink order with all eligible
edges p<=j. The resident vertex set may change; this section does NOT
make arbitrary physical role changes free.

Add one source vertex at physical position p with a distinct key A.
At numerical threshold v<=A its contribution to the physical cover
profile is +1 on cuts to the right of p and zero to the left. Therefore
the matching rank increases by one exactly when ALL old minimizers lie
to the right of p. The LEFTMOST old minimizing cut is nondecreasing in
v, by the physical single-crossing inequality used above. Consequently
this rank increase is supported on one numerical interval (T,A],
possibly empty. For a new sink at position j the symmetric argument
uses the RIGHTMOST minimizing cut, and the increase is supported on
(A,T]. Empty hosts and exterior positions obey the same formula.

At the endpoints of such an interval, the rank-walk derivative changes
by +1 then -1. Since source atoms only have increments 0,-1 and sink
atoms only 0,+1, inspection gives, at EVERY numerical threshold t,

  0 <= birth_new(-infinity,t] - birth_old(-infinity,t] <= 1,
  0 <= death_new[t,infinity) - death_old[t,infinity) <= 1.       HT10a

For example source insertion either creates a birth at T or cancels a
death there, and creates a death at its own new key A. Sink insertion
is the mirror. In particular deleting ANY resident source or sink
only tightens both allowed-configuration families, including deletion
of the key itself from the reference universe. Vertex deletion cannot
increase the unnormalized bank H.

Let the old key set have size n and the new set K'=K union {A}. For any
allowed NEW birth configuration X remove its smallest element, if it
is nonempty, and also remove A if A is still present. The remaining
subset Y of K is an allowed OLD birth configuration: subtracting the
first element lowers every nonzero prefix count by one, enough for
HT10a, and the extra deletion cannot spoil any upper-prefix constraint.
Recording the at most two removed elements recovers X. Thus

  Omega_B(new) <= (n+2)^2 Omega_B(old).

Remove the largest element for the reflected death family. Therefore

  H_new <= H_old + 4 log(n+2).                         HT10b

Replacing a resident key, or moving a vertex to another physical role,
can be represented as a deletion followed by an insertion. The same
O(log n) price holds when the vertex population stays at most n. This
statement deliberately uses ONE unnormalized fixed-bank universe.
It does not claim that merging several already repriced components
costs only O(log n); HT7 only gives the other, splitting direction.

The fresh direct check sampled 12000 arbitrary (not necessarily
column-sorted) source/sink vertex insertions and verified both
pointwise inequalities HT10a and the exact integer volume bound. The
proof uses single crossing, independently of this check.

## HT11. A paid numeric acquisition boundary in the actual TG word

Use the compiled actual band TG5--7 from
scratch-route-global-construction-oct19-tail-gray-exceptions.md.
Its entry holds every distance >=C=BH, so Q_entry<=N(C-1)^2. Every
actual successful exchange has physical distance g>=H and numeric
span delta>0, including every inserted matching pass. The exact
Q-drop identity gives the WHOLE-HISTORY bound

  sum_all actual band exchanges delta
       <= Q_entry/(2H) <= NB^2 H/2.                  HT11a

Partition the ORIGINAL numeric ranks into intervals of integer width
w, with one uniformly random integer origin modulo w. This is an
analysis partition and does not change the deterministic gap word.
An exchanged pair of numerical span delta is separated by this grid
with probability min(1,delta/w)<=delta/w. By linearity, with no
independence assumption about the actual history,

  E_origin[number of cross-numeric-tile exchanges]
       <= NB^2 H/(2w).                              HT11b

Take w=B^2 H. Then the entire band has at most N/2 such exchanges in
expectation over the ANALYSIS origin. Each tile contains at most w
original keys. If a fixed-role bank uses tile membership as its
resident reference, a crossing exchange performs at most two exports
and two imports, each paid by HT10. For a family in which each
physical endpoint belongs to at most k such fixed-role banks, this
particular acquisition bill is at most

  O(k N log(2w))                                    HT11c

in expectation over the origin. Hence at least one origin realizes
this analysis bound for the same given input. No random gap word or
all-input union bound is being inferred.

The boundary covered by HT11 is NUMERIC. A thin same-tile exchange
can still cross a PHYSICAL bank boundary, and can update that bank's
source upward or its sink downward. Such a change is not a favorable
external monotone update and is NOT paid by HT11b. Thus HT10--11 give
a legitimate price for one changing-reference mechanism, but do not
supply the missing TG thin service or a free physical bank assignment.
An application must still exhibit its actual fixed-role hosts and pay
all other anti-monotone updates, or avoid them by a wholeword argument.


## HT12. Pair-sum orders do NOT imply historical fixed roles

This section corrects a tempting but invalid extension of the one-state
role test. If all candidate pair sums g+h are held, the CURRENT
candidate inversion graph has no directed length-two path. It does not
follow that a physical site keeps one role through simultaneous
matching passes. Both endpoints of a later candidate edge can change
in opposite directions in the same earlier matching pass.

There is an exact useful repair statement. Suppose Q_h is genuinely a
matching pass, g+h is held just BEFORE it, and a physical g-edge
(x,x+g) becomes inverted during Q_h. Then BOTH anti-monotone endpoint
changes must occur: x receives a larger value A from x-h, and x+g
receives a smaller value D from x+g+h. Indeed if just the first change
occurred, the old held edge (x-h,x+g) forbids the inversion; if just the
second occurred, use (x,x+g+h). Favorable changes only strengthen these
inequalities. Hence the old OUTER pair

  (x-h, x+g+h), distance g+2h,

was already an actual ordinary inversion, with exactly the numeric
span A-D of the newly created g-inversion. Pair-sum orders do not
control this three-term distance. If g+2h is also held, regeneration is
impossible.

This is a witness identity, not yet a payment: the outer pair need not
be an executed successful gate, and a thin new pair has a thin outer
numeric span. Charging its existence directly to TG's thick-event bill
would therefore be unjustified. Any use must jointly bound repeated
outer-witness reuse or prove the relevant three-term order was acquired.

### HT12b. Candidate-edge ancestry, not a fixed key-pair path

Fix one 2-adic valuation a during a TG block and a current candidate
inverse edge of physical distance r, with H<=r<C and v_2(r)=a.
Backtrack it across one earlier genuinely matching g-pass in this same
valuation block. The distance r+g has higher valuation and is at least
2H, hence is held. If neither endpoint receives an anti-monotone
update, the same physical edge was already inverse; its OLD numeric
interval contains the new interval. If an anti-monotone update occurs,
HT12 forces both, and the old outer edge has distance r+2g and exactly
the new interval. The outer distance retains valuation a.

Any inverse ancestor must have distance <C, since the old tail C is
retained. Consequently an ancestry path can have at most
floor((C-H)/(2H)) strictly outward, double-anti steps. Between them it
may stay on the same physical edge with a larger numeric interval.
This is a depth bound for PHYSICAL EDGE INVENTORY ANCESTRY. It does
not follow a fixed pair of numerical keys and does not exclude a
numeric span becoming thick when the containing interval expands.

This bound alone does not count thin actions: a proof must still
control repeated use of ancestors, birth versus execution time, and
all passes outside the fixed valuation block. No all-history thin bound
is inferred merely from this finite depth.

### HT12c. The one-step inventory ancestry is injective

The HT12b parent map has no copying. An output inverse edge either
inherits its old physical location, or is born from a unique old outer
edge (u,v) by moving both endpoints inward by g. These two formulae
are separately injective. To exclude their only possible collision,
suppose (u,v) is the outer parent of an inner output edge
(u+g,v-g), whose new endpoint values are A>B. Write C,D for the OLD
values at u+g,v-g. The old outer values are A at u and B at v; both
g-swaps succeeded. The cross physical distances are v-u-g, a sum of
the new candidate length and g, hence are held. They give

  A <= D,        C <= B.

After the two swaps the OLD outer locations (u,v) have values C,D,
so C<=B<A<=D: that old physical location is ordered. It cannot also
be an output inverse edge inheriting the same parent. Thus the map
from output candidate inversions to old candidate inversions is
injective on the whole inventory, not just along one selected path.

A successful g-comparator permanently consumes its old g-edge token
in this inventory: the same-site output is ordered, and it cannot be
the outer parent of a positive candidate edge, since that would require
new distance g-2g<0. Distinct successful comparators therefore consume
distinct ancestral inventory tokens through the entire valuation
block. This is a genuine no-reuse statement for roots, but the INITIAL
root inventory can still have Theta(NC) members. It is not an O(N log H)
count and does not make their numerical thinness or cross-block births
free.

## HT13. Separator reserve also pays component MERGES under imports

The caveat in HT10 has a precise bookkeeping repair. For one fixed
physical-role bank, let H_full be the HT6 stock on ALL its current
resident vertices and keys, including isolated ones. Let H_parts be
the sum of the HT6 stocks separately normalized to its current actual
ordinary inverse components. The HT7 union injection gives

  S_separator := H_full-H_parts >= 0.                 HT13a

Keep this saving as an explicit reserve rather than discarding it
when a component splits. Then the account

  H_parts + S_separator = H_full

has all the following actual-history properties:

* an internal successful source/sink gate never increases it;
* deleting any resident vertex never increases it;
* importing one resident role-vertex increases it by at most
  4 log(n+2), with n the resident population before the import.

These statements are HT6 and HT10 on the ONE full-bank universe.
They remain true even if an import merges arbitrarily many currently
separate components. A merge may increase H_parts by much more than
O(log n), but that increase is automatically offset by drawing down
S_separator; only the stated import allowance is new money.

Consequently a local argument is allowed to use current component
normalization through arbitrary paid imports, PROVIDED it carries this
separator reserve and does not spend the same reserve twice. If the
bank population always stays <=w and M imports occur, the account has
initial capacity at most 2w log2 and receives at most
4M log(w+2) additional capacity. This is not an admission for moves by
itself, but it removes the component-merge bookkeeping obstruction to
combining a genuine future admission with HT11's numeric acquisition.

For multiple banks this applies separately and requires an actual
bounded incidence/overlap statement. It does not authorize free
redefinition of a bank or simultaneous full credit in overlapping
hosts. Physical role changes can be implemented as a paid delete/import
at the same key; they still have to be counted by the real construction.

## HT14. Exact endpoint-count ledger for an extreme-deletion coupling

This auxiliary identity uses root's ED1--ED3 coupling, from
scratch-root-oct19-extreme-deletion-signed-transport.md. It does not
assert a new move bound. In one coupled fixed-role history X>=Y, put

  Phi = #nonempty discrepancy intervals at sources
            - #nonempty discrepancy intervals at sinks.

The initial largest-source replacement has Phi=1. At a positive split,
one source interval becomes a low source child and a high sink child,
so Delta Phi=-1. At a negative split a sink interval produces the same
two children, so Delta Phi=+1. A common success with two nonempty
intervals preserves their counts at both roles. A common success with
exactly one interval transports it from one role to the other: source
to sink changes Phi by -2, and sink to source by +2. Other gates leave
Phi unchanged.

Writing R_TS,R_ST for these TWO actual common-transport counts gives

  P-Q = 1-Phi_final + 2(R_TS-R_ST).                   HT14

Thus the whole signed split fee can be rewritten as an endpoint term
and signed interval RETURN flow. It is incorrect to drop the negative
returns or maximize each deletion separately. In particular, a source
star can have P=m in one deletion; no per-deletion logarithmic bound is
implied.

A TS common transport moves a lower numerical interval [u,v] past a
common source key c>v; the ST mirror has c<u. Those common keys have
real numerical hooks in the rest of the discrepancy partition. Any
amortization of the return flow must retain these hooks and the actual
Gray chronology. The identity merely makes that remaining quantity
explicit; the bounded endpoint term alone cannot pay the full history.

## HT15. A whole-array Hall-bar fragmentation reserve pays LOG acquisition

This section permits changing physical roles and applies to EVERY
actual sequence of inverted exchanges, including every literal shift
in any legal gap word. It uses a different rank profile from HT1:
all physical sites are eligible sources or sinks according to their
current threshold bits.

For numeric cut v=1,...,N-1 define

  nu_t(v)=min_(physical k) [#keys>=v at positions<k
                                +#keys<v at positions>=k].

This is the maximum matching size of the current binary inversion
graph. For one actual exchange A>B at positions i<j, outside B<v<=A
the binary string does not change. Inside that interval the physical
cover profile changes by EXACTLY

  c'_k(v)-c_k(v)=-2 * 1[i<k<=j].                     HT15a

Consequently nu_t(v) is pointwise permanently nonincreasing, even
though the numerical birth count of this whole-array profile need
not be nonincreasing (the HT5 example already shows fragmentation).
The rank walk has increments in {-1,0,1} and zero endpoints.

For integer level h>=1 let A_h(t)={v:nu_t(v)>=h}, a subset of the
N-1 consecutive original numeric cells. Its connected components are
interval fragments. A_h only loses cells, so its fragments only shrink,
split, or die, and never merge. If a fragment of L cells loses kappa
cells, let the remaining nonempty fragments have lengths a_1,...,a_r;
then sum a_i=L-kappa and r<=kappa+1.

Put

  F_h=sum_frag log(L+1),
  R_h=sum_frag [L log2-log(L+1)] >=0.

For that one old fragment the exact reserve drop is

  R_before-R_after
     =kappa log2-log(L+1)+sum_i log(a_i+1).           HT15b

It is nonnegative. Indeed product_i(a_i+1)>=L-kappa+1 and
2^kappa(L-kappa+1)>=L+1. Thus R_h permanently decreases.
If the aggregate F_h increases at a step, the same reserve drop is
at least that increase. In particular

  sum_t (F_h(t+1)-F_h(t))_+ <= R_h(0)
                                      <= |A_h(0)| log2.      HT15c

There is a stronger direct acquisition version. Let the old fragment's
existing birth/death endpoint labels continue in a LARGEST remaining
child, and create fresh labels for all other children. Their total
new endpoint-choice log volume is at most

  sum_(i != largest) log(a_i+1) <= R_before-R_after.   HT15d

To check the inequality, subtract the left side in HT15b. What remains
is log[2^kappa(a_max+1)/(L+1)], which is nonnegative because
(a_max+1)>= (L+1)/(kappa+1) and 2^kappa>=kappa+1.
If no child remains, the fresh-label cost is zero. The inherited birth
endpoint moves right and inherited death endpoint moves left, so these
are genuine monotone endpoint labels within the inherited fragment.
No new reference span is independently maximized.

Pay each INITIAL fragment log(L+1), and each later fresh child the
same log of its ACTUAL birth length. HT15d telescopes to

  total lifetime endpoint-choice log acquisition at level h
     <= F_h(0)+R_h(0)=|A_h(0)| log2.                 HT15e

Two independent endpoint labels cost twice this bound. Now weight
level h by 1/h. For the ONE whole actual original input,

  sum_h (1/h) [all initial and freshly acquired fragment log fees]
     <= log2 sum_(v=1)^(N-1) H_(nu_0(v))
     <= (N-1)log2 [1+log(N+1)] =O(N log N).          HT15f

The same bound controls all positive regeneration of the weighted F,
and at most twice it controls all negative variation. These are actual
whole-history bounds, without a fixed-role assumption, a per-band
reset, or a changing-universe import convention.

The limitation is specific. This is a public reserve for GLOBAL
level-fragment endpoint labels. One still has to inject the bank's
actual changing-role Hall strands or actual Gray service into those
labels, retaining the 1/h factor. A gate can leave the global nu walk
unchanged (for example 321 ->231), so HT15 is not itself a move
admission. Individual bank tokens cannot simply be charged their
unweighted full-universe log volume against HT15f. The new content is
the fully paid fragmentation/acquisition mechanism available if that
real embedding or signed transport is established.

Fresh validation for HT15 is in
scratch_route_transport_oct19b_global_hall_fragmentation.py. Its completed
run checked 300 ordinary complete-gap histories, 15991 individual real
successful shifts, every pointwise global-rank monotonicity update,
every largest-child integer inequality, and the total lifetime weighted
log acquisition against its ONE initial harmonic cell capacity. The
proof is HT15a--f; the finite check is not an asymptotic extrapolation.

## HT16. RA transports binary VERTICES, hence matching rank, without fixed roles

Fix one genuine TG valuation block, with candidate distances
H<=r<C and v2(r)=a. Every actual pass g in the block is matching,
has the same valuation, and genuinely starts with every candidate
r+g held. Fix one numeric threshold v. Let G_t(v) be the binary
candidate inversion graph on physical sites: its edges are i<j,
j-i in the candidate set, with x_i>=v>x_j. Sources and sinks are
defined by the CURRENT bits, rather than frozen physical roles.

For the actual g-pass define pi_g(v) to exchange precisely those
disjoint comparator pairs whose threshold bits change from10 to01.
Ordinary successful comparisons of two equal threshold bits are
ignored in this binary permutation. Thus pi maps the input bit
at each vertex to its output location.

For any output edge (i,j), if neither endpoint has an anti bit
change, its source bit1 was already1 and its sink bit0 was already0.
Neither endpoint can participate in a binary-changing favourable
swap: that would leave output bit0 at i or bit1 at j. Consequently
both vertices are fixed by pi, and the input edge is (i,j).

If the source has an anti bit change0->1, the old held r+g order
forces the sink's anti change1->0, exactly as in RA1. The converse
is identical. Their old positions are i-g and j+g; the old outer
edge has length r+2g<C and the same valuation. It is precisely the
inverse image of (i,j) under the SAME permutation pi. Therefore

    pi_g(v)^(-1) G_output(v) is a SUBGRAPH of G_input(v).     HT16a

This strengthens the edge injection in HT12c: it preserves vertex
incidences and vertex-disjointness simultaneously. Compose these
actual threshold-dependent permutations through the block. In the
resulting binary token labels the candidate graph only loses edges;
its connected components only split, and its maximum matching rank

    nu_candidate,t(v)

is permanently nonincreasing. There is no assertion that one ordinary
numeric-key permutation works simultaneously for every v. Ignoring
same-bit swaps is essential, and is legitimate for the binary graph.

As v passes one original key, one site changes from source to sink.
Delete its source row, then add its sink column. Each operation changes
matching rank by at most1 in its respective direction, so the NET
change is in{-1,0,1}. The numeric rank profile has zero endpoints.
Hence it is another Motzkin walk, even though this restricted candidate
graph need not have the full-Ferrers physical min-cut formula.

All HT15 level-fragmentation and largest-child acquisition inequalities
therefore apply to this candidate rank profile DURING THE ONE BLOCK.
Its total weighted log acquisition is at most

    log2 sum_v H_(nu_candidate,entry(v)) <= O(N log N).     HT16b

Moreover nu_candidate,t(v)<=nu_global,t(v) because its physical graph
is a subgraph of the full binary inversion graph. This domination alone
does not inject fresh labels of different valuation blocks into a
single global fragment label, and does not authorize resetting HT16b.
Nor does deleting a successful g-edge necessarily reduce matching
rank. Thus HT16 is a genuine changing-role capacity transport theorem,
not a move admission or a completed TG bound. Its useful distinction
from the false historical-fixed-role claim is that binary vertex
labels are transported by the real pass rather than frozen at sites.
