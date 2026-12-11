# Continuation through296: sparse square-entry gate

2026-10-11. Read scratch-root-continuation-through-295.md for all earlier
results and boundaries. The latest user says all future work must be done
by Root alone. Do not spawn or resume subagents. None were used this turn.
No running shell jobs. Goal ACTIVE; final all-fixed-word complexity NOT
solved. Poonen comparison lower vs Pratt upper still leaves the gap.

The previous goal turn was PROGRESS: independent proofs, actual-state
verification, and registration of296. No blocker, no pause, no completion.

Current registration: main through296; ledger147; three indexes synced.
Latest aggregate scratch-root-sections-174-296-audit.json.
427 matched displays/unique tags,454 source-hash rows,zero controls.
Registered sources immutable; corrections in new notes. No Lean sources
or high-school guides. New results not Lean-verified.

New independent note: scratch-root-sparse-square-entry.md.
Verifier: verify_root_sparse_square_entry.py.
Audit: scratch-root-sparse-square-entry-audit.json.

Main positive theorem: For any r>=2,d>=1, an actual input both
d*r^2-sorted and d*(r+1)-sorted is completed inside every d-chain by
word(dr,d), with W<=2 floor[N(r^2-1)/6] and comparisons adding the
two scan counts. First dr-chain has local r/r+1 constraints because
d*r*(r+1) is a multiple of the retained small anchor. The next d-chain
has r/r+1 constraints after the real first pass. Apply287 twice.

This replaces the entire interval entry of295 by TWO anchors, one small.
At d1, K=r², the cost is O(NK), on all inputs in the stated entry class.
No sharp two-pass coefficient claimed. r2 matches old local(2,1) case.

Initial Inv of that entry class can be Theta(Nr³), from290 with
k=r+1,t=r-1,p=r². Exact source x_((r+1)a+s)=(r+1)a-(r²-2)s gives
Inv=N*r(r-1)(r+2)/6-(r+1)r(r-1)(r+2)(r²-3)/24 for N=(r+1)M,
M>=r(r-1). Router cost/reserve<=4(r+1)/(r(r+2))->0.

Two scoped cost barriers were proved, NOT broader impossibilities:
1. A direct q=r+1 pass from Fix(K=r²) can cost Omega(N²/q).
   General coprimeK,q source x_(Ka+s)=sL+a, N=KqT,L=qT,T>=2,
   has Wq>=q*T(T-1)*K(K-1)/4>=N²/(16q). Each q-chain consists
   of T complete cycles of all K residues; cross-cycle inversions give
   the bound. Does not survive arbitrary prep automatically.
2. Literal growing-base product closure is too expensive. A={K,...,K+r},
   r>=c sqrtK,r<K: its distinct five-fold products number>=c'K^(9/4).
   Ordered tuples=(r+1)^5; any P has <=tau(P)^4 representations;
   elementary tau(P)<=C P^(1/80), P<=(2K)^5, proves it.
   For K~logN/loglogN all products are o(N); scans alone cost
   Omega(NK^(9/4))>Poonen target NK². Only words including the ENTIRE
   product layer are excluded, not sparse selected products/general gaps.

Checks:81 uniform actual two-pass routes,9 actual sharp sources,
51 direct-anchor counterinputs,5 finite multiplicity cases. Asymptotic
product result is analytic, not inferred from these small enumerations.

Next real task: on Fix(r²) for r²~log n/loglogn, construct a common
sparse multiscale prefix producing r+1-sortedness at O(n logn/loglogn)
comparison cost (then296 gives the desired merger-scale sufficient gate),
or show a meaningful obstacle using true histories. This is conditional
and unresolved. Avoid calling the small anchor free, assuming a full
product DAG is cheap, or interpreting the router itself as a global
algorithm. Whole objective remains arbitrary fixed words, all lengths,
both moves/comparisons and actual prefix cost.

One-shot registration helpers are not idempotent; do not rerun.
