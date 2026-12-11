# A quantitative multi-generation router on one actual input

2026-10-11. Independent continuation of FS; frozen FS files and shared
manuscript unchanged. This constructs one actual input for an explicit
nontrivial family of complete gap words. It does not prove a lower bound
for every ordering of that gap set.

## 1. A cap-free exit at complete gap 1

**Exit lemma.** Every adjacent-rank inversion present at entry to the
complete gap-1 insertion pass dies by its own direct successful swap,
exactly once. No adjacent-rank episode is born in this pass.

Proof. Each successful gap-1 swap has empty physical open interval.
Consequently it cannot change the relative order of either endpoint
with any third token. Only the endpoint pair changes its relative order.
A nonconsecutive rank pair changes no adjacent-rank edge; a consecutive
rank pair directly kills that edge. Complete insertion exchanges every
input inverted rank pair exactly once. Thus every entry inverted
adjacent-rank pair pays directly, without any assumption rho_exit<=1.

## 2. The rectangular rotation router and its exact states

Let 1<=t<=m/2, b=m-t, and put

    C(m,t)=(t,t+1,...,m-1,0,1,...,t-1).

Run complete gaps m-1,m-2,...,1. Write X_h for the actual input of
stage h. The following three formulas describe the SAME trajectory.

High phase, b<=h<=m-1, r=m-1-h:

    X_h(i)=t-r+2i                 if 0<=i<=r;
           t+i                   if r<i<b;
           i-b                   if b<=i<h;
           t-r-1+2(i-h)          if h<=i<m.

Middle phase, t<=h<=b, p=b-h:

    X_h(i)=i                     if i<p;
           p+1+2(i-p)            if p<=i<p+t;
           t+i                   if p+t<=i<b;
           p+2(i-b)              if b<=i<m.

Low phase, 1<=h<=t, p=b-h:

    X_h(i)=i                     if i<p or i>=b+h;
           p+1+2(i-p)            if p<=i<b;
           p+2(i-b)              if b<=i<b+h.

The formulas agree at h=b and h=t; X_(m-1)=C(m,t).
The input chain inversions are exactly the following disjoint pairs:

    high:   (i,i+h), 0<=i<=r;
    middle: (p+s,b+s), 0<=s<t;
    low:    (p+s,b+s), 0<=s<h.

In every case the left rank exceeds the right rank by ONE. In the high
phase each chain has at most two vertices. In the middle phase prefix
ranks are lower than the active ranks, and the middle segment is higher
than both alternating blocks. A middle-segment vertex and a right-block
vertex have physical distance less than h, so cannot share an h-chain.
For the two alternating blocks, same-chain distance is h+u-s, with
|u-s|<h, forcing u=s. The low-phase argument is the same with two blocks
of length h, bounded by identity prefix/suffix. Thus the listed pairs
are all input inversions, not only a selected subset.

Exchanging this matching yields X_(h-1) (or identity after h=1), by
substitution in the formulas. Hence these are actual complete-pass
states, and

    rho_h=1,
    c_h=W_h=min(h,m-h,t,m-t),
    sum_(h=1)^(m-1) c_h=t(m-t)=:F.                 (IR1)

The sum is the area of the t-by-(m-t) rectangle: two triangular ramps
of heights 1,...,t-1 and a plateau of length m-2t+1 at height t.

The adjacent-rank inversion set at input is exactly the rank-pair set
of this matching: {t-r-1+2i} in high phase and {p+2s} in middle/low.
All c_h incoming episodes die directly. No newborn can die in the same
pass: all successful pairs have disjoint rank endpoints, while each
newborn shares one endpoint with its birth swap and is not that pair.
After the pass the next state's c_(h-1) episodes therefore are actual
newborns. Put c_0=0. Then

    B_h=c_(h-1),  D_h=c_h,
    total births F-1, total direct deaths F.       (IR2)

Repeated occurrences of a rank edge are different actual episodes,
separated by death and subsequent birth. Nothing is copied from a
counterfactual independent stage input. Each newborn episode has
physical span h-1 at output and is killed directly at the next stage.

There is a literal rectangular event packing. Each cell (i,s) with
0<=i<b and 0<=s<t identifies the unique successful event at

    gap h=b+s-i, positions (i,i+h), rank edge a=i+s.

Its rank endpoints are (a+1,a). Conversely every successful event has
this representation. The diagonal a=i+s counts the repeated actual
payments of the SAME local rank edge:

    E_a=min(a+1,m-a-1,t,m-t), 0<=a<m-1.          (IR2a)

For edge a=t-1, E_a=t. Its first episode is the initial one; the next
t-1 episodes are born after previous deaths. Their direct-death gaps
are m-1,m-3,...,m-2t+1. Thus balanced t gives Theta(L) distinct actual
generations of one fixed component edge, in addition to the total
Theta(NL) episode count. A diagonal counts actual events on one trace,
not separately chosen inputs for the different cells.

## 3. A closed full-cost packing with interleaved global ranks

Choose d>=2, m>=4, 2<=t<=floor(m/2), N=dm, L=m-1.
The physical position of lane r and lane index i is di+r. On even lanes
put local C(m,t), and on odd lanes put local identity. Let y_r(i)
be these local ranks. Assign the GLOBAL rank

    x_(di+r)=d*y_r(i)+r.

Execute complete word Q(d,m)=(d(m-1),...,2d,d,1). Every window
comparator is confined to one lane and corresponds exactly to a local
complete gap-h comparator. The global swap rank span is d, while its
local rank span is one. GLOBAL rho is d, not one.

A component-neighbor episode is the physical inversion of the actual
tokens (d*(a+1)+r, d*a+r) in lane r. These are neighboring LOCAL ranks;
for d>=2 they are NOT adjacent global ranks. Confinement means their
relative order and births/deaths obey precisely the actual local
rotation ledger IR2. Every successful window event belongs to a unique
lane and pays exactly one incoming local-neighbor episode. No event
is used twice. With K=ceil(d/2), all K routers belong to the SAME N-token
permutation and the SAME complete word.

After the window all lanes are locally increasing, giving x_(di+r)=di+r.
Thus the array is global identity and final gap 1 is inert. This proves
an exact full-trajectory statement with no additional tail cost:

    W_Q=K*t(m-t),
    B_component=K*[t(m-t)-1],
    initial component-neighbor episodes=K.       (IC1)

This is a component episode packing, not an application of global-adjacent
FS1. Its justification is the actual lane-preserving comparator graph
and the explicit states above. It remains a same-input successful-move
lower bound. Missing gaps may be appended after gap 1 as inert passes
if a word containing all gaps is required; this still singles out a
particular ordering.

The selected successful positions have a uniform formula. Put ell=m-t.
At local gap h they are (i,i+h), where

    max(0,ell-h) <= i <= min(ell-1,m-h-1).

The endpoint local ranks are

    (2i+h-ell+1, 2i+h-ell).

This agrees with the three-phase states and makes each event's component,
rank span, physical span, and episode payment explicit.

## 4. An optional global-adjacent guardian variant

The following variant illustrates FS2 with GLOBAL adjacent-rank episodes.
Its final gap-1 pass has an additional substantial cost, so it is not
the closed-cost construction of section 3.

Couple the routers to cross-window guardians as follows.

Choose d>=2, m>=4, 2<=t<=floor(m/2), N=dm, L=m-1. Physical position
of lane r and lane index i is di+r, 0<=r<d, 0<=i<m. Lane r owns the
consecutive GLOBAL rank interval [rm,(r+1)m).

On even-numbered lanes put C(m,t)+rm; on odd-numbered lanes put the
identity (0,1,...,m-1)+rm. This is one permutation of all N ranks.
Let K=ceil(d/2) be the number of rotating lanes. Execute the full word

    Q(d,m)=(d(m-1),d(m-2),...,2d,d,1).            (IR3)

A complete gap-dh pass stays in one lane. Its chain subsequences are
exactly that lane's gap-h chains; other lanes cannot participate in
its comparisons or swaps. Every rotating lane follows the explicit
states above, and every identity lane remains inert. Consequently the
ENTIRE actual window has rho_(dh)=1, not merely a selected subhistory.

For each neighboring pair of lane rank intervals select boundary edge

    g_r=((r+1)m,(r+1)m-1),  0<=r<d-1.

Each is inverted initially. If r is even, its lower token (lane-r
maximum) occupies d(b-1)+r, while its upper token (identity next-lane
minimum) occupies r+1; b>=2 puts the upper token strictly to the left.
If r is odd, the lower token occupies d(m-1)+r, while the upper token
(rotating next-lane minimum) occupies db+r+1; t>=2 gives the same
strict inversion. Their endpoints have different residues modulo d.

FS2 therefore preserves all d-1 guardians through ALL L active passes.
At every layer the whole input has K*c_h internal episodes plus these
same guardians. The internal episodes die and regenerate as in IR2;
the guardians are neither destroyed nor regenerated. At the final
gap-1 pass the cap-free exit lemma directly pays all guardians.

The same-input, multi-generation episode totals are exactly

    initial adjacent episodes     K+d-1,
    births in the active window   K[F-1],
    internal direct payments      KF,
    final guardian payments       d-1.

Thus the selected actual episode packing certifies

    W_Q >= KF+d-1 = K*t(m-t)+d-1.                (IR4)

No independently optimized rank assignments are added here: the
complete N-token permutation and every pass state are fixed above.

After the active window every lane is increasing, so the final array
before gap 1 is x_(di+r)=rm+i. Its ordinary inversions number

    binom(d,2)*binom(m,2).

Indeed each pair of lanes contributes one inversion for each pair of
lane indices i<j, with the higher-lane token physically earlier. Full
gap-1 insertion pays this count exactly. Hence the TOTAL trajectory
cost, including swaps which kill no adjacent-rank episode, is

    W_Q=K*t(m-t)+binom(d,2)*binom(m,2).           (IR5)

The final pass has births zero and exactly d-1 rank-span-one swaps;
its other successful swaps kill no adjacent-rank edge.

## 5. Quantitative layer/rank/span budget

Choose t=floor(m/2), so F=floor(m^2/4). Then, for every m>=4,

    B_component=K[F-1] >= (d/2)*m(m-1)/4 = N*L/8.  (IR6)

The closed construction has N=dm global ranks and L=m-1 active layers.
Each lane uses m local ranks, embedded in global ranks with spacing d.
The longest gap is dL=N-d. Every actual window swap has local rank span
one and GLOBAL rank span d. Newborn component spans in layer h are d(h-1);
each episode is transported into the next target chain and directly
paid there. In the optional consecutive-interval variant, d-1 global-adjacent
guardian episodes survive all L layers by residue protection. A gap-dh
swap may simultaneously kill one component episode
and birth zero, one, or two episodes of the next layer; their total birth
count is the exact c_(h-1) per rotating lane.

Thus births and selected payments grow as Theta(NL) when m grows,
with all rank, physical-span, and layer costs explicit. For fixed d,
L=Theta(N), giving a quadratic selected payment on this explicit word.
This is a multi-generation enlargement of the local birth/direct-death
mechanism used by the six-block gadget, coupled to actual protected
cross-lane reserves. It does not assert that a layer can be repeated
without additional rank/span resources or that every ordering has
this cost. All omitted gaps can be appended after gap 1 as inert passes,
if a word containing every gap 1,...,N-1 is desired; that is still only
this particular ordering.

## 6. Audit

Run python verify_agent_multigeneration_lane_router_61.py.
It verifies the explicit rotation states, the complete input inversion
matching, actual births/deaths, and next-generation spans. It then
executes BOTH global permutations and their full words, checking closed
interleaved cost and the interval-variant guardians
after every swap, all window rank spans, final cap-free direct payment,
and exact total cost. Finite data validate the implementation and
formulas; the asymptotic statement follows from IR1--IR6, not fitting.
