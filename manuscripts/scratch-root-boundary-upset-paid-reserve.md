# One boundary reserve pays the entire finite history

2026-10-14. Root works alone after section347. This combines the existing
interval-upset inventory theorem (section111) with the numerical-core
transfer theorem (section345). The tools themselves are already proved;
the new quantitative interface pays finite boundary moves independently of
pass count. No Lean verification and no all-input Shellsort complexity upper.

## Actual prefix cost and remaining boundary reserve

Let X:Z->Z be a bijection with |X_i-i|<=V, where V is a nonnegative
integer. Restrict the same raw keys to positions 0,...,N-1, and execute any
one fixed finite positive gap word Q. Gaps may be unordered, repeated or
at least N, and the word need not complete sorting. Keep the original raw
numerical labels throughout. Put

    A={a in Z: V<=a<N-V}.

If N<=2V this set is empty. Otherwise every key in A occurs in the finite
restriction, and section345 gives its exact infinite physical position at
every actual completed checkpoint. Let E be the finite labels outside A.
For any finite checkpoint y, define the actual reserve

    R_E(y)=#{i<j: y_i>y_j, and (y_i in E or y_j in E)}.

For an actual prefix P of Q, partition its standard insertion moves into
W_A(P) and W_E(P), according as the two exchanged ORIGINAL numerical keys
both belong to A or at least one belongs to E. Standard insertion is
conceptually realized by adjacent-chain inverted exchanges, with exactly
one exchange per successful shift. Then

    W_E(P)+R_E(PX)<=R_E(X|[0,N)).

Consequently

    W_A(P)<=W_P(X|[0,N))
             <=W_A(P)+R_E(X|[0,N))-R_E(PX)
             <=W_A(P)+4V^2.

This is a paid-prefix PLUS genuine remaining-reserve inequality on the
same input. It is not a conditional maximum, a new input at each stage,
or a small budget for all internal moves. The original boundary labels E
are fixed at entry; they are never reselected from physical endpoints.

## Proof: the extreme-key weight is an interval upset

For a numerical inversion a>b, set

    w([b,a])=1{b<V or a>=N-V}.

This equals the indicator that at least one endpoint is outside A and
is nondecreasing under interval inclusion. Section111's actual interval
transport therefore pays each successful exchange with this weight from
the decrease in R_E. Explicitly, a physical intermediate key c<b
contributes w([c,a])-w([c,b])>=0; c>a contributes
w([b,c])-w([a,c])>=0; and b<c<a contributes
w([c,a])+w([b,c])>=0. The exchanged inverted pair itself contributes
w([b,a]). Summing the actual exchanges gives the claimed prefix inequality.
No claim that individual numerical inversion pairs are monotone is needed:
births inherit a smaller rank interval, preserving the upset budget.

For the INITIAL reserve, if a finite key is below V then its initial
position is less than 2V. An inverted pair involving this low key has
BOTH initial keys below V, or has the other key to its left. Thus both
positions of any such inversion lie in [0,2V). Likewise an inversion
touching a key at least N-V lies wholly in [N-2V,N). Every boundary
inversion is therefore contained in one of these two initial strips.
For V>=1,

    R_E(X|[0,N))<=2*binom(min(N,2V),2)<=4V^2-2V.

Possible strip overlap only double counts and causes no problem. If V=0,
X_i=i and the reserve is zero. Notice that later physical positions of
boundary keys need not stay inside these strips: only the initial reserve
is localized; the whole-history proof uses the original numerical weight.

## The central fee is exactly transferred, including all connectors

At each PRE-pass checkpoint, W_A is the number of inverted q-chain pairs
whose two numerical keys belong to A. The core theorem equates their two
physical positions in the finite and infinite arrays at that checkpoint.
Their q-chain inversion indicators thus agree exactly. Sum on the SAME
infinite history across all passes in the word. This defines a protected
central pair fee K_A(P), and

    W_A(P)=K_A(P).

The resulting finite upper is K_A(P)+R_E(initial), rather than an assertion
that all finite output keys equal the infinite output or that each finite
pass equals its periodic density. Finite boundary-only passes can be active;
their entire extra move fee is paid by this one reserve.

For standard key comparisons let B_P=sum_(q in P)(N-q)_+. Records retain
their usual exact subtraction, giving the safe whole-prefix upper

    C_P<=K_A(P)+R_E(initial)+B_P.

This explicitly pays scans. Boundary MOVES have no factor |P|; the scan
budget still does. Nothing here removes comparison overhead.

## Periodic upper transfer with an explicit remainder

Suppose X_(i+d)=X_i+d for a positive integer d. The actual infinite
checkpoints have the same periodicity. They also preserve the original V:
complete chain sorting is order preserving on input fields, and the two
ordered fields i-V and i+V bounding X are fixed by every such pass.
For the FULL fixed prefix P, let
L_P(r) be the sum over its actual pre-pass checkpoints of the number of
smaller q-chain inversion partners of the original numerical key a, where
a mod d=r. This depends only on r. It counts every infinite pass inversion
once, by its larger numerical endpoint, and

    w_per(P)=sum_(r=0)^(d-1) L_P(r)

is the actual whole-prefix move fee per physical period. It is an actual
trajectory fee, not a maximum over unrelated stage states. With
m_r=|{a in A:a mod d=r}| and M=max(N-2V,0),

    K_A(P)<=sum_r m_r L_P(r)
           <=ceil(M/d)*w_per(P).

Thus, for every such source and every fixed word,

    W_P(X|[0,N))<=ceil(max(N-2V,0)/d)*w_per(P)+R_E(initial)
                 <=ceil(max(N-2V,0)/d)*w_per(P)+4V^2.

Add B_P for comparisons. Nonzero conserved drift is allowed. This is now
a genuine finite whole-prefix UPPER for a specified bounded periodic
source, with all boundary fees explicitly paid. It is not an upper over
arbitrary input permutations and does not repair the unpaid interior
occupation of the balanced burst candidate.

For example, if a family has w_per(P)/d<=L_N, d<=N and V^2=O(N L_N),
then its finite moves are O(N L_N). The V requirement must be checked on
the ORIGINAL source. Known coherent burst inputs can have V proportional
to N, so this correction can be quadratic and is not a useful complexity
upper for those sources at their previously selected finite lengths.

## The quadratic protected-core correction is necessary

For every V>=1, let X_i=V-i on 0<=i<=V and X_i=i elsewhere on Z.
It is a bijection with displacement at most V. Restrict to N=4V+3 and
take Q=(1). All inversions lie in the reversed first V+1 positions. At
most one of their keys, namely V, lies in A. Hence K_A(Q)=0, while

    W_Q=R_E(initial)=V(V+1)/2, and R_E(final)=0.

The prefix-reserve inequality is exactly attained, and a uniform o(V^2)
additive correction to the protected central fee is impossible. This is
an all-parameter source family, not extrapolation from finite tests.

## Scope and next obligation

The next candidate-wide problem remains an actual interior cost budget:
control K_A uniformly over arbitrary sources, or produce a new coherent
counterfamily. The boundary theorem isolates and pays an earlier missing
component; it does not supply the balanced candidate's all-input upper,
determine the unrestricted moves optimum, or close Poonen--Pratt matching.
