# Component-local Phi plus a fixed forest coefficient still fails color drift

2026-10-14. Root alone. All-size counterexample for the SPECIFIC
candidate CmpPhi+C rho, with coefficient1 on CmpPhi and any fixed C.
Not Lean-verified. No claim against all component potentials, other
Phi coefficients or a multistep/initial-only comparison.

## Candidate and a connected two-scale numerical graph

For the CURRENT available inverse graph, discard isolated vertices,
partition into connected components, and sum395's complete-graph Phi
using the actual ranks restricted to each component. Call this CmpPhi.
Let rho=|active vertices|−|nontrivial components|, the graphic forest
rank. Since inverse edges only disappear, rho never increases. Both
CmpPhi and rho have linear initial bounds. The intended payment
candidate was CmpPhi+C rho; bounded tests through H4 had not rejected
C=1, but are superseded by the construction below.

Fix m>=2 and M>=2. There are P=m+M+1 left keys and Q=m+M right
keys. Use these local distinct numeric ranks0,...,P+Q−1:

- a bridge left key B=2m+2M;
- m active left keys A_i=2i+1,0<=i<m;
- M regular high left keys U_t=2m+M+t,0<=t<M;
- m active right keys R_j=2j,0<=j<m;
- M high right keys V_s=2m+s,0<=s<M.

The available graph includes all A_i--R_j pairs, all U_t--V_s
pairs, and all bridge-to-right pairs. There are also A_i--V_s pairs,
but these are numerically ordered and stay inert. U_t--R_j pairs are
UNAVAILABLE. The current inverse graph consists of j<=i active edges,
the entire M-by-M high block, and the bridge to all right keys. It is
connected and every vertex is active. Give every available edge its
own color; below this law is embedded literally into macro diagonals.

Initially CmpPhi is therefore the complete Phi on ALL P+Q keys. Let
G0 be the sum over current available inverse edges of1 minus the
individual complete-Phi drop, before recomputing components.397 gives

    G0=sum_(t,j)[delta_(U_t,R_j)−1],

since precisely those M m inverted complete-graph edges are missing.

## A quantitative lower on the missing-edge deficit

At thresholds n=2m+r,1<=r<=M, every missing edge crosses n and the
complete harmonic denominator is at most M+m. This contributes at
least m M²/(M+m) to the sum of missing-edge delta values.
At n=2m+M+t,1<=t<=M, exactly m(M−t) missing edges cross n,
with denominator M+m, contributing m M(M−1)/(2(M+m)). These ranges
are disjoint; all other thresholds contribute nonnegative quantities.
Subtracting the number M m of missing edges proves

    G0 >= m M (M−2m−1)/(2(M+m)).

This bound can be negative at small parameters; the exact defect may
still be positive there. We use it asymptotically with M=m^3.

## Recomputing components cannot cancel the dominant deficit

Let Gcmp=sum_e[1−CmpPhi(x)+CmpPhi(T_e x)] over all initially inverse
edge colors. We must NOT assume component recomputation only raises
the potential; it can also lower it. Bound that lowering explicitly.

1. For A_i--R_j swaps the bridge still touches every right vertex.
   The only retirements are one or two active left keys when j=0.
   These retired keys have rank0 or1, so they have no complete cross
   inversions, and removing these smallest left keys changes no
   remaining left rank index in Phi. Recomputed CmpPhi equals full Phi.
2. For U_t--V_s swaps the graph stays connected except that the selected
   regular left retires when s=0. That key now has value2m and its
   only complete inversions are with the m active right keys, with
   left rank index M+1. Removing its row loses m/(M+1), while shifts
   of lower rows can only increase their Phi. Across these M cases,
   total recomputation loss is less than m.
3. For B--V_s with s>0, only the highest-valued right vertex retires;
   its complete inversion contribution is0 and all other indices are
   unchanged. For s=0, the graph may split, but the remaining high
   block is a complete separated M-by-(M−1) component. Its Phi alone
   is2M−1−h_M. The full Phi of the post-state is less than P+Q,
   so the recomputation loss is at most2m+2+h_M.
4. For each of the m B--R_j colors, the complete separated M-by-M high
   component survives with Phi2M−h_M. Thus the loss is at most2m+1+h_M.

The last two cases are at most m+1 exceptional bridge colors. In all,

    Gcmp >= G0−L,  L=m+(m+1)(2m+3+h_M).

This is a signed bound on the SAME-state full-color sum. No input
supremum or independently maximal component is introduced.

## Exact forest-rank decline and divergence of the required coefficient

Every selected color has one successful edge. Summing rho's decline
over those candidates gives exactly

    sum_e[rho(x)−rho(T_e x)]=2M+4m+2.

The four edge classes above contribute2m−1, M, M+1 and2m+2 respectively.
The bridge-to-smallest-active-right case retires three vertices and
splits the surviving graph into two nontrivial components, for rank
drop4; the other bridge-to-active colors have rank drop2. Each split
and retirement is counted only on that candidate's actual post-state.

Set M=m^3. The two lower bounds and the exact forest sum imply

    Gcmp/(sum_e Delta_e rho) >= m/4−O(1) ->infinity.

Thus for every fixed C>=0, some legitimate initial state has

    sum_e[1−(CmpPhi+C rho)(x)+(CmpPhi+C rho)(T_e x)]>0.

After dividing by the number of active colors, this is a positive
conditional mean payment deficit under the actual uniform color law.
The fixed-coefficient component/forest candidate is FALSE, despite
its linear initial budget and small finite tests.
The proof fixes coefficient1 on CmpPhi; it does not establish a
counterexample to a CmpPhi+C rho with an arbitrary larger coefficient
a, nonlinear local weights, a multilevel decomposition, or an
initial-only expectation upper. No superlinear total cost follows.

## Literal legal macro embedding with distinct differences

The colored graph is not merely abstract. Let n=P+Q, and order the
physical participant slots as B, then all A_i, all R_j, all U_t,
and all V_s. Give the slot at ordinal r the common side coordinate

    q_r=2n r^2+r, 0<=r<n, and take H=q_(n−1)+1.

Put a left or right participant at its stated coordinate on that
side. Then A_i are before R_j, U_t are after R_j and before V_s,
and B is before every right slot. The macro condition left<=right
is exactly the available/inert graph above. Distinct positive
coordinate differences are unique: modulo2n a difference determines
r−s in1,...,n−1, and division then determines r+s. Thus every
participant edge uses a different macro color.

Shift all participant values by H−P. Fill unoccupied left slots with
0,...,H−P−1 and unoccupied right slots with H−P+n,...,2H−1, each once.
Those dummy left/right keys are below/above every participant and
are permanently numerically inert. Complete standard insertion gaps
H+d have chain length at most2, so every active color reproduces the
single edge exactly. The current inverse graph and component budgets
ignore these isolated dummies. Uniform full color order restricts to
the uniform active-edge law without altering the process.

The spatial scale is polynomial (H=O(n^3)); efficiency of this
counterexample embedding is not needed for the unbounded coefficient
claim. It is one ordinary fixed input and a legal input-independent
macro color law for each parameter, without adaptive source changes.

## Independent checks and remaining research

The verifier separately uses current numeric component graphs and
weighted-pair Phi, checks the exact forest-rank sum and loss bound,
and tests larger constructed states by exact threshold arithmetic.
Small literal full arrays run standard insertion; coordinate-difference
uniqueness and every fixed-coefficient divergence bound are checked
separately. Finite checks do not supply the all-size impossibility.

The candidate failed because a locally complete component can remain
connected through a narrow bridge while large rank pools suppress
another substructure's Phi payment. Connected components alone are
too coarse for that local one-step proof.397's signed exports/rebates
and402's inversion-cover theorem remain valid. The general macro
linear mean, full-word deterministic transfer, main matching bounds
and secondary uniform-INPUT expected TOTAL NlogN remain OPEN/ACTIVE.

Completed audit:seven exact connected graph states and5957 numerical
component transitions, including recomputation losses and forest rank;
four initial pair/threshold Phi crosschecks;three literal distinct-
difference macro geometries and57 standard insertion transitions;
101 explicit growing-coefficient bounds. All final checks passed.
The coefficient1 candidate is disproved by the symbolic bounds;
the finite tests do not establish a broader negative claim.
