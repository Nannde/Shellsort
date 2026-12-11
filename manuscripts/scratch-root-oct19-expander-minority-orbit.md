# Minority-sensitive actual binary orbit of the expander word

2026-10-19 root continuation. This strengthens the binary interface of
DE to sparse LOW/HIGH populations. It is not an ordinary worst-case
improvement, does not pay intermediate rank buckets for free, and does
not justify ending the main goal. All added statements are unformalized.

Use the fixed dyadic-stage complete word DE1, or the paid matching
compilation MC4. Every requested pass in stage q has gap at least q;
the stage exit holds q and q+a for its small-bias B_q. The argument
includes every actual parent pass of the compilation.

Let K be the number of LOW keys. At a q-held checkpoint let n_r be
the number on runner r. Holding q+a gives

    n_(r+a mod q) <= n_r+2.                              (MS1)

The same small-bias graph as DE3 has incoming expansion at least8/5
for sets of size at most q/2. Suppose K<=q/2. All sets
H_t={r:n_r>=t}, t>=1, have size at most K, hence at most q/2.
Every incoming neighbor of H_t belongs to H_(t-2). Consequently,
with rho=5/8,

    |H_t| <= K rho^floor((t-1)/2), t>=1,
    sum_r n_r^2 = sum_(t>=1)(2t-1)|H_t|
                <= K sum_(j>=0)(8j+4)rho^j
                = (416/9)K.                            (MS2)

No ordinary rank is replaced with a runner-local rank. The exact
binary inversion area is

    M=sum_r[r n_r+q n_r(n_r-1)/2]-K(K-1)/2.

In particular, MS2 implies the convenient uniform bound

    M <= 32qK,                 K<=q/2.                 (MS3)

Reflecting physical sites and interchanging LOW/HIGH leaves every
complete gap-sort unchanged up to reflection/complement. The same
bound therefore holds with K replaced by k=min(K,N-K).

At entry to active stage q, the preceding stage2q has already ended.
If k<=q, MS3 at2q gives M_entry<=64qk, and every actual success costs
at least q units of M. If k>q, the old DE3 bound gives
M_entry<=128q^2. Thus ALL successes of this stage, including parents,
satisfy

    W_stage <=128 min(k,q).                              (MS4)

The first stage q>=N/2 instead uses initial M<=k(N-k)<=Nk,
which gives W_stage<=2k and obeys the same bound. Summing dyadic q
gives

    W_whole <= C k[1+log_2(N/k)],     1<=k<=N/2,          (MS5)
    W_whole=0,                       k=0.

The finite inactive DE tail is paid by its entry area, at most
32q0 min(k,q0), and can be bounded by a fixed absolute constant times
k. If there is no active scale then N<=2q0 and initial M<=2q0 k.
For MC the cutoff q_*(N) grows polynomially in log N; it must not
be called a constant here. Nevertheless its tail has TWO actual
bounds on the same history:

    W_tail <= min(C q_*^2, k p_tail),
    p_tail <= C(1+loglog(2N))^2.                          (MS6)

The second holds because each binary matching pass has at most k
successes. If k>=sqrt(N), the first is at most C' sqrt(N)<=C'k:
the ratio of a fixed polynomial in log(2N) to sqrt(N) is uniformly
bounded over N>=2. If k<sqrt(N), the second is at most
C'k log(N/k), since p_tail<=C'log(2N) and
log(N/k)>log(N)/2. In the no-active case N ranges over a fixed finite
set and initial M<=Nk pays C'k. Thus the SAME MS5 bound also holds
for the complete MC word, including all actual parent and tail calls.
This two-case payment, rather than silently freezing q_*(N), is what
removes the cutoff factor.

MS5 controls the real binary history for every initial mask, not just
an original-input average. It is useful for rare rank populations and
for actual boundary-crossing events. It does NOT count the ordinary
exchanges internal to a numeric rank block, whose physical slots can
change when outside keys cross. Applying a new independent mask per
block and summing ambient budgets is still invalid. Indeed the dense
all-integer decreasing word has an even stronger binary minority fee,
yet has quadratic ordinary cost; support geometry and same-input
interactions must remain in any ordinary transfer.
