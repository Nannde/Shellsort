# Canonical terminal-cost quotients and a backward proof of capacity five

2026-10-11. Root independent continuation. No Lean verification or all-height/asymptotic optimality claim. This work concerns common fixed insertion mergers on two-sorted inputs. Standard arbitrary-input Shellsort remains the long-term objective.

## 1. An exact global finite representation of terminal move cost

Let w=[q]+v be any odd word ending in1, q=2r+1. Its tail fee B=A_v is even. For every integer e, centered division d=floor((e+r)/q) leaves u=e-qd in[-r,r]. The exact edge action gives

    A_w(e)=|d|+B(u).

Thus the pair consisting of q and the finite center values B(0),...,B(r) determines the ENTIRE integer terminal-cost profile, not merely its values on tested inputs. Since A_w(e)=B(e) on0,...,r, the pair may be read from the current profile itself.

For e>=0 the quotient is nonnegative, and

    A_w(e+q)=A_w(e)+1,     lim_(e->infinity) A_w(e)/e=1/q.

The leading gap is recoverable from this slope. Therefore two such terminal words have equal all-integer fees iff their leading gaps and finite center curves agree. Any common odd prefix h then has equal cumulative terminal fees, because its paid action is the same and its last current edge is inserted into the equal tail profiles. This is a precise left-context congruence for terminal move costs on two-sorted states. It is not a statement of intermediate-array equality, comparison equivalence, or a general right-context quotient for partial sorting words.

A formal generating function follows without approximation:

    sum_(e>=0) z^e t^(A_w(e))
      = [sum_(a=0)^(q-1) z^a t^(A_w(a))]/(1-t*z^q).

The numerator's second half is the reflected center with fee1. This generates integer-edge fees; it is not the full permutation risk partition, whose path occupation weights must still be supplied.

## 2. Exact backward first-failure pruning

Construct a descending word backwards, starting at the necessary tail[1]. If the current tail profile first exceeds a common peak budget K at f, every new earlier gap q>=2f+1 is inert on f. Every still earlier gap is even larger and is also inert there. Hence no such prefix can repair that failure. Every feasible extension must start with

    q<=2f-1.

This holds also for nonconstant budgets b(e), with f the first edge where A(e)>b(e). It uses the current ACTUAL tail profile, not a guessed capacity.

For peak feasibility on0,...,M, all gaps>=2M+1 are inert on these edges throughout. The proven terminal domination rule allows deleting initial2M-1 and consecutive odd gaps of difference2, except necessary final1. Thus one may completely search move-dominated normal forms by choosing next larger q in

    [top+4, min(2f-1,2M-3)],

with the exceptional first choice top1 using lower endpoint3. Every branch computes the exact scalar fold, and a node budget returns unknown. The search is finite, but this is not a polynomial-time general algorithm.

Memoization uses the canonical key(top,A(0),...,A(floor(top/2))). Those center values reconstruct all other fees by section1. It is therefore exact even beyond the test radius and in every later prepended context. In generated failed states the center is within the budget, since the new radius lies below the previous first bad point; byte encoding in the supplied fixed small-height searches is lossless. Unknown branches are never marked exhausted.

## 3. Complete fifth-height capacity

The nonmemoized backward solver on M122,K5 completely exhausts18,267,324 nodes, including13,098,209 dead leaves, and finds no feasible word. An independently structured memoized solver proves the same result in1,163,093 visits, with444,188 exact congruence hits and718,905 distinct failed profiles. Neither solver assumes any fifth-height capacity, lastmax inequality, critical ternary shape or first-record deficit.

Since the domination normal form represents a no-more-expensive word for EVERY original word, infeasibility in this search gives the universal fixed-height theorem

    P_5(w)<=121, equivalently max_(0<=e<=122)A_w(e)>=6.

The pure-three word(81,27,9,3,1) is feasible through121, so the capacity is sharp. Combined with the earlier independently certified levels, P_h<=c_h=(3^h-1)/2 is now proved for0<=h<=5. No assertion is made for h>=6.

## 4. Capacity and last-maximum bounds are equivalent at each height

This equivalence is analytic and holds for any proposed constant C at one fixed height H. Suppose every odd terminal word has P_H<=C. Take ANY tail profile B whose maximum on0,...,r is H, last attained at T. Prepend q=2r+1. Centered division and the exact first-exceedance formula, which needs no descending hypothesis, give

    P_H([2r+1]+v)=2r-T.

The universal capacity therefore forces2r-T<=C. Conversely, if this lastmax bound holds for every tail prefix of height H, any terminal word with P_H=L has lastmax T<=L on its entire safe prefix, so L<=2L-T<=C. Thus capacity and lastmax at the same height are equivalent when quantified over all words.

For C=c_H this equivalence immediately extends the universal lastmax bound to H5, with no extra enumeration of every prefix. It also proves both previously unresolved negative-half suffix inequalities at H<=5. Indeed prepend2r+1 and stop at L=q-j. If max_(j<=u<=r)B(u)=H-1, the resulting prefix has maximum H last attained at q-V, where V is the first suffix index of height H-1. If the suffix maximum is at most H-2, the last H remains at T. Applying the new universal lastmax bound gives exactly

    2r+1-2j+V<=c_H,     4r+2-2j-T<=c_H.

This does not complete an all-height induction: at larger H it is the same unsolved capacity problem in an equivalent form. It clarifies why proving those same-height suffix statements cannot be treated as an independent free assumption.

## 5. Scope and checks

The verifier checks the global center representation, quasiperiod and rational generating identity against direct signed trajectories; equivalent-profile words under new prefixes; first-failure cropping against exhaustive small normal words; both complete M122 certificates; and the all-word normalization premises. It performs no Lean compilation. A limited sixth-height run remains incomplete and is not a negative certificate.
