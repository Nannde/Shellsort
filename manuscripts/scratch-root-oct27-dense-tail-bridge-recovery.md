# Dense-tail bridge recovery: corrected entry contracts and paid compilation

2026-10-27. Solo; unregistered; not Lean verified. This note supersedes
the dense-tail obstruction claimed in the recent first-bridge notes.
It reuses the inversion-span barrier of §387 and the October19 pointwise
parent compiler; neither is claimed as a new theorem here.

## 1. The entry classes were conflated

Fix(H) means only x_i<x_(i+H). DenseTail(H) means ALL orders h>=H,
equivalently no inversion has physical span >=H. They are different.

The recent three-residue source, N=6kg, H=3g, is exactly
x_(bg+r)=(b mod3)(2kg)+floor(b/3)g+r,
0<=b<6k, 0<=r<g.
Each g-runner is LOW,MIDDLE,HIGH repeated in that order. Its exact
g-insertion fee is g*3*binom(2k,2)=g(6k^2-3k).
For k>=2, however, x_(2g)=4kg>x_(6g)=2g: it violates the 4g-order,
which belongs to the claimed dense tail >=3g.
Thus it proves an expensive Fix(3g) bridge, NOT an expensive DenseTail(3g)
bridge. The earlier contrary statement and its proposed obstruction to
dense-tail schedules are withdrawn.

## 2. Direct bridge from a dense tail

Let the ACTUAL entry lie in DenseTail(H), 1<=g<H<=N.
Every inversion within a g-chain has separation jg<H. Full insertion
counts precisely the entry chain inversions. Consequently
    W_g(x) <= U(N,H,g):=sum_(j=1)^floor((H-1)/g) (N-jg)_+
            <= N floor((H-1)/g).
Also C_g<=W_g+N-g and scans_g=N-g.
For any fixed R>=1 and g>=H/R this pays O_R(N) for a genuine first
smaller gap, with no need for a smaller retained stencil support.
In particular g=ceil(H/3) has W_g<2N (when g<H).
This does not prove that its output has a dense tail starting at g.
Acquiring ONE gap and acquiring EVERY greater gap remain separate tasks.

## 3. A cheaper complete bridge for arbitrary H/g

Replace a direct request g by acquire(g), with
    acquire(h):
        if h>=H or h already executed in this module: return
        acquire(2h)
        acquire(3h)
        execute full insertion at h
Every h>=H really is already held; this is the only skipped entry order.
Each executed pass has its 2h and3h orders, hence is actually matching.
Every executed gap is a multiple of g, so all exchanges stay within the
original g-runners. Each such inverted exchange decreases the original
runner inversion count by at least one. The terminal g-sort sorts the same
runner multisets. Thus for EVERY allowed input
    F_compiled(x)=F_g(x),   W_compiled(x)<=W_g(x).
The number of executed passes is exactly
    P(H,g)=#{(a,b)>=0 : 2^a 3^b g < H}.
Unique factorization ensures there is no duplicate gap in that count.
With R=H/g>1,
    P(H,g) <= (1+log_2 R)(1+log_3 R).
Let S(H,g)=sum_(2^a3^bg<H)(N-2^a3^bg).
Then on the same input
    W_compiled <= min(U(N,H,g), floor(N/2) P(H,g)),
    C_compiled <= W_compiled+S(H,g),
    scans_compiled = S(H,g).
This is O(N(1+log R)^2) TOTAL including every new pass.

An arbitrary common suffix has IDENTICAL states and costs after this
replacement, because the original pass boundary agrees exactly.
The old prefix is literally retained and paid. If R_old and R_new denote
the sums of nonroot minimum records of the direct and compiled modules,
    Delta C = Delta W + S(H,g)-(N-g)+R_old-R_new.
In particular Delta C<=S(H,g), but no pointwise comparison dominance is
claimed. Moves do have the pointwise nonincrease just proved.

The least retained generator argument only says one particular stencil
cannot introduce a smaller generator. It does not preclude parent-ready
scale crossings: if DenseTail(H) holds, g=ceil(H/2) has true2g/3g parents
already held. More generally the module above crosses arbitrary ratios
by actually executing the necessary parents.

## 4. What remains after the valid bridge

A bridge achieves g-order at the stated cost, not a complete new dense
tail, a uniform low displacement window, or an improved final sorting
order. Iterating fully completed smooth barriers is already subject to the
project's earlier lower results. The open constructive work is a fixed
interleaving that obtains useful joint orders more cheaply than those
completed barriers, with a SAME-input total bound. A new obstruction
must use its actual retained entry class, not the weaker Fix(H) class.

The recent LCA four-kernel idea is also not new: §334 UT6--7 already gives,
for J=[lo,hi) split at m,
    1{lo<=b<m<=a<hi}
      =K_(m-1,m)-K_(lo-1,m)-K_(m-1,hi)+K_(lo-1,hi),
where K_(u,v)=1{b<=u,a>=v}. This has coefficient norm <=4 and partitions
all distinct rank pairs. It disproves any inference that finite linear
variation for the other canonical rule rules out ALL signed rank bases.
Its unresolved difficulty is actual external flux/occupation, already
spelled out in §334, not existence of a four-term representation.

The recent endpoint/scan tradeoff is a weaker rewriting of C<=W+B:
a universal comparison lower L_N directly implies max W+B>=L_N, without
the factor2 or the endpoint proxy. This is an existing elementary
consequence, not a new asymptotic lower. In particular a common worst-case
W=O(NlogN), B=O(NlogN) construction is already excluded; moves-only and
comparison optimization must remain distinct.

## 5. Fresh independent verification

scratch_root_oct27_dense_tail_bridge_recovery.py runs literal insertion,
independently enumerates each dense-tail entry, checks parents before
EVERY compiled pass and matching at actual microexchanges, compares direct
and compiled endpoints and fees, and retains paid larger-input prefixes.
Results:
- 10,719 exhaustive dense-tail sources through N7;
- 54,959 direct-versus-compiled bridge cases and110,809 compiled passes;
- 144 larger bridge histories through N97, including paid actual prefixes;
- 24 three-residue source/formula checks, explicitly rejecting dense-tail
  membership for every tested k>=2;
- 163,625 LCA four-rectangle checks on all rank pairs through N34.

No frozen validator or registration was rerun. These finite checks do not
prove a new asymptotic upper: all-size bounds above follow from the
inversion-span count and original-runner inversion descent.
Goal remains ACTIVE. This is a correction and a usable paid construction
interface, not the final optimal-complexity result.

