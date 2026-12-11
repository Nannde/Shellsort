# A genuinely paid small anchor from exponential localization

2026-10-19. Ongoing root construction, using the actual matching compiler
MR1--MR2 and persistent convex displacement moments already proved in
the live research. This is an acquisition bound, not a final Shellsort
asymptotic improvement. It improves the particular O(Nd) direct-anchor
estimate in the affine-dictionary construction to O(N log^2(2d)).
All comparisons and scans remain separate. No frozen registration or
Lean verification is claimed, and this is not a stopping result.

## LA1. Entry and literal operation

Let x be an ordinary rank permutation of length N. Suppose R>0 and fixed
absolute constants A,c>0 satisfy

    sum_keys exp(c |position(key)-rank(key)|/R) <= A N.       (LA1)

For an integer 1<=K<=R, execute the actual recursive acquire(K): acquire
2g, acquire3g, execute the complete g-pass; ignore g>=N or previously
executed gaps. The seen set and every choice are input independent.
It may contain previously completed requests, whose orders really hold.
Every newly executed gap belongs to {K 2^a 3^b:a,b>=0}, and its 2g,3g
orders are genuinely held. Therefore each pass's successes are a
matching, including on unequal finite runners. Its exact output at the
end of this entire call is Q_K x, and its move count is no more than
the direct K insertion cost. These are MR1--MR2, not an assumption
that the original direct pass was matching.

Each actual inverted transposition preserves or decreases the sum of
every convex function of signed rank displacement. Consequently LA1
continues to hold before EVERY helper pass in this real acquisition.

## LA2. An especially simple matching-tail bill

Consider one successful pair at positions i,i+g with keys a>b. At its
entry cut,

    |a-i|+|b-(i+g)| >= g+(a-b)>g.

At least one of its endpoints has absolute rank displacement >g/2.
Successful pairs are disjoint, so different successes can be charged
to different such endpoints. Thus the actual matching pass has

    W_g <= min(N/2, A N exp(-c g/(2R))).                    (LA2)

This uses the full input and its current displacement profile. No
independence between keys or passes, no frozen endpoint set, and no
artificial truncation of successful insertion chains is used.

## LA3. Summing every smooth helper, including the distant ones

Put d=R/K>=1 and u=log(2d). Helpers g<=R number at most

    (1+log(d)/log2)(1+log(d)/log3) <= C u^2.

Each costs at most N/2. For j>=0, helpers in [2^j R,2^(j+1)R)
number at most C(u+j+1). Indeed a has O(u+j+1) possible values and
for each a the admissible b lie in a half-open interval of length
log2/log3<1, so there is at most one b. The finitely many actual
helpers below N are a subset of these sets. LA2 gives their tail
bill at most

    A C N sum_(j>=0) (u+j+1) exp(-c 2^j/2)
        <= C_(A,c) N u.

Together these prove the all-N acquisition estimate

    W_acquire(K)(x) <= C_(A,c) N log^2(2R/K).               (LA3)

Vacuous helpers above the actual array are omitted, never simulated
on a padded input. A previously seen helper can only reduce the
executed subset. If K>=N the call is vacuous and the inequality is
automatic. Thus arbitrary physical N/R ratios cause no boundary fee.

## LA4. Constructive consequence and unpaid obligations

In the affine dictionary construction with R=2^m, Q=R-1,
d=2^s and K=R/d, first actually acquire Q and then K. The same
persistent LA1 pays Q by O(N) and K by LA3, for a combined
O(N log^2(2d)) moves, replacing that construction's O(Nd) estimate.
The two resulting checkpoints are the exact direct-pass checkpoints;
the held Q,K orders and every later affine parent identity remain
valid. The larger spread dictionary is actually obtained on the same
input. No free smaller anchor or favorable entry restriction is added.

The call uses at most O(log^2(2N/K)) different gap requests. A scan
bound follows by paying at most N per request, but this generally
depends on N/K rather than R/K. The exponential tail makes MOVES
cheap; it does not make far helper scans free. Retained conductors
and cross-call seen-set sharing may reduce the real request count,
but require their own accounting. No O(N log^2 d) comparison bound
is inferred from LA3 alone.

In particular, buying a much larger d is now affordable for the MOVE
construction, and its later random-height or fixed-table traffic is
still unpaid. One must prove an actual whole-grid improvement or a
strong enough common-word certificate before changing the final
worst-case conclusion. The research continues.

## LA5. In fact the first displacement moment suffices

The useful acquisition bound needs less than LA1. Put

    F(x)=sum_keys |position(key)-rank(key)|,
    z=F(x)/(N K).

Every inverted transposition decreases or preserves F. The disjoint
successful pairs of a genuinely matching g-pass satisfy, by LA2's
two-endpoint inequality,

    g W_g <= sum_successful_pairs (D_a+D_b) <= F(entry)
                                                   <= F(x).

Therefore the whole actual acquisition has the universal estimate

    W_acquire(K)(x)
        <= sum_(a,b>=0) min(N/2, F(x)/(K 2^a 3^b)).        (LA5)

This infinite sum is just an upper bound on the FINITE real helper
set. It never asks the algorithm to execute any illegal gap. If
z<=1/2 it is at most

    (F(x)/K) (sum_a 2^(-a))(sum_b 3^(-b))=3F(x)/K.

If z>1/2, helpers with 2^a3^b<=2z number O(log^2(2+z)).
Those with 2^j(2z)<2^a3^b<=2^(j+1)(2z) number at most
C[log(2+z)+j+1], as in LA3, and each costs at most N/2^(j+1).
Summing the geometric tail proves

    W_acquire(K)(x) <= C N log^2(2+F(x)/(N K)),            (LA6)

with a universal absolute C. The stronger small-z estimate above
should be retained rather than losing it in LA6's additive N.
Equivalently W<=C N psi(z), where psi(z)=z for z<=1 and
psi(z)=1+log^2 z for z>1. The junction constants are absolute.

In particular F(x)<=C_0 N R gives the same O_(C_0)(N log^2(2R/K))
small-anchor fee, WITHOUT an exponential entry moment. This broader
entry can be useful when only genuine coarea/footrule information has
been obtained. The exact output, parent readiness, arbitrary physical
N, prior seen-set handling, and unpaid scan distinction in LA1--LA4
are unchanged. It does not make acquisition free or prove an ordinary
whole-grid bound.
