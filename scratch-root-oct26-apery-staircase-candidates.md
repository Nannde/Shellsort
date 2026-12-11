# Staircase event candidates for a paid prefix

2026-10-26, solo continuation, unregistered and not Lean verified.
This is an exact constructive search reduction, not a Shellsort order
bound or a stopping result. It keeps the complete-pass fee of AR1--3.

## Integer staircase

Let the actual retained numerical semigroup S contain q and R=q+1.
Write w_r for its Apéry vector modulo q. Set

    v_r = ((q+1)r-w_r)/q,  0<=r<q,
    V(r+jq)=v_r+j(q+1),  0<=r<q, j in Z.           SC1

All v_r are nonnegative integers: rR is already in S, and w_r has
residue r. The retained R order gives w_(r+1)<=w_r+R for r<q-1,
so v is nondecreasing. Across the seam V(q)=q+1>=v_(q-1).
Consequently V is a nondecreasing integer staircase on Z.

For 1<=r<q define

    h(r)=min(floor(V(2r)/2),floor(V(3r)/3)),
    g(r)=r+q(r-h(r)).                               SC2

Since w_s>=s, V(kr)<=kr+floor(kr/q), k=2,3. Hence
floor(V(kr)/k)<=r, so h(r)<=r and g(r)>=r>0.
Writing a gap as g=r+qk, its parent conditions are exactly
2(r-k)<=V(2r), 3(r-k)<=V(3r). Thus SC2 is precisely the least
fundamental candidate in residue r from AR1. It is a missing gap
exactly when h(r)>v_r. This derivation is a coordinate rewrite of
the classical Apéry fundamental-gap test, not a new test.
See Elizeche--Tripathi, Lemma 1:
https://cs.uwaterloo.ca/journals/JIS/VOL24/Tripathi/trip47.pdf

Both terms in h are nondecreasing; hence h is nondecreasing.
If h is constant on an integer interval [a,b] within [1,q-1],
then for every r in that interval

    g(r)=g(a)+(r-a)(q+1).                            SC3

If g(r) is missing, then h(r)>v_r>=v_a, so g(a) is missing too.
Moreover g(r)-g(a) is already held. Therefore

    S+<g(r)> subset S+<g(a)>.

The same whole-path replacement as AR3 applies: replace a requested
g(r) by g(a), retain the larger semigroup, skip any later request
already held, and otherwise preserve its two true parents. Recompute
the current staircase before every replacement. The resulting word
uses no more passes and reaches any upward-closed target reached by
the old word. It remains independent of ordinary input values.
This is semigroup/pass-count dominance, not pointwise moves dominance.

## Only staircase events need be examined

Let B={b in [1,q]: V(b)>V(b-1)} and J=|B|. The seam b=q is
included, and V has exactly these jumps modulo q. A change of h(r)
can occur only when 2r or 3r crosses a jump of V. It is enough to
enumerate

    {1} union {ceil((b+jq)/k): b in B, k in {2,3},
                    1<=b+jq<=k(q-1)},              SC4

then retain positions in [1,q-1], remove duplicates, and evaluate
SC2 there. Every first point of a constant-h interval is included.
There are at most 1+5J raw event positions. Some events leave h
unchanged and can be deleted as well. Testing missingness afterwards
gives an exact candidate set for the minimum-pass construction problem.

At the initial S=<q,q+1>, v is identically zero on [0,q), J=1.
There are at most two actual candidates after constant-h pruning:
the first integers at q/2 and 2q/3 (with coincidences and small-q
exceptions handled by SC2--4). This is independent of the magnitude
of q. Later jumps must be followed in the actual acquired semigroup;
no bounded-jump invariant is asserted.

## Exact staircase update

For an acquired g=r+qk and h=r-k,

    V'(s)=max(V(s), V(s-r)+h), s in Z.               SC5

This is exactly AR2 under SC1, including negative arguments and the
periodic seam. It preserves V(s+q)=V(s)+q+1. The raw candidate
breakpoints of V' are the old jumps and their translates by r modulo q;
between those locations both arguments in SC5 are constant. Thus
J'<=2J. Integer maximum and seam updates give a compressed exact
representation without allocating q entries, when J is small.

The open constructive issue is to choose these event acquisitions so
that their total paid count is O(log^2 q/(loglog q)^delta), 0<delta<=2,
before conductor O(q^a), a<sqrt(2). The previously recorded
slowly-varying bootstrap already transfers that hypothesis to a genuine
all-N total-cost improvement. SC1--5 do not prove the count. They make
the state and action geometry exact and remove an unnecessary q-wide
action scan; they do not reclassify finite search as an asymptotic bound.

Fresh verification: 7344 states, 7288 actual semigroup updates,
236044 candidate-domination checks, independent Dijkstra minima,
and 12 full dense-versus-compressed greedy paths at q16..512 passed.
The constructor is scratch_root_oct26_staircase_compiler.py. The
rational profile and its paid integer lift are continued in
scratch-root-oct26-rational-profile-integer-lift.md.
