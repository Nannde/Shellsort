# Exact spacing transport and an ordinary all-history entropy budget

2026-10-17, independent research scratch. This is a forward structural
construction. No new moves/comparisons order bound is claimed. Frozen
registered files and audits are not modified or executed.

Let x be an ordinary q-sorted permutation of length n. Use its genuine
rank-separated extension X(i+n)=X(i)+n. Set d_i=X(i+q)-X(i)>0. Then
sum_(i mod n) d_i=nq. Each actual complete gap pass preserves q-order.

For one actual g-pass, write Y=Q_g X and e_i=Y(i+q)-Y(i). Define

    A_t(i)=X(i)+t d_i,       0<=t<=1.

This is a genuine interpolation of two q-sorted arrays. Complete g-sorting
of A_t is piecewise affine in t. Off the finitely many crossing times per
period, its derivative at output site i is d_(pi_t(i)), where pi_t is the
actual sorting map from output positions to source positions. Modulo n it
is a permutation. All period lifts have the same derivative d, so they
introduce no correction. At t=0 the output is Y; at t=1 it is the q-shift
of Y. Consequently the exact matrix

    P_ij = measure{t in [0,1]: pi_t(i)=j modulo n}

has nonnegative entries, every row and column sum one, and

    e_i = sum_j P_ij d_j.                                  (ST1)

This is an explicit complete-pass transport, stronger than merely invoking
existence of a majorization matrix. It belongs to the same original
ordinary history. Each interpolation crossing time is rational for integer
ordinary input; the companion script builds P with exact Fraction lengths.

Define E_q=(1/q) sum_i d_i log(d_i/q). It is nonnegative by Jensen. Using
the row/column sums and (ST1), the actual entropy production is exactly

    E_q(X)-E_q(Y)
      = (1/q) sum_ij P_ij d_j log(d_j/e_i) >= 0.            (ST2)

Although individual summands can be negative, the total is a genuine
relative entropy. More precisely,

    Q_ij=P_ij d_j/(nq),      Qbar_ij=P_ij e_i/(nq)

are probability measures and KL(Q||Qbar)=Delta E_q/n. Pinsker gives the
ALL-input quantitative stability inequality

    D_g(X):=(1/q) sum_ij P_ij |d_j-e_i|
             <= sqrt(2n Delta E_q).                       (ST3)

The Hellinger version is also immediate:

    (1/q) sum_ij P_ij (sqrt(d_j)-sqrt(e_i))^2 <= Delta E_q. (ST4)

For every bounded observable |F(i,j)|<=1, the two exact transport measures
satisfy

    |sum_ij (Q_ij-Qbar_ij) F(i,j)|
                 <= sqrt(2 Delta E_q/n).                  (ST5)

This compares transport weighted by actual rank mass with transport
weighted by the output site's average rank mass. It does not assert that
the successful-move count already equals one of these observables.

Now apply ST1 separately to every pass of ONE actual word of length L,
always using the current actual spacings. Telescoping ST2 and Cauchy give

    sum_(t=1)^L D_(g_t)(X_(t-1))
         <= sqrt(2nL [E_q(X_0)-E_q(X_L)])
         <= sqrt(2nL E_q(X_0)).                            (ST6)

No independent input or phase maxima are taken. If the initial ordinary
input also holds R-order and gcd(q,R)=1, the conductor c=(q-1)(R-1)
implies |X(i)-i|<=c-1 (unless q=1 or R=1, which is already sorted).
Thus d_i/q<=1+2R and

    E_q(X_0)<=n log(1+2R),
    sum_t D_t <= n sqrt(2L log(1+2R)).                     (ST7)

In particular, for L<=C log(1+2R), the entire discrepancy budget in ST6 is
at most sqrt(2C) n log(1+2R), uniformly in the growing anchor q. This is a
whole actual-history estimate; its cost is not repurchased at each pass.

For the strict equality case, entropy production zero means that the
strictly convex rearrangement between X and its q-shift has no discordant
comparison along a g-chain. The two canonical sorting maps then agree,
so the actual source-to-output key motion sigma satisfies
sigma(i+q)=sigma(i)+q. Conversely this equivariance just permutes the
spacing vector and gives zero production. Boundary handling is done on
long repeated intervals as in the full-gradient convex-order proof; a
discordant comparison repeated once each period has a positive loss per
period and cannot disappear in that limit.

The missing bridge is quantitative and specific: one needs to represent
the extra ordinary successful-move action, relative to a compatible family
of periodic/recession trajectories, by bounded observables of the TWO
measures in ST5 (plus a paid O(n) per-pass error). ST6 would then pay their
entire discrepancy with a uniform leading coefficient. Equality alone
does not prove this. Indeed finite pure-powers-of-two rank-graph probes
warn against a universal additive bridge to only q-periodic sources for
arbitrary words. This note supplies the transport and global bank, not a
claim that the missing interpretation has been established.

Companion `scratch-route-spacing-entropy-transport.py` constructs exact P
and checks all matrix identities on 7,160 ordinary histories through n=7.
The displayed KL and Pinsker numerical checks merely illustrate their
analytic proofs; no finite test is substituted for the all-N statements.

## The reverse entropy is a warm-up-only bank

There is a distinct ordinary site-normalized entropy

    F_q(X)=sum_i log(q/d_i).

Jensen and the integer bound d_i>=1 give

    0<=F_q(X)<=n log q,                                   (ST8)

independently of R, the conductor, and n. It decreases at every complete
pass. For the same explicit P, define two probability measures

    U_ij=P_ij/n,     V_ij=P_ij d_j/(n e_i).

Their total masses are one by ST1, and

    KL(U||V)=[F_q(X)-F_q(Y)]/n.

Therefore the exact site-normalized remapping discrepancy satisfies

    R_g(X):=sum_ij P_ij |1-d_j/e_i|
                   <=sqrt(2n Delta F_q),
    sum_(t=1)^L R_(g_t)(X_(t-1))<=n sqrt(2L log q).        (ST9)

The companion module also checks these identities. ST9 is sublinear in L
for every fixed q, but no bounded-observable formula identifying it with
the discrepancy in successful moves is asserted.

## A small common temperature bank, including arbitrary revisits

For every real h>0 define

    F_(q,h)(X)=n log(h+q)-sum_i log(h+d_i),
    B_(q,h)(X)=(h/q) F_(q,h)(X).

The same majorization proof makes each B_(q,h) nonincreasing under every
actual complete pass. Positivity, d_i>0, and the mean constraint give

    0<=B_(q,h)(X)<= (nh/q) log(1+q/h)<=n.                 (ST10)

This cap is uniform in all the actual input parameters. Now fix ANY
H>0. Give any selected actual pass t a price h_t in [H,2H], with no
restriction on how many such passes occur, their gap values, their order,
or how many times this price band is revisited after intervening passes.
Then

    sum_selected (h_t/q) Delta_t F_(q,h_t)
          <=2 B_(q,H)(X_0)<=2n.                         (ST11)

Proof. The convex spacing function underlying B_(q,h) has curvature
`h/[q(h+d)^2]`. For h in [H,2H], this is at most twice the curvature
`H/[q(H+d)^2]`. Their Jensen gaps under the SAME exact P consequently
satisfy `(h/q) Delta F_(q,h)<=2 Delta B_(q,H)`: subtracting affine
functions does not affect a Jensen gap. Summing over the selected passes
uses only the true decrease of B_(q,H); all intervening actual passes also
decrease it, so the selected losses are at most its one initial fund.
This proves ST11 without purchasing a new fund at any switch.

In particular, if all assigned prices lie in A dyadic bands, their entire
same-history dissipated price is at most 2nA. A dyadic band can contain an
arbitrarily long finite subword. Nothing here assumes the number of
passes in each band is bounded.

The continuous aggregate of these small banks is exactly the mass entropy:

    integral_(h=0)^infinity B_(q,h)(X) dh/h = E_q(X).       (ST12)

Indeed the sum of spacings is nq, so the integral of
`n log(h+q)-sum log(h+d_i)` converges at infinity. Integrating its elementary
antiderivative gives `sum d_i log d_i-nq log q`, divided by q. This is a
genuine shared occupation family with a uniform n cap at every temperature.
The missing task remains to pay the relevant actual successful-move
objective by these dissipation terms, retaining compatible periodic motion
or other residual terms. ST11 alone is not a sorting-complexity bound.

For unbounded candidate costs one can retain the exact reverse transport
entropy instead of using a bounded-observable Pinsker estimate. For any
real array Z(i,j), lambda>0 and the SAME measures U,V above,

    E_U Z <= [Delta F_q/n + log E_V exp(lambda Z)]/lambda. (ST13)

This is the relative-entropy variational inequality, obtained by applying
nonnegativity of KL(U || V exp(lambda Z)/E_V exp(lambda Z)). Along L
actual passes, the entropy parts telescope to at most log q, while the
logarithmic moment terms are paid on the same sequence of actual
transport measures. Thus a uniform moment estimate for a correctly
identified transport observable could absorb rare large per-key fees
without first replacing them by a worst-case q bound. Identification of
the successful-move observable is still required; ST13 supplies no such
identification by itself.

## Whole-word exact actual-move bridge on a single path space

For this section let `m_t(j)` be the ACTUAL number of smaller-endpoint
successful moves of the key at source site j in pass t. It is computed
before the complete pass by counting larger preceding keys in the same
actual gap-chain. Thus `sum_j m_t(j)=W_t`, exactly, with no rank-span weight.

Use the reverse-time finite path `(i_L,...,i_0)`. Under U choose i_L
uniformly, and transition from i_t to i_(t-1) with probability
`P_t(i_t,i_(t-1))`. Every one-time marginal is uniform because P_t is
doubly stochastic. Therefore the actual whole-word successful moves obey

    W_word/n = E_U sum_(t=1)^L m_t(i_(t-1)).               (ST14)

On the SAME path support define V by the row-stochastic Doob transitions

    V_t(i,j)=P_t(i,j) d_(t-1)(j)/d_t(i),

again choosing the final site uniformly. Their path likelihood ratio
telescopes exactly:

    V(path)/U(path)=d_0(i_0)/d_L(i_L),
    KL(U||V)=[F_q(X_0)-F_q(X_L)]/n<=log q.               (ST15)

The last equality uses only uniform U marginals at the two endpoints;
all d_t are positive. If the word finishes sorted, d_L is identically q.
Then each V marginal is explicitly

    Prob_V(i_t=i)=d_t(i)/(nq),

by reversing the Doob transform and the column sums of the future P's.
Consequently

    E_V sum_t m_t(i_(t-1))
        = (1/(nq)) sum_(t,j) d_(t-1)(j) m_t(j).           (ST16)

Applying the entropy variational inequality to the ONE whole path gives,
for every lambda>0,

    W_word <= [F_q(X_0)-F_q(X_L)
                 + n log E_V exp(lambda sum_t m_t(i_(t-1)))]/lambda.
                                                               (ST17)

This IS an identification of the actual unweighted moves with an additive
path observable. It does not independently maximize passes or keys.
The remaining obligation has become a specific full-path exponential
occupation estimate under the rank-spacing-biased V law. No such small
estimate is asserted in this note. A bound on the first moment ST16 alone
does not supply it; nor is a fixed-rank coarea coupling automatically the
same joint law as this Markov path.

The module function `wholeword_transport` computes the exact rational
Feynman--Kac moment for any rational base theta>1, as well as ST14, on
the actual original input and word. An independent inline run checked
1,286 q-sorted ordinary inputs through n=7 with the entire descending
legal-gap word; it used theta=3/2 and checked final sorting and ST17.
The output moment is explicitly a computed moment, with no claim that it
already has the required uniform growing-parameter upper bound.
