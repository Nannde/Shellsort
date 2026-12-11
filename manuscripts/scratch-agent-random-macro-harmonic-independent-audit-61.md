# Independent audit of the random macroband harmonic bound and its quantifiers

2026-10-11. Independent proof audit and verifier. The source audited is
`scratch-agent-random-diagonal-harmonic-61.md` by the cycle agent. No frozen
file or shared manuscript edited. Its fixed-input expectation and record
moment arguments are valid as stated. The conditioning must stay at the
next global pass, not silently move to a future successful-event time.

## Model and filtration

There are H left slots L_i and H right slots R_k. Matching color j compares
(L_i,R_{i+j}), 0<=i<H-j. Choose all H colors in a uniform permutation.
Fix the input ranks before this random order is selected. At boundary t,
the sigma field contains every processed color and the entire actual state;
the next color is uniform among the r remaining colors.

Define D_i(t) as the set of remaining colors whose current pair at L_i is
inverted, and d_i=|D_i|. No independence of these sets is required. Every
left value decreases and every right value increases. Thus an incident
pair once ordered cannot become inverted; successful events at other
left slots can only remove possibilities from D_i.

At the next global pass, conditional on the full history, each color has
probability 1/r. Every partner of L_i corresponds to a unique color, so

\[
 \Pr\{\text{success at }L_i\mid\mathcal F_t\}=d_i/r,
 \qquad
 \Pr\{j\mid\mathcal F_t,\text{success at }L_i\}=1/d_i
                \quad(j\in D_i).                  \tag{1}
\]

That is the exact conditional uniformity used by the theorem. Changes to
D_i caused by earlier colors are already part of the conditioned state.

## Simultaneous matching and right feedback

Order the d current partner values increasingly. If the successful partner
is the s-th smallest, the new left value is that partner's old value.
Its selected right slot receives the larger old left value and is removed
with its color. The pass is a matching, so no other gate touches this L_i
or selected right slot. Other right slots only rise. Therefore

\[
 d_i(t+1)\le s-1\quad\text{on success},\qquad
 d_i(t+1)\le d_i(t)\quad\text{otherwise}.          \tag{2}
\]

An old noninverted partner cannot join the set because its value was at
least the old left value, which is at least the new one. This proves (2)
after the entire simultaneous matching, not just after L_i's own gate.
There is no frozen-right-value or static-record assumption.

## Harmonic supermartingale

Write h_d=sum_{k=1}^d 1/k, h_0=0, and let S_i(t) be paid successes so far.
The exact identity

\[
 \frac1d\sum_{s=0}^{d-1}h_s=h_d-1
\]

with (1)--(2) proves

\[
 \mathbb E[S_i(t+1)+h_{d_i(t+1)}\mid\mathcal F_t]
                     \le S_i(t)+h_{d_i(t)}.        \tag{3}
\]

There are only H bounded steps. Summing conditional drift, with terminal
d_i=0, gives

\[
 \boxed{\mathbb E_\pi W(x,\pi)
 \le B(x):=\sum_i h_{d_i(0)}
 \le (H+1)h_H-H=O(H\log H).}                      \tag{4}
\]

Every paid swap has one left endpoint, so W=sum_i S_i with no overcount.
Correlated trajectories cause no issue for expectation. The same proof
can start at any exposed history, using its current remaining inversion
degrees and a uniform random continuation.

## Why future-success sampling is different

Uniformity in (1) does not say that the first future successful partner is
uniform among D_i at the **entry** to a window. Other passes can raise some
right values before that future event and change the survival probabilities.

A concrete H=3 witness is

\[
 L=(3,4,1),\qquad R=(5,0,2).
\]

Initially D_0={1,2}. If color 0 comes first, it is a no-op at L_0, but it
raises R_1 from 0 to 4 through L_1's successful gate. R_2 stays 2. L_0's
first success is then necessarily color 2. Over all six random orders,
the first successful partner is color 1 in two orders and color 2 in four:

\[
 \Pr\{\text{first partner}=1\}=1/3,
 \qquad \Pr\{\text{first partner}=2\}=2/3.
\]

It is not uniform on the initial pair set. The audited proof avoids this
mistake by using (3) at every global pass. If one uses an embedded event
process instead, the changing current set and its stopping-time conditioning
must be retained explicitly.

## Exact record moments and fixed-input tails

For z>=1 put

\[
 G_d(z)=\prod_{k=1}^d(1+(z-1)/k),\qquad G_0=1.
\]

These are the probability-generating functions for the count of lower
records in d uniformly permuted distinct values. They increase with d and
satisfy G_d=(z/d)sum_{s<d}G_s. Equations (1)--(2) therefore prove directly
that z^{S_i(t)}G_{d_i(t)}(z) is a supermartingale. In particular,

\[
 \boxed{\mathbb E z^{S_i(H)}\le G_{d_i(0)}(z)
                 \le\exp((z-1)h_{d_i(0)}).}       \tag{5}
\]

This is an exponential-moment bound; it does not require static partner
values or independence between slots. The per-left record bound is sharp
within this model: take L_0=2H-1, L_i=i-1 for i>0, and R_k=H-1+k. Every
other left slot stays below every right slot, so only L_0 can swap. Its
successes are exactly the lower records of the uniformly ordered right
values, and equality holds in the first part of (5) for i=0.

Holder's inequality, rather than independence, gives

\[
 \mathbb E z^{W/H}
 \le\prod_i(\mathbb E z^{S_i})^{1/H}
 \le\exp((z-1)\mu_x),\quad \mu_x=B(x)/H.          \tag{6}
\]

For a>=mu_x>0, optimize z=a/mu_x to obtain

\[
 \boxed{\Pr\{W(x,\pi)\ge Ha\}
 \le \exp[-a\log(a/\mu_x)+a-\mu_x].}              \tag{7}
\]

If mu_x=0, every initial edge is ordered and W=0 deterministically. The
bound applies to every fixed input and to conditional uniform continuations.
At a=C log H the exponent has order log H, giving polynomially small
fixed-input failure probabilities. This part of the cycle agent's note
is valid with the stated quantifiers.

## What is uniform over an input class

Let X be a finite family of K fixed inputs chosen before the random order.
Set mu_*=[(H+1)h_H-H]/H. A valid union bound from (6), for u>=0, is

\[
 \Pr\left\{\max_{x\in X}W(x,\pi)
      \ge H[(e-1)\mu_*+\log K+u]\right\}\le e^{-u}. \tag{8}
\]

Thus a polynomial-size fixed input family has simultaneous O(H log H)
cost with polynomially high probability. The log-sum exponential bound
and Jensen's inequality also give

\[
 \mathbb E\max_{x\in X}W(x,\pi)
       \le H[(e-1)\mu_*+\log K].                  \tag{9}
\]

More generally, for any z>1, the same argument gives an expected-maximum
upper H[log K+(z-1)mu_*]/log z. These are valid class bounds, not an
exchange of max and expectation.

For X equal to all (2H)! rank permutations, log K has order H log H.
The displayed class bound exceeds the trivial H(H+1)/2 comparator count.
Optimizing the fixed-input Chernoff exponent does not yield an O(H log H)
all-input maximum: at that cost scale it only pays log H rather than
log((2H)!). Therefore this audited argument supplies no nontrivial
subquadratic estimate for the random supremum over **all** inputs.

The valid conclusions are sup_x E_pi W(x,pi)=O(H log H), and the finite-
class bounds above. E_pi sup_x W(x,pi), or one fixed order's worst-input
cost, needs a different argument. This is a gap in what the proof implies,
not a proof that a stronger uniform theorem is false.

## Independent exact audit

`verify_agent_random_macro_harmonic_audit_61.py` implements the macroband
matching from scratch. It enumerates arbitrary distinct-rank states and
all nonempty remaining-color subsets for H<=3, then every possible next
color, checking the success-rank bound after full simultaneous updates,
exact rational harmonic drift and three rational record moment drifts.
It separately enumerates complete random orders for every H<=3 input
and several H=4,5,6 inputs to check expectations and individual record
moments. Additional deterministic-seed states at H=4,8,16 exercise larger
matchings. The first-future-success counter is asserted, and 873 complete
orders of the explicit sharp-record inputs H=1,...,6 give exact equality
in the record expectation and generating-function bound.

Verification passed 5,174 arbitrary conditional states, 15,826 exact harmonic
drift checks and 47,478 rational record-moment drift checks. Complete-order
expectation audits checked 758 fixed inputs through 7,826 random orders,
separately from the 873 sharp-record orders. No implementation of the audited
cycle-agent proof is imported by this new verifier.
