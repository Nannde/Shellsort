# All-residue genuine matching batches at half the actual conductor

2026-10-18. New constructive arithmetic reduction. No global order
improvement is claimed; the uniform low-set covering estimate is open.

Let S be the actual retained numerical semigroup, containing q, with
actual conductor C>0 and Apéry vector w_r modulo q. Put K=ceil(C/2).
Choose an arbitrary fixed support G inside [K,K+q), and execute its
ordinary complete passes in any fixed order. Skip only semigroup-held
members, using the actual evolving semigroup; this is input independent.

Every actual new g has its true 2g and 3g orders already at ENTRY,
since 2g>=C. Also every sum of two support members is at least C.
Consequently every pass is a matching pass and the entire batch has
fixed source/sink roles. Its exact retained semigroup is

    S'=S union (union_(g in G) (g+S)).                       (AB1)

This assertion concerns acquired orders on the same ordinary input;
it never replaces the actual checkpoint by a fresh source. All passes
remain charged, at most N/2 successful shifts and O(N) scans each.

For t>=0 define A_t={r in Z/qZ:w_r<=t}. Suppose U+A_t=Z/qZ. For each
u in U select the unique g_u in [K,K+q) congruent to u modulo q.
Then the actual output satisfies

    c(S')<=K+t.                                             (AB2)

Indeed, for each residue r choose r=u+s with s in A_t. The genuinely
held member g_u+w_s has that residue and is at most K+q-1+t. The
maximum output Apéry value is no greater; subtract q-1. Skipping a held
g_u causes no problem because it was already available.

Unlike the earlier odd-only parent cover interface, this batch permits
all 2-adic valuations and has no extra retained-R term in its conductor
bound. It may be applied repeatedly on the one evolving actual S.

## A concrete all-parameter research target

Start at S_0=<q,q+1>, whose conductor is q(q-1). Fix lambda in (1/2,1)
and repeat AB1 with t=floor(lambda C)-ceil(C/2) whenever this is
nonnegative. AB2 then gives c_next<=floor(lambda C).

If one constructs the translate covers of the SUCCESSIVELY acquired
low sets using total size O((log q)^2/loglog(q+3)) before conductor
O(q^a), with fixed a<sqrt(2), every pass is genuinely matching and
paid. The existing slowly varying bootstrap would yield actual all-N
worst W and C of order O(N log^2 N/loglog N). The support count, all
prior acquisitions, and the evolving low-set profile must be proved.
The bound cannot be inferred from a set's density alone.

For the initial two-generator semigroup, A_t is a consecutive residue
interval, since w_r=r(q+1). An interval low set of length ell has the
explicit cover U={0,ell,2ell,...,(ceil(q/ell)-1)ell}. Therefore the
first constant-factor conductor reduction really takes only O(1)
matching passes. This fact does not iterate automatically: new low
sets are unions of shifted old profiles, and subsequent phases can
have fragmented cyclic geometry.

A single generator h in S coprime to q supplies the arithmetic
progression {0,h,...,floor(t/h)h} in A_t. It gives an explicit cover
with at most ceil(q/(floor(t/h)+1)) translates, by tiling cyclic
coordinates in multiples of h. Several actual small generators can
supply digit boxes and more efficient tilings. The useful missing
theorem is a tiling/cover invariant for those evolving actual low sets.

The standalone unrestricted greedy code instead chooses the single
eligible gap of any residue that optimizes exact maximum/sum Apéry.
It supplies exploratory profiles only; it is not a proof of this
planned batch cover target.

## Why this safe half-conductor batch cannot supply the proposed gain

The last target is in fact unavailable if EVERY new gap is constrained
to be at least half the CURRENT actual conductor. This can be proved
for the whole genuine acquired semigroup, without using a particular
cover algorithm or extrapolating samples.

Let S_0=<q,q+1>, and let C_i be the conductor immediately before a
genuinely new g_i, with g_i>=ceil(C_i/2). Conductors never increase.
For any earlier acquired g_j one has

    g_i+g_j >= (C_i+C_j)/2 >= C_i,

so g_i+g_j was already held BEFORE executing g_i. Also 2g_i is held.
Induction in the actual semigroup extensions therefore gives EXACTLY

    S_final=S_0 union (union_i (g_i+S_0)).                  (AB3)

Indeed, adjoining g_i gives S_i union(g_i+S_i). By the induction
hypothesis, every term using g_i and a previous new generator is
already in S_i, since g_i+g_j>=C_i. The only possible new terms are
g_i+S_0. Thus no genuinely new low-profile mixed sum is created.

Suppose K acquisitions leave conductor C_*. Put H=C_*+q-1. Every
residue must have a final Apéry representative at most H. In S_0 the
representatives are r(q+1), 0<=r<q, so S_0 contributes at most
floor(H/(q+1))+1 such residues. Each translate g_i+S_0 contributes at
most that same number, even after discarding the positive g_i. Hence

    (K+1)[floor((C_*+q-1)/(q+1))+1] >= q,                  (AB4)

and in particular

    C_* >= (q+1)[ceil(q/(K+1))-1]-q+1.                   (AB5)

For K=polylog(q), this is q^(2-o(1)), far above the needed exponent
sqrt(2). This is a lower bound only for the safe half-conductor
acquisition class, not for unrestricted fixed words or arbitrary
fundamental acquisition. It explains the precise arithmetic defect
of trying to iterate AB2 unchanged.

The low-cover diagnosis is even more direct. At every later low
threshold t<C_current/2, all previously bought generators exceed t;
any sum using one also exceeds t. Thus A_t is EXACTLY its initial
two-generator prefix {0,...,floor(t/(q+1))}. A claimed evolving rich
low-set invariant in this class would be false.

The positive continuation must exploit genuinely paid parent orders
for gaps g<C_current/2. Such a gap may enter a subsequent low profile
and generate mixed sums. Its 2g membership cannot be replaced by the
conductor bound; it must come from the actual current Apéry profile.
The unrestricted global-greedy constructor does use these smaller
true fundamental gaps and is not excluded by AB3--5.
