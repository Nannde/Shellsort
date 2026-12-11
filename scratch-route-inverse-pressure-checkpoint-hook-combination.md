# Checkpoint Hook combinations are zero-sum on one complete ordinary rank path

2026-10-18. Exact extension of the directed Hook target, followed by
finite LP discovery. No growing-q fee inequality is established.

Fix one ordinary numeric input retaining q,q+1 and one whole fixed word.
At any fixed checkpoint t, threshold all original numerical keys in
increasing order. The threshold outputs at t are precisely the LOW rank
path of the ONE actual numeric checkpoint output x_t. For its kth cover
write eta_t(k)=H(T_(t,k+1))-H(T_(t,k)). All these checkpoint arrays still
retain q,q+1. Their empty and full LOW sets are unchanged prefixes and
have chain Hook=(q+1)!. Therefore, for EVERY checkpoint separately,

    sum_(k=0)^(N-1) eta_t(k)=0.

Consequently a pointwise same-rankedge inequality may use ANY fixed
signed linear combination of coherent checkpoint eta values:

    f_w(k) <= p(q)+sum_t alpha_t(q) eta_t(k),

and summing yields W_w(x)<=N p(q) on the SAME input, with no new bank
for any checkpoint. Coefficients and checkpoints must be fixed before
seeing the input. Numerical optimization of coefficients at each input
is not allowed. A per-phase p=O(logq) still sums to log-squared; this
identity alone does not reduce that bill.

New checkpoint-hook-lp.py uses all weak chip compositions of mass q on
q+1 cyclic tree sites and deduplicates the resulting normalized q-count
states. It obtains56 states/140 legal rank edges atq4 and11440/51480
atq8 (these are q*Catalan_q states). It follows the full static word,
records eta at each true phase end, then fits a SINGLE coefficient vector
against all those edges via floating-point LP. This is discovery only:
no exact multiplicative certificate or all-parameter proof is inferred.

Atq4 one initial+final fit gives p=.77777778 with coefficients about
-.48089835,+.16029945 in natural-log units. Atq8 all phase checkpoint
fits give p=1 with zero coefficients. Random1000-state subsets q16/32
have max named fees2/3; the q32 all-phase fit reduces3 only to2.96386435,
with no clear coefficient pattern. Initial-only and endpoint fits there
are zero. These tiny improvements are not a growing-q conclusion.

## Genuine hard inputs are replayed through the entire word

The separate hard-transport-replay.py reconstructs the ACTUAL original
rankedge counts from transport's saved first-band long-path chips. It
executes the entire static word, including the real earlier even child,
without resetting the background at any phase. Old firstband fees at
q128/256/512/1024/2048 were7/11/24/28/54. On those SAME original rank
edges the full static word gives0/0/2/4/3. Their checkpoint hook traces
are saved. This is a useful actual history distinction, not a claim that
all long paths disappear or a uniform fee upper.

New hard-source-ranks.py also runs the genuine periodic hard_source(q)
through the complete static word and names its six highest-fee ranks.
It then reconstructs each of their true lower ideals and independently
checks its marked fee. Max named fees atq16..1024 are1/2/3/4/5/7/7,
and corresponding total move densities agree with the earlier static
samples. These are coherent source checks; neither the source maxima
nor periodic averaging is used as an ordinary all-input upper.

New adversarial-static.py searches ordinary legal q,q+1 rankedge states
while retaining a coherent entire-word replay. Twelve-second runs q32,
q64,q128 found only small residual witnesses (about1.56,1.47,1.44 times
ln(q+1)); their finite search is not exhaustive, so no upper is claimed.
The live analytical task remains Gray queue-window grouping and a true
shared weighted rank record. The finite tools above are discovery aids,
not a stopping result for the global asymptotic problem.
