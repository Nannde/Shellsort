# Dynamic packet transport paid by hereditary physical edge density

2026-10-27. Independent algebraic/construction route. New unregistered work;
no frozen ledger, manuscript, old audit, Lean source, or shared index is edited.
Priority correction after reading the older PD manuscript: PD3/PD4 already
contain the tube lift and entropy tensorization; PD6 already contains the
actual cache-edit epoch argument and rank-offset weighted ledger. EG
restates/generalizes those mechanisms with explicit full-support fees and
constants; it is NOT a newly discovered epoch theorem.

This is a positive all-input same-history packet fee, not a final optimal
Shellsort schedule or a claim that matching parents are free.

## EG1. Model and the physical one-service premise

Let Q be a fixed complete-insertion gap word on N distinct keys. Assume each
actual nonvacuous pass is a matching and each gap occurs at most once. Thus
any unordered physical pair {i,j} is used successfully at most once in the
WHOLE word: its gap j-i has one pass, and that pass uses each matching edge
once. All parent acquisitions must be included in Q and in its support T.
The theorem does not turn a nonmatching requested word into such a Q.

Partition the original numeric ranks into consecutive packets P, with sizes
s_P <= d. Coarsening to packet labels gives the very same coarse history:
external successful swaps exchange different labels; internal successes
exchange ranks of one packet. Let m_P be the number of external successful
swaps incident to P. Every such event replaces one physical slot occupied by
P with one new slot, possibly a previously visited slot. Consequently
sum_P m_P = 2 W_coarse, on this ONE input and Q.

Let G_T have the actual physical sites as vertices and edges whose positive
distance belongs to T. Suppose a nondecreasing function f satisfies

    e(G_T[S]) <= |S| f(|S|)  for every finite physical S, |S|<=2d.     (EG1)

Then the total internal successes, INCLUDING every previously certified
forced swap FW in PC, satisfy

    W_internal <= 2 (N + 2 W_coarse) f(2d).                         (EG2)

For packets smaller than d use their own s_P and f(2s_P). None of the
coarse or forced work has been omitted.

Proof. For one packet P of size s, split the actual event timeline into
epochs, each containing at most s external arrivals for P. There are at
most 1+floor(m_P/s) nonempty epochs; an empty terminal epoch can be ignored.
Throughout one epoch every P slot belongs to the union U of its s entry
slots and at most s newly arrived slots. Thus |U|<=2s. Every internal
success of this epoch uses a physical edge induced by U. The one-service
premise makes these successes inject into physical edges, even if a slot
leaves and later reenters. EG1 bounds the epoch by 2s f(2s). Summing gives
2(s+m_P)f(2s). Sum packets and use sum s=N and sum m=2W_coarse.

An external event at an epoch boundary is assigned consistently to the
following epoch; its new slot is counted among that epoch's arrivals. The
choice of boundary convention changes neither union-size nor epoch bound.
The epochs are analysis only: no state-dependent gap selection occurs.

## EG2. High-order rough support gives logarithmic physical density

Split T=A disjoint-union B. Assume every integer relation

    sum_(a in A) u_a a + sum_(b in B) v_b b = 0,
    sum |u_a| + sum |v_b| <= 2d

has all v_b=0. Relations internal to A are allowed without restriction.
This allows cancelling parallelograms; it is not a graph-girth assumption.
For each S of v<=2d vertices, the B edges satisfy

    e_B(S) <= (v/2) log_2 v.                                      (EG3)

Proof. In a connected component of the full A/B distance graph on S, choose
a rooted spanning tree. Give each vertex the vector of net B-edge counts
along its tree path. Every edge agrees with this vector labeling: the
corresponding fundamental closed walk has length at most v and hence zero
B coefficients by the hypothesis. An A edge preserves the vector; a B edge
changes it by one signed standard basis vector. Different vertices may
have the SAME vector; injectivity of the lift is unnecessary.

If any B edge remains, choose a B coordinate and integer cut t separating
some labels. All edges crossing the cut are edges of this one B distance,
and form a matching: each physical vertex has at most one neighbor across
the cut, because crossing coordinates must be t,t+1. Therefore crossing
edges <= min(v0,v1). Induct on v. Binary entropy satisfies
v H_2(v0/v)>=2 min(v0,v1), giving EG3. Apply across components using
sum v_i log v_i <= v log v. This proof keeps arbitrary multiplicities of
coincident vector labels and arbitrary A-edge structure.

If A is a subset of the positive dyadic powers, it independently satisfies

    e_A(S) <= v log_2 v.                                         (EG4)

Proof. Split physical sites by parity. Only distance-1 edges cross; their
number is at most 2 min(v_even,v_odd). All remaining dyadic edges live
inside a parity class and dividing by two reduces them to dyadic edges.
If one parity is empty, divide all differences by two until a nontrivial
split appears, unless v=1. Induction with the same entropy inequality gives
EG4. This does not multiply by the number of available dyadic scales.

Combining EG3/EG4 gives f(v)=(3/2)log_2 v and hence

    W_internal <= 3 (N+2 W_coarse) log_2(2d),
    W_fine <= W_coarse + 3 (N+2 W_coarse) log_2(2d).                (EG5)

For A empty the coefficient 3 improves to 1. This pays both unknown gates
and forced internal swaps, rather than bounding only uncertain gates by
binom(d,2). It charges actual external marker arrivals with logarithmic,
not linear, dependence on packet size.

## EG3. A directly applicable bounded-codegree version

If the FULL actual support graph has codegree at most K, then every
v-vertex induced graph satisfies

    2e/v <= (1+sqrt(1+4K(v-1)))/2,
    e <= (v/4)(1+sqrt(1+4K(v-1))).                                (EG6)

Indeed sum_x binom(deg(x),2) <= K binom(v,2); convexity proves EG6.
Thus EG2 gives the unconditional-on-relations packet fee for any legal
matching word whose enlarged support has the proved codegree K:

    W_internal <= ((N+2W_coarse)/2)
                  * (1+sqrt(1+4K(2d-1))).                        (EG7)

This includes the fully paid matching-expander compiler MC, with its
absolute support codegree K=C_23. It is O((N+W_coarse)sqrt(d)); it does
not assert that the compiled support obeys the stronger EG2 relation
hypothesis. Its parent tubes have relations such as 2c-c-c=0.

## EG4. Full costs and the remaining construction problem

All comparisons and scans remain literal. With B_Q=sum_(g in Q)(N-g)_+,

    C_Q <= W_Q+B_Q,    scans_Q=B_Q.

EG5/EG7 bound actual moves and may be substituted here, but neither
reduces B_Q. The original complete word and its exact coarse trajectory
are retained, and W_coarse is the worst bill still to control uniformly.
A coarsened array with repeated colors is not a shorter ordinary input.
In particular EG5 is not a free recursive reduction of N to N/d.

Existing DE selection excludes short mixed relations and allows growing
relation length to be selected with a cutoff. EG5 additionally needs a
MATCHING edge-once word with this FULL support; acquisition can add parents
and break the relation condition. No such gap conversion is silently
claimed here. EG7 already covers the actual MC word; EG5 suggests a new
construction target: paid matching acquisition preserving logarithmic
hereditary edge density, or a tube-aware hereditary density theorem.

The lattice edge proof is given self-containedly above. A primary source
for the broader edge-isoperimetry context is Ahlswede--Bezrukov (1995),
Edge isoperimetric theorems for integer point arrays,
https://doi.org/10.1016/0893-9659(95)00015-I . No external theorem is needed
for EG1--EG7 and no originality is claimed for grid isoperimetry itself.

The useful interface, already present in PD6, is the actual-history epoch conversion from hereditary
physical edge sparsity to a fee for moving rank packets, including all FW.
Final matching upper/lower asymptotics remain open.

## EG5. Independent finite verification

New checker scratch-agent-oct27-algebra-global-dynamic-packet-check.py and
its same-prefix audit.json exercise 33,512 actual complete matching
histories at N=2,...,7, generated by real paid2g/3g acquisition and ending
in gap1. They verify physical edge one-service, 525,858 packet ledgers,
767,166 epoch union/edge injections, and the bounded-codegree fee. Actual
whole-history totals are191,080 moves,736,248 key comparisons,650,324
scans. Additional22,802 finite spread-set tests check dyadic density.
These are independent finite checks of the stated general proofs, not a
proof by extrapolation and not a numerical optimality claim.
