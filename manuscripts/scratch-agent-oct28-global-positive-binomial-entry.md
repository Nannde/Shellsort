# A positive binomial basis gives subpolynomial-radix ordinary entry concentration

**WHOLE-WORD STATUS, 2026-10-28:** the intended TOTAL budget for the
specified fast-growing-R constructions in P86/P87, including P88's
variable-stage-C extension with the same physical scales, is now
DISPROVED by the single-input whole-word lower in
[`scratch-root-oct28-endpoint-fixed-whole-word-lower.md`](scratch-root-oct28-endpoint-fixed-whole-word-lower.md).
Its guarded inverse recursion proves
W>=Omega(N R h0^2/(log h0)^2) on ONE ordinary original input, retaining
the actual full prefix, all intermediate passes and the real final1.
For P87 the excess factor over the proposed total budget grows like R;
it also defeats P86's specified subpolynomial-R scan target. P88's
preselected C variation does not evade that construction. The positive
basis, entry moments, true parents and paid fine/anchor/scan/tail
resources below remain valid. This boundary does not disprove the
constant-R2/rho7 direction or establish a lower for all fixed schedules;
the main unrestricted optimality goal remains open.

GI8--9 further show that, with polynomial B=h0^(theta+o(1)), this
architecture has worst actual comparison and TOTAL cost
Omega(N h0^2/[log h0 * loglog h0]) for EVERY fixed per-word choice
2<=R<B/2, INCLUDING predetermined varying physical ratios under GI9's
guards. Those guards keep the same fixed polynomial radix, row structure
and bounded integer unit updates |lambda_s|<B. The input-independent
scan bill supplies one branch of the obstruction; no equally strong
successful-moves-only claim is made in that branch. Thus slower ratios
or pauses between fast jumps do not recover the earlier
N h0^2/(log h0)^2 joint target. The R2 direction remains open at its own
larger scan order; different architectures remain outside this boundary.

2026-10-28. Stronger positive all-size entry theorem for the constant
physical-halving rotating construction. It improves fixed-rho7 P7 by
choosing rho=2^r-1 and representing binary digits by positive binomial
coefficients. The true old physical prices are retained, and every
intermediate binary valuation is supplied BEFORE the current offset row.

This does not yet prove a smaller total move/comparison fee. The
specific rotating word's coarse traffic remains the missing bill.
Root and this lane independently derived the same positive identity;
the theorem and fresh literal realization are recorded here once.

## P81. True old tables and the new fixed-word parameter family

Choose B=2^t and an integer3<=r<=t, and put

    rho=2^r-1,      lambda=rho-B (odd).

At each physical H=2^h, the actual complete word requests H, followed
by H+(c_H B^j mod H) for B^j<H in descending j. Across halving
physical scales take c_H=c_(2H)*lambda^(-1) modulo H. Only this
smaller-modulus congruence is required; canonical representatives need
not satisfy it modulo2H. It implies

    c_(2^aH)=lambda^a c_H modulo H.

After the REAL H-pass, all old acquired physical generators

    G_(a,j)=2^aH+(c_(2^aH)B^j mod2^aH),    a>=1      (P81)

remain held. Earlier rows at a starting formal H_top>=N and above
are globally vacuous. Define their units consistently; then they are
genuine orders on all ordinary inputs and cost zero work. No near-H
current table or signed order is supplied for free.

## P82. Exact positive binomial valuation witnesses

For a current place d_j=B^j and binary offset
0<=s<min(t,h-jt), write s=rq+b with0<=b<r. The exact identity is

    2^s=2^b(rho+1)^q
       =sum_(a=0)^q 2^b binom(q,a) rho^a.            (P82)

Use it to form the positive ACTUALLY HELD distance

    f_(j,s)=sum_(a=0)^q 2^b binom(q,a)G_(a+1,j).     (P83)

For the actual highest digit radix b_j=2^min(t,h-jt), lambda equals
rho modulo b_j. All old modulus terms in P81 vanish modulo b_jd_j.
Therefore

    f_(j,s)/d_j
      ==c_H sum_a 2^b binom(q,a)lambda^(a+1)
      ==rho c_H 2^s modulo b_j.                     (P84)

Since rho*c_H is odd and s<log_2 b_j,

    v_2(f_(j,s))=jt+s.                              (P85)

Every coefficient in P83 is a nonnegative integer. The argument works
with a partial highest digit and arbitrary odd current unit, and uses
no numerical-input-specific accident.

## P83. Physical price and exact all-theta proxy

The true old gap G_(a+1,j) is less than2^(a+2)H. Thus

    f_(j,s)<4H2^b sum_a binom(q,a)2^a
                    =4H2^b3^q.                     (P86)

Only old depths a+1<=1+floor((t-1)/r) are required, with their real
physical scale factors2^(a+1). Filling all h binary valuations by P83
allows the already proved ordinary DEC theorem to apply on the actual
output of the H-anchor. Define the exact finite arithmetic quantity

    F(t,r)=sum_(s=0)^(t-1)4^(s mod r)9^floor(s/r).

Then, with m=ceil(h/t),

    V_entry=(1/4)sum_(v<h)(f_v^2-4^v)
              <=4H^2 m F(t,r).                      (P87)

For a simple uniform closed estimate, split s by its quotient q. The
sum of its possible remainders is at most(4^r-1)/3 and the geometric
sum over q is at most9^(floor((t-1)/r)+1)/8. Hence

    F(t,r)<= (3/8)4^r9^(t/r),
    sigma_entry<=sqrt(3/2) H sqrt(m) 2^r3^(t/r).      (P88)

Choose r to be the nearest permitted integer to
sqrt(t log_2 3), capped to[3,t]. For unbounded t,

    sigma_entry/H <=sqrt(m) 2^(2sqrt(t log_2 3)+O(1))
                     =sqrt(m) B^o(1).               (P89)

This is a growing improvement over the former one-frame B sqrt(m)
proxy, and over fixed-rho7's B^(log_7 2) sqrt(m). All-theta Gaussian
means the genuine empirical ordinary displacement MGF, not merely a
second moment or binary-word mean.

For t<3 use the existing fixed-radix baseline word. The finite small
t cases are not covered by an unavailable r in[3,t].

## P84. The actual anchor, offset degree and complete fee boundary

For the H-anchor itself use P87 on the previous completed scale2H;
ordinary runner transport pays W_H<=C n sqrt(m(2H))2^r3^(t/r).
Its comparisons and scans remain literal. The current offset row is
not assumed to have executed when claiming this anchor price.

At each actual current target g=H+u, let

    G=2H+(c_(2H)d_j mod2H),
    f=H+(c_H B d_j mod H),
    k=(rho*u-(c_(2H)d_j mod2H)-(c_HB d_j modH))/H.

The current unit relation makes k integral, and k>=-2. The exact
genuine parent identities are

    Bg=f+[B-1+(Bu-u_far)/H]H,
    rho*g=G+f+[rho-3+k]H.                           (P810)

All brackets are nonnegative; the latter is at least rho-5>=2.
At a partial top digit f=H. Hence every current target has real Bg
and rho*g parents and degree at most(B-1)(rho-1). The actual MP/LS
fine theorem applies on each descending row.

If B is a fixed power of h0=ceil(log_2N), then r=Theta(sqrt(log h0)),
rho=B^o(1), and that degree is B^(1+o(1)). The fine fees for fixed
polynomial original-rank packets are therefore still subleading to
the desired n h0^2/log h0 when the power of B is strictly below1.
The number of real halving-stage requests has scans
O(n h0^2/log h0), including all anchors and a final real1-pass.

These favourable resources do NOT pay the actual coarse swaps.
The safe independent degree bound still gives an extra growing factor,
and the generic additive-band/normalized-GS shortcuts were already
disproved. No improved TOTAL rate is asserted from P89 alone.

## P85. Exact construction and physical validation

The fresh standalone checker constructs every old generator in P83
at its real physical modulus, verifies positive binomial coefficients,
all binary valuations, P87 and true P810 parents, then executes actual
ordinary complete histories from a genuinely vacuous top table.
Every older acquisition is counted in that same word; it is not an
unpaid prefix. All prior orders are retained throughout.

The theorem is the positive integer argument P82--88. The finite audit
checks its implementation and ordinary endpoint semantics; it does not
replace that proof or establish the missing coarse bound.

Fresh completed audit: 936 arithmetic parameter cases through h=256,
41,907 positive binomial basis gaps, with checked old depth at most13.
Thirty-six actual ordinary prefix histories execute174 real anchors and
374 real offset passes/true parent pairs from a genuinely vacuous upper
boundary. Every old acquisition is included in the same numerical word.
They pay801,102 moves,3,893,012 actual key comparisons and3,216,772
scans, with198 actual basis-held checks and the ordinary second-moment
consequence. Every exact positive valuation and physical price bound
passes; all runs complete with exit0. The audit is
`scratch-agent-oct28-global-positive-binomial-entry-audit.json`.
The checker selects r by exact finite minimization of F(t,r); the
asymptotic existence estimate P89 uses the displayed rounded square-root
choice and does not depend on fitting these finite minimizers.

## P86. One parameterized theorem for a fixed dyadic physical ratio R

The same positive argument holds with ANY fixed dyadic physical ratio
R>=2 for the whole N-dependent word, not just2. Use actual scales
H_prev=R H and choose rho=2^r-1>=2R+3, lambda=rho-B. The old tables
at physical depths a+1 now have their TRUE prices

    G_(a+1,j)<2R^(a+1)H.

The exact positive binomial witness P83 and valuation proof P84--85
are unchanged, since they use only lambda==rho modulo the actual
current digit radix. Its real price is

    f_(j,s)<2R H 2^b(R+1)^q,    s=rq+b.              (P812)

Define F_R(t,r)=sum_(s<t)4^(s mod r)(R+1)^(2floor(s/r)).
Then the existing ordinary DEC theorem gives

    V_entry<=R^2 H^2 m F_R(t,r)
      <=(3/8)R^2 H^2 m4^r(R+1)^(2t/r),
    sigma_entry/H<=sqrt(3/8) R sqrt(m)2^r(R+1)^(t/r). (P813)

For the geometric-series estimate, the exact multiplier before
4^r(R+1)^(2t/r) is at most
(R+1)^2/[3((R+1)^2-1)]<=3/8 for R>=2. No physical depth cost or
base digit prefactor has been discarded.

At each current target the true RP identities now have oldG at RH and

    rho*g=oldG+currentfar+[rho-R-1+k]H,    k>=-R.

The coefficient is nonnegative because rho>=2R+3. Thus actual Bg and
rho*g orders, proper B-colouring, and maximum degree
U<=(B-1)(rho-1) still hold. The REAL H-anchor must be priced from the
preceding completed R H row's stock; the physical scale factor R is
retained in that transport fee as well.

For a given t,R choose r near sqrt(t log_2(R+1)), subject to
rho>=2R+3 and r<=t. If log R=o(t), the square-root choice eventually
satisfies both constraints and yields

    sigma_entry/H<=R sqrt(m)
              2^(2sqrt(t log_2(R+1))+O(log R+1)).     (P814)

For example let h0=ceil(log_2 N), choose B=2^t with t=Theta(log h0)
and fixed exponent B=h0^(theta+o(1)),0<theta<1, and choose a dyadic
R with log_2 R=Theta(log h0/loglog h0). Then R,rho and the extra
P814 factor are h0^o(1), while U=h0^(theta+o(1)). There are
O(h0 loglog h0/log h0) physical stages. Their actual scans are

    O(n h0^2 loglog h0/(log h0)^2).                  (P815)

With polynomial original-rank packet width, the strict-row MP/LS
fine fees sum to n h0^(1+theta+o(1)), subleading to P815. The true
anchors sum to n h0^(3/2+o(1)), also subleading. Formal top tables
are globally vacuous. If h0 is not a multiple of log_2R, execute the
physical stages while H>R, then execute the last actual remaining
dyadic anchor1<=H<=R and its partial table (if H=1 it already sorts).
The preceding stock and the same anchor transport calculation pay the
last anchor. For its sole m=1 offset use the ACTUAL smaller parent
H*g, an H-multiple already held, together with rho*g from RP; since
rho is odd and H dyadic its degree is at most(H-1)(rho-1)=h0^o(1).
Using full B in that terminal degree bound would retain an unnecessary
h0^theta factor and is not the argument. Thus the complete last
anchor/table costs n h0^o(1). At that actual completed table, P813 gives
sigma<=C R^2 sqrt(m)2^r(R+1)^(t/r)=h0^o(1). A final REAL gap1 therefore
costs at most4n sigma+2n in TOTAL by the ordinary transport bound.
This closes the final finite boundary with a subleading paid cost.
No actual coarse move fee for the earlier rows is supplied by these
resources, so P815 is a scan bound, NOT a claimed TOTAL upper.

This single parameterized theorem records the genuine moment gain
while avoiding a proliferation of output-only candidate templates.
It escapes the known R^2/B signed source scale in that subpolynomial-R
regime, but does not prove an arbitrary-input worst-case fee bound.

The existing checker now also verifies40 general-R integer parameter
cases (R=2,4,8,16,32), with each positive physical old-frame basis,
every valuation and exact rho-parent coefficient, including partial
highest digits. These are arithmetic checks; the36 ordinary physical
histories above remain the R=2 literal subset. All updated checks pass
with exit0, without claiming unexecuted large-R literal histories.

A genuine complete macro fallback is available: with true Bg and rho*g,
execute 2^(t-1)g,...,2g,g. Each helper has true double and rho multiple,
so its real degree is at most(rho-1)/2 and TOTAL is O(nrho) per helper.
The exact macro endpoint is F_g. The complete independent fallback costs
O(nrho t) per requested offset, hence O(nrho h0^2/log R) over this
physical-scale family. Because rho>=2R+3, the coefficient rho/log R does
not tend to zero. Thus compiling every target independently this way
returns a baseline-or-worse certificate; it cannot turn P813 into a new
TOTAL bound. This is only a limitation of that displayed upper formula,
not a lower bound on actual word costs or shared-helper compilers.

## P87. One polynomial-R resource example reaches the target scan order

The condition logR=o(t) in P814 is a sufficient asymptotic simplification,
not a premise of the exact theorem P812--813. A small fixed polynomial
R is also legal and removes P815's extra loglog factor from the SCAN bill.

Let h0=ceil(log_2N), L=log_2 h0, and, for sufficiently large h0, choose

    t=floor(L/4),  q=floor(L/100),  r=ceil(L/20),
    B=2^t=h0^(1/4+o(1)),
    R=2^q=h0^(1/100+o(1)),
    rho=2^r-1=h0^(1/20+o(1)).                    P817

Use the existing fixed-radix baseline for the finite small h0 where
these choices have not yet met their guards. Eventually q>=1,
rho>=2R+3, r<t and rho<B. These parameters are fixed for the ENTIRE
N-dependent word. The exact positive binomial basis and true parent
identities from P86 therefore apply without modification.

There are O(h0/logh0) physical stages and O(h0/logh0) offsets per longest
row. Summing the actual requests gives

    scans=O(n h0^2/(logh0)^2).                    P818

The true degree is U<=(B-1)(rho-1)=h0^(0.30+o(1)). The SAME already
proved strict-row MP/LS fine-packet resource calculation, with fixed
polynomial original-rank packet width, sums to

    fine fees <=n h0^(1.30+o(1)).                 P819

For anchors use P813 DIRECTLY, retaining the extra preceding physical
factor R. Its moment multiplier at an actual H-anchor is

    R^2 2^r(R+1)^(t/r)
       =h0^(2/100+1/20+1/20+o(1))
       =h0^(0.12+o(1)).

The sum of sqrt(m) over physical stages is
O(h0^(3/2)/(q sqrt(t))). Thus the real anchor resource is

    anchors <=n h0^(1.62+o(1))/(logh0)^(3/2),     P820

which is subleading to P818. Rounding t,q,r changes only o(1) in these
displayed powers; no use of the logR=o(t) approximation is made.

At the final actual H<=R use the already described effective H*g and
rho*g parents, with degree at most(H-1)(rho-1)=h0^(0.06+o(1)). The last
anchor, terminal table and real gap-one transport have resource at most
n h0^(0.12+o(1)), so the ordinary finite boundary is still subleading.

This SINGLE explicit example improves the paid scans/fine/anchor/tail
resources of the same P86 family. It does NOT pay the actual coarse or
mixed row traffic. The SD full-prefix row obstruction and AR fixed-rho
row obstruction prevent assuming those fees are uniformly O(nm).
Consequently P818 is the target SCAN order, not a TOTAL upper bound or
a solution of the main all-fixed-word problem.

## P88. Variable stage rotations retain a positive prefix-product basis

The parameter C in rho=2^r-C may vary at EVERY physical stage without
losing the actual old-table certificate. This is one extension of the
same resource family; it does not pay coarse moves or assert that varying
the units prevents a hard source from regenerating.

Fix Q=2^r<B and, BEFORE seeing the input, choose any sequence of positive
ODD integers C_s<=C_max<Q-(2R+2). Put rho_s=Q-C_s and
lambda_s=rho_s-B, so every rho_s>=2R+3 is odd. The physical stages,
anchors and descending offsets are exactly those of P86. Only the unit
division parameter lambda_s varies. Formal older tables above a vacuous
top may be extended by any same-bounded C values; they remain genuine
vacuous orders on every finite input.

At one current H checkpoint look BACKWARD through the real chronology,
indexing its last unit relation by l=1, then earlier ones by l=2,3,...:

    c_(R^k H)==c_H product_(l=1)^k lambda_l (modH).

Every actual old generator still has its TRUE physical price

    G_(k,j)=R^kH+(c_(R^k H)d_j modR^k H),
    R^kH<=G_(k,j)<2R^kH,  d_j=B^j.             P821

Only the smaller-modulus congruence is used; canonical representatives
are not assumed to agree modulo a larger old modulus.

Put P_0=1 and P_a=product_(l=2)^(a+1)rho_l for a>=1. The elementary
exact identity is

    Q P_a=P_(a+1)+C_(a+2)P_a.

Define A_(0,0)=1, zero outside0<=a<=q, and

    A_(q+1,a)=A_(q,a-1)+C_(a+2)A_(q,a).

All coefficients are nonnegative integers. Multiplication by Q proves

    Q^q=sum_(a=0)^q A_(q,a)P_a.                P822

Constant C reduces to binom(q,a)C^(q-a). Variable C needs this positive
recurrence, rather than an unproved binomial formula in repeated units.

For a current digit and binary offset s=rq+b,0<=b<r, use the actually
held distance

    f_(j,s)=sum_(a=0)^q 2^b A_(q,a)G_(a+1,j).  P823

At its actual radix b_j dividing B, the old residue products are
rho_1 P_a. The old modulus terms vanish modulo b_j d_j, so

    f_(j,s)/d_j
      ==c_H rho_1 2^b sum_a A_(q,a)P_a
      ==c_H rho_1 2^s (mod b_j).

Since c_H and rho_1 are odd, v2(f_(j,s))=jt+s EXACTLY. Every partial
top digit is included. All coefficients combine genuinely acquired old
physical distances with positive integer multiplicities.

The price does not discard any physical old depth. With
S_q=sum_a A_(q,a)R^a, the recurrence gives

    S_(q+1)=R S_q+sum_a C_(a+2)A_(q,a)R^a
              <=(R+C_max)S_q.

Consequently

    f_(j,s)<2RH 2^b(R+C_max)^q.                P824

The greatest old depth required remains1+floor((t-1)/r). Define

    F_(R,Cmax)(t,r)
      =sum_(s<t)4^(s modr)(R+C_max)^(2floor(s/r)).

The ordinary DEC theorem applies on the ACTUAL post-anchor state and
provides

    V_entry<=R^2 H^2 m F_(R,Cmax)(t,r),
    sigma_entry/H<=sqrt(3/8) R sqrt(m)
                         2^r(R+C_max)^(t/r).  P825

The same geometric-series constant3/8 holds because R+C_max>=3.
For log C_max=O(logR) and logR=o(t), the rounded square-root choice of
r yields the same subpolynomial P86 resource, with R+C_max in place
of R+1. The current true-parent identity depends only on its immediately
preceding rho_1, so Bg and rho_1*g remain held and the degree is at most
(B-1)(rho_1-1). Fine packets, actual anchors, scans and the effective
terminal H*g parent remain part of the same literal word.

There is also a direct P87-scale example, using EXACT estimates rather
than the sufficient logR=o(t) simplification. Keep its displayed
t=floor(L/4), q=floor(L/100), r=ceil(L/20), where L=log2 h0. Choose ANY
preselected odd C_s<=R^4. Eventually R^4+2R+2<Q, so all guards hold.
The scans remain P818, and U<BQ gives the same exponent0.30 in P819.
The anchor multiplier, INCLUDING its preceding physical factor R, is

    R^2 Q(R+R^4)^(t/r)
      =h0^(0.02+0.05+0.20+o(1))
      =h0^(0.27+o(1)).

The true anchors therefore sum to at most
n h0^(1.77+o(1))/(logh0)^(3/2), still below the scan scale P818.
The last finite boundary is paid by the same actual-parent argument
with this multiplier; no unpaid terminal sort is introduced. This new
example does not alter P87's constant-C exponent0.12 or bound P820.

Varying C is a fixed input-independent freedom. C near R does NOT
eliminate SD's local obstruction: its amplitude and low-subdigit size
can be retuned. Neither a moment certificate nor stage-to-stage unit
variation pays the missing actual coarse/mixed traffic. No TOTAL-rate
improvement is asserted in P88.

The new independent checker is
`scratch-agent-oct28-algebra-global-variable-rotation-basis-check.py`,
with its adjacent JSON audit. It verifies328 variable old-modulus paths,
7,608 positive basis gaps,2,684 nontrivial positive Newton identities,
1,338 partial-top gaps,412 exact entry-proxy bounds and738 true immediate
rho-parent identities. Twelve actual ordinary full words with genuinely
varying C start from a vacuous top, execute96 real anchors and108 real
offset passes, and check108 parent/degree gates plus339 directly held
positive old basis gaps. Every acquisition is in that same paid history;
the literal totals are5,585 shifts,22,080 key comparisons and17,664 scans.
All checks exit0. The finite audit establishes implementation and endpoint
semantics, not a missing coarse-fee estimate or a new worst-case rate.
