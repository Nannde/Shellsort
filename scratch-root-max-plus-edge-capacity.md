# Exact edge-history envelopes, terminal move domination, and universal low-height capacities

2026-10-11. Root independent continuation after section280. No Lean verification. The unrestricted optimal Shellsort asymptotics remain unresolved. The full move-only Omega(NlogN) baseline already exists at section187; the results here concern the restricted two-sorted merger, and do not replace that baseline.

## 1. Model and the terminal cost profile

Reuse the proved two-sorted integer fold. For odd q=2r+1 and current signed edge e,

    d=floor((e+r)/q), E_q(e)=(-1)^d(e-qd), a_q(e)=|d|.

For a fixed word ending in1, A_w(e) is the cumulative gross fee along this actual edge trajectory. It is even, A(0)=0, A(e)>0 for e!=0, A(e) congruent e modulo2, and adjacent values differ by exactly1 in magnitude. Even passes are inert on two-sorted inputs. Once an odd gap has been executed, any later odd gap at least as large is inert. Thus arbitrary-order repeated merger words normalize to strictly descending odd words ending in1 with exactly the same moves.

For any tail v ending in1, if q=2R-1 and R>=2, its terminal fee after q on an edge s with |s|<=R is A_v(s) for |s|<R, and1+A_v(R-1) at |s|=R. Lipschitzness gives

    A_v(R)<=1+A_v(R-1).

Consequently deleting this q never increases the whole terminal move cost on any current rankpath supported in [-R,R]. At the start of a length2m or2m+1 merger one can delete the nonterminal gap2m-1. After a preceding odd p-pass, the current edge range is bounded by R=(p-1)/2, so the nonterminal gap p-2 can likewise be deleted. Iterating yields a move-optimal normal form with initial nonterminal gap at most2m-3, and consecutive odd gaps separated by at least4, except for the necessary final gap1. This is terminal move domination, not an equality of intermediate arrays or a proved comparison rewrite. The tail-ending-in1 hypothesis is essential.

## 2. A lossless max-plus state for scalar peak feasibility

Fix starting edges e=0,...,M. At one common prefix h, let z_h(e)=|E_h(e)| and c_h(e) be its actual cumulative gross fee. Define

    H_h(s)=max{c_h(e):z_h(e)=s}, 0<=s<=R_h.

The initial H is zero on0,...,M. Because each absolute fold maps a full integer radius interval onto a full smaller radius interval, all these states are represented. Its exact update is

    H_(hq)(u)=max_(s:|E_q(s)|=u)[H_h(s)+a_q(s)].

For every common tail v,

    max_(0<=e<=M) A_(hv)(e)=max_s[H_h(s)+A_v(s)].

In particular forcing the terminal gap1 gives max_s(H_h(s)+s). This compressed state retains the most expensive actual preimage at every current edge. It is not reset to uniform or to a reachable support alone. It exactly decides a scalar peak budget; the initial-edge occupation/prefix-area data needed for the entire worst-move functional are additional information, so no full worst-move oracle is claimed from H alone.

A safe residual cut is H(s)+need(s)<=K, where need(0)=0, need(s)=1 for odd positive s,2 for even positive s. It follows from positivity and terminal parity of A_v. If the remaining cutoff is q and two histories have the same H and q, their future peak feasibility is identical; memoizing only fully exhausted infeasible states is therefore sound. A node-budget exhaustion remains unknown and is never cached as a proved failure.

## 3. Universal capacities at fixed heights zero through four

Let c_a=(3^a-1)/2. Define P_a(w)=max{L:max_(0<=e<=L)A_w(e)<=a}. For any fixed test prefix0,...,M, every gap at least2M+1 is inert throughout: |E_q(e)| never exceeds the initial M. Therefore, after normalizing, ALL positive-integer words reduce on this test prefix to subsets of odd gaps3,...,2M-1 followed by1.

The independent original-edge DFS enumerates that full domain. Its only cuts are the proved residual parity bound and removal of literal inert passes; it keeps all original edges and all paid fees. Testing M=c_a+1 gives:

| a | critical radius c_a | first impossible radius M | largest tested gap | exhaustive nodes |
|---:|---:|---:|---:|---:|
|0|0|1|1|1|
|1|1|2|3|1|
|2|4|5|9|9|
|3|13|14|27|261|
|4|40|41|81|189953|

Every listed first-impossible instance is completely exhausted with no feasible word. This proves P_a(w)<=c_a for every finite merger word, at these five FIXED heights, independent of its original largest gap, order or length. Descending powers of3 attain equality. This is not a theorem for arbitrary a.

The height2 bound also has a short analytic proof: a profile at most2 on1,...,5 would have fees1 at3 and5, contradicting the geometric fee-one separation proved in the companion note.

These fixed capacities have a further universal finite implication. If a prefix0,...,L has maximum h<=4, then L<=40. All larger gaps are inert on that prefix, so exhaustive checks for L=1,...,40 cover every possible word and prefix of height at most4. A second full-domain DFS, with the same sound residual cut, confirms the last-maximum, endpoint, and both low-suffix inequalities in this entire fixed-height range. They are the equations from the first-exceedance note; the universal claim at heights above4 remains open.

## 4. Certified history reserve gates

Suppose a<=4 is certified and R>=c_a+1. If H(s)>=K-a for every s=1,...,c_a+1, then every feasible common tail would have A_v(s)<=a on that prefix, contradicting its certified capacity. This is an exact infeasibility gate using paid history on actual preimages.

The companion critical-profile certificate further proves that on0,...,c_a a budget a forces the balanced-ternary profile T(s). Thus, if H(s)>=K-a on all s=1,...,c_a, any feasible tail must have A_v(s)=T(s) there. If some H(s)+T(s)>K, the branch is infeasible. The fee-one characterization also forces the tail's gaps1,3,...,3^(a-1), and forbids odd gaps between any such coin e and2e+1. These gates are downstream of the independently established lower-level certificates; the level-five search never assumes level-five capacity.

## 5. Remaining boundary

The complete capacity theorem here stops at a=4. A max-plus/memoized level-five search at M122 and an independent SMT encoding both reached explicit resource limits; their outcomes are incomplete/unknown, not infeasibility. The known pure-three word is feasible at M121. New domination and reserve gates justify a smaller future search space, but do not close the universal induction.

The written verifier independently checks signed original-edge trajectories against the H update, small full-subset feasibility against both C++ solvers, the low-height certificates and witnesses, and terminal move domination. Registered sources are preserved. No final goal-completion claim is made.
