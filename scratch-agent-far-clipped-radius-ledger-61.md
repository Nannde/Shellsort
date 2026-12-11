# Far home-cut traffic: clipped radius births, stalls, and a far-only obstruction

Independent retree_61 note following the actual complete-pass birth ledger.
No manuscript or frozen verifier is edited. This note proves exact interfaces
and an obstruction; it does not prove the candidate's remaining O(B) far
traffic bound.

The dyadic rank-packet net-birth/death algebra is NOT new here. It is already
in roadmap M4, equations (5.7),(5.8), and the historical rank-LCA results.
Its precise remaining issue is cross-time hierarchical recycling.

## 1. Far endpoint traffic is clipped-displacement positive variation

Let numerical rank a have physical position p before the complete q-pass
and p' afterward. Define the two components

    U_q(p,a)=(p-a-q)_+,
    V_q(p,a)=(a-p-q)_+.

The registered net wrong-way home-cut traffic is

    beta(a)=(|p'-a|+|p'-p|-|p-a|)/2.

Its near part consists of wrong-way crossed unit cuts whose home distance is
at most q, with the existing left/right integer conventions. Its far part is
exactly

    beta_far(a)
      = [U_q(p',a)-U_q(p,a)]_+
        +[V_q(p',a)-V_q(p,a)]_+.                           (C1)

For example a left net move p'<p crosses wrong cuts p'<c<=min(p,a).
The far cuts have c<=a-q, so their number is
max(0,min(p,a-q)-p'), precisely the V_q positive increment.
The right formula is symmetric.

Let P_j=beta_far,j, and let R_j be the sum of the negative component
increments in the same complete pass. Define

    F_rho(x)=sum_a (|pos_x(a)-a|-rho)_+.

Then the exact fixed-radius identity is

    R_j-P_j = F_{q_j}(before)-F_{q_j}(after).               (C2)

Every F_rho is nonincreasing under every actual inverted transposition.
The function z -> (|z|-rho)_+ is convex, so its assignment cost has the
Monge inequality

    phi(i-a)+phi(j-b)>=phi(i-b)+phi(j-a)

for i<j and a>b. Consequently the right side of (C2) is nonnegative.
This does not make the individual rank-component positive variation small.

## 2. Exact cross-stage radius-birth ledger

For the actual strictly descending word, put q_0=N-1, and let p_j(a) denote
the position after pass j. Let

    S_j=F_{q_j}(x_j), S_0=F_{N-1}(x_0)=0,
    A_j=F_{q_j}(x_{j-1})-F_{q_{j-1}}(x_{j-1}).

Because q_j<=q_{j-1}, this radius-birth term satisfies

    0<=A_j<=N(q_{j-1}-q_j).

Only one component can be positive for a given key at a fixed position, so
there is no extra factor 2 in this elementary bound. Combining with (C2),

    S_j=S_{j-1}+A_j+P_j-R_j.                               (C3)

For the candidate's dyadic anchors, all consecutive ratios satisfy
q_{j-1}/q_j<=2, including the initial ratio from N-1 to the largest fitting
gap P-1 at arbitrary N, P=2^floor(log2 N). Therefore

    sum_j A_j/q_j
      <=N sum_j(q_{j-1}/q_j-1)
      <=2N sum_j ln(q_{j-1}/q_j)
      <=2N ln(N-1).                                       (C4)

The inequality u-1<=2ln u is used only for 1<=u<=2. This conclusion is not
valid for an arbitrary descending word with a large skipped-gap jump.

Thus shrinkage of the home neighborhood contributes o(B) for
B=Theta(N ln^2N/lnlnN). The remaining far traffic is not explained by these
radius births.

## 3. Tail depletion is also lower order on the spectral candidate

Write

    E_N=exp(2sqrt(lnlnN)).

The registered all-input spectral checkpoint bound, with its controlled,
near-top, and fixed small-stage cases, gives

    F(x_j)<=C N q_j E_N

uniformly after the actual passes of the refined word. Since S_j<=F(x_j),
Abel summation of (C3) gives, for a sorting word ending at q_s=1,

    sum_j (R_j-P_j)/q_j
      = sum_j A_j/q_j
        +sum_{j=1}^{s-1} S_j(1/q_{j+1}-1/q_j).             (C5)

The initial and final terms vanish: S_0=0 and x_s is the identity.
Using the checkpoint upper and the bounded ratios,

    sum_j (R_j-P_j)/q_j
      =O(N lnN E_N)=o(B).                                 (C6)

The last limit is E_N lnlnN/lnN ->0. This proof does not presume that a
truncated-footrule drop is bounded by the ordinary footrule drop; that
pointwise claim can fail.

Thus normalized far corrective traffic and far wrong-way traffic agree up
to lower-order cost. The remaining gate is balanced actual far circulation.
The registered complete-pass identity and near traffic payment still imply
that an all-input O(B) cost theorem is equivalent to

    sum_j P_j/q_j=O(B),

up to the already paid baseline and lower-order depletion terms.
Equations (C4)--(C6) isolate two terms that cannot supply the missing large
payment on their own.

## 4. A sufficient actual-stall score interface

Consider one actual elementary q-exchange at i<j=i+q, ranks a>b.
Its positive clipped-far variation is

    min(q,(i-a)_+)+min(q,(b-j)_+).                          (C7)

The first term is the high key moving right away from a home to the left;
the second is the low key moving left away from a home to the right.
They cannot both be positive because a>b and i<j.

Any positive term has a<i or b>j. The entire numerical rank interval
[b,a] then lies strictly on one side of the physical swap interval [i,j].
The ordinary footrule drop of this exchange is zero. These are actual
footrule stalls; no immediate footrule decrease pays them.

For a fixed-radius component, endpoint positive variation is at most the
sum of its positive variations along the actual within-pass path. Therefore

    P_j/q_j <=
      sum_{actual q_j exchanges}
       [ min(1,(i-a)_+/q_j)+min(1,(b-j)_+/q_j) ].           (C8)

Bounding this actual stall score by O(B) would suffice, but is stronger than
the endpoint traffic criterion and remains unproved for the candidate.
This reduction describes the disjoint rank-position boxes to which the
existing M4 birth/death algebra could be applied. Same-half raw pair
recreations must be cancelled before using its strict-descendant NET-birth
property.

## 5. An actual far-only family fixed by one old anchor

Take q>=4 and N>=16q. Put

    ell=ceil(N/q), h=floor(N/(4q)).

Use residue chain 0 as the active chain. Assign every other q-residue chain
a disjoint consecutive rank interval below the active chain, in increasing
order along that chain. The active chain's entire rank interval is
[N-ell,N), not merely the active initial subsegment.

On its first 2h positions use relative ranks

    [h,0,h+1,1,...,2h-1,h-1],

then use 2h,2h+1,...,ell-1 on the remaining active positions.
Every q-chain parity stream is increasing, so the whole original input is
fixed by the old 2q pass. All other q-chains are already q-sorted. The current
q-pass pays exactly

    W=h(h+1)/2.

Every changed position lies within the first (2h-1)q<=N/2-q, whereas its home
rank is at least N-ell>=3N/4-1. Hence all changed keys stay strictly more than
q LEFT of home, both before and after the pass.

On those keys ordinary footrule and F_q are linear functions a-p. Their
total remains constant because the active physical position sum is unchanged.
Thus

    Delta F=Delta F_q=0, beta_near=0,
    beta_far/q=W=h(h+1)/2.                                 (C9)

The last equality follows from the active chain's relative footrule
h(h+1)=2W; its net leftward displacement is qW. More generally every tail
F_rho is unchanged for rho up to

    d_0=N-ell-(2h-1)q>q.

This is a rigorous family where many far wrong-way events receive no payment
from ordinary or relevant truncated-footrule drop.
For q=o(sqrtN), its target-stage far traffic is Theta((N/q)^2), exceeding
the two-pass mandatory budget Theta(N).

## 6. Embedding into a complete anchored binary sorting word

If N=2^A and q is a power of two, every earlier binary gap
2q,4q,...,N/2 is a multiple of 2q. The same source is fixed by them all.
Thus it is an actual original input for the complete descending binary word,
not only a separately chosen intermediate state.

For fixed q=4, the target pass has h=N/16 and contributes

    beta_far/q=W=N^2/512+O(N).

The complete binary word's budget is

    B=sum_{k=0}^{A-1}(N-2^k)=(A-1)N+1.

Consequently its far traffic divided by B grows as N/(512A).
Its gaps have consecutive ratio 2, so anchored ratios alone do not control
far circulation. This is a far-only refinement of the known poor binary
Shell family, not a new general sorting lower bound or a counterexample
to the jointly spectral multiband candidate.

At that target stage the old residue graph from one anchor has no expansion.
The example therefore confirms that the candidate's full old-band residue
mixing, or another genuinely cross-time property, is essential.

## 7. Independent audit and remaining gap

verify_agent_far_clipped_radius_ledger_61.py writes
scratch-agent-far-clipped-radius-ledger-audit-61.json. It verifies:

- 34,406 actual complete-pass far positive-variation identities from every
  permutation through N=7;
- 236,008 fixed-radius tail-footrule monotonicity checks;
- 59,002 elementary far-stall score identities;
- 252 complete anchored actual orbits with exact rational radius-birth and
  Abel ledgers;
- 63 far-only one-anchor sources, with actual inert prefix and target costs;
- 21 embeddings into the complete binary-prefix constraints.

No asymptotic rate is fitted to those values. The open candidate payment is
still sum beta_far/q=O(B). The general rank-packet M4 theorem was read and
reused as context, not re-registered as a new result.
