# A robust signed bank with positive span-plus-count and negative excess

2026-10-19. Positive same-input continuation of the critical frame proof
and root's finite-middle argument. This is an all-size static capacity
and an actual complete-pass ledger. The negative-hole excess depletion
in the ledger is still unpaid; no improved Shellsort order is claimed.
No frozen artifacts, registration or Lean files are changed.

Use the INTEGER additive-length critical kernel K from
scratch-joint-history-oct19-critical-frame-capacity.md. Write

    p(h)=max(K(h),0), n(h)=max(-K(h),0),
    I_h(x)=sum_i 1[x_i>x_(i+h)],
    S_h(x)=sum_i (x_i-x_(i+h))_+,
    E_h(x)=S_h(x)-I_h(x).

The ranks are the original distinct integer ranks 0,...,N-1. Let
F={ell<=L} be the fixed polylogarithmically sparse short-sumset in that
proof, so n(h)>=eta*A(h)/2 outside F and p(h)=0 outside F.

The robust potential is

    R(x)=sum_h [p(h)(S_h+I_h)-n(h)(S_h-I_h)]
        =sum_h [K(h) S_h+|K(h)| I_h].                (RV1)

There is a constant C, independent of N and of x, such that

    R(x)<=C N.                                      (RV2)

This is stronger than separately bounding signed S+I and signed S-I:
the choice of the count sign depends on the sign of K. Such a choice
cannot be obtained by subtracting two signed upper bounds.

## Large positive edges route into actual negative excess

Consider an inverted parent endpoint pair a>b with span delta=a-b,
and an intermediate physical site with distinct key c. Let e1,e2 be
the rank excesses (span-1)_+ of the two ordered child pairs; a child
which is not inverted contributes zero. Then

    delta+1 <= 4(e1+e2)                             (RV3)

except when delta=2 and c=b+1.

Indeed, if b<c<a, then e1+e2=delta-2; for delta>=3,
delta+1<=4(delta-2). The delta=2 case is the stated exception, and
delta=1 has no distinct intermediate numeric key. If c lies outside
[b,a], one inverted child has span at least delta+1, so its excess is
at least delta. This also proves RV3 for delta=1 and delta=2 outside.

For each actual positive parent of physical lag h, use the balanced
fractional split weights q_h(u) from CF5. If delta=2, discard its one
exceptional split site, if present. No other sites need be discarded.
Since max q_h(u)<=3h/log^(2L+3)h=o(Q_h), the surviving normalization
Q_(i,h) is at least Q_h/2 uniformly over every parent for all sufficiently
large h. This is the same original-coordinate normalization as FM3 in
scratch-root-oct19-finite-middle-excess-linear-bank.md, with at most one
deleted site.

Multiply RV3 by p(h)q_h(u)/Q_(i,h). For a fixed received negative child
edge of physical lag t, each h has at most two possible parent edges,
and each of their coefficients is at most 8p(h)q_h(t)/Q_h. Its TOTAL
received coefficient is therefore at most

    16 sum_h p(h)q_h(t)/Q_h=o(A(t)).                (RV4)

CF8-CF10 prove the last estimate, including all valuation boundary
cases; balance restricts h to [3t/2,3t]. Choose a finite starting scale
so RV4 is at most eta*A(t)/4. Process only parents large enough that
all their balanced children exceed this scale. Since every child lag
is outside F, the corresponding negative excess coefficient absorbs
the parent and retains half its original negative lower bound.

Thus for a fixed finite H,

    R(x)<=sum_(h<H) p(h)(S_h+I_h)
             -(eta/4) sum_(h outside F) A(h)E_h.    (RV5)

Negative K inside F is simply discarded in this upper bound. RV5 is
an aggregate inequality on the ONE ordinary input, not a different
worst input chosen for each received child.

## The residual negative excess pays the short span term

The short count term in RV5 is at most N sum_(h<H)p(h)=O(N). For the
short span term, use the exact coarea

    S_h=sum_(tau=0)^(N-2) D_h^(binary,tau),

where the binary label is HIGH iff x_i>tau. Let r_tau be the number of
adjacent HIGH-to-LOW transitions in this physical binary string. Then
D_h^(binary,tau)<=h*r_tau, so the short span term is at most
B sum_tau r_tau for a fixed B.

For the negative excess, use the different exact coarea

    E_h=sum_(tau=0)^(N-1)
               #[(i,i+h):x_i>tau>x_(i+h)].          (RV6)

At each tau this is a ternary string: HIGH above tau, LOW below tau,
and exactly one MIDDLE site, namely the site holding key tau. Let s_tau
be the number of HIGH-to-LOW transitions after omitting this one middle
site only for defining the order of the remaining labels. The original
physical coordinates of every edge and kernel remain unchanged.
Inserting the middle site as LOW recovers the preceding binary string,
so r_tau<=s_tau+1.

Put Z_tau=sum_(h outside F) A(h)D_h^(HL,tau). The fresh count cover FM6
with one middle site gives, at a fixed finite cutoff H0,

    sum_(f in F,f>=H0) D_f^(HL,tau)
                       <=sum_(h outside F)D_h^(HL,tau).

The short F-lag count is at most C0*s_tau. The total HL inversion count
is at least s_tau(s_tau+1)/2. As A(h)>=1, these facts imply

    Z_tau>=s_tau(s_tau+1)/4-(C0/2)s_tau.             (RV7)

This is exactly FM6-FM7's original-coordinate injection; it does not
delete the middle site from a physical lag. Combining RV5-RV7 gives

    R(x)<=C1 N + sum_tau [B(s_tau+1)
                   -(eta/4)(s_tau(s_tau+1)/4-C0*s_tau/2)].

The quadratic expression in each s_tau is bounded above by a constant.
There are N thresholds, proving RV2. In particular the short positive
span term was NOT bounded by its crude O(N^2) maximum.

## What the robust bank pays along one actual whole history

For a complete ordinary gap pass define, at each exact physical lag h,

    s_h=S_h(before)-S_h(after),
    d_h=I_h(before)-I_h(after).

The already established shifted-hinge contraction, including thresholds
-1 and 1, gives s_h>=|d_h|. Define nonnegative clocks

    u_h=s_h+d_h=drop(S_h+I_h),
    v_h=s_h-d_h=drop(S_h-I_h).                      (RV8)

Then the EXACT potential change is

    R(before)-R(after)=sum_h p(h)u_h-sum_h n(h)v_h.  (RV9)

Suppose a pass is matching, as when its entry already holds 2g and 3g.
Its actual inversions are precisely its disjoint adjacent g-chain
inversions. At exact lag g the pass kills them all, so d_g=W_g,
s_g=sum_(actual successes)delta, and

    u_g=sum_successes(delta+1)>=2W_g.               (RV10)

All positive-lag u terms are nonnegative. Let M be any selected subset
of matching passes with smooth gaps in a full ordinary sorting word.
Other complete passes may be present. Consequently

    2 sum_(t in M) p(g_t)W_t
       <=C N + sum_t sum_h n(h)v_(h,t).            (RV11)

RV11 charges only depletion of negative-lag GLOBAL RANK EXCESS;
negative-lag unit inventory is absent. This does NOT imply that only
nonunit actual swaps can pay this bill. A unit exchange can change
global rank spans of other still-inverted physical pairs. For example
(2,0,1) -> (1,0,2) is a global-span1 exchange at gap2, while exact-lag1
excess falls from1 to0. The bill still may be large and has NOT been
bounded here.

For nondecreasing nonnegative analysis prices a_t, whole-time Abel and
RV2 (terminal R=0) give the further legal form

    2 sum_(t in M) a_t p(g_t)W_t
       <=C N a_final + sum_t a_t sum_h n(h)v_(h,t). (RV12)

No lower bound on R is needed. One can use a_t equal to the inverse
historical minimum gap; if beta>eta, own coefficients then dominate a
positive constant, since p(g)=(beta-eta)A(g)>=(beta-eta)g for smooth g.
This does not remove the remaining normalized negative-hole excess
depletion. Bounding that ACTUAL shared bill, or changing the word to
make it small, remains the main required step toward an improved order.
