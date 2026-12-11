# Paid lifting through an uncompleted divisor prefix

This is a worst-case, ordinary-input interface for arbitrary deterministic
fixed words. It extends the OLD completed-barrier same-input lifting
argument to prefixes which need not sort their residue classes. The price
which remains uniformly available is a sorted-output-fiber maximum, not
the unconstrained prefix maximum. An explicit growing separation below
shows why these two quantities cannot be exchanged. No unrestricted
asymptotic optimum is claimed.

## UP1. The exact price available at every sorted divisor entry

For a word A on m sites define

    L_m(A)=max{W_A(x): F_A(x)=id_m}.

Identity belongs to the fiber, so L_m(A) is well-defined, including an
empty or wholly vacuous word. Suppose every gap of a prefix P is a multiple
of d. Let A=P/d be the scaled word and let m_r be the length of physical
runner r modulo d. No completed d-sort is assumed. Every y in Fix(d)
has increasing keys in each runner. Place into that runner the relative
permutation attaining L_(m_r)(A), using exactly y's own runner key set.
Increasing rank relabeling preserves every comparison and successful
shift. The ONE resulting ordinary original x satisfies

    F_P(x)=y,    W_P(x)=sum_r L_(m_r)(A).            (UP1)

Consequently for ANY subsequent fixed word V,

    max_x W_(PV)(x) >= sum_r L_(m_r)(A)
                         + max_(y in Fix(d)) W_V(y). (UP2)

The suffix need not have any monotonicity or matching property. Choose
its maximizing y first, then use the construction above. There is no
incompatible addition of independently selected actual entries. Scans
and key comparisons of the original prefix remain real and paid.

More generally, for any fixed nonnegative alpha,beta, replace L by the
maximum of alpha W+beta C in the identity-output fiber; UP1--2 remain
valid for that same joint objective. One must maximize the joint price,
not separately add maxima of W and C. Runner index offsets do not change
root termination because these are the actual global d-runners, and
every P gap is d times its local gap.

When P really sorts every d-runner, its local identity fiber contains all
relative permutations. UP2 then reduces to the OLD completed-barrier
equality. The new point is the exact restricted price when that
completion hypothesis is absent.

## UP3. A retained smaller order makes the identity fiber rigid

For 1<=h<=g, suppose x is h-sorted and a complete g-pass sorts x globally:

    x in Fix(h),    T_g(x)=id_m.

Then x was identity already. For g>=m this is immediate. Otherwise each
key stays in its physical g-runner, so x_i is congruent to i modulo g.
Put delta_i=x_i-i. For i+h<m, strict h-order and the congruence give

    x_(i+h)-x_i >0,  x_(i+h)-x_i congruent h (mod g),
    x_(i+h)-x_i >=h,  delta_(i+h)>=delta_i.

At the first h positions r<h<=g, nonnegative ranks and x_r congruent r
modulo g imply delta_r>=0. Every later position lies on one of those
h-chains, so all delta_i>=0. A permutation has sum_i delta_i=0. Hence
all deltas vanish, proving the assertion.

Now let h be the minimum gap of ANY nonempty word A, and write A=A0 A1
where A0 ends at the first occurrence of h. Every A1 gap is at least h.
If F_A(x)=id, the state before the last pass is h-sorted by preservation;
the preceding lemma forces that state to be identity. Repeating backwards
through A1 proves

    {x:F_A(x)=id}={x:F_A0(x)=id},
    W_A(x)=W_A0(x) on this entire fiber.             (UP3)

Every A1 pass has zero moves on the fiber, and exactly its ordinary scan
bill in comparisons. Thus even the complete move-cost generating
polynomial of the identity fiber is unchanged by A1. This is a property
of this endpoint fiber, not a license to delete A1 on arbitrary inputs.

## UP3a. Quantitative backward defect at an arbitrary actual output

The rigidity has a stronger form which does NOT require a globally sorted
endpoint. Let x be h-sorted, g>h, and y=T_g(x). Define the actual output
defect count

    D_(g-h)(y)=|{i: i+g-h<m and y_i>y_(i+g-h)}|.

These are only adjacent edges of the (g-h)-runners, not all their
inversions. Then

    W_g(x) <= ceil(m/h) (ceil(m/g)-1) D_(g-h)(y).    (UP6)

Proof: let pi(i) be the final position in y of the key originally at i.
It is a permutation, pi(i) congruent i modulo g, and x_i=y_(pi(i)).
Call an h-edge (i,i+h) bad if pi(i+h)<pi(i). Write its backwards distance
as ell g-h, ell>=1. Entry h-order gives y_(pi(i))<y_(pi(i+h)). Since y
is g-sorted,

    y_(pi(i)+h-g) >= y_(pi(i+h)) > y_(pi(i)).

The first comparison follows by ell-1 forward g-steps. Thus this bad edge
gives the output (g-h)-defect whose right endpoint is pi(i). Different
bad edges have distinct i, hence distinct pi(i), so their count is at
most D_(g-h)(y).

On an h-chain with NO bad edge, pi(i+h)-pi(i) is positive and congruent
h modulo g, so it is at least h. Consequently delta_i=pi(i)-i is
nondecreasing along that chain. Its first position r<h<g has delta_r>=0;
its last position s>=m-h>m-g has delta_s<=0. Every delta on this chain
is therefore zero. Only chains containing a bad edge can contain a
nonfixed position, and there are at most D such chains. Thus the number
of nonfixed positions is at most ceil(m/h)D.

The exact successful shifts of the complete pass equal its original
g-runner inversion count. An inverted pair cannot have both positions
fixed by pi, because their original keys would then equal their final
g-ordered keys. Each nonfixed position has at most ceil(m/g)-1 other
positions in its g-runner. Counting such incidences proves UP6; possible
double counting only weakens the upper bound.

In particular, if y is (g-h)-sorted then D=0 and the whole g-pass was
inert. Conversely EVERY active g-pass with a smaller retained h-order
must leave at least one genuine (g-h) defect. If h,g>=epsilon m for
fixed epsilon>0, UP6 forces D=Omega_epsilon(W_g(x)), with an explicit
constant. This is a real output constraint and uses no hypothetical
independence of current key ranks.

UP6 is not yet a whole-history lower. Defects from different passes
can overlap and later passes can remove them; their counts cannot be
added without a temporal accounting argument. The useful new boundary
is that expensive coarse passes cannot be assigned simultaneously cheap
fine-order endpoints when a nearby smaller order is actually retained.

If g>=m/2, its runners have at most two sites: the nonfixed-position
count is exactly 2W_g. The same proof therefore improves UP6 to

    W_g(x) <= (ceil(m/h)/2) D_(g-h)(y).             (UP7)

The dependence on m/h cannot simply be dropped. Let g=2t+1, m=2g,
h=2, and take the genuinely 2-sorted original

    x_(2a)=g+a, x_(2a+1)=a, 0<=a<g.

Exactly the t+1 even-left g-pairs swap; the odd-left pairs are already
ordered. Direct substitution in the output gives only two (g-2) defects,
at left endpoints0 and g+1. Thus

    W_g=t+1=(g+1)/2,   D_(g-2)(T_gx)=2.           (UP8)

So an arbitrarily large gap after only the tiny retained order2 can
leave just two such defects despite Theta(m) actual shifts. UP7 is an
order-sharp dependence on m/h in this regime, up to an absolute factor.
The macroscopic retained-order premise is essential to a constant-factor
defect payment and must not be silently omitted.

## UP4. The unavailable prefix bill can be a logarithmic-square factor

Take m=2H and A=(H,H+1,...,H+p-1), 1<=p<=H. UP3 truncates its
identity fiber to the first H-pass. Its H runners have two sites each,
so the fiber has 2^H inputs and

    L_(2H)(A)=H.                                   (UP4)

On the other hand the OLD ascending top-band source

    D_H=(2H-1,2H-3,...,1, 2H-2,2H-4,...,0)

makes every actual comparator of A successful. At pass j (zero-based)
the H-j active pairs have entry keys

    left_i=2H-1-j-2i,
    right_(H+j+i)=2H-2-j-2i,  0<=i<H-j.

They differ by one. Swapping them gives these same formulas for pass
j+1 after dropping the expired pair, establishing the actual orbit
inductively. All runners have length at most two, giving both the upper
and the common-source attainer

    max_x W_A(x)=B_A=pH-p(p-1)/2.                   (UP5)

This reuses the OLD top-band orbit; the new consequence is its exact
separation from the uniformly liftable identity-fiber price UP4.

Set p=ceil(K ln^2 m) for fixed K>0 at sufficiently large even m. The
ratio of the actual prefix maximum to its sorted-fiber maximum is
p-p(p-1)/(2H)=Theta(log^2 m). Appending Pratt yields a legal fixed sorter
with O_K(m log^2 m) W, C and scans on EVERY original input. Thus a
Pratt-order budget does not make the sorted-fiber prefix price a
constant-factor proxy for its unrestricted worst moves.

For an actual unfinished divisor checkpoint with d>=2, scale all these
prefix gaps by d on N=2dH sites. Each of the d equal runners obeys the
same statements: the uniform price in UP1 is dH=N/2, while the actual
prefix worst is d[pH-p(p-1)/2]. The growing ratio persists. An arbitrary
mixing suffix must be analyzed on its real entry; UP2 remains valid but
cannot be upgraded by replacing its prefix term with the larger maximum.

This identifies the precise limitation of trying to remove completed
barriers using only sorted child endpoints. It does not rule out lifting
through more general reachable endpoints with their full paid fiber data.

## UP5. Many macroscopic retained orders do not give independent inventory

UP6 holds simultaneously for every genuinely retained h<g. One may
therefore form a multi-distance inventory of the SAME actual output, but
its terms cannot be retired independently at constant cost. The following
exact family tests precisely that proposed strengthening.

Choose integers K>=1 and g>=3K, put N=g+1, and start from identity except
at four positions:

    x_0=g-K, x_K=0, x_(g-K)=g, x_g=K.

This ordinary permutation is h-sorted for EVERY

    h in H={g-K,g-K+1,...,g-1}.

For a direct verification, an h-edge has left endpoint at most K and
right endpoint at least g-K. The four exceptional endpoint cases obey
the indicated order, and all other keys are unchanged identity ranks.
Executing these K gaps as a real prefix is therefore inert on x, while
its actual scans and comparisons are K(K+3)/2. Every h is macroscopic,
at least 2g/3. The next g-pass has just one comparison and one successful
shift. Its actual output y is identity with two disjoint transpositions:

    y_0=K, y_K=0, y_(g-K)=g, y_g=g-K.

For s=1,...,K its adjacent runner defects are exactly

    D_s(y)=4 for s<K,   D_K(y)=2.                  (UP9)

The same formulas hold already at x: this inventory is NOT a newly
created budget which could automatically be credited to the g-pass.
The two inverted pairs have physical length K. A single complete K-pass
fixes both of them in exactly TWO successful shifts and sorts globally.
Thus one subsequent actual pass clears an inventory of 4K-2 using two
moves, even though all K backward-defect premises held on the same input.

This is also compatible with a near-Pratt whole-word budget. Take K a
power of two of order ln^2N, and append the complete Pratt word after the
real prefix and g-pass. Every Pratt gap greater than K is inert on y;
gap K fixes its two pairs, and every subsequent pass is inert. The whole
source execution has exactly THREE moves. On arbitrary inputs the
prefix gaps exceed N/2, so their moves are bounded by their actual scan
bill O(K^2), while Pratt has its usual O(Nlog^2N) full worst-case bill.
The entire fixed sorter therefore has O(Nlog^2N) W, C and scans on every
input. The example is not caused by gratuitous quadratic scans, a free
prefix, a changed original input or incompatible per-h witnesses.

## UP6. Harmonic distance weights still overcount retirement

Freeze nonnegative distance weights w_1,...,w_K and define

    Phi_w(z)=sum_(s=1)^K w_s D_s(z).

On UP9 the one output inventory is

    Phi_w(y)=4 sum_(s<K)w_s+2w_K,                 (UP10)

and each of the two actual cleanup shifts removes exactly half of this
amount. Thus a proposed uniform per-success retirement bound c forces

    2 sum_(s<K)w_s+w_K <= c.                      (UP11)

In particular w_s=1/s fails: each success retires
2 Harmonic(K)-1/K=Theta(log K). Harmonic multi-distance weighting alone
does not produce a constant-price temporal budget. For a fixed
nonnegative weight sequence, validity for growing K forces bounded
partial sums. Normalizing those sums does give a valid coarse budget,
but also removes the proposed multiplicity gain from the K held orders.

This is a restriction on the stated frozen distance-only inventory,
not on all weighted or adaptive potentials. If weights depend on N,
UP11 must be checked for that N and the claimed uniform range of K;
no blanket impossibility of N-dependent designs is asserted. If weights
depend on the actual state or checkpoint, their repricing changes must
be included in the temporal accounting. UP10 cannot be applied while
silently keeping the weights of one state at a different state.

## UP7. A valid retirement definition must charge endpoint congestion

For a frozen collection of physical forward edges e=(i,j), i<j, assign
nonnegative weights a_e once, and put

    Phi_a(z)=sum_e a_e 1[z_i>z_j].

Consider one REAL successful unit exchange at positions u<v, with entry
keys A=z_u>B=z_v. Its positive retirement mass is exactly

    a_(u,v)
    + sum_(j>u,j!=v, B<z_j<A) a_(u,j)
    + sum_(i<v,i!=u, B<z_i<A) a_(i,v),             (UP12)

where absent edges have zero weight. Its net decrease in Phi is this
mass minus the weight of newly inverted edges. Only the two changed
endpoints can affect the inventory. Therefore a sufficient, genuinely
state-uniform per-success bound is

    load_a(u,v):=outweight_a(u)+inweight_a(v)-a_(u,v) <= 1

for every unit exchange position pair allowed by the actual future word.
Under these constraints, telescoping along that whole actual suffix gives

    W_suffix(y)>=Phi_a(y)-Phi_a(final).            (UP13)

The final term is zero for a sorting suffix. This is a conservative
weighted edge-packing certificate: weights can be optimized for the
actual entry, but must then stay frozen during this use of UP13. Checking
only that an edge has one distance label is insufficient; distinct
distance defects can all share the same exchange endpoints, exactly as
UP9 does. Rank restrictions in UP12 can sharpen the load for a proved
class of future states, but may not be omitted from that proof.

For translation-invariant distance weights, write Lambda=sum_s w_s.
The safe endpoint load is at most 2Lambda, so

    Phi_w(y)<=2Lambda W_suffix(y)                 (UP14)

for any sorting suffix. This bound, unlike constant retirement for
unweighted/harmonic sums, survives UP9. Combining simultaneous UP6 bounds
with UP14 cancels the same total weight; it yields no automatic logarithmic
gain from increasing the number of retained orders.

There is a further capacity limit on this PARTICULAR safe-load
certificate. Any universally sorting suffix contains gap1, so its load
constraints include all pairs (i,i+1). Write A=sum_e a_e and let A1 be
the sum on adjacent edges. Summing those N-1 constraints gives

    2A-A1<=N-1,  hence A<=N-1.                    (UP14a)

Here all outgoing and incoming weights are counted once each, and each
adjacent edge is subtracted once; A1<=A. Consequently a one-checkpoint
certificate using only these endpoint loads has Phi_a(y)<=N-1. It cannot
itself certify a superlinear whole-word lower, even after optimizing
arbitrary position-dependent edge weights. The bound concerns this
sufficient gross-retirement relaxation, not every linear or nonlinear
potential: a sharper NET-decrease proof can exploit new inversions which
offset positive retirement, or restrictions on actual ranks/states.
Multiple checkpoints still require the signed repricing account below.

For checkpoint-dependent weights, the precise missing term is signed
repricing. With states z_t and potentials Phi_t frozen during step t, put

    A_t=Phi_(t+1)(z_(t+1))-Phi_t(z_(t+1)).

Then the sum of frozen-step net decreases is exactly

    Phi_0(z_0)-Phi_T(z_T)+sum_t A_t.               (UP15)

If each frozen-step decrease is paid by its actual moves, this entire
signed expression is a valid lower bound on those moves. Dropping
negative repricings or crediting new defects without this identity is
not justified. Controlling these terms, or proving a less congested
actual inventory on an appropriate common source, is the remaining
temporal obligation. The unrestricted asymptotic lower is not closed.

## UP8. Rank-aware NET cancellation still permits logarithmic service

The OLD additive-rank-pair ledger (scratch-agent-additive-pair-nogo-61.md,
A6) gives the exact signed change, including newly inverted pairs. Its
no-go theorem concerns an UPPER payment rule Delta Phi>=1. Here the
direction is the LOWER-certificate requirement Delta Phi<=c W, and the
entry is restricted by actual smaller orders. We reuse its ledger but
do not infer this opposite-direction statement from its old theorem.
The projection-atom signed bank in section540 and the column-local digit
coupon hypothesis also do not supply this restricted net-drop estimate.

Freeze a rank-span kernel f on the same ordinary original ranks and put

    Psi_f(z)=sum_(i<j,z_i>z_j) f(z_i-z_j),
    F(t)=sum_(r=1)^t f(r), F(0)=0.

For a successful exchange with ranks A>B and physically intermediate
keys C, the exact net drop is

    f(A-B)
    +sum_(C<B) [f(A-C)-f(B-C)]
    +sum_(B<C<A) [f(A-C)+f(C-B)]
    +sum_(C>A) [f(C-B)-f(C-A)].                    (UP16)

Ranks outside the physical interval contribute zero. In particular the
first and last sums can be negative; they are not positive retirements
or an omitted charge. Every use below includes them in full.

Apply UP16 to the SAME four-key ordinary original of UP9, with its real
inert prefix and next gap g. The exchanged endpoint ranks are
A=g-K and B=K; all other original ranks lie physically between them.
Writing d=g-2K, elementary summation gives the exact actual one-move bill

    Psi_f(x)-Psi_f(T_gx)
       =2[F(g-K)-F(K)]-f(g-2K).                  (UP17)

This identity is valid for signed f too. It incorporates all pair births
against external numerical ranks, so the earlier gross endpoint-load
obstruction is not being reused as a net-drop proof.

For nonnegative f and g=4K, UP17 implies

    Delta Psi_f=2 sum_(r=K+1)^(3K)f(r)-f(2K)
               >=sum_(r=K+1)^(2K)f(r).           (UP18)

The true held interval H={3K,...,4K-1} contains K macroscopic orders,
all at least three quarters of the active gap. Nevertheless a proposed
constant net service bound c after this entry forces the entire rank-span
shell mass on (K,2K] to be at most c. Thus many simultaneously true
macroscopic orders do not, by themselves, guarantee constant net service
for a kernel with growing shell masses.

A concrete exact kernel is f(r)=bit_length(r)/r, comparable to log(2r)/r.
On reverse at N sites its inventory is

    sum_(r=1)^(N-1)(N-r) bit_length(r)/r
       =Theta(N log^2N).

But UP18 is at least bit_length(K)/2, whereas UP17 is at most
4 bit_length(3K). Hence the ONE actual success on the macro-ordered
four-key source has Theta(log N) NET drop when N=4K+1. The large intended
initial capacity cannot be coupled to constant service using only those
retained-order hypotheses.

All those orders can be explicitly executed, as in UP9, at their real
quadratic prefix scan cost. There is also a near-Pratt budget test when
the hypothesis means actual sortedness rather than explicit acquisition
of each individual h: execute just the gap3K, then4K, then the full Pratt
word, with K a power of two. The original already has EVERY order in H;
the first actual pass leaves it unchanged, the4K pass has the net drop
above, and the real K cleanup occurs within Pratt. This legal word has
O(Nlog^2N) worst W/C/scans and exactly three moves on this source. Only
3K is explicitly acquired before4K in this latter word; do not conflate
that fact with explicit acquisition of the entire interval H.

## UP9. The shell obstruction's exact quantifiers

UP18 also applies at a local scale4K inside a longer N-key original:
put the whole four-key permutation on the first4K+1 sites and append
larger identity ranks. There are no cross-block inversions. Its actual
3K-prefix is still inert, its4K pass still has one move, and the same
rank-span kernel f_N and formula apply. The other local orders in H
hold in the GLOBAL array too, by rank-separated block autonomy.

Suppose a nonnegative kernel f_N is required to have net drop at most c
per successful move on ALL these actual local-scale test histories, for
every dyadic K with4K+1<=N. Then each dyadic shell (K,2K] has mass<=c.
The unit coefficient can be bounded by a separate actual retained-order
test: (1,4,0,3,5,2), gap3 first (inert), then gap4, exchanges only ranks4,2.
Its exact net drop is f_N(1)+f_N(3)+f_N(4), so nonnegativity gives f_N(1)<=c.
The same source embeds into every N>=6 by ordered identity padding.

For N>=6 and R the greatest dyadic integer at most(N-1)/4, summing the
shell tests K=1,2,...,R gives

    sum_(r=1)^(2R) f_N(r) <= c(2+log_2 R).         (UP19)

Thus the contribution of ranks at distance at most2R to the potential
on ANY original is at most O(c NlogN). A nonnegative kernel supported
on those distances cannot provide Omega(Nlog^2N) inventory with c=O(1).
For a single N-independent nonnegative kernel tested at every N, the
same argument bounds its full prefix sums by O(c logN), and hence its
full potential capacity by O(c NlogN).

These quantifiers matter. Macro orders in UP19 are macro relative to
their local active gap4K, not necessarily to the global N. A potential
valid only at one top-scale checkpoint cannot be tested at every local
K without an additional hypothesis. An N-dependent kernel can also put
weight on untested larger rank spans; UP19 alone does not bound that
part. Signed kernels can have shell cancellations, so the nonnegative
shell inference does not cover them. State-dependent rank weights need
the real signed repricing account UP15. None of these open cases is
excluded by the present ordinary-history counterfamily.

## UP10. What actually acquiring the four-key orders would cost

For the four-key source with g=4K, its true positive sorted gaps below
N=4K+1 are EXACTLY {3K,...,4K-1}. For each h<3K the pair (0,h) is
inverted; gap4K has the inverted endpoint pair. The remaining gaps are
ordered as checked in UP9's construction.

If an actual prefix ends at this same source, every gap it requested
must be among these sorted gaps, by order preservation. Sums of two such
gaps exceed N, so its nonvacuous additive closure is exactly its distinct
requested gaps. Acquiring the entire interval therefore needs at least
K distinct passes and scan bill at least

    sum_(h=3K)^(4K-1)(N-h)=K(K+3)/2.             (UP20)

This is a real acquisition barrier for that PARTICULAR endpoint. The
next construction changes the ordinary source and generates a dense
near-g family by a genuinely sparse completed prefix.

## UP11. A sparse executed prefix really acquires the counter's macro orders

Fix m>=1, N=3m+2 and g=N-1=3m+1. Construct ONE ordinary permutation by
assigning the residue classes modulo3 increasing rank intervals in this
order: residue1 gets ranks0,...,m; residue2 gets m+1,...,2m; residue0
gets2m+1,...,3m+1. Keys within each physical residue runner increase.
Thus the source is 3-sorted, and in particular

    x_0=2m+1, x_g=m.

Now execute the actual input-independent prefix

    P_N = all gaps 3*2^a*3^b<N in decreasing order.

This is the standard Pratt sorter on EACH real residue3 runner. It has
O(log^2N) passes and sorts those runners on EVERY original input. Every
pass has its actual2q,3q parent orders, acquired earlier or vacuous.
Its EXACT truncated additive closure is

    S_N={0,3,6,...}<N,                             (UP21)

because gap3 is executed and every requested gap is its multiple.
Consequently the prefix has actually acquired every multiple of3 in
[ceil(3g/4),g), a set of Theta(N) macroscopic orders. These constraints
are universally guaranteed by the executed prefix, independent of the
special source's incidental properties. The target g is NOT in S_N.

On the stated original, every prefix pass is inert, so its literal cost is

    W_P=R_P=0, C_P=B_P=sum_(q in P_N)(N-q).        (UP22)

The next actual g-pass has just its endpoint comparison, exchanges the
ranks2m+1 and m, and has W=C=B=R=1. All other original ranks are physically
between those two endpoints. Applying the signed ledger gives

    Psi_f(x)-Psi_f(T_gx)
       =2[F(2m+1)-F(m)]-f(m+1).                  (UP23)

For every nonnegative f this is at least sum_(r=m+1)^(2m) f(r).
For f(r)=bit_length(r)/r it is Theta(logN). Thus even a dense family of
macroscopic orders ACTUALLY GENERATED by an O(log^2N)-pass prefix does
not imply constant per-success NET service for that kernel. The prefix
has zero successful moves on the SAME original, so its move bill cannot
absorb that logarithmic loss. Its full comparisons/scans are retained;
they are already of Pratt order, and no claim about a free comparison
budget is made.

Append the ordinary full descending Pratt word at length N. This makes
P_N followed by g and Pratt a legal fixed sorter. The acquired prefix
costs O(Nlog^2N) in W/C/B on every original, the one g-pass costs at most
one successful move, and the tail has its standard O(Nlog^2N) bound.
Hence the counter also lies within that all-input whole-word budget.

Ordered identity padding embeds the same source into any larger length
N'. Use the actual P_(N') prefix there. It still acquires precisely the
3-multiple closure on every input and is inert on this original. Gap
g=3m+1 has exactly one successful shift; all other insertion entries are
ordered. Its actual W=R=1 and C=B=N'-g, while UP23 is unchanged because
no cross-block pair is inverted before or after. The held near-g family
is macroscopic relative to this actual g; do not call it macroscopic
relative to N' when m is much smaller.

This strengthens UP19's actual local-scale tests: a single explicit
prefix P_(N') and its real closure support all m with3m+2<=N'. No
rank-dependent prefix, imaginary acquired state, or free prefix change
is needed. A uniform constant net-service bound after this prefix would
force sum_(r=m+1)^(2m)f_(N')(r)<=c at every such m. Its dyadic sums give
the same O(c N'logN') capacity bound for the tested small-span component.

The acquired near-g family here consists of multiples of3; it is not
a consecutive interval. UP20 still applies to acquiring the entire
interval at the old four-key endpoint. Requirements such as gcd1,
specified nonmultiple orders, or a conductor below a stated threshold
are additional hypotheses and are not silently supplied by this example.
The unrestricted optimal asymptotic orders remain open.

## UP12. A gcd1 extension costs two real prefix moves

Correction to an intermediate, unpublished guess: appending q=3m-1 to
UP11 is NOT inert. Its two successful exchanges must be executed and
the target's rank endpoints must be recalculated. The following paid
version is independently verified; it replaces that false suggestion.

Take m>=2. After the actual P_N prefix of UP11, execute q=3m-1. Its
three insertion entries compare physical pairs (0,q),(1,q+1),(2,q+2).
The first and third pairs invert, while the middle pair is ordered.
There are no longer runners at this length. Thus

    W_q=R_q=2, C_q=B_q=3.                         (UP24)

The actual new endpoints for the next g=3m+1 pass are now A=2m at
position0 and B=m+1 at positiong. The g-pass still makes exactly one
successful shift. This prefix has really acquired the coprime semigroup

    S=<3,3m-1>,   conductor(S)=6m-4.             (UP25)

Indeed the least attainable representatives of residues0,2,1 modulo3
are respectively0,q,2q. The largest hole is2q-3. In particular
g=3m+1, of residue1, is still a hole for m>=2 because2q>g. All the
previous macro orders divisible by3 remain held. For m>=3 the conductor
is larger than the physical N=3m+2; gcd1 alone is not a small-conductor
condition.

All other original ranks remain physically between positions0 andg.
Therefore the target's recomputed exact signed net drop is

    Delta Psi_f=2[F(2m)-F(m+1)]-f(m-1).          (UP26)

For f(r)=bit_length(r)/r this remains Theta(logm). For example, if m>=8
and L=bit_length(m), the positive sum has m-1 terms, each at least
L/(2m), while f(m-1)<=L/(m-1). Hence its net drop is at least

    L[(m-1)/m-1/(m-1)] >= L/2.

A constant multiple of bit_length(2m) bounds it above. This is a
single actual target move after TWO fully paid acquisition moves, not
a free coprime prerequisite. It defeats a constant bound on that target
move's net loss. An earlier draft incorrectly extended this conclusion
to amortization over all THREE moves without bounding the q-pass's
signed contribution. That extension is withdrawn: the q-pass can
INCREASE Psi_f, partly offsetting the target drop. No all-size bound on
the combined two-pass net drop is asserted here. The prefix comparisons
and scans remain exactly B_P+3, and are not discarded in the whole-word
budget.

The verifier now computes all three actual potentials directly and
records q_net_drop, target_net_drop and combined_net_drop. For example
at m=8 and f(r)=bit_length(r)/r, the q-pass drop is approximately
-0.42763772, the target drop is4.11051449, and the combined drop is
3.68287676. These finite numbers verify signed accounting; they do not
prove an asymptotic amortized obstruction. The established asymptotic
claim in UP12 concerns only the target pass after the paid prefix.

Appending full Pratt again sorts every original at O(Nlog^2N) W/C/B.
For identity-padded length N'>=3m+2 the q-pass has W=R=2 and
C=B=N'-q; the g-pass has W=R=1 and C=B=N'-g. The original local keys
and UP26 are unchanged, and the exact prefix closure is the truncation
of the same coprime S. A smaller-conductor or more specified attained
order hypothesis is outside this counterexample's scope.

## UP13. Sourcewise payment fails; completed divisor chains admit a common payer

A pointwise compiled-scan payment already fails in the smooth alphabet.
For N=2^k execute the dyadic word (N/2,...,1) on the OLD closed atom
A_(N/2). Atom fragmentation bounds each stage by N/2 moves; scans are
Nk-N+1. Thus actual original C/TOTAL are Theta(Nk), while EVERY same-core
universally matching sorting replacement has Omega(Nk^2) scans by OLD
RB15. This is not a ratio to the original's worst input: other sources
can be much more expensive. It does not refute an existential common
witness, and no new atom or matching lower is claimed.

There is a positive common-witness bridge under completed divisor
barriers. Let w=(g_1,...,g_p=1) with g_j a proper divisor of g_(j-1).
Let M_j be the true maximum W of its j-th direct pass on the actual
preceding image. Initially this image is all permutations; thereafter
it is exactly Fix(g_(j-1)). Every earlier gap is a multiple of that
smallest gap, and the prefix completely sorts each such residue runner.
OLD completed-barrier fiber independence permits any next image to have
a prefix-maximizing original preimage, by increasing relabeling inside
the unchanged runner rank sets. Induction gives ONE original x* with

    W_w(x*)=sum_j M_j=max_x W_w(x).                (UP27)

At stage j there are no constraints between distinct g_j-runners,
because every earlier gap is a multiple of g_j. Within a runner of
length l the retained order is h=g_(j-1)/g_j, or only vacuous orders
at the first stage. Apply OLD TS2's conditional smooth completion to
this local image: scans are at most64 times its true maximum ordinary
inversions. All runners use restrictions of ONE physical macro, namely
the missing smooth multipliers below the quotient conductor, decreasing.
Their lengths differ by at most one; the only differing quotient
conditions are vacuous distances, which cost zero scans locally.
Thus the physical macro bill is exactly the sum of local scan bills.
The local rank sets are unconstrained, so their inversion maxima sum
to exactly M_j. This yields a matching macro with b_j<=64M_j, exact
direct-pass endpoint, and pointwise no greater moves. Its helpers are
g_j times smooth numbers and preserve the original rough core.

Concatenate these actual macros. On the single original x* of UP27,

    B_compiled=sum_j b_j<=64 W_w(x*)
                          =64 max_x W_w(x).        (UP28)

Hence for this divisor-chain subclass, RB15's fixed-core matching scan
lower DOES transfer to the original's actual worst moves and therefore
comparisons. The payment comes from compatible true stage maxima,
not from replacing compiled W by compiled B. No general C=B+W identity
is used. This is a structural consequence of OLD terminal static
payment and OLD barrier independence, NOT a new asymptotic lower for
nested-divisor words: Report76 and the old barrier notes already supply
strong lower obstructions for that class.

The two missing hypotheses for a general word are explicit. Prefix gaps
crossing target runners introduce XR's compatibility constraints. An
unfinished barrier replaces the unrestricted prefix maximum by UP1's
smaller sorted-output-fiber price. UP28 does not bypass either problem
and does not prove the arbitrary fixed-finite-core actual-cost lower.

## UP14. One acquired order pays a nondivisor macro within factor two

Assume the actual prefix image is Fix(h) on N sites; a real h-pass
supplies such an image. The target g need not divide h, nor h divide g.
Let its possible inversion-pair inventory be

    E_h(g)=sum_(k>=1,kg<N,h does not divide kg)(N-kg).

Pairs at distance divisible by h are already ordered. All other pairs
within a g-runner are between DISTINCT h-runners. List those h-runners
in ANY order, assign each a disjoint consecutive rank interval in that
order, and increase keys within the runner. Make a second ordinary
array with the same runner ordering reversed. Both arrays x+,x- are
genuine Fix(h) inputs. Each eligible g-runner pair is inverted in
exactly ONE of them; no dependence on its internal runner level is lost.
Consequently the exact direct-pass moves obey

    W_g(x+)+W_g(x-)=E_h(g).                       (UP29)

Let M_h(g)=max_(x in Fix(h)) W_g(x). Since all actual inversions are in
the eligible inventory, UP29 proves

    E_h(g)/2<=M_h(g)<=E_h(g).                     (UP30)

This uses TWO concrete alternatives and chooses the more expensive one;
it does not sum costs of incompatible originals as a lower witness.
The preceding h-pass is truly executed on either alternative, with
W_h=0 and C_h=B_h=N-h. Original scan/comparison fees stay paid.

OLD CR2's conditional smooth matching macro has actual scan bill
b_h(g)<=E_h(g), because every executed multiplier is a distinct missing
multiple of g. It preserves every target-runner key set and the exact
g-pass endpoint, stays in g's rough core, and does not increase moves.
Combining it with UP29 gives the positive static bridge

    b_opt(h,g)<=b_h(g)<=E_h(g)
                   <=2W_g(x*)<=2M_h(g),          (UP31)

where x* is one of the two explicit originals. If h divides g, all
quantities are zero and the macro is empty. Thus the minimal genuinely
nondivisor case has no unbounded scan-versus-true-move separation.

One can also pay the first h-pass compilation and the g macro on one
original for the two-request word(h,g). Let M0 be the unrestricted
h-pass maximum. Reverse each h-runner of x* before starting: the first
pass costs exactly M0 and returns precisely x*, with no changed runner
rank sets. The first macro has scan bill at most M0 by CR2, so the
two macros together cost at most M0+2W_g(x*)<=2W_(h,g)(original).
This two-request compatibility is OLD first-pass fiber independence
applied to the new explicit pair-cover bound, not a permission to add
such stage prices across an arbitrary longer word.

## UP15. Two consecutive acquired orders break the moves-only price bridge

The extension of UP31 to TWO orders already fails by an unbounded
factor, even with just two actual prefix passes. Let r>=3 and set

    S=<r,r+1>, g=r^2-r-1, N=g+r=r^2-1.

Execute prefix(r,r+1). The familiar consecutive-generator arithmetic
gives g notin S and every integer greater than g in S. For1<=d<r,

    g-d=(d-1)r+(r-1-d)(r+1) in S.

Thus the target g has r eligible physical pairs (i,g+i),0<=i<r, but
no two can BOTH invert on an array in Fix(S). For i<j, their cross
distances g-(j-i) and g+(j-i) belong to S. The two required forward
cross-orders, together with the two proposed target inversions, form
a strict order cycle. Hence every actual entry in this true image has
W_g<=1.

An explicit ordinary common fixed point attains one move. Among sites
0,...,g assign the smallest ranks to the holes of S, increasing by
physical site; then assign the remaining ranks to members of S in
increasing physical order. Sites greater than g receive the largest
identity ranks. Closure under addition prevents a held edge from going
from an S-site to a hole-site, so the resulting array is S-sorted.
Its pair(0,g) is inverted (in fact by adjacent numerical ranks), and
every other g-pair ends in the larger identity tail. Therefore

    max_(Fix(S)) W_g=1,   E_S(g)=r.               (UP32)

Since2g>=N, the target itself is universally matching and has exactly
r scans/comparisons on EVERY input. Its optimal matching endpoint
macro is just this pass, with b_opt(S,g)=r: no nonvacuous multiple
helper other than g exists, and OLD endpoint rigidity rules out an
active nonmultiple helper. Thus

    b_opt(S,g)/max_(Fix(S))W_g = r -> infinity.   (UP33)

All prefix costs are concrete on the displayed original:
W_prefix=R_prefix=0 and C_prefix=B_prefix=2N-2r-1. The target costs
W=R=1 and C=B=r. Hence this is NOT scan inflation relative to the
original's comparisons: b_opt=C_target exactly, and the paid prefix
is larger still. It refutes only a moves-only macro payment. It does
not refute a bound by B_target+M_target or a whole-word comparison
normal form. The earlier spectral XR example supplies the stronger
comparison separation with many generators; two generators have not
been proved sufficient for that stronger statement here.

This pinpoints the minimal change from UP29: a single acquired order
leaves independent residue-chain rank blocks, whose reversed orders
invert every eligible pair exactly once across the two sources. Two independent acquired
orders can create cross-pair cycles, invalidating that two-source
cover. The family is not asserted to lie in one fixed finite rough-core
alphabet as r grows. No unrestricted complexity conclusion follows.

## UP16. Two consecutive acquired orders admit a constant comparison-price bridge

Let 2<=h<N, S=<h,h+1> with the vacuous tail at N, and 1<=g<N.
The real prefix (h,h+1) has image exactly Fix(S). Write

    M=max_(x in Fix(S)) W_g(x), B=N-g.

Then the OLD CR conditional smooth macro, not just an unspecified
optimizer, has a universally matching exact endpoint refinement with

    b<=2048(B+M).                                (UP34)

Every helper is g times a smooth integer, so it preserves g's rough core.
This is a static price theorem. It does not add different maximizing
entries at different checkpoints or prove a general whole-word lower.
It also does not assert the same bound for arbitrary nonconsecutive
two-generator semigroups, which remain outside this argument.

If g is held, use the empty macro. If g>=N/2, the direct pass is already
matching and b=B. Assume henceforth g<N/2 and g not held. Let c be the
conductor of the truncated quotient {k:kg in S}, with kg>=N vacuous.
Its genus K is at most c-1. OLD CR/TS counting gives

    b<=N P(c)<=16N sqrt(c),                       (UP35)

where P(c) counts smooth integers below c. For c<128, the elementary
rectangle count P(128)<64 gives b<64N<128B, proving UP34 in this case.
No move witness is needed to pay these bounded-conductor scans.

### Early holes in any quotient semigroup

Suppose c>=128 and put L=floor(c/4). Let J be its number of holes in
[1,L], and m be its least positive member. The initial m-1 integers
are holes. Its last hole F=c-1 has nonzero residue modulo m, and every
nonnegative F-jm is a hole; otherwise addition of m would represent F.
If m<=L this supplies at least floor(L/m) early holes. Consequently

    J>=sqrt(L)-1>=sqrt(L)/2>=sqrt(c)/8.           (UP36)

For the first inequality, split at m<=sqrt(L): in that branch use
floor(L/m), and in the other use min(m-1,L). The bound L>=c/8 and
c>=128 justify all displayed roundings. This is a property of the
ACTUAL quotient including its vacuous tail, not an infinite-hole guess.

### Two compatible ordinary sources cover every early physical hole

On the actual sites i=0,...,N-1 define two raw-key arrays

    A_i=i-h(i mod h),
    D_i=i+(h-1)(i mod(h+1)).

Each has distinct keys and is both h-sorted and(h+1)-sorted. Rank each
ONCE to get ordinary permutations with identical comparison traces.
These are the familiar consecutive-order affine constructions in two
complementary orientations; no independent per-distance source is chosen.
Both real prefix passes fix either original and pay their full scans.

For a positive hole t=ah+b, 0<=b<h, the consecutive-semigroup criterion
is a<b. On A, a pair of distance t inverts exactly when its left residue
modulo h is less than h-b, giving density(h-b)/h. Since
t=a(h+1)+(b-a), on D it inverts exactly on the b-a wrapping residues
modulo h+1, giving density(b-a)/(h+1). Thus their density sum is at least

    (h-a)/(h+1).                                 (UP37)

For an early quotient hole k<=L let t=kg. The physical semigroup's last
hole is h(h-1)-1. Since(c-1)g is a physical hole,

    (c-1)g<=h(h-1)-1, g<h^2/127,
    t<=cg/4<h^2/3.

Hence a<h/3 and UP37 is greater than1/2 (c>=128 also forces h>=12).
Moreover c<=ceil(N/g), so cg<N+g<3N/2 and t<3N/8. Over the true finite
start interval of length N-t, each periodic inversion indicator loses
at most its period relative to density times interval length. The SUM
of the two actual distance-t counts is therefore at least

    (N-t)/2-(2h+1)>=5N/16-3h>=N/8              (UP38)

whenever N>=16h. Sum this over the SAME J early hole distances. These
are distinct inversion pairs within g-runners, and a full direct g-pass
has exactly their total runner inversion count as moves. One of the TWO
ordinary sources therefore satisfies

    M>=NJ/16>=N sqrt(c)/128.                     (UP39)

Together with UP35 this gives b<=2048M for N>=16h. It uses one selected
source, not the sum of maxima of different distance witnesses.

### Short physical arrays use a different explicit source

If N<16h and c>=128, then c<=ceil(N/g) implies
g<N/(c-1)<16h/127<h/4. Reverse each consecutive block of h positions,
using increasing disjoint rank intervals between blocks, with the last
short block treated the same way. Every held gap h or h+1 is ordered,
so the real prefix is again inert on this ONE ordinary original.

Within a full block, the first floor(h/(2g)) target multiples each have
at least h/2 inverted pairs. There are at least h/(4g) such multiples,
and at least N/(2h) full blocks. Thus

    M>=Nh/(16g)>N(c-1)/256>=Nc/512.              (UP40)

UP35 now gives b/M<=8192/sqrt(c)<2048. This completes all cases of UP34,
including finite unequal runners and the actual boundary losses.

### Actual comparison interpretation and remaining history boundary

Choose the explicit source giving UP39 or UP40 when c>=128; for small
c the scan bill alone pays. The original prefix(h,h+1) is executed with
W=0 and C=B_prefix=2N-2h-1 on every selected source. Direct target
comparisons obey the exact identity C_g=B+W_g-R_g and hence
max(B,W_g)<=C_g. Therefore the theorem supplies a genuine same-entry
comparison-price bound b<=4096 C_g on an explicitly selected original,
with its entire actual prefix cost separately retained. It never
assumes C_g=B+W_g. The target's refined endpoint and every old constraint
are preserved by the actual macro.

The finite two-order example UP33 remains consistent: its M=1 but
b=B, already paid by the original target comparisons. Unlike the old
many-generator spectral XR separation, consecutive two-generator images
cannot have an unbounded conditional macro scan ratio relative to
B+M. A sequence of such static payments still needs compatible
prefix fibers to become one whole-word payment; UP34 alone does not
provide that temporal compatibility.

## UP17. Arbitrary coprime two-generator images: exact phase averaging removes the boundary loss

Provenance: OLD section466, scratch-root-coprime-apery-actual-atom.md,
already constructs the one-direction two-generator affine phase source
and its exact physical-phase weighted-hole counts. Those mechanisms are
reused here. The complementary-direction sum and its early-hole
comparison-price consequence below are the additional deduction; no
novelty is claimed for the underlying phase-source method.

Let a,b>=2 be coprime, and let S=<a,b> plus the true vacuous tail at
physical length N. The actual prefix(a,b) has image Fix(S). For a
nonheld target g<N define B=N-g, M=max_(Fix(S))W_g. The SAME conditional
smooth macro as in CR satisfies

    b_macro<=1024(B+M).                           (UP41)

Unlike UP16, this does not require consecutive generators or a bounded
ratio a/b. All sources below are ordinary length-N originals, and both
prefix passes are actually executed, fixing those sources and paying
(N-a)_++(N-b)_+ comparisons/scans. Vacuous prefix gaps are allowed.

For the coprime residue j_a(i)=(b^(-1)i mod a), define the integer raw
source X_i=a i-(ab-1)j_a(i). Modulo a its keys are j_a(i), and
X_(i+a)=X_i+a^2. These facts prove distinctness, which is all finite
rank-standardization requires; surjectivity onto all integers is NOT
asserted. It is a-sorted
and b-sorted. The former difference is a^2. For a b-step the j index
increases by one modulo a, giving key difference1 without a wrap and
1+a(ab-1) with a wrap. Exchange a,b to define a second source Y.

Every positive hole t of <a,b> has the unique form

    t=u b-v a, 1<=u<a, 1<=v<b.

For distance t, X has an inversion precisely on the nonwrapping u-shift
of its j index: its raw difference is u-v a^2<0 without wrapping and
a^2(b-v)+u-a>0 with wrapping. Its inversion density is1-u/a. The same
hole is t=(b-v)a-(a-u)b for Y, whose density is v/b. Therefore

    density_X(t)+density_Y(t)=1-t/(ab).           (UP42)

Use ALL physical phase shifts X_(i+s),0<=s<a, and Y_(i+s),0<=s<b.
For EACH phase restrict to the same N real sites and rank-standardize
once. A physical shift does not alter the retained orders. For every
fixed finite distance t<N, averaging over phases gives EXACTLY
(N-t) times the corresponding density, with no periodic endpoint loss.
Average the sum over all selected distances before choosing a phase;
this keeps one common original and does not choose a new phase per t.

If g>=N/2, it is already matching; if the quotient conductor c<128,
the old b_macro<64N<128B bound applies. For c>=128 and g<N/2 use the
J>=sqrt(c)/8 early quotient holes k<=floor(c/4) from UP36. Since the
largest physical hole is ab-a-b,

    (c-1)g<=ab-a-b, g<ab/127, kg<ab/3.

Also cg<N+g<3N/2 gives kg<3N/8. Thus UP42 and the exact phase average
give at least N/4 inversions per early distance when the two phase
averages are added. One source among these a+b finite candidates has

    W_g>=NJ/8>=N sqrt(c)/64.                      (UP43)

Together with b_macro<=16N sqrt(c), this proves UP41, in fact
b_macro<=1024M in the large-conductor case. This finite averaging is
only a deterministic witness-existence argument for a worst-case
static image. It makes no uniform-original-input or random-word claim.

## UP18. Noncoprime generators retain the same constant bridge

Now let a,b be arbitrary positive generators and d=gcd(a,b). A held
target uses an empty macro. The cases g>=N/2 or c<128 are paid as above.

If d divides g, the two prefix gaps and target act independently in
the REAL d-runners. Divide by d, obtaining coprime generators A,B and
target G on each actual runner length. If A or B is1, the target is
already held. Otherwise apply UP41 in each runner. Their lengths differ
by at most one, so the physical conditional smooth macro restricts to
exactly each local macro after omitting locally vacuous helpers; the
quotient missing sets can differ only at that one boundary length.
Its physical scans are the sum of local scans. There are no constraints
between these d-runners, so their target move maxima can be realized
simultaneously by increasing relabeling of independent rank sets.
Summing the local inequalities therefore yields the SAME UP41 globally.

If d does not divide g, put q=d/gcd(d,g)>=2. Construct two ordinary
sources by giving each d-runner a consecutive rank interval, using
opposite runner orders, increasing within runners. Both are fixed by
the actual prefix(a,b). A g-runner pair whose multiplier k is not a
multiple of q lies in different d-runners, and is inverted in exactly
one of the two sources. Let L=floor(c/4). At least L/2 of1,...,L are
not multiples of q, and all their kg<N are missing. Since Lg<3N/8,
the sum of the two target fees is at least NL/4>=Nc/32. Hence

    M>=Nc/64.                                    (UP44)

The macro bound16N sqrt(c) now gives b_macro/M<=1024/sqrt(c)<=1024.
Thus UP41 holds for EVERY two-generator image, including noncoprime
generators, with the original actual prefix fees retained.

This identifies a genuine scope difference from the old multi-generator
spectral XR separation: an unbounded conditional macro scan ratio to
B+M cannot occur after only TWO acquired gap generators. No assertion
is made that three generators suffice for such a separation. Nor may
these static witnesses be summed along a longer word without actual
fiber compatibility. Same-core helpers and exact original endpoints
are preserved, but the unrestricted whole-history optimum remains open.

## UP19. Three near-neighbors and every consecutive interval have the same bridge

The two-generator phase method extends to the structured interval

    S=<h,h+1,...,h+r>,  h>=2, 1<=r<h,

including EXACTLY three consecutive generators when r=2. Let the actual
prefix execute all these generators in increasing order on N real sites,
with vacuous gaps still accounted for. Its image is Fix(S), with the
true vacuous tail understood. For a target1<=g<N define B=N-g and
M=max_(Fix(S))W_g. The conditional smooth matching macro satisfies

    b_macro<=1024(B+M),                           (UP45)

with a constant independent of N,h,r. The endpoint and rough core remain
those of the direct target g-pass. This is a conditional static bridge,
not an improved unrestricted sorting bound or a whole-history charge.

The old interval Apéry formula is w_b=h ceil(b/r)+b,0<=b<h; equivalently
t=ah+b is a hole exactly when b>ra. One direct proof is that a summands
from[h,h+r] can realize every extra offset0,...,ra. Conversely any
representation of t uses at most a summands, so its extra offset is
at least b and at most ra. The exact conductor is

    c_S=h ceil((h-1)/r),   F_S=c_S-1.             (UP46)

This arithmetic is reused, not a new interval-semigroup theorem. The
new witness combination for arbitrary target rays uses TWO raw sources:

    X_i=r i-(h+r-1)(i mod h),
    Y_i=r i+(h-1)(i mod(h+r)).                    (UP47)

Both have distinct keys. X_i modulo h equals i modulo h, and
X_(i+h)-X_i=rh>0. Y_i modulo h+r is -i modulo h+r, and
Y_(i+h+r)-Y_i=r(h+r)>0. These facts prove distinctness without assuming
any coprimality involving r. Rank-standardization on the actual finite
N sites therefore gives ordinary permutations preserving every comparison.

They hold EVERY order h+j,0<=j<=r. For X a nonwrapping shift of residue
j gives difference rh-(h-1)j>=r; a wrap adds h(h+r-1)>0. For Y a wrapped
residue step of size h+j gives difference r+j(h+r-1)>0; a nonwrap is
positive directly. The endpoint j=r is its period step. Thus the real
full prefix fixes every phase of both sources, with W=0 and

    C_prefix=B_prefix=sum_(j=0)^r (N-h-j)_+.      (UP48)

For any hole t=ah+b, b>ra, source X inverts a distance-t pair exactly
on the nonwrapping b-shift of residues modulo h. Its density is1-b/h:
the no-wrap difference is h(ra-b)+b<0, and wrapping adds a large positive
term. For Y write t=a(h+r)+(b-ra). Its remainder v=b-ra lies in1,...,h-1.
The no-wrap difference is positive. On wrapping it becomes

    ra+(h+r-1)b-(h-1)(h+r)<0,

because b<=h-1 and ra<b. Its inversion density is v/(h+r). Therefore

    density_X(t)+density_Y(t)
      =1-b/h+(b-ra)/(h+r)
      =1-r t/[h(h+r)].                            (UP49)

Average all h physical shifts of X and all h+r physical shifts of Y,
each restricted and ranked ONCE at the same N. Just as in UP17, this
is an exact finite phase average of ALL chosen distances on the SAME
original family. There is no periodic-boundary loss and no per-distance
choice of an incompatible maximizing phase.

If g is held use the empty macro; if g>=N/2 use the already matching
direct pass; if quotient conductor c<128 pay b_macro<128B. Otherwise
c>=128 and g<N/2. Its early holes k<=floor(c/4) number at least
J>=sqrt(c)/8 by UP36. Since(c-1)g<=F_S and rF_S<h(h+r), for each such
physical hole t=kg,

    r t/[h(h+r)]
       <=[c/(4(c-1))] rF_S/[h(h+r)]
       <32/127<1/3.                              (UP50)

Also t<3N/8. UP49's exact phase-average sum is therefore at least N/4
per early hole. Selecting ONE ordinary phase from the two families gives
M>=NJ/8>=N sqrt(c)/64. Combining with the old macro upper16N sqrt(c)
proves UP45 with the stated constant1024.

For r=2 the actually executed prefix consists of exactly the three
near-neighbor gaps(h,h+1,h+2). Thus this explicit three-generator family
cannot exhibit the old spectral XR comparison-price divergence. The
same proof covers intervals of growing width with their full acquisition
scan bill retained. It does not cover an arbitrary third generator such
as a+b-1, nor prove that any three-generator semigroup admits a finite
uniformly weighted phase family like UP49. Those cases and cumulative
same-original payments over multiple checkpoints remain open.

## UP20. A noninterval three-generator gluing family

Take coprime p,q>=2 and an odd r in T=<p,q>. Consider the actually
acquired image of the prefix(2p,2q,r), whose infinite semigroup is

    S=<2p,2q,r>=2T union (r+2T).                  (UP51)

The equality uses r in T: two copies of the odd generator can be
absorbed into2T. Thus an even2u is in S exactly when u is in T; an
odd t is in S exactly when t>=r and(t-r)/2 is in T. If
c_T=(p-1)(q-1), its exact conductor is

    c_S=2c_T+r-1.                                (UP52)

The last hole r+2(c_T-1) is odd and exceeds the last even hole.
For every actual finite N and target1<=g<N, put B=N-g and
M=max_(Fix(S))W_g. The usual same-core conditional smooth macro obeys

    b_macro<=4096(B+M).                           (UP53)

This is a growing noninterval three-generator family. For example choose
u>=2,k>=2 and

    a=2u, b=2uk+1, c=a+b+1=2[u(k+1)+1].

Set p=u, q=u(k+1)+1, r=b. Then gcd(p,q)=1 and
r=q+(k-1)p belongs to T. The three given generators are precisely
2p,r,2q. The third c is genuinely missing from<a,b>: it is not a
multiple of2u, subtracting one b leaves2u+1, and2b>c for k>=2.
Thus this supplies an explicit nonredundant a+b+1 subfamily outside
the already proved consecutive intervals. The prefix can be executed
as(a,b,c); its common fixed-point image is independent of that order.

### A real gluing lift preserves all three acquired orders

Let r=2ell+1. For ANY strictly T-sorted integer raw source Z_j on the
integer line, define

    X_(2j)=2Z_j,
    X_(2j+1)=2Z_(j-ell)+1.                       (UP54)

The source has distinct keys: each parity is injective and the two
parities have different numeric parity. Gaps2p,2q inherit the actual
T-orders. A gap r from an even site compares2Z_j with2Z_j+1; from an
odd site it compares2Z_(j-ell)+1 with2Z_(j+ell+1). Since r is in T,
the latter difference is at least1. Thus the third order is genuinely
held, without an unpaid repair or ignored cross-parity constraint.
Every finite restriction, physical shift and once-only rank standardization
is a legitimate ordinary source fixed by the entire actual prefix.

For an even physical distance2v, both parities see exactly the original
Z comparison at distance v. For an odd distance t>=r, put v=(t-r)/2.
Its even-start comparisons see Z at distance v; any such Z inversion
remains a strict X inversion despite the added1. The odd-start
comparisons can only add further inversions. Averaging physical parity
and all underlying Z phases therefore retains at least half of the
Z inversion density at v. All these are comparisons on one actual
lifted source family, not on independently reassigned parity rank sets.

### The large-r branch: low odd distances are paid directly

Write c for the target quotient conductor. Held targets, g>=N/2 and
c<128 are handled by the same empty/matching/bounded-conductor cases
as before. Assume c>=128, g<N/2, and L=floor(c/4).

If g is odd and r>=cg/8, then every positive odd k<=c/16 gives
kg<r, hence a missing distance. There are at least c/64 such k.
Use the special Z_j=j in UP54. For every odd t<r its even-start
comparisons invert; thus phase parity averaging gives density1/2.
Since kg<cg/16<3N/32, these distances collectively give one ordinary
phase with W_g>=Nc/256. In particular b_macro<=16N sqrt(c) is paid
by4096M in this branch. All corresponding prefix passes are executed
and inert on the chosen original, while their scans remain real.

### Remaining branches: the two Apéry sources of T survive the lift

If g is even, every missing multiple kg corresponds to the T-hole
kg/2; the last quotient hole gives(c-1)g/2<=c_T-1<pq.
Every early v=kg/2 is then less than pq/3. Lift the TWO complementary
T-sources of UP17. Their density sum at v is1-v/(pq)>2/3, and even
distances lose no parity factor.

If g is odd and r<cg/8, UP52 and the last quotient hole imply

    (c-1)g<=2c_T+r-2,
    cg< (16/5)pq                                (UP55)

because7c/8-1>=5c/8 for c>=128. For an early missing distance t=kg,
if t is even use v=t/2; if t is odd and t>=r use v=(t-r)/2.
Each v is a positive T-hole and v<cg/8<2pq/5. The two lifted source
families have combined physical inversion density at least1/4 there
(the odd branch includes its factor1/2). For odd t<r use instead
Z_j=j, with its exact density1/2. Thus these THREE source types together
give a density sum at least1/4 on EVERY early quotient hole.

Average each source type over ALL of its physical phases (period2p,
2q, and2). The finite distance count is exact, with N-t>5N/8.
UP36 supplies J>=sqrt(c)/8 early holes. Sum over all distances before
selecting ONE phase from ONE of the three types. The maximum is at
least one third of the sum of the three averages, giving safely

    M>=NJ/24>=N sqrt(c)/192.                     (UP56)

Together with16N sqrt(c), this gives b_macro<=3072M, within UP53.
The even-g branch is stronger and can use the same conservative constant.
All finite and small-conductor cases are covered without growing a
source family separately for every distance.

The original prefix bill on every selected source is exactly
W_prefix=0 and C_prefix=B_prefix=(N-2p)_++(N-2q)_++(N-r)_+.
The target and the complete macro use the same real entry and endpoint.
No actual original comparison is replaced by B+W; C>=max(B,W) is enough
for a same-entry comparison payment. UP53 closes this particular
noninterval three-generator price separation, not all three-generator
images, a+b-1 families, or multi-checkpoint whole-word compatibility.

## UP21. Iterated gluing: a finite source family with an explicit radix price

The actual source lift extends beyond parity. Let T be a numerical
semigroup, d>=2, r in T, gcd(d,r)=1, and S=dT+r N_0. Every integer t
has a unique canonical expression

    t=dv+ur, 0<=u<d, v an integer,
    t in S iff v in T.                           (UP57)

For the nontrivial direction, reduce the coefficient of r modulo d;
the removed multiple of dr contributes a nonnegative multiple of r
to v, which stays in T. Negative v is therefore a genuine obstruction.

For ANY injective integer source Z strictly ordered at every member
of T, define the generalized real-site lift by

    i=dj+sr, 0<=s<d:   L_(d,r)Z(i)=d Z(j)+s.     (UP58)

This is a value at every integer physical site, since r is invertible
modulo d. It has distinct keys: differing s have distinct numeric
residues modulo d; within a residue, injectivity of Z applies. Gaps
dt inherit the old T-orders. A step r increases s by1 until it wraps;
at the wrap it compares d Z(j)+d-1 with d Z(j+r), which is larger
because r is in T. Thus every finite physical restriction is genuinely
S-sorted after one rank-standardization, with NO source repair.

Suppose Z has an inversion-period P, meaning Z(j+P)=Z(j)+K for a fixed
positive integer K. The lift has period dP for every inversion indicator.
For a target distance t=dv+ur, the d-u nonwrapping start residues compare
Z(j) and Z(j+v). If v>0, each strict Z inversion remains a strict lifted
inversion, since its scaled decrease is at least d and u<d. Averaging
ALL dP physical phases uniformly therefore gives the density lower

    rho_lift(t)>=(d-u)/d * rho_Z(v)>=rho_Z(v)/d.  (UP59)

The canonical coordinate map over those phases runs through every
(s,j mod P) exactly once. This proves the density statement even when
the residues' physical order is not s=0,1,...,d-1. If v<0, choose
Z(j)=j; the nonwrapping raw difference dv+u is negative, so the lifted
identity has density at least1/d. Cases v=0 are held and need no witness.

### A tower and its one-common-input payment

Start with T_0=N_0 and a fixed list of actual gluings

    T_j=d_j T_(j-1)+r_j N_0,  j=1,...,L,
    d_j>=2, r_j in T_(j-1), gcd(d_j,r_j)=1.

Its executed finite generator list is obtained from G_0={1} by
G_j=d_j G_(j-1) union{r_j}; it has at most L+1 generators. Let

    D=product_(j=1)^L d_j,
    Q_j=product_(i=j)^L d_i,
    A=sum_(j=1)^L Q_j<2D.                        (UP60)

Construct L source types. Type j starts with Z(i)=i immediately before
layer j, then applies the TRUE lift UP58 at layers j,...,L. Identity
is T_(j-1)-sorted, so each type is a valid T_L-sorted raw source. Its
inversion period is Q_j. It is immaterial that these are different
originals: their whole-target fees are averaged once, and a single
maximizing original is selected only after that common sum is formed.

For any positive hole t of T_L, repeatedly take UP57 down the tower.
If all canonical quotients were nonnegative members at the bottom,
t would be held. Therefore at some layer j its first negative
quotient occurs. Type j starts with the lifted identity at precisely
that layer and gives density>=1/d_j. All outer layers have positive
hole quotients, so UP59 preserves a fraction at least1/d_i at each.
Hence type j has rho_j(t)>=1/Q_j, and simultaneously for EVERY hole

    sum_j Q_j rho_j(t)>=1.                       (UP61)

No separate phase is selected for separate holes. At actual length N
and target g, sum the exact finite phase counts over all missing
multiples kg<N. With the OLD CR inventory

    E_S(g)=sum_(k>=1,kg<N,kg notin S)(N-kg),

UP61 gives

    E_S(g)<=sum_j Q_j average_phase W_g(x_(j,phase))
           <=A max_(x in Fix(S)) W_g(x).         (UP62)

Every x_(j,phase) is obtained by restricting that one physical phase
to the SAME N real sites and ranking once. Choose the largest actual
fee among this finite set. Since CR's real conditional matching macro
has b_macro<=E_S(g), the result is the stronger moves-only static bridge

    b_macro<=A W_g(x*)<=A M, A<2D.               (UP63)

The actual generator prefix G_L can be executed in any fixed order.
On the selected original it has W=0 and exact C=B=sum_(h in G_L)(N-h)_+.
All those costs remain paid. Helpers preserve the target's rough core
and exact endpoint. If no target hole remains, the macro is empty.
Fixed depth and fixed radices give an absolute constant independent
of the potentially huge connectors r_j. The recursion for this
particular certificate is A_j=d_j(A_(j-1)+1), A_0=0.

### Depth loss is real for a MOVES-only price, but not a comparison separation

For binary radices d_j=2, take r_1=3 and
r_j=2^(2j-2)+1 for j>=2. Each new r_j exceeds the preceding conductor
and is odd, hence satisfies all actual gluing hypotheses. The final
semigroup has multiplicity D=2^L and Frobenius number

    F=D^2/2-1, L>=2.                             (UP64)

It is symmetric: for a one-layer Frobenius F_new=dF_old+(d-1)r,
the canonical representation of F_new-t is
d(F_old-v)+(d-1-u)r. Induction from N_0 with F_0=-1 shows exactly one
of t,F_new-t belongs to the semigroup, with negative integers excluded.
This elementary symmetry calculation and the Frobenius formula are
standard numerical-semigroup arithmetic, reused here for actual fees.

Set the real array length N=F+D and target g=F. For1<=s<D, s is a
hole by multiplicity, so symmetry gives F-s held; also F+s is held.
Exactly as in UP15, any two target inversions would contradict those
two cross-orders. The hole-before-member rank assignment on[0,F],
followed by larger identity keys, is a genuine fixed point of the
entire executed generator prefix and attains one target move. Therefore

    M=1, b_opt=B_g=D, A=2D-2.                    (UP65)

The target itself is universally matching since2F>=N, and endpoint
rigidity forces its D scans. Thus the radix/depth factor in UP63 is
necessary up to2 for a uniform MOVES-only macro payment on this family;
it is not merely loose phase counting. The generator prefix has L+1
real requests, all with zero moves on this witness but full C/B paid.
For comparisons, however, C_target=B_target=D already pays the macro.
UP65 is NOT a comparison-price divergence and does not extend the
many-generator spectral XR counterexample to bounded generator count.

This supplies a generic iterated structural bridge and its precise
limitation. It covers only gluings satisfying r_j in T_(j-1), not
arbitrary fixed-k generators. With growing depth/radices it loses a
growing moves factor; whether the weaker B+M comparison price admits
better depth dependence remains unresolved. No cumulative whole-word
lower is inferred from adding static witnesses at different times.

## UP22. The target arithmetic can remove entire gluing layers from the price

UP63 uniformly covers ALL holes, which needlessly charges layers that
the particular target's multiples never cross. For a fixed target g,
track a positive integer lattice a, initially a=g at the outermost
layer, containing every currently relevant canonical distance.
At a layer(d,r) and for t=dv+ur,0<=u<d, distinguish:

* If d divides a, every relevant t has u=0 and v=t/d>0. No new
  negative-quotient hole can originate at this layer, and the real lift
  preserves the underlying inversion density EXACTLY. Replace the
  inner lattice by a/d and omit this layer's identity-reset source.
* Otherwise let e=gcd(d,a)<d. Invertibility of r modulo d forces u
  to be a multiple of e; hence d-u>=e. The retained density fraction
  in UP59 improves from1/d to e/d. Also v is always a multiple of
  gcd(a,r), since this gcd is coprime to d and divides t-ur. Use that
  inner lattice and retain the identity-reset source if v<0.

These lattice updates are read from OUTSIDE to INSIDE and use only the
fixed tower and target, never the current input. They can overapproximate
the inner argument set; coverage of this larger set is safe. Compute
the source weights from inside out, starting A_0(g)=0. A divisible
layer leaves the weight total unchanged; a crossing layer multiplies
all inner weights by d/e and adds its reset source with weight d/e:

    A_new=A_inner                       (divisible layer),
    A_new=(d/e)(A_inner+1)               (crossing layer). (UP66)

Every retained source is still lifted through ALL outer layers,
including divisible ones. Omitting a reset source does not omit any
actual order or prefix pass. The weighted-density proof of UP61 now
gives, for all missing multiples of this ONE target simultaneously,

    b_macro<=E_S(g)<=A(g) W_g(x*)<=A(g) M,
    0<A(g)<=A when g is not held.                 (UP67)

The witness x* is selected after summing the full finite target fee
over the complete phase family, at the original physical length N.
All generator-prefix scans and comparisons remain executed and paid.
For binary towers, every trailing factor2 of the target bypasses an
outer layer until the first odd quotient; a generic product-of-radices
charge does not capture this exact improvement.

### Combining the move payer with the original scan bill

Let c be the same actual target quotient conductor, and P(c) the number
of smooth multipliers below c. The SAME macro also satisfies
b_macro<=P(c)B, since every helper is at least g and there are at most
P(c) helpers. The two bounds refer to the SAME selected original from
UP67; B is deterministic. Adding b_macro/A(g)<=W_g(x*) and
b_macro/P(c)<=B yields

    b_macro <= [A(g)P(c)/(A(g)+P(c))] [B+W_g(x*)]. (UP68)

For held targets the macro is empty, so no division by zero is needed.
Thus the comparison-price coefficient is at most min(A(g),P(c)), with
the displayed harmonic combination somewhat sharper. In particular a
large radix product alone does not imply an expensive comparison price:
bounded quotient conductor is already paid by B. UP65's depth witness
falls in precisely that regime.

UP68 does NOT prove a universal constant or polynomial-depth coefficient.
For an odd target in a binary tower, every layer may still cross, and
the quotient conductor can grow too. The remaining genuinely difficult
case has both A(g) and c unbounded; merely observing a low single-hole
density at a fraction of the GLOBAL Frobenius number is insufficient.
What matters is the whole sequence of missing TARGET multiples and its
actual quotient conductor. No finite ratio experiment is promoted to
a uniform theorem here.

### The old spectral counterexample is not automatically a gluing counterexample

The OLD XR prefix uses complementary generator pairs with one common
sum C, with all generators in an open interval(m,2m). Assume at least
two distinct pairs, and discard duplicate generators. Every remaining
generator is minimal: a sum of two positive generators exceeds2m.
Remove any one generator z. The remaining set still contains a full
complementary pair, so its gcd divides C. It also contains C-z, so
that gcd divides z as well. Consequently

    gcd(all generators except z)=gcd(all generators). (UP69)

After dividing by the common gcd, deleting ANY one minimal generator
leaves gcd1. This numerical semigroup cannot have a nontrivial final
gluing representation dT+r N_0 of UP57 with d>=2: r is necessarily an
essential minimal generator, and every OTHER minimal generator is a
multiple of d. That would contradict UP69. This is an arithmetic
distinction between the two classes, independent of the spectral
constants or source estimates in XR.

Thus XR does not presently disprove a constant comparison-price bridge
for all valid gluing towers. Conversely UP68 does not establish such
a constant. Keeping the actual acquired generators is essential; one
cannot invoke the gluing theorem for a different semigroup obtained by
silently adding, deleting or repairing prefix constraints.

## UP23. Binary gluing towers have a polynomial-depth comparison-price bridge

The exponential moves-only price of UP63 is unnecessary when the
original target scan bill is retained. Consider ANY valid binary tower
T_j=2T_(j-1)+r_j N_0 from T_0=N_0, with all r_j odd and in the actual
preceding semigroup. It has depth L; connectors need not follow the
special UP65 family. At length N and target1<=g<N let

    B=N-g, M=max_(Fix(T_L))W_g.

Then the same conditional smooth macro satisfies

    b_macro<=128(L+1)^2(B+M).                    (UP70)

More precisely, for a nonheld target put v=v_2(g)<L and ell=L-v.
The constant in UP70 can be replaced by128(ell+1)^2. This is a
static comparison-price theorem uniform in ALL connector magnitudes,
N and target gaps; it is not a depth-independent bound or a whole-word
source-compatibility theorem.

### Evolving target quotient and one selected reset layer

The last v binary layers see only even target multiples. Their
canonical residues are zero, so membership of kg in T_L equals
membership of k g0 in T_ell, where g0=g/2^v is odd. This equality
concerns the actual finite quotient too, with kg>=N made vacuous.
If v>=L then g is a multiple of2^L and is held, explaining the
nonheld restriction. No actual prefix layer is deleted from execution.

Let c be that finite target quotient conductor. Held targets use the
empty macro, and g>=N/2 is already matching. Assume g<N/2 and c>=2.
The Frobenius number of the inner tower is

    F_ell=sum_(j=1)^ell 2^(ell-j)r_j-2^ell.

Since(c-1)g0 is an inner semigroup hole, put

    U=(c-1)/2^ell,
    R=max_(j<=ell) r_j/g0 > U.                   (UP71)

The last inequality follows from F_ell/g0<R(2^ell-1)<R2^ell. Choose
ONE index j attaining R. Use UP21's type-j source, starting from
identity at layer j and lifted through ALL remaining layers to T_L.

For each positive odd integer k<U/2, select the original physical
target-multiple distance

    t=2^(ell-j) k g.                              (UP72)

At every layer outside j this distance has canonical residue zero;
after division it becomes the odd distance k g0<r_j at layer j.
The identity-reset binary source has EXACT inversion density1/2 on
such an odd distance. Hence the final fully lifted source also has
density1/2 there, without a factor per outer layer. All these distances
are holes of the actual final semigroup and multiples of the original g.

They fit safely inside the SAME finite array:

    t<[(c-1)/2^(j+1)]g<N/4,

because the last quotient hole satisfies(c-1)g<N. For U>=4 there
are at least U/8 positive odd k<U/2. Average all physical phases of
this ONE source type, restrict to N sites and rank once. Each selected
distance contributes exactly(N-t)/2>N/4 on average. Thus some ONE
ordinary original fixed by the whole executed generator prefix has

    W_g>=NU/32,     M>=NU/32.                    (UP73)

This counts a whole arithmetic subfamily of target multiples, not one
low-density global-Frobenius hole. The index j is chosen from the fixed
tower and target before selecting a source phase, never separately for
different distances. All retained orders and prefix fees are unchanged.

### Combining that genuine move bill with scans

The same macro has b_macro<=N P(c)<=N(1+log_2 c)^2. If U<4 then
c<5*2^ell, so1+log_2 c<ell+4; since B>N/2,

    b_macro/(B+M)<=2(ell+4)^2<=13(ell+1)^2.

If U>=4, UP73 and B>N/2 give

    b_macro/(B+M)
      <=32(1+log_2 c)^2/(16+U).

Using c<=2^ell(U+1), put H=ell+1 and
1+log_2 c<=H+log_2(U+1). The elementary inequality
log_2(U+1)<=2sqrt(U) holds for U>=4 (equality is not needed; its
derivative comparison gives a nonnegative increasing difference).
Thus the preceding ratio is at most

    64H^2/(16+U)+64log_2^2(U+1)/(16+U)
       <=4H^2+256<=68H^2,

since H>=2. The stated128H^2 constant leaves rounding slack and covers
all cases. If a generator or helper is vacuous its real scan count is
zero; the construction never adds artificial array sites.

All actual prefix passes remain paid: on the selected ordinary source
W_prefix=0 and C_prefix=B_prefix=sum_(h in G_L)(N-h)_+. The target and
compiled macro share that real entry, have identical endpoint, and
macro moves do not exceed direct target moves. No claim C=B+W is used.
The sourcewise comparison form follows from C_target>=max(B,W_target).

UP70 removes the exponential depth dependence for the B+M comparison
price throughout the binary-tower class. It is consistent with UP65,
whose moves-only ratio is exponential but whose target scans pay it.
A depth-independent coefficient, nonbinary radices without dependence
on their size, arbitrary generator sets, and compatible payments at
many actual checkpoints remain unresolved.

## UP24. Fixed prime radix and a genuinely acquired fixed base

Let T_0 be ANY fixed numerical semigroup with Frobenius number F_0
(F_0=-1 for N_0). Let p be prime and take L actual legal gluings

    T_j=p T_(j-1)+r_j N_0,
    r_j in T_(j-1), gcd(p,r_j)=1.

The executed prefix is the resulting scaled base-generator list plus
all actual connector generators, in any fixed order. No assertion
about the cost of acquiring it on every original input is assumed.
For length N and target1<=g<N set B=N-g and
M=max_(Fix(T_L))W_g. For a nonheld target put

    v=min(v_p(g),L), ell=L-v, g0=g/p^v,
    Fplus=max(0,F_0),
    H=ell ceil(log_2 p)+ceil(log_2(Fplus+2))+5.

Then the same conditional smooth macro obeys

    b_macro<=512 p H^2 (B+M).                    (UP74)

For fixed p and fixed base this is O((ell+1)^2), uniformly over N,g
and all connector magnitudes. It includes the ternary case p=3.
Held targets use an empty macro; g>=N/2 uses the direct matching pass.
The only remaining case is nonheld g<N/2, with actual target quotient
conductor c>=2 and U=(c-1)/p^ell.

Each of the outer v layers has zero canonical residue on every target
multiple. Membership reduces to that of k g0 in the actual T_ell,
including the original physical vacuity cutoff kg>=N. If ell=0,
(c-1)g0<=F_0, so c<=Fplus+1. This is paid by the ORIGINAL target scans:
b_macro<=P(c)B. A base-fixed target is not declared automatically held;
this is the distinction from the N_0 base in UP23.

For ell>0, primality guarantees gcd(g0,p)=1. The exact Frobenius
recurrence gives

    F_ell=p^ell F_0+(p-1)sum_(j=1)^ell p^(ell-j)r_j.

If U>=max(8,2Fplus), choose a layer maximizing R=r_j/g0. The last
quotient hole implies

    U<=F_0/g0+(1-p^(-ell))R,
    R>U-Fplus>=U/2.                              (UP75)

Start from the identity integer source just before that layer and
apply ALL genuine lifts UP58 through layer L. Identity is sorted at
every base and earlier order, so no unavailable base witness or free
repair is required. For every positive k<U/4 not divisible by p,
kg0<r_j. Its canonical u=(kg0)r_j^(-1) mod p is in1,...,p-1, and
the identity-reset source has inversion density at least1/p. Select
the physical target-multiple distance

    t=p^(ell-j)kg <(c-1)g/(4p^j)<N/8.           (UP76)

All layers outside j see zero residue and preserve this density
without additional loss. There are at least U/16 such k for U>=8:
the integers strictly below U/4 number at least U/8, and at least
half of1,...,n are not divisible by p. Average all physical phases
of this ONE reset-source type and select one ordinary length-N
original after summing all selected distances. Therefore

    M>=NU/(32p).                                 (UP77)

The same original is fixed by the FULL executed generator prefix;
its true prefix W is zero and C=B_prefix=sum_(h in G_L)(N-h)_+.

For the complementary case U<max(8,2Fplus), one has
U+1<9(Fplus+2), hence1+log_2 c<=H and
b_macro/(B+M)<=2H^2. For U>=max(8,2Fplus), combine UP77 with B>N/2:

    b_macro/(B+M)<=32p(1+log_2 c)^2/(16p+U).

Use1+log_2 c<=H+log_2(U+1) and
log_2(U+1)<=2sqrt(U). The right side is at most
8pH^2+256p<=512pH^2. This proves UP74, including all finite length
and vacuous-generator cases. The bound is deliberately conservative.
The actual comparison form follows using C_target>=max(B,W_target);
no missing runner-root correction is discarded.

### The companion tower's genuine base is C8

Root's separately proved MD6 in
scratch-root-oct28-companion-mandatory-doubles.md gives
C_k=3C_(k-1)+(4^k-3^k)N_0 as a LEGAL gluing exactly for k>=9.
UP74 therefore applies from the real numerical base

    C8=<5103,8991,14175,21087,30303,42591,58975>.

The independent exact Apéry calculation below certifies
F(C8)=410402 and conductor410403. Its base term has
ceil(log_2(Fplus+2))=19. Thus at companion level k>=8, with
L=k-8 and any nonheld target g,

    ell=max(0,k-8-v_3(g)),
    b_macro<=1536(2ell+24)^2(B+M).               (UP78)

For g=3^k all late layers divide out, so ell=0 and the static
coefficient is independent of k. The residual base target is3^8;
whether that particular base ray admits a sharper seed-specific price
is a separate existing arithmetic question. UP78 pays NO acquisition
cost of C8 or C_k for free. It compares a direct target with its
endpoint-preserving matching macro AFTER the genuine acquired image.
In particular it does not improve the known acquisition scan bracket.

For several actual checkpoints, each application may select a different
prefix-fixed original. These static lower witnesses cannot be added.
A valid consequence, if b_j<=K_j(B_j+M_j), is only
max_j b_j/(2K_j)<=max_x C_whole(x), since each whole-word worst
comparison cost includes its actual target cost and B_j+M_j is at
most twice that target's worst comparisons. Any sum over checkpoints still needs UP27-type fiber
compatibility or another common-source construction. None is proved
by the prime-radix extension alone.

## UP25. A legal tower does not make stage maxima compatible

UP74 concerns one actual conditional target. The missing temporal
compatibility can already fail after the depth2 binary tower

    T_1=<2,3>, T_2=2T_1+5N_0=<4,6,5>.

The first three requests(4,6,5) genuinely acquire this image. Consider
the ordinary complete word w=(4,6,5,1) at N=8. Exact enumeration of
ALL40320 ordinary originals gives the true conditional stage move
maxima(4,2,2,13), but

    sum_j M_j=21, max_x W_w(x)=19.               (UP79)

This finite assertion is a complete computational certificate, not
an inferred asymptotic formula. There are1181 actual outputs y of
P=(4,6,5). The verifier stores EVERY output's full fiber size, maximal
prefix W/C, and attaining original. For every output with Inv(y)=13,
the maximum prefix move price in THAT fiber is6. Conversely a fiber
with prefix move maximum8 has Inv(y)<=11. These are precise paid
prefix/output incompatibilities, not a lack of a guessed phase source.
The ordinary comparison stage maxima here DO add: their sum and the
whole maximum are both26. UP79 must not be misreported as a comparison
counterexample.

A slightly longer actual word supplies the comparison failure too:

    v=(4,6,5,3,1), N=8.

Full exact enumeration independently yields

    stage maximum W=(4,2,2,3,7), sum18, whole max15;
    stage maximum C=(4,2,3,7,13), sum29, whole max28. (UP80)

Every C is the literal complete-insertion key comparison count with
its actual runner-root termination; no C=B+W substitution occurs.
The saved complete joint(W,C) histogram and explicit maximizing
originals certify these finite maxima. The extra gap3 is a real
acquisition after the legal tower; it cannot be considered a fresh
independent entry. Thus even legal tower acquisition followed by
simple targets does not license exact addition of conditional costs.

### The finite conflict has an exact growing ordinary embedding

For each d>=1, take N=8d and scale v to

    V_d=(4d,6d,5d,3d,d).

Its d actual residue runners are independent copies of the length8
word, with no free padding or uncounted work. Therefore

    max_x W_(V_d)(x)=15d, sum stage W maxima=18d,
    max_x C_(V_d)(x)=28d, sum stage C maxima=29d. (UP81)

Every d-sorted output y has a prefix-comparison-maximizing original
preimage: keep its true rank set in each d-runner, and use the verified
length8 C-attainer as that runner's relative original permutation.
It follows for ANY fixed suffix Q that

    max_x C_(V_d Q)(x)
       =28d+max_(y in Fix(d)) C_Q(y).             (UP82)

The same holds separately for moves, with15d. These are OLD completed
barrier fiber independence applied at the END of V_d, where its
premise is genuinely satisfied. They do not make its earlier stages
independent. Thus the spurious stagewise comparison total would remain
too large by exactly d even after adding the SAME suffix maximum.
For w's analogous scaling, the move gap is exactly2d.

This grows the absolute incompatibility but gives only a constant
ratio,29/28 for comparisons. It neither disproves a constant-factor
common payer nor turns into the spectral XR price divergence. It
does show what any multi-checkpoint use of UP74 must additionally
control: the paid fiber price at the desired next endpoint. Keeping
only the actual held semigroup and a separate maximum fee loses this
information, even for a valid small gluing tower. A compatible
inverse-source construction or a bounded cumulative fiber loss is
still required for a whole-history theorem.

## UP26. Bounded reset epochs admit an actual whole-word common payer

There is a structural class where the UP25 incompatibility can be
contained without multiplying losses across all checkpoints. Choose
completed divisor barriers

    h_0>=N, h_s=1, h_j divides h_(j-1),

and fixed epochs Q_j whose gaps are ALL multiples of h_j and which
end with a complete h_j-pass. Initially the h_0 condition is vacuous;
every later epoch really begins at the preceding completed barrier.
Earlier gaps are also multiples of h_(j-1), so the actual image at
that boundary is exactly Fix(h_(j-1)). The number of epochs is arbitrary.

For either moves or actual comparisons, define M_j as the whole Q_j
maximum over that true entering image. Every prescribed output
y in Fix(h_j) has an entering preimage in Fix(h_(j-1)) attaining M_j.
To prove this, work inside each real h_j-runner. Its entry restriction
is precisely h_(j-1)/h_j-sortedness, and Q_j/h_j sorts its unchanged
key set completely. Choose a maximizing relative entry permutation
subject to that stride order, then relabel it increasingly with y's
actual runner keys. Relative comparisons and ALL runner-root endings
are preserved. Different h_j-runners are independent. This proves the
constant maximal fiber price at THIS completed endpoint, even though
intermediate checkpoint fibers can have the losses in UP25.

Backward induction from the final sorted array therefore constructs
ONE ordinary original x* on which every epoch attains its whole
maximum. Consequently

    max_x Cost_(Q_1...Q_s)(x)=sum_j M_j           (UP83)

for moves or comparisons separately. It does not assert that the same
input simultaneously maximizes both objectives. This is an application
of OLD completed-barrier rank relabeling with the constrained local
entry retained, not a new general image-independence theorem.

If each epoch has at most R actual requests, the sum of all conditional
STAGE comparison maxima is at most R times the full comparison maximum:
each individual stage can be reached from some legitimate epoch entry,
so its maximum is at most that epoch's M_j. Summing inside epochs and
then using UP83 gives

    sum_i max_(actual prefix image) C_(g_i)
       <=R max_x C_whole(x).                     (UP84)

R bounds the distance between genuine resets, not the total word
length. The number of epochs can grow without worsening this factor.
Thus bounded internal fiber losses do not multiply merely because
there are many completed divisor resets. Arbitrary nonreset histories
are outside this argument.

### Two-request reset epochs pay their whole matching compilation

A stronger, useful special case needs no independently assumed
per-stage comparison bridge. Let

    Q_j=(a_j,h_j), a_j a positive multiple of h_j,

allowing vacuous or already held requests. The two physical requests
need not form a divisor chain with h_(j-1); for example an epoch
(6d,2d) can follow a real4d barrier. Let U_j,V_j be the true first
and second stage move maxima on their respective actual images.

At the first request the image is Fix(h_(j-1)). UP31 applies even
when a_j does not divide h_(j-1), giving a same-core matching macro
with b_first<=2U_j. At the terminal h_j request, ALL prefix gaps
are multiples of h_j. Inside each actual h_j-runner its full retained
semigroup is the one generated by h_(j-1)/h_j and a_j/h_j, with the
correct vacuous tail. OLD TS2 gives a matching completion costing at
most64 times that runner's true inversion maximum. Different runners
have independent rank sets, so those maxima sum to EXACTLY V_j.
The physical macro restricts to these local macros; unequal lengths
differ only by vacuous distances. Hence b_last<=64V_j.

Both U_j and V_j are at most the WHOLE epoch's maximum M_j: for the
second, a maximizing current entry is itself a valid epoch original
fixed by a_j; no free installation or unattainable stage state occurs.
Therefore

    b_compiled(Q_j)<=2U_j+64V_j<=66M_j.

Use the ONE x* supplied by UP83 for moves. Concatenating the actual
macros preserves EVERY original pass endpoint and the exact held
closures, uses only same-core helpers, and has pointwise no greater
moves. Its ENTIRE real scan bill satisfies

    B_compiled<=66 sum_j M_j
               =66 W_whole(x*)=66 max_x W_whole(x). (UP85)

This is a genuine whole-history payment independent of the number of
epochs, not a sum of incompatible stage witnesses. Original prefix,
terminal, comparisons and scan bills all remain ordinary executed
costs. The constant is not claimed sharp.

If the original word lies in a fixed finite rough-core alphabet, its
compiled word stays there, so OLD RB15 can legitimately transfer its
matching scan lower through UP85 to this class's actual worst moves
and comparisons. This is a structural compiler/payment consequence;
it is not claimed as a new asymptotic lower beyond older completed-
barrier results. It extends the pure divisor-chain bridge UP28 to
nondivisor excursions between resets.

General tower acquisition, including arbitrary companion prefixes,
need not reach these completed barriers with at most two requests.
Neither UP84 nor UP85 asserts that inserting such resets is free,
preserves the original word, or retains its optimal cost. The remaining
unrestricted task is to control long unfinished epochs or prove a
different compatibility principle without forcing costly resets.

## UP27. An arbitrary acquired image has a logarithmic-square width price

This extends the OLD TS chain-extension argument to the SUBSET of
incomparable pairs lying in target g-runners. It does not replace their
joint compatibility by independent runner maxima. Let H be the actual
nonvacuous prefix gaps, S their truncated additive closure, and g<N a
nonheld target. If H is empty, reversing each g-runner attains every
target inversion pair and CR's macro scans are at most that direct
move maximum. Otherwise put

    h=min H, d=gcd(g, all members of H), mu=h/d.

The gcd uses ALL actual retained generators, not just gcd(h,g): another
generator can otherwise impose constraints between the proposed classes.
Both old orders and target g genuinely preserve the real d-runners.
Inside each such runner, the h/d=mu residue classes are ordered chains.

For each color s in0,...,mu-1, and separately in each actual d-runner,
take the OLD chain-extension construction: add relations putting every
point incomparable with a point of chain s before that chain point.
The added relations are acyclic. Indeed any proposed cycle alternates
added y_i->x_i with old paths x_i<=y_(i+1), where all x_i lie on ONE
chain. Incomparability forces x_i<x_(i+1), impossible around a cycle.
Choose a linear extension and assign ranks accordingly. Combine the
extensions of the different real d-runners using separate increasing
rank sets. This is ONE ordinary global source x^(s) in Fix(S).

Every missing target pair i<i+kg is incomparable in the true poset.
In the source whose color is its left endpoint's h/d chain, it is
actually inverted. Thus, for

    E=E_S(g)=sum_(k>=1,kg<N,kg notin S)(N-kg),

the SAME mu constructed originals satisfy

    sum_s W_g(x^(s))>=E,
    max_s W_g(x^(s))>=E/mu.                      (UP86)

This keeps cross-runner constraints: the only independently chosen
extensions live in genuine d-runners with no old constraint between
them. Selecting the most expensive source is a valid one-original
lower. Each original is fixed by the entire real prefix, whose exact
W=0 and C=B_prefix still execute. Since h<N, mu does not exceed the
shortest nonempty d-runner length; no imaginary chain padding is used.

### From hole count to the comparison price

Let K be the target quotient genus and L=ceil(N/g). The OLD finite
semigroup hole-mean inequality gives sum_(k hole)k<=KL/2. Therefore

    E=KN-g sum_(k hole)k>=K(N-gL/2)>=K(N-g)/2,   (UP87)

where the final inequality uses N>=g(L-1). This handles the unequal
physical target runners without replacing N by gL. CR also gives

    b_macro<=P(2K)(N-g)<=(log_2 K+2)^2 B.

Choose x* from UP86 and write W*=W_g(x*). Then

    b_macro/(B+W*)
       <=(log_2 K+2)^2/[1+K/(2mu)]
       <=kappa(mu):=2(log_2 mu+3)^2.             (UP88)

For the last bound, if K<=2mu its numerator is at most
(log_2 mu+3)^2. Otherwise put u=K/(2mu)>1 and A=log_2 mu+3>=3.
The ratio is at most(2A^2+2log_2^2u)/(1+u)<=A^2+8<=2A^2,
using log_2 u<=2sqrt(u). Hence UP88 is a uniform all-parameter
conditional comparison-price bridge for ANY number of acquired gaps.
It depends on normalized minimum order, not generator count. The old
spectral XR family has growing mu, so this does not contradict its
unbounded conditional scan price.

## UP28. Three-request resets and a controlled formula for long epochs

UP26's three-request version now follows without a new compatibility
assumption. For Q_j=(a_j,b_j,h_j), all requests multiples of h_j,
starting at a real h_(j-1) barrier, the first target uses UP31's
b_1<=2U_1. The second target has the actual two-generator image
<h_(j-1),a_j>, so UP41 gives b_2<=1024(B_2+U_2). The terminal h_j
uses independent true h_j-runners and OLD TS, giving b_3<=64U_3.
Every U_i is at most the whole-epoch move maximum, and B_2 is no
larger than its comparison maximum. Consequently

    b_epoch<=2114 C_epoch^*,
    B_compiled_whole<=2114 C_whole^*.            (UP89)

The last inequality uses the actual ONE original attaining every
whole-epoch comparison maximum in UP83. No stage maxima are presumed
compatible within an unfinished epoch, and the number of epochs is
unrestricted. This is a whole-word constant payer for three-request
reset epochs, not merely a repetition of their static bounds.

For an arbitrary epoch of R_j requests with terminal h_j and initial
completed barrier h_(j-1), put q_j=h_(j-1)/h_j. At every nonheld stage,
all preceding requests and the target are multiples of h_j. The actual
minimum retained legal order is at most h_(j-1), unless none yet exists,
which has the stronger empty-entry bound above. Thus UP27's

    mu_i<=q_j, kappa(mu_i)<=kappa(q_j).

Let M_W,j and M_C,j be the true WHOLE epoch maxima. Each conditional
stage move maximum is at most M_W,j, by taking its maximizing fixed
point as the original epoch entry. Summing the same-core macros gives

    b_epoch<=kappa(q_j)[B_epoch+R_j M_W,j]
            <=(R_j+1)kappa(q_j) M_C,j.

Use UP83's common comparison-maximizing original for all epochs to get

    B_compiled_whole
       <=max_j{2(R_j+1)(log_2 q_j+3)^2} C_whole^*. (UP90)

Every original pass boundary and rough core is preserved. In particular,
bounded reset ratio q and bounded requests per epoch give a constant
whole-history payer regardless of total depth. Long unfinished epochs
have an explicit linear R and logarithmic-square reset-ratio dependence;
this formula does not require a bounded number of retained generators.
The factorR is not claimed necessary or optimal. Without completed
barriers the outer exact sum is unavailable, and no unrestricted
comparison approximation or matching asymptotic optimum is claimed.

## UP29. One Apéry bank pays a whole long epoch, without a request-count factor

Fix a genuinely held order2<=q<=N, and an arbitrary original fixed word
w on Fix(q), with any order, repeats and number of requests. There is
an exact-boundary universally matching compilation satisfying

    B_compiled<=4q B_w
       +(q-1)N ceil(log_(4/3)(N+q)).             (UP91)

All helpers are multiples of their original target, so every original
pass endpoint is preserved and macro moves are pointwise no greater.
IMPORTANT: their multipliers need NOT be smooth. This construction
does not preserve a prescribed finite rough-core alphabet and cannot
be used to transfer the fixed-core RB15 lower. It is an unrestricted-
helper comparison normal form, with all real acquisition already paid.

Maintain the actual full held semigroup S, including its vacuous tail.
For each residue s modulo q let w_s be its least member of S, w_0=0.
Since every distance>=N is held, initially w_s<N+q; acquisitions can
only decrease these same quantities. They are one SHARED bank for the
whole word, not independently reset at each original target.

To process a missing original target g, let F be its CURRENT largest
missing quotient multiplier and put s=q/gcd(q,g). The quotient holds s.
If F>=4s, choose

    k=F-s floor((F-1)/(2s)),
    F/2<k<=F/2+s<=3F/4.                          (UP92)

The physical helper kg is missing: if it were held, adding the held
q-multiple(F-k)g would hold Fg. Both2kg and3kg are beyond the last
quotient hole and hence genuinely held. Thus the complete kg-pass is
universally matching on its real entry. Moreover kg and Fg have the
same physical residue modulo q. The OLD w for that residue exceeds
Fg; after the helper the NEW w is at most kg, so

    w_new<3w_old/4.                              (UP93)

Execute the helper and recompute the actual closure and F. Every such
large helper geometrically decreases one shared positive w_s. There
can be at most(q-1)ceil(log_(4/3)(N+q)) across the ENTIRE word.
This bounds their actual scans by the second term of UP91.

Once F<4s, repeatedly execute the largest remaining missing multiplier
times g. Its parents exceed that last hole, so these passes are also
genuinely matching. F cannot increase again. Fewer than4s<=4q such
helpers suffice for this original target, each costing at most N-g.
Sum these short completions against the ORIGINAL requests' real scans
to obtain4q B_w. Held/vacuous original requests can be skipped; their
original scans are not transferred to the refined word. The completion
ends with g held, all helpers are its multiples, and its exact endpoint
therefore equals direct g-sorting. This proves UP91 and move domination.

### Comparison consequence for arbitrary-length completed merger epochs

If w sorts EVERY input in Fix(q), the OLD all-arity comparison theorem
(section319, scratch-root-periodic-merger-signed-transport.md) gives
C_w^*>=c_0 N lnN with absolute constants uniform in q>=2, for large N.
Also C_w^*>=B_w. These are statements about the SAME word's worst cost;
choose its actual comparison maximizer once. UP91 consequently gives

    B_compiled<=K q C_w^*                         (UP94)

for an absolute K. Small N are absorbed by a larger absolute constant;
q>N can be replaced by the genuinely vacuous order N. This reuses
the established merger lower and claims no new NlogN lower. It gives
an actual compiler price independent of the number of original requests.

For UP26's nested completed reset epochs, divide an epoch ending h
into its real h-runners. The incoming local order is q=h_prev/h.
Use the longest local runner length m=ceil(N/h) for the shared quotient
bank, and replace q by min(q,m) if q is vacuous throughout that runner.
Parents valid on that quotient remain valid on every shorter runner.
The decisions need not equal a separately recomputed shorter-runner
compiler. Count large helpers once using the length-m bank, and charge
each by at most N actual physical scans; charge each small helper
against its original physical target scan bill. This gives
4q B_epoch+O(qN log(m+q)), without padding any scan count.
The older uniform merger lower applies to each nontrivial
local length, and independent runner rank sets make their epoch maxima
compatible. Thus an unrestricted-helper compilation has

    B_compiled_whole<=K max_j q_j * C_whole^*.     (UP95)

UP83 supplies ONE original comparison maximizer for all epochs. The
number and length of epochs do not occur in this coefficient. If q_j=1
the epoch is already completely held and contributes no compiled work.
This removes UP90's R factor when reset ratios are bounded, at the cost
of allowing new rough cores. For growing q this bound may be weaker
than UP90; neither is declared universally preferable.

## UP30. Binary resets remove the request-count factor while preserving cores

For an arbitrary Fix(2) sorting word, delete even gaps and already held
odd requests from its compilation. The active original requests are
strictly descending odd records q_1>...>q_t=1. Use the initial sentinel
q_0 equal to the least odd integer>=N, a genuinely vacuous order.
At a new odd request g=q_j, the real entry holds2 and q_(j-1), hence
every odd distance>=q_(j-1). Let k be least with3^k g>=q_(j-1), and
execute3^(k-1)g,...,3g,g, skipping any already held requests. Every
helper has its double held from2-order and its triple held earlier
or at the true old odd boundary. The macro has exact g-sort endpoint
and no more moves than the direct target.

Beyond the original g it has at most k-1<=log_3(q_(j-1)/g) helpers.
The logarithms telescope over the ONE real sequence of records, so

    B_compiled<=B_original+N log_3(N+1).          (UP96)

Unlike UP91, all added multipliers are powers of3, so rough cores are
preserved. Nothing in UP96 depends on the number of original requests.

The OLD signed-ball comparison bound for two-sorted mergers (section318,
scratch-root-two-sorted-signed-ball-scan.md) gives, for N>=64,
C_original^*>=N lnN/(6ln12). Since B_original<=C_original^* and
ln(N+1)<=2lnN, UP96 yields B_compiled<=32 C_original^*. For N<64,
no compiled gap repeats, so B_compiled<=N(N-1)/2 and C_original^*>=N-1,
giving the same constant. N=1 is empty. Hence

    B_compiled<=32 C_original^*                   (UP97)

for every complete Fix(2) merger, with SAME-CORE helpers and exact
original boundaries. This is a compiler/payment consequence of the
old comparison theorem, not a new solution of the move-only merger
problem. It does not assert B_compiled<=constant W_original^*.

Applying it in the actual runners of arbitrary-length binary reset
epochs and using UP83 at completed boundaries gives the full-word
same-core inequality B_compiled<=32 C_whole^*, independent of total
epoch count and internal request count. Extra helpers that are vacuous
on a shorter local runner have zero local scans. Thus the R factor is
removed for this genuine nondivisor, long-epoch class without changing
the rough-core alphabet. General bounded reset ratio q>=3 has UP95,
but a same-core analogue of UP97 is not proved here.

## UP31. Held3 also removes R with same-core helpers

For an arbitrary fixed original word on the actual image Fix(3), maintain
the TWO current positive Apéry minima w_1,w_2 modulo3, including true
vacuous distances. Initially both are less than N+3, and they never
increase. If a requested g is missing, s=g mod3 is1 or2 and w_s>g.
Addition of the held w_s shows w_(2s mod3)<=2w_s. Thus

    T=max(w_1,w_2)<=2w_s.

Choose D least with2^D g>=T and execute the missing helpers
2^(D-1)g,...,2g,g in descending order. Every helper's triple is held
from3-order; its double is held from the preceding helper or the true
threshold T. Gaps at least T with nonzero residue are held, while
multiples of3 are held already. All parents are therefore actual,
not hypothetical quotient constraints. The macro has exactly the
direct g-sort endpoint and no greater moves. Its powers-of2 helpers
preserve the original rough core.

There are at most D<=2+log_2(w_s/g) helpers, each costing at most N-g.
The original target acquisition leaves the new w_s<=g. Hence the
extra logarithmic fee is paid by the decrease of the SAME bank
log_2(w_1 w_2). Across arbitrarily many original requests this telescopes:

    B_compiled<=2B_original+2N log_2(N+3).        (UP98)

This is a fully paid exact-boundary compilation for EVERY fixed word
on Fix(3), including words not yet sorting, nonmonotone orders and
repetitions. It uses one current bank and all actual prefix constraints;
there is no per-stage input maximization or reset of the Apéry credit.

If the word completes sorting on all Fix(3) originals, OLD section319's
uniform all-arity C^*>=c_0 NlnN together with B_original<=C^* pays
UP98 by an absolute constant times C^*. Small N can be absorbed into
the constant. For nested reset epochs of ratio3, the real terminal
runner decomposition, the same globally scheduled helper restrictions
and UP83's completed-barrier common maximizer give

    B_compiled_whole<=K_3 C_whole^*,             (UP99)

with one absolute K_3 independent of request count and epoch count.
Unequal local lengths can use the longest-runner bank; parents held
there remain held on shorter runners. Helpers are counted once and
their actual physical scans are summed, rather than assuming separately
optimized local words coincide. The old merger lower on local lengths
pays the resulting O(Nlog(ceil(N/h)+3)) bank term; bounded small lengths
are paid by the original terminal scan bill.

Together UP97 and UP99 remove R while preserving cores for any nested
reset architecture whose ratios are2 or3, even with arbitrarily long
nondivisor excursions between its completed barriers. Fixed-core RB15
can be transferred through this whole-word comparison payment. This
does not establish a new unrestricted Shellsort lower or optimality:
the class still requires those real completed barriers, and their
insertion into a general word is not free. For other fixed ratios the
unrestricted-helper UP95 remains available; a same-core bank of this
strength has not been proved here.

## UP32. Every fixed held order admits a same-core shared-bank compiler

This removes UP29's unrestricted-helper qualification and UP31's
restriction to retained orders2 or3. Suppose a real prefix has acquired
q-order, q>=2, and let w be ANY fixed continuation word. The word may
be long, nonmonotone, repeated, and not yet sorting. There is a fixed
universally matching compilation retaining EVERY original boundary,
pointwise no greater moves and the SAME rough core of each target,
with actual scans

    B_compiled <= q(1+log_2 q)B_w
                  +q(q-1)N log_2(N+q).          (UP100)

The q acquisition is genuinely earlier and all its fees remain paid;
it is not inserted for free or counted as part of the new continuation.
The bound is independent of the continuation's request count. For q>N
one may use the genuinely vacuous order N as the bank modulus; q=1
means every continuation pass is already held and needs no helpers.

### One target: high bands first, increasing order within each band

Maintain the full actual held closure S with its true vacuous tail.
Its Apéry minima w_s modulo q satisfy w_0=0 and w_s<N+q. For an
unheld original target g<N, put d=gcd(q,g), s=q/d and u=g mod q.
The nonzero subgroup generated by u has s-1 residues. Since w_u is
held, every one of these residues has a representative j w_u for
some1<=j<=s-1, so

    T=max_(r divisible by d) w_r <=(s-1)w_u.      (UP101)

Every target multiple at least T is held. List all smooth multipliers
k=2^a3^b with kg<T. Partition them into bands2^j<=k<2^(j+1).
Process bands from largest to smallest, but INSIDE each band process
k in INCREASING order. Skip any helper already held or vacuous.

The actual2kg and3kg parents of every executed helper are in STRICTLY
higher bands, or at least T and held initially. They are therefore
genuinely held when needed. Hence every complete helper pass is
universally matching. The final band contains only k=1 and obtains g.
All helpers are smooth multiples of g, preserving its rough core.

Within one band, at most ONE helper of each physical residue modulo q
executes. Once the smallest active helper with that residue is acquired,
any later same-residue helper is its positive q-multiple translate and
already held. There are at most s residues in the target subgroup.
Thus if J is the number of nonempty potential bands, the actual helper
count is at most sJ, where

    J<=1+log_2(T/g)
      <=1+log_2 q+log_2(w_u/g).                  (UP102)

The final g acquisition lowers the real w_u to at most g. The macro
is an arbitrary fixed sequence of complete g-multiple passes ending
with g. Each success decreases ordinary inversions INSIDE the original
g-runners by at least one; the final endpoint sorts their unchanged key
sets. Therefore its total successful shifts are at most the direct
g-pass's runner inversions, even though the helper word is not globally
numerically decreasing. This is exactly OLD MR's applicable scope.

### The whole word spends one bank, not one bank per target

Every helper is at least g and costs at most N-g scans. UP102 and
s<=q give the target bill at most

    q(1+log_2 q)(N-g)+qN log_2(w_u/g).

For the actual before/after values of this SAME macro,
log_2(w_u/g)<=log_2(w_u before/w_u after). All other Apéry minima
also weakly decrease. Summing over the actual continuation word
telescopes against the single bank

    sum_(r=1)^(q-1) log_2 w_r,

whose initial value is less than(q-1)log_2(N+q) and whose final value
is nonnegative. This proves UP100. Repeats and held requests contribute
no compiled work; original scans of those requests remain in B_w.
The closure at EVERY original boundary is exactly S+<g>, since all
helpers are g-multiples and g is acquired. No artificial strengthened
checkpoint is smuggled into the next macro.

### Whole-history comparison payment at arbitrary bounded reset ratios

When w sorts EVERY ordinary input in Fix(q), the OLD uniform all-arity
comparison lower319 gives C_w^*>=c_0 NlnN, while B_w<=C_w^*. For
2<=q<=N, log(N+q)<=log(2N). UP100 therefore implies, with one absolute K,

    B_compiled<=K q^2 C_w^*.                     (UP103)

Finite small lengths are absorbed in K using the terminal scan bill
and the fact that compiled gaps do not repeat. This is a new compiler
consequence of the OLD lower, not a new proof of that lower.

For UP26's actually completed nested-reset architecture, use the
longest true terminal runner as the common quotient cutoff for each
epoch, and count each physical helper only once. Old q=h_prev/h
order is held on all runners; helpers and their parents valid for the
longest runner are valid on shorter runners. Use its shared residue
bank to bound the number of helpers, then pay their REAL physical
scans, not padded scans. If q exceeds every local runner length,
replace it by that longest vacuous length for the bank; this only
improves the q^2 coefficient. The old merger lower summed across the
independent real runners and the bounded-small-runner terminal bill
pay the Nlog(local_length+q) bank term. UP83 supplies ONE original
attaining all whole-epoch comparison maxima. Consequently

    B_compiled_whole<=K max_j(q_j^2) C_whole^*.   (UP104)

This is SAME-CORE, exact-boundary and independent of epoch count AND
of the number of requests within each unfinished epoch. It removes
UP90's R factor for ANY uniformly bounded reset ratio, including4,
5 and other nonsmooth ratios. The sharper constants for ratios2,3
in UP97/99 remain valid. Fixed-core RB15 can now be transferred through
this entire class's actual comparison payment without changing cores.

General words may lack these completed barriers, and inserting them
can change costs and the actual word. UP104 does not make that step
free, resolve optimal unrestricted complexity, or assert that the q^2
dependence is sharp. It closes the fixed-q long-epoch shared-bank
problem within the stated real acquisition scope.

## UP33. Normalized Apéry credit survives actual changes of modulus

UP100 need not restart its bank when a smaller original gap is acquired.
Let S be the true truncated held semigroup at length N, with finite
positive hole set H(S), and let q be ANY held positive order (q=N is
legitimately vacuous). Write w_s for its Apéry minima modulo q. Define

    Gamma(S,q)=sum_(s=1)^(q-1) log_2(w_s/s),
    Psi(S,q)=q Gamma(S,q).

The exact finite product identity is

    product_(s=1)^(q-1) w_s/s
       =product_(h in H(S)) (h+q)/h,             (UP105)
    Gamma(S,q)=sum_(h in H(S)) log_2(1+q/h).

Proof: on residue s>0 the holes are exactly s,s+q,...,w_s-q; their
ratios(h+q)/h telescope to w_s/s. Residue0 has no holes because q
is held. Multiply over residues. The empty residue products are1.
This is a finite arithmetic identity with the REAL vacuous tail;
it assumes no periodic padding or bound on the acquired generator count.

If an actual pass enlarges S to T and a new held modulus r<=q is
chosen, then H(T) is a subset of H(S), and each remaining term obeys
log(1+r/h)<=log(1+q/h). Therefore

    0<=Gamma(T,r)<=Gamma(T,q)<=Gamma(S,q),
    0<=Psi(T,r)<=Psi(S,q).                        (UP106)

In particular acquiring a new minimum gap and switching to it cannot
create a hidden positive bank increase. No comparison/move payment
is required for the change of representation ITSELF. The actual pass
which acquired it is still executed and its own fees are not omitted.
If q=1 is held, S has no holes and Gamma=Psi=0.

### A dynamic-modulus exact-boundary compilation

Start at any true prefix image S_0 and choose its smallest held
nonvacuous order q_0, or the genuine vacuous q_0=N if none exists.
For each original requested g_i use UP32's smooth-band macro with
the current modulus q_i held fixed DURING that entire macro. After
the exact original endpoint has been obtained, set

    S_(i+1)=S_i+<g_i>, q_(i+1)=min(q_i,g_i)

for a nonvacuous request; held/vacuous requests leave the state as
appropriate and may be skipped in compilation. If g_i is held it
cannot be smaller than the current minimum q_i. Every helper remains
a smooth multiple of g_i, so all original endpoints and rough cores
are preserved and macro moves are pointwise no greater than direct.

For a nonheld target, the real old Apéry minimum w_u and postmacro
minimum satisfy w_u'>0,w_u'<=g_i. Since the denominator s in Gamma
is fixed throughout the macro, UP32's extra logarithmic charge satisfies

    q_i log_2(w_u/g_i)
       <=q_i[Gamma(S_i,q_i)-Gamma(S_(i+1),q_i)]
       <=Psi(S_i,q_i)-Psi(S_(i+1),q_(i+1)).       (UP107)

The last step includes the actual acquisition AND modulus change;
it is not a comparison of two independently initialized banks.
Thus for ANY complete continuation, even without any completed divisor
barriers, the actual compiled scans obey

    B_compiled <= sum_(active original i)
                       q_i(1+log_2 q_i)(N-g_i)
                   +N[Psi(S_0,q_0)-Psi(S_T,q_T)]. (UP108)

All terms refer to one input-independent original schedule and its
actual chronological closures. This is a global scan CERTIFICATE
with one initial credit, not a sum of independently selected input
maxima or freshly priced phases. It eliminates the need to pay
NlogN again merely because the held minimum changed nondivisibly.

### The remaining cost is quantitative, not a switch-sign error

UP108 does not yet compare the compiled scans to the original word's
actual worst comparisons by a uniform constant. Its weighted original
scan term can be large, and the initial credit may vastly overprice
real work. At the completely unconstrained length-N entry with q=N,
UP105 gives the exact value

    Gamma(S_0,N)=log_2 binomial(2N-1,N),
    N Psi(S_0,N)=N^2 log_2 binomial(2N-1,N)
                =Theta(N^3).                    (UP109)

This is already much larger than the elementary quadratic compiled
scan ceiling, so monotonicity alone is not an optimal-complexity
argument. It also cannot turn a large decrease of an upper-certificate
bank into a lower bound on actual original moves/comparisons. A useful
next payment theorem must control the particular charged decreases
and weighted scans by actual history, or use a tighter joint credit.
No such unrestricted bound is asserted here. The root's separate
paid-prefix bank-overprice analysis addresses that quantitative issue;
UP105--108 only settle the actual change-of-modulus compatibility.

Subsequent actual-price resolution: XR7--10 in
scratch-root-cross-runner-refinement-boundary.md construct complete
fixed sorters with original C*=Theta(Nlog^2N), whereas EVERY universally
matching refinement preserving all their original pass endpoints has
actual scans Omega(Nlog^2N loglogN). Unlike a large-bank counterexample,
this measures required compiler work and retains the original paid
prefix, many targets and full Pratt suffix. Consequently a universal
constant comparison payment for UP108's exact-boundary compiler class
is FALSE. Further sharpening of this bank cannot prove that general
claim. The counter uses growing rough cores; fixed-core specializations
and methods allowed to change intermediate original endpoints remain
outside that negative conclusion. The unrestricted main goal remains open.

## Independent audit

verify_agent_uncompleted_divisor_prefix_lift.py checks literal complete
insertion, the retained-order rigidity, identity-fiber equality and cost
truncation, growing top-band identities and the same-original divisor
lift. It does not import the OLD top-band source or frozen verifiers.
It also exhausts UP6 on every h-sorted permutation with h<g<m through
m=8, checking the actual output defects and the complete successful fee.
The multi-distance extension checks21 growing four-key families,84
weighted cleanup swaps, and4290 actual successful exchanges with exact
Fraction weights. It verifies the real inert prefix, one g-move, both
inventories at the same original/output, two-move cleanup, harmonic
retirement, the Pratt tail where K is a power of two, and the exact
positive-retirement identity UP12 and safe load bound. Another280 checks
verify the summed adjacent-load capacity and41 full histories verify
signed repricing with checkpoint-varying normalized exact weights. The prior
374706 word/input histories,34097 backward-defect passes,6520 rigidity
checks,173724 sorted-fiber truncations and70 divisor lifts still pass.
The rank-aware net extension checks14 original/padded four-key families
with both the exact logarithmic kernel and arbitrary signed Fraction
kernels,1429 literal successful exchanges against UP16, and4 padded
versions of the six-key unit-shell test. All negative birth contributions
are retained in these direct potential differences. It also verifies
the sparse explicitly executed prefix and actual Pratt tail, distinguishing
all true macro orders from the one order acquired by that prefix.
The actually acquired-closure extension checks16 native/padded
three-runner originals. It verifies the complete explicit P_N word,
its exact semigroup closure, every actual parent order, zero original
prefix moves with the full C/B bill, the one target move and exact root
correction, UP23 by direct rank-pair sums, and the genuine sorted endpoint
after a full Pratt suffix. Six further four-key cases verify the exact
true-order set and mandatory acquisition scan sum UP20. Final JSON PASS
contains every actual prefix, acquired near-gap set and full W/C/B/R.
Fourteen further native/padded paid-coprime cases check UP24--26,
the exact generated semigroup, target hole, full conductor (beyond the
physical truncation when necessary), recomputed rank endpoints, signed
target drop and actual complete Pratt sorting. The old false inert
guess is explicitly excluded; the saved prefix move bill is TWO.
Eight divisor chains through N8 enumerate original permutations to find
every true stage maximum and ONE original attaining their sum. Actual
conditional macros check parent readiness, identical final output,
move nonincrease on that witness, all macro scan prices and UP28.
Nine growing dyadic/atom cases check UP13's original W/C/B and an
explicit Pratt scan bill. The numeric descending Pratt word is NOT
claimed to preserve every dyadic boundary or pointwise dominate it.
The one-order extension checks4324 actual triples through N24, including
2960 cases with neither gap dividing the other: both ordinary rank-block
sources, exact UP29 pair counts, actual h-prefix costs, the conditional
macro's acquired parents/endpoints and UP31's scan bill. An independent
permutation enumeration supplies91 true static maxima through N7.
Sixty-two growing consecutive-generator families check both cross-order
relations, the explicit fixed-point source and complete W/C/B/R. The
smallest member N8,<3,4>,target5 also exhausts all297 image permutations
and confirms its exact maximum one move. All prior checks still PASS.
The consecutive comparison bridge extension checks264 nonheld triples
through N4097:205 bounded-conductor cases,12 short-array cases and47
long-array cases, including10 targets already matching by their physical
length. It independently checks59 early-hole bounds, constructs and
rank-standardizes BOTH affine sources plus the block source, counts
their actual g-runner inversions, and verifies the finite density losses,
short-block bound and conditional macro's exact acquired parents/scans.
Twenty-eight literal prefix/target/macro histories cover all three
branches (12 bounded,9 short,7 long), with actual W/C/B/R, identical
target endpoints, move nonincrease and fully paid inert acquisition.
The verifier completed normally and saved PASS; the all-size conclusion
is UP34--40's proof, not an extrapolation of these finite cases.
The general two-generator extension was then run as its independent
new audit function, preserving the already completed prior audit results.
It checks337 literal original/prefix/target/macro cases:75 held targets,
148 coprime cases,90 gcd-crossing targets and24 gcd-divisible targets.
There are105 cases with at least one actually vacuous prefix request.
All three nonheld structural branches include conductor>=128 cases;
the gcd-divisible cases include unequal physical runner lengths.
It constructs4996 ordinary physical-phase sources and checks1224 exact
finite phase-density identities. The saved rows include the selected
ONE original, the actual prefix W/C/B/R, target W/C/B/R, the complete
macro, exact endpoint agreement and scan/move bounds. In gcd-divisible
cases it independently verifies that each local macro is the restriction
of the global one. The function returned PASS, and its complete results
were added under general_two_generator_bridge in the same JSON.
The interval extension was run separately as interval_generator_audit,
without rerunning or overwriting prior successful audit sections. Its
final execution returned exit0/PASS for320 actual prefix/target/macro
cases, including91 exact three-neighbor cases,12 large-conductor cases,
and61 cases with at least one vacuous prefix request. It constructs
11682 ordinary physical-phase originals, checks1662 exact finite
paired-density identities and62427 semigroup membership/conductor facts.
Every saved case retains one selected phase's original array, the full
executed prefix and W/C/B/R, target and macro costs, exact endpoint and
move domination. Results are under interval_generator_bridge in the
same JSON; the all-parameter conclusion follows from UP46--50.
The noninterval gluing extension was independently run as
three_generator_gluing_audit and completed exit0/PASS:80 real
prefix/target/macro cases,5966 ordinary physical-phase originals,
1238 early-hole density checks and49111 exact semigroup membership/
conductor checks. The saved cases include68 bounded cases and all
three large-conductor branches:3 large-odd,6 small-odd and3 even.
Each row stores one selected ordinary source, all three actual prefix
passes with W/C/B/R, target and complete macro costs, identical endpoint
and move domination. Results are under three_generator_gluing_bridge
in the same JSON; no old frozen verifier was rerun or rewritten.
The generic iterated-gluing extension was run independently and returned
exit0/PASS for115 actual finite target cases over11 valid towers,
including mixed radices2,3,4,5 and depth4. It constructs1586 ordinary
phase originals, checks211 weighted ALL-hole density inequalities and
422 exact symmetry memberships. The code validates r_j in T_(j-1)
and gcd(d_j,r_j)=1 before constructing a tower; an initially supplied
invalid test connector was rejected and replaced, not treated as a
passing case. Five binary-depth separation cases at depths2..6 reach
N2111 and verify the explicit prefix-fixed attainer, cross-orders,
actual one-move target, exact D scans/comparisons and A=2D-2. Each
static bridge row stores its weighted phase mean, E_S(g), selected
ONE original and literal prefix/target/macro W/C/B/R. The final data
are under iterated_gluing_bridge in the same JSON; prior completed
audit sections were preserved.
The target-lattice refinement independently returned exit0/PASS for43
actual target cases over six towers. It constructs989 ordinary phase
sources and checks632 weighted-hole inequalities using the target-specific
weights, then verifies the SAME source's complete prefix, direct target,
macro endpoint, W/C/B/R and harmonic bound UP68. For the binary depth4
tower, target8 reduces the price from30 to2; the mixed(6,4)-radix example
with target12 reduces28 to2. Another76076 integer checks verify UP69
on complementary pairs after primitive normalization. Complete results
are under target_gluing_bridge in the same JSON. The constant/polydepth
comparison question for jointly growing A(g),c remains unproved.
That earlier boundary is partially superseded by UP23 for BINARY towers:
its new independent audit returned exit0/PASS for116 actual target cases
over six valid towers, including64 even targets and18 cases with U>=4.
It checks36 exact density-1/2 target distances and560 ordinary physical
phase sources. Every row verifies the true selected layer, current
quotient conductor, full prefix image constraints and literal original/
macro W/C/B/R and endpoint; large-U rows also check W>=NU/32. Invalid
initial test connectors were rejected by the tower-membership assertion
and replaced before the successful run. Results were appended under
binary_depth_comparison_bridge in the same JSON without rerunning old
successful sections. The general nonbinary and depth-independent
comparison questions remain open.
UP24 supersedes the fixed-prime part of that earlier boundary. Its
independent prime_base_comparison_audit completed exit0/PASS for253
literal target cases over primes2,3,5 and bases N_0,<3,4>,<4,6,9>.
The cases split69/81/103 by prime and include73 ell=0 base-only cases.
Eleven large-U cases exercise actual reset sources over NONTRIVIAL
bases (six binary, four ternary, one quinary);34 selected-distance
density checks and281 ordinary phase originals are verified. Every row
retains full acquired base/connector prefix W/C/B/R, target and macro
fees, actual selected source, and exact endpoint agreement.
The same new function independently computes C8's5103 Apéry values,
certifies each by reachable predecessor and all generator-edge triangle
inequalities, and records F8=410402 and conductor410403. Six companion
level specializations are explicitly labelled arithmetic-only, not
large ordinary executions; the true membership of late connectors is
the separately proved MD6 input. Results are under
prime_base_comparison_bridge in the same JSON, with prior completed
audit sections preserved.
The next independent tower_checkpoint_compatibility_audit exhausts
40320 original permutations for EACH of UP79 and UP80, recording literal
W/C/B/R at every pass. It saves all1181 prefix fibers for UP79 and a
complete joint cost histogram for UP80, with separate W/C attainers.
Twelve scaled ordinary histories at d=1,2,3,5,8,13 check the claimed
exact maximal-prefix fee at a prescribed arbitrary d-sorted output,
and execute a real sorting suffix on that SAME output/source. The
function completed exit0/PASS, and its certificate is saved under
tower_checkpoint_compatibility in the same JSON. The all-d conclusion
uses exact runner autonomy and the exhaustive eight-key base, not
extrapolation of the six tested scale values.
The new reset_epoch_common_payer_audit independently enumerates489600
ordinary histories across six completed-reset words through N9. It
finds exact whole-epoch W and C maxima separately and checks UP83's
whole-word equality for each objective, including nondivisor excursions.
Thirty real conditional macros verify all acquired parents, exact
original boundaries, move domination and first/terminal scan bounds.
On ONE maximizing original per word every epoch's move maximum is
attained and its full macro scans are paid by66 times that actual
epoch fee; the complete compiled word satisfies UP85. The function
completed exit0/PASS, stored under reset_epoch_common_payer in the
same JSON. The arbitrary-epoch-count theorem is the rank-set relabeling
proof above, not extrapolation from these finite examples.
The arbitrary-image width audit independently returned exit0/PASS
for84 nonheld target cases with up to five actual prefix requests,
including repeated and vacuous gaps and nontrivial common gcd. It
constructs594 ordinary chain-extension sources via direct topological
sorting, checks all3031 eligible target pairs have the stated common-
family coverage, and verifies the genuine old orders and paid prefix.
It executes target and conditional macro with exact W/C/B/R, endpoint
agreement, move domination, E>=KB/2 and the logarithmic-square price
(using an integer-rounded conservative coefficient in the checker).
Results are under quotient_width_bridge in the same JSON. The general
bound is UP86--88's analytic proof, not inferred from those examples.
The long-reset extension independently returned exit0/PASS for five
complete reset words,126720 ordinary histories and33 actual macros.
It includes three-request epochs and one genuinely longer six-request
unfinished epoch, with nondivisor requests, repetitions and vacuity.
For every word it computes exact epoch comparison maxima, selects ONE
original attaining their sum, and verifies all original boundary arrays,
pointwise macro move dominance, UP89 for three-request epochs, and
the integer-rounded conservative UP90 coefficient for every epoch and
the whole compiled word. Results are under long_reset_epoch_bridge
in the same JSON. The arbitrary-count conclusions use UP83 and the
analytic static width lemma, not finite extrapolation.
The geometric_apery_compiler_audit independently completed exit0/PASS
for114 original words at retained orders2,3,5,7, with arbitrary/repeated
and fully descending requests through N128. It executes456 ordinary
Fix(q) histories, checks9432 exact original-boundary macros and32
geometric helper events. Every event verifies the true old/new Apéry
minimum, strict3/4 decrease and actual matching parents; per-residue
counts use exact integer inequalities, not floating logarithms. It
checks all small-helper charges against4q times original scans and
the complete shared-bank bound, actual outputs and move domination.
Results are under geometric_apery_compiler in the same JSON. The new
helpers are explicitly not asserted to preserve rough cores.
The binary_long_epoch_compiler_audit independently completed exit0/PASS
for39 words and600 ordinary Fix(2) histories through N257, checking8128
original boundaries. Small inputs through N8 are exhaustive within
Fix(2). It verifies exact helper-power/core preservation, matching
parents, output equality, pointwise move dominance and the integer
telescoping helper-count bound3^extras<=least_odd_at_least_N.
The ternary_long_epoch_compiler_audit independently completed exit0/PASS
for39 words and2892 actual Fix(3) histories, checking23592 original
boundaries and449 shared Apéry-charge events. It includes all Fix(3)
permutations through N8. The two-row threshold, exact multiplicative
credit telescope, real parents, core-preserving powers of2, full scans
and literal endpoints/moves are checked. The audits are saved under
binary_long_epoch_compiler and ternary_long_epoch_compiler in the same
JSON, preserving earlier completed results. All-size comparison
payment uses the explicit compiler inequalities and cited OLD merger
lower, not the finite samples' measured maxima.
The general_core_bank_audit independently completed exit0/PASS for270
arbitrary/repeated/descending continuation words at held q=2,3,4,5,6,7,
8,9,10,11,12,15 through N257. It executes810 ordinary original histories,
checking25848 prescribed boundaries and15126 actual parent conditions.
Across6132 target macros it verifies the true subgroup threshold,
the at-most-one-active-helper-per-band/residue rule, exact multiplicative
Apéry-bank telescope, same-core smooth multipliers, actual scans,
endpoint identity and pointwise move domination. Its scan inequality
uses an integer-rounded conservative version of UP100. Full records
are under general_core_bank_compiler in the same JSON. A preceding
smooth-q-only recursive prototype is retained as an additional finite
audit but is superseded by the all-q band-order proof, not a separate
claimed mathematical advance. Earlier successful audit sections were
preserved rather than rerun.
The dynamic_modulus_bank_audit independently completed exit0/PASS.
It verifies4876 exact Fraction product identities and2306 actual
acquisition/smaller-modulus transitions, including q=N and the empty
hole set at q=1. Twenty-seven complete words produce108 actual original
histories and3068 prescribed boundary checks with nondivisor changes
of the held minimum. Each macro checks actual parents, same residue
band skipping, endpoint equality and pointwise move dominance. Its
weighted charge product is bounded exactly by the single initial/final
Psi product, and the full scan estimate is checked with a conservative
integer logarithm. Very large exact Fraction certificates are serialized
as hexadecimal numerator/denominator pairs after an initial decimal
conversion limit was encountered; no truncation or floating substitute
is used. Full results are under dynamic_modulus_bank in the same JSON.
All asymptotic claims above follow from the explicit formulas; finite
enumeration only checks the concrete maps and accounting.


## UP34. Forward fiber prices give an exact multi-replacement ledger

UPDATE: UP35 below disproves the proposed uniform local bound UP113 by
a genuine one-scan matching insertion. The ledger remains exact; the
historical OPEN wording below describes the conjecture before UP35.

This is a precise remaining local-price interface, not a proved universal
constant compiler. It complements XR22's one-block image argument and the
root's backward continuation-value accounting. It does not sum separately
chosen prefix/suffix maxima as a lower on one original input.

For a fixed actual original prefix P, define on its full image Fix(S_P)

    F_P(y)=max_{x:T_P x=y} C_P(x).

The maximum is finite and attained. Every y in Fix(S_P) is a legitimate
original input fixed by P, so the fiber is nonempty. Unlike an arbitrary
conditional maximum, F_P requires EXACT output y and keeps all literal
prefix fees. In particular F_empty(y)=0. The exact recurrence is

    F_(P,h)(z)=max_{y in Fix(S_P), T_h y=z}
                  [F_P(y)+C_h(y)].               (UP110)

Fix one original input and a modified full execution. Original requests
retained unchanged advance the index P to(P,h). Replacing a whole next
original block G by Q advances it to(P,G). Require the modified state at
each such index to belong to Fix(S_P); acquiring all original required
orders suffices. Newly acquired extra orders and different array endpoints
are allowed. At an unchanged request on the REAL current state y, z=T_h y,
put

    sigma=F_(P,h)(z)-F_P(y)-C_h(y)>=0.

At a replacement block y -> z=T_Q y, put the SIGNED deficit

    D=C_Q(y)+F_P(y)-F_(P,G)(z).                   (UP111)

These are evaluated on the single actual modified trajectory. They do not
select a new actual input per stage. If the original and modified complete
words sort, the final potential is F_W(identity)=M_old, the original whole
comparison maximum. Summing the potential changes gives the EXACT identity

    C_new(x)=M_old+sum_replacements D
                      -sum_unchanged sigma.      (UP112)

Thus a uniform bound D<=alpha B_G at all actual replacement events would
imply C_new(x)<=M_old+alpha sum_replaced B_G<=(1+alpha)M_old for alpha>=0,
independently of the number of batches. This is a sufficient local
condition still to be proved or refuted; UP112 alone does not prove it.
The finite original-prefix fiber maxima are a mathematical certificate,
not a polynomial-time algorithm claim.

For INSERTIONS only, the original prefix index does not advance: G is
empty, D=C_Q(y)+F_P(y)-F_P(T_Q y). If every inserted matching pass q obeyed

    F_P(y)-F_P(T_q y)<=lambda (N-q),              (UP113)

then matching C_q<=2(N-q) and UP112 would give the single-budget theorem
C_new(x)<=M_old+(2+lambda) sum_inserted(N-q). Actual matching may arise
from additional earlier orders not in P; any proposed proof must handle
that stronger actual entry class, rather than silently assuming q is
matching on the entire original Fix(S_P). UP113 is OPEN here. Finite
search without a counterexample is not a proof of it.

### Two exact obstructions to stronger simplifications

At N8 take P=(6,4,3), whose closure below8 is {0,3,4,6,7}. Let

    y=(0,1,2,3,5,6,4,7), q=2,
    z=T_2 y=(0,1,2,3,4,6,5,7).

Both q parents4,6 are genuinely held. The q-pass has W1,C7,B6, but
F_P(y)=13 and F_P(z)=12. Thus even a genuinely matching added order can
LOWER forward fiber price. Maximizing preimages include respectively
(0,1,2,4,7,6,3,5) and(0,1,2,3,7,6,5,4); all40320 originals are enumerated
to certify the upper as well as the attaining lower. The prefix has297
distinct actual output fibers. Monotonicity cannot replace UP113.

A stronger proposed bound by inserted MOVES alone also fails. At N8 let
P=(7,5,2,3), q=1, and y=(0,1,2,4,3,6,5,7). The original prefix really holds
2 and3, so q is matching on its entire original image. Exact enumeration
gives F_P(y)=22, F_P(identity)=19, while W_1(y)=2 and C_1(y)=9. Hence the
fiber-price loss is3>2 moves. Both swaps use adjacent global numerical
ranks; output-fiber price is not the old fixed-suffix Lipschitz function.
This failure does not refute UP113, since B_1=7. Neither example by itself
proves an unbounded full-word minimax ratio.


The independent `forward_fiber_ledger_audit()` in the existing cross-runner
verifier completed exit0 PASS. It builds exact prefix fiber maxima from
467040 original-prefix observations, including all40320 permutations for
each of the two N8 examples, and stores attaining original preimages.
It then checks UP112 on80 complete modified histories through N8 with
600 actual ledger events, including both matching insertions and whole
matching block replacements. Every real state belongs to the required
original-prefix image; all signed deficits and nonnegative unchanged-step
slacks are preserved. Full data are in `forward_fiber_ledger` in the
existing `verify_root_cross_runner_refinement_boundary.json`.
No finite search establishes UP113. The zero-loss and one-move-loss
simplifications are false; the uniform scan-loss condition remains open.


## UP35. A real one-scan matching insertion disproves UP113

UP113 is FALSE for every universal constant lambda. The new step here is
embedding the OLD exact output-fiber gate in a genuine complete matching
pass with one scan. The gate law itself is not new: this proof explicitly
uses `scratch-root-adjacent-output-fiber-gate.md`, FG2, FG3, FG8 and FG12.
Those statements concern exact forward fibers, not merely a maximum over
a relaxed entry class. No new three-block dynamic-programming conjecture
is required for this conclusion.

### Old local gate, with the original prefix fee retained

Fix m>=5 and local length n=2m. Let y+ be identity except that the FIRST
and LAST adjacent physical pairs are swapped, and y- identity except
that only the first pair is swapped. Both are 2- and3-sorted. With
p=(2,3), OLD FG8 says exactly in the present notation

    F_p(y+)-F_p(y-) >= m-4.                       (UP114)

For clarity its actual-price proof is as follows. A 2-sorted preimage
under the3-pass has a rank-color path confined to the two gate bands.
The two gates of y+ allow exactly two preimages; y- has only one, itself.
The occupied y+ preimage z+ has W3=m-1 and at most three nonroot minimum
records, giving C3(z+)>=3m-7; y- has C3=2m-3. For EVERY specified 2-sorted
intermediate array, reverse each of its two2-runners. This is an ordinary
original input attaining the same gap2 comparison maximum m(m-1) and
returning that exact intermediate array. Thus the first-pass fee cancels
in the DIFFERENCE of exact fiber maxima, proving UP114. It is not omitted
from either actual original history.

One explicit occupied preimage assigns ascending ranks to parity slots
using the color word BBB(AB)^(m-3)AAA, where A is the next even position
and B the next odd position. It is a concrete permutation, not an assumed
source. The two-preimage classification and W3=m-1 are OLD FG1--2.

### Embedding as a genuine additional order with exactly one scan

Choose ANY d>=2, put N=2md, and execute the literal global prefix

    P=(2d,3d).

Its d physical residue runners are independent copies of the local p.
Construct an ordinary output Y+ as follows. Runner0 receives the highest
n ranks (d-1)n,...,dn-1 in increasing order. Runner d-1 receives the
lowest n ranks0,...,n-1 in pattern y+. For each1<=r<=d-2, runner r receives
r n,...,(r+1)n-1 in increasing order. This partitions all N distinct ranks.
Each runner is fixed by local2 and3, so Y+ is in the REAL image Fix(S_P).

Now actually execute q=N-1. This complete pass has just the pair0,N-1.
Its first key is(d-1)n and its last key is n-2. It swaps them. Hence

    W_q(Y+)=C_q(Y+)=B_q=1, TOTAL_q(Y+)=3.          (UP115)

Both matching parents2q and3q are vacuous, so the pass is universally
matching on the full array, without a relaxed entry assumption. Moreover
q is not an old held order: q is -1 mod d, whereas P generates only
multiples of d below N. This is a genuinely new order.

Call the output Y-. The rank pattern in runner0 stays identity: its first
key becomes n-2, still below all the remaining high keys. Runner d-1 has
had its last key n-2 removed and replaced by the larger key(d-1)n. On
restandardizing this runner, its last pair becomes increasing and its
first pair remains swapped, exactly y-. Every other runner keeps identity.
Both Y+ and Y- thus remain in Fix(S_P).

For any specified global output Y, each runner's final key set is fixed.
The operations of P never change those sets. The input fiber is the
Cartesian product of the local p-fibers with these rank sets; actual
comparisons sum across runners. Independent local maximizing preimages
can be assembled into ONE ordinary global permutation. Consequently

    F_P(Y)=sum_(r=0)^(d-1) F_p(rankpattern(Y on runner r)).

This is an EXACT product theorem for a specified output, not an illicit
sum of independent worst sources with cross-runner constraints. It applies
to Y+ and Y- separately even though the new q-pass changes their runner
key sets: local comparison prices depend only on relative rank pattern.
All identity-runner terms cancel and UP114 proves

    F_P(Y+)-F_P(T_q Y+) >= m-4,    B_q=1.          (UP116)

Taking m arbitrarily large refutes UP113. It also refutes any universal
bound by q's actual moves, comparisons or TOTAL, since those are1,1,3.
The same actual prefix-maximizing original can be executed through P and
then q; no free choice of an unreachable Y+ is involved.

### Low-budget prefixes and the remaining scope

For every original input, the two global passes have the safe OLD FG12
upper bound

    C_P(x)<=5Nm/6+2N.                            (UP117)

This follows by summing each pass's runner inversion ceiling and its
mandatory scans; it is an upper, not an asserted simultaneously attained
maximum. Choose d growing with m, for example d=2^m. Then m=Theta(log N)
on this explicit integer subsequence, so the prefix has worst comparisons
O(Nlog N), yet the one-scan fiber-price loss tends to infinity. One can
also choose a slower growing local m by increasing d further. Thus the
obstruction is not confined to a globally quadratic original prefix.

This does NOT prove that adding q increases complete minimax comparisons
by an unbounded factor. It refutes the proposed LOCAL additive fiber-loss
bound that would have paid the UP34 ledger. Other signed deficits/slacks
or wholeword budgets can still compensate. In particular XR22 and the
root's prefix-excess-funded multi-batch replacement remain valid. UP34's
identity is unchanged; its hoped-for universal UP113 scan estimate is
now closed negatively.


The independent `one_scan_fiber_loss_audit()` completed exit0 PASS. It
exhaustively enumerates66188 local Fix2 arrays for m3..9, certifying the
exact two-versus-one inverse fibers and their comparison maxima; the
observed exact difference is m-3, stronger than the m-4 theorem used.
It separately executes23 scaled global cases,46 actual original-prefix
histories and115 literal complete passes, including d=256 and1024 at
N4096 and20480. Both rank-pattern changes, actual prefix attainers,
W/C/B/TOTAL of the one-scan new pass, old-order preservation and the
uniform prefix budget are checked. It imports no old gate constructor or
verifier. Full ordinary sources, outputs and stage fees are recorded under
`one_scan_fiber_loss` in the existing cross-runner JSON. The universal
claim uses the explicitly cited OLD FG8 theorem and exact runner-product
proof, not extrapolation from these finite tests.


## UP36. The gate's large fiber loss is compensated by EVERY complete suffix

This section diagnoses UP35's counterexample in the complete UP34 signed
ledger. It is not a new generic rank-transport theorem: the bound on a
fixed suffix is exactly OLD section307 / `scratch-root-rank-span-connector-
savings.md`. The new conclusion is an explicit, necessary cancellation
of the unbounded forward-fiber loss, for every genuine complete suffix.

Keep m>=5,d>=2,n=2m,N=nd and P=(2d,3d). Modify only UP35's assignment of
numerical rank intervals: runner0 receives n,...,2n-1 increasingly,
runner d-1 receives0,...,n-1 in pattern y+, and each runner r with
1<=r<=d-2 receives(r+1)n,...,(r+2)n-1 increasingly. These disjoint intervals
again partition ALL original ranks. The old exact fiber product and
prefix budget are unchanged. Write Y for this actual prefix output and
Z=T_(N-1)Y. The one-scan pass now swaps exactly ranks n and n-2. Hence
its global numerical rank span is2, independent of both m and d.

The modified runner0 is still increasing and the modified last runner
still standardizes to y-. Consequently the true forward price loss

    L=F_P(Y)-F_P(Z) >= m-4                       (UP118)

still diverges, although the two actual arrays are connected by precisely
three adjacent-global-numerical-label transpositions. For ANY fixed
ordinary suffix V, allowing arbitrary gaps, repetitions, nonmatching
passes and unbounded length, OLD307 gives

    |C_V(Z)-C_V(Y)|<=3.                          (UP119)

For any real original x reaching Y after P, the ENTIRE paid histories
P,V and P,(N-1),V therefore satisfy

    C_(P,(N-1),V)(x)-C_(P,V)(x)<=4.              (UP120)

Both include the identical, possibly expensive P history. No prefix
maximum is substituted in this same-input comparison. UP120 is asserted
for this specified family of source outputs, not all inputs of the word.
For d=2 the rank assignment already coincides with UP35's original one.
For d growing, this choice shows the same compensation inside UP117's
O(Nlog N) prefix-budget example as well.

Now assume the original fixed word P,V is a complete sorter and put
M=max_x C_(P,V)(x). Define the total UP34 unchanged-step slack of V at an
entry u in Fix(S_P) by

    S_V(u)=M-F_P(u)-C_V(u)>=0.

It is exactly the sum of the nonnegative sigma values of the actual
suffix trajectory, by UP110 and its final potential F_(P,V)(id)=M.
The original x attaining F_P(Y) exists; it makes every earlier prefix
slack sum zero. The inserted event has signed deficit D=1+L. Directly,

    S_V(Z)-S_V(Y)
       =L-[C_V(Z)-C_V(Y)] >= L-3 >= m-7.          (UP121)

Thus EVERY complete suffix must generate at least the additional linear
slack needed to cancel the large fiber loss, up to an absolute3. In the
whole ledger,

    D-S_V(Z)=1+[C_V(Z)-C_V(Y)]-S_V(Y)<=4.          (UP122)

These statements concern the SAME two actual suffix histories. The
maximizing original preimage is used only to realize the exact prefix
price once, not reselected at checkpoints. UP121 also explains why a
bound on each positive D separately discarded crucial compensation.
The negative result UP35 remains correct; it simply cannot by itself
supply a negative whole-history comparison result.

A version for several such insertion events would require controlling
which actual rank spans occur in their evolving input histories. The
OLD paid-defect acquisition theorem DA4 supplies one general baseline
transport interface, but no new scan-only or unrestricted compiler bound
is deduced here. The next meaningful difficulty is joint compensation
when the total actual numerical-rank transport is itself large.


Independent verification: `verify_agent_fiber_suffix_compensation.py`
imports no shared or historical verifier. It enumerates66188 local Fix2
inputs to check seven exact gate fibers, then checks19 global settings
and190 same-original suffix pairs (380 complete old/new histories when
the shared actual prefix is included). Every arbitrary suffix ends in1,
including nonmonotone and repeated gap words. Exact suffix comparison
changes, the signed slack DIFFERENCE, rankspan2, prefix-attaining originals,
and the whole same-input increase<=4 all pass. It does not pretend to
compute the large full-word worst M: M cancels from the checked difference,
and individual slack nonnegativity is established by the proof above.
The standalone process exited0/PASS; full sources, outputs and stage fees
are in `verify_agent_fiber_suffix_compensation.json`. The cross-runner
shared verifier was not modified in this continuation.
