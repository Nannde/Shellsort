# Prefix-compatible extraction of an ascending multi-stage router

2026-10-11. Independent note; registered files and shared manuscript
unchanged. This proves a same-input successful-move lower for an ascending
run with an EXACT no-op-prefix compatibility criterion. It allows
nontrivial smaller-gap prefixes. It does not extract such a run from
every word, nor prove a universal super-N-log-N lower.

## 1. The prefix semigroup criterion

On N positions let Q have an arbitrary prefix P, followed by consecutive
complete passes

    H,H+1,...,H+L-1,

where 1<=L<=H and H+L<=N. Any suffix may follow. Let S(P) be the additive
semigroup of nonnegative sums of the prefix gaps, restricted to positive
integers less than H+L. Repeated prefix gaps do not change this semigroup.
Define the forbidden set

    F(H,L)=[1,L-1] union [H,H+L-1].              (AR1)

Empty intervals are omitted.

**Ascending extraction theorem.** If S(P) intersects F(H,L) trivially,
there is ONE original N-token permutation such that every prefix pass
is inert, and the selected ascending pass H+j has exactly L-j actual
successful moves, for j=0,...,L-1. Consequently

    W_Q>=L(L+1)/2.                              (AR2)

The criterion is also necessary for the particular no-op-prefix entrance
template defined below. This necessity is not an impossibility claim
for all source choices or for active prefixes which might reach a useful
state by another trajectory.

## 2. The entrance template and its exact joint realizability

Work first on n=H+L positions. The participating tokens occupy two short
runs U_i at position i and V_i at position H+i, 0<=i<L. Prescribe their
TOTAL relative rank order by local labels

    label(U_i)=2L-1-2i,
    label(V_i)=2L-2-2i.                         (AR3)

The n-2L middle positions contain filler tokens. Their global ranks are
to be determined. Each complete gap-g prefix pass is inert exactly when
all its input chains are increasing. Impose the forward constraints
x_i<x_(i+g) for every i,i+g<n and g occurring in P.

These forward constraints form a DAG. Its reachability is precisely

    i reaches j iff j-i belongs to S(P).

Indeed any path sums prefix gaps; conversely a nonnegative representation
of j-i gives an increasing path whose intermediate positions stay between
i and j and therefore inside [0,n).

Within either participating run, earlier physical position has higher
required label. These required inversions have differences [1,L-1].
Across the runs, U_i has higher required label than V_k iff k>=i, with
physical difference H+k-i. Thus the required inverted participant
physical differences are EXACTLY F(H,L). If S(P) intersects F, a prefix
path forces the opposite rank order, making the no-op entrance impossible.

Conversely, suppose the intersection is empty. Every prefix-poset relation
between participants agrees with their prescribed label order. Add arcs
that totally order participants by increasing label. The resulting graph
is still acyclic: any hypothetical cycle containing these new arcs can
be compressed into old-poset paths between participants and new order
arcs. Each old path moves forward in the label order, and each new arc
moves strictly forward, so the compressed cycle cannot close. A cycle
with no new arc was already impossible.

Topologically order the enlarged graph and assign all n global ranks
0,...,n-1 in that order. This simultaneously realizes every prefix chain
order and AR3. Fill positions n,...,N-1 with identity ranks n,...,N-1.
All cross-padding pairs are increasing, so every original prefix pass,
including gaps extending into padding, is inert on the full array.
This is one original global rank assignment satisfying ALL chosen target
stages, not independently optimized matchings for separate stages.

The participants need NOT have consecutive GLOBAL ranks: some fillers
may lie between them in rank. We use their relative labels to establish
actual comparisons and cost, not a global rank-span-one assumption.

## 3. The complete actual ascending trajectory

At entrance to selected stage H+j, j=0,...,L-1, the labels actually at
participating positions are

    u_i(j)=2L-1-2i-min(j,L-i),
    v_k(j)=2L-2-2k+min(j,k+1).                  (AR4)

The filler positions are unchanged. Since n=H+L<=2H<=2(H+j), each
nontrivial target chain inside the local block has exactly two vertices.
Its possible comparisons are precisely

    (i,H+j+i), 0<=i<L-j.

They involve U_i and V_(i+j), whose actual entrance labels are

    u_i(j)=2L-1-2i-j,
    v_(i+j)(j)=2L-2-2i-j=u_i(j)-1.              (AR5)

They are therefore inverted for EVERY global rank assignment realizing
AR3. These pairs are disjoint, so each exchanges once. No filler belongs
to a target comparator; padding participates only in already-ordered
chain extensions. Thus the actual complete target pass has exactly L-j
successes and exchanges only these participant pairs. Substitution after
those swaps gives AR4 at j+1. This proves the full same-input trajectory
and AR2 by induction.

Every event swaps neighboring participant labels. These labels identify
ACTUAL tokens, although they are not necessarily consecutive global ranks.
A participant-neighbor episode is their actual reversed physical order.
The selected swaps have disjoint label endpoints, so a newly born episode
cannot die in another target swap within that same pass. Each successful
event directly pays one distinct actual episode. Repeated label edges
can contribute again only after real death and regeneration. The total
selected payment is L(L+1)/2, with no copied reserve.

After all targets the participant labels are reverse(0,...,L-1) on the
left and reverse(L,...,2L-1) on the right. Their initial neighbor reserve
is L and final unpaid reserve is 2L-2, hence the exact participating
birth/death ledger gives

    D=L(L+1)/2,
    B=D+L-2,
    D-B=L-(2L-2).                               (AR6)

Final surviving episodes are not added to AR2 as hypothetical payments.
Additional global-adjacent episode behavior involving fillers is not
needed or claimed.

## 4. Useful extractable prefix families

If a distinct-gap word contains the consecutive ascending run above and
EVERY earlier gap is greater than H, then no earlier gap can belong to
[H,H+L-1], since all those distinct gaps appear in the chosen run. Thus
every prefix gap is at least H+L and S(P) is empty below H+L. The theorem
applies automatically. This localized gadget explains why a short run
can be prefix-compatible even though the full-size reversed-Y entrance
might have been changed by earlier gaps.

This statement needs the distinct-gap or no-earlier-target occurrence
condition. A repeated earlier target gap invalidates the argument.
More generally any prefix semigroup avoiding AR1 is allowed; it may
contain smaller gaps.

Concrete infinite smaller-gap-prefix family: put H=3L and N=4L. Use
any prefix whose gaps are multiples of 2L, then the ascending run
3L,3L+1,...,4L-1, followed by any suffix. Below N, its semigroup contains
only 2L, which avoids [1,L-1] and [3L,4L-1]. An explicit global rank
assignment, by physical blocks of length L, is

    block 0: L+(2L-1,2L-3,...,1),
    block 1: (0,1,...,L-1),
    block 2: (3L,3L+1,...,4L-1),
    block 3: L+(2L-2,2L-4,...,0).

It is already 2L-sorted, so its smaller-gap prefix is inert. Participants
here DO have consecutive global ranks. The actual ascending run pays
L(L+1)/2=Omega(N^2). A full-gap word can be formed by putting gap 2L
first, this run next, and all omitted gaps in any suffix; earlier smaller
gap use therefore does not automatically destroy ascending extraction.

For a general family with L>=alpha*N and a compatible prefix, AR2
implies a quadratic worst successful-move lower. Smaller L gives the
explicit L^2 budget. The compatibility criterion alone does not force
such a run in an arbitrary ordering, and prefixes with sufficiently
large additive closure can exclude this entrance template.

## 5. Audit

Run python verify_agent_ascending_prefix_router_61.py. It checks semigroup
compatibility against acyclicity of the actual prefix constraints plus
participant order, constructs a global topological rank assignment, and
executes the prefix and every complete target pass. It checks actual
event labels, births/deaths and the fixed multi-stage input, as well as
the explicit infinite smaller-prefix example. No finite search is used
to infer an arbitrary-order universal lower.
