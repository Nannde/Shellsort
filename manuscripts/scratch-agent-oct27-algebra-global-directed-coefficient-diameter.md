# Directed coefficient paths with an explicit positive word

Date: 2026-10-27. Scope: a new arithmetic compilation lemma for the actual
FC fixed-clock table transitions. This does not improve the complete
sorter's asymptotic cost. No shared ledger or frozen audit is modified.

## DC1. The directed alphabet

Let H=2^h, h>=3, and U=(Z/HZ)^*. The already proved FC2 transition is

    c_new = s_t c_old mod H,    s_t=(3-2^t)^(-1), 2<=t<=h.

It executes at most h real matching complete-insertion passes, preserves
all old orders, and costs TOTAL<=3nh, scans<=nh on every actual input
whose old coefficient table has really been acquired. Negative residues
are represented by their positive residues; physical gaps remain H+r_v.
No inverse edge is assumed free. Acquiring the first table retains its
previously proved full cost.

## DC2. A triangular unit basis

For 2<=t<h put delta_t=s_t/s_(t+1). Then

    delta_t-1 = -2^t/(3-2^t),

so v_2(delta_t-1)=t. Consequently the 2^(h-2) products

    product_(t=2..h-1) delta_t^(b_t),  b_t in {0,1},

are exactly the units congruent to 1 mod 4, each once. To see injectivity,
take the smallest t where two bit vectors differ. Their quotient is
1+2^t times an odd unit modulo 2^(t+1), since every later factor is 1
modulo 2^(t+1). It cannot be 1 mod H. Counting proves surjectivity.

This gives an executable bit algorithm: maintain the residual target u.
At stage t, the residual is 1 mod 2^t. Set b_t=0 if it is 1 mod 2^(t+1),
otherwise set b_t=1 and divide the residual by delta_t. At the end the
residual is 1 mod H.

## DC3. Every coefficient change has a positive FC word of length <=h

Define P=product_(t=2..h) s_t. Given the desired multiplier u in U,
choose epsilon in {0,1} so that u/(P s_2^epsilon) is 1 mod 4; this is
possible because s_2=-1. Apply DC2 to this residual, obtaining the bits b.
Then

    u = P s_2^epsilon product delta_t^(b_t)
      = product_(t=2..h) s_t^(e_t),

where

    e_2 = 1+epsilon+b_2,
    e_t = 1+b_t-b_(t-1)       (3<=t<h),
    e_h = 1-b_(h-1).

Every exponent is nonnegative and their sum telescopes to h-1+epsilon,
which is at most h. The exponent of s_2 can be reduced modulo 2. Thus
the factorization is a word in the ACTUAL forward FC alphabet. Although
the proof uses delta_t quotients, the executed word uses only s_t with
nonnegative multiplicities. This distinction repairs the otherwise
invalid inference from an undirected diameter to a directed acquisition.

Fix any order of the factors, for example increasing t, and execute that
word. It takes c_old to the preselected c_new=u c_old. This compilation
is independent of the input permutation. Its actual all-input fee is

    TOTAL_change <= 3 n h^2,    scans_change <= n h^2.

The first coefficient table is still separately paid. The old arbitrary
coefficient shadow acquisition costs O(n h log h) in the near-soft regime,
so DC3 is not an asymptotic improvement over that alternative. Its new
content is a completely explicit directed path in the parent-compatible
FC graph, without analytical projection or additional odd-parent kernels.

## DC4. The order h directed diameter is unavoidable for this alphabet

The alphabet has h-1 commuting generators. At most

    binomial(h-1+m,m)

group elements can be represented by positive words of length at most m:
this counts all nonnegative exponent vectors of total at most m, including
duplicates. For m=o(h), its logarithm is o(h), whereas |U|=2^(h-1).
Therefore no o(h) worst-target directed-diameter bound is possible for
these FC generators. Combined with DC3, the directed diameter is Theta(h).

This only concerns reaching EVERY prescribed odd coefficient. A short
fixed list whose additive roots provide a weak spectral or variance
certificate may require substantially fewer reachable endpoints; DC4
does not rule out that constructive target. Nor does the positive-word
factorization prove any additive spectral property of its intermediate
coefficients. All h parent passes per transition remain in the scan bill.

## DC5. Verification and scope

The companion Python driver checks all odd target multipliers for
3<=h<=14, proves each chosen residual bit condition numerically, builds
the nonnegative exponent word, checks its length, and checks its directed
endpoint. It does not simulate physical insertion again: that mechanism
and its complete actual-runner checks are in the FC note and audit. The
new arithmetic checker is independent of the old or frozen checkers.

No new complete sorting upper bound is claimed. The remaining task is
to construct a much smaller useful root stream or a shared acquisition
bundle whose additive certificate repays its actual words and final
suffix; arbitrary-target reachability alone does not do that.
