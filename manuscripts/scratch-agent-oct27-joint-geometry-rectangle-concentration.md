# A real across-row concentration stock for the special rectangle

2026-10-27. All-size positive theorem on ONE actual SS5 rectangle history.
Unregistered and not Lean verified. The new dyadic-circle variance bound
removes one logH factor from the former diameter-squared threshold stock.
It does not itself remove the logH factor in actual ordinary moves or
scans. All thresholds below come from the same ordinary numerical array.

## RC1. One-sided dyadic-circle concentration

Let M=2^h. Let f be ANY real function on Z/MZ satisfying

    f(x+2^j)-f(x)<=Q_j, 0<=j<h, Q_j>=0.

All additions are moduloM. Then

    Var_uniform(f) <= (1/4) sum_(j=0)^(h-1) Q_j².     RC1

The bound is sharp when allQ_j=Q: f(x)=Q popcount(x) obeys every forward
inequality and has variancehQ²/4. The direction of the inequalities
matters: reverse differences need not be bounded by the sameQ_j, so
ordinary bounded-difference/Efron--Stein cannot simply be cited.

Proof by induction: putm=M/2. The top step is its own inverse, giving
|f(x+m)-f(x)|<=Q_(h-1). Definea(x)=[f(x)+f(x+m)]/2 onZ/mZ. Each of its
lower dyadic forward differences is the average of TWO genuine forward
differences of f, including their actual wraps, and is therefore<=Q_j.
The exact variance decomposition is

    Var(f)=Var(a)+(1/M)sum_(x<m)[f(x)-f(x+m)]²/2
          <=Var(a)+Q_(h-1)²/4.

Induction provesRC1. More generally, recursive antipodal averaging and
Hoeffding's elementary two-point bound also give

    E exp(theta[f-Ef])
       <=exp(theta² sum_j Q_j²/8).                  RC1b

One applies the conditional two-point exponential bound to the top
antipodal fiber, averages, then inducts on its conditional meana. Thus
RC1 includes an actual subgaussian concentration law, not only diameter.
No external paper is required for this elementary proof.

## RC2. Actual special-row height inequalities

Use H=2^h and the legal SS5 fixed-coefficient rectangle. The exceptional
e=3H/2 has really been acquired. At the exit of actual q-row, every
qH+3*2^v,0<=v<=h-2, ande is really held, with H-order retained.

For EACH actual numeric rank cutk, let t_u be the number of keys<=k in
physical H-columnu. H-order makes those keys the initialt_u sites of
that column. Heldg=qH+r gives

    t_((u+r)modH)-t_u <= q+floor((u+r)/H).

Definef(u)=t_u+u/H. Its true forward bound is

    f((u+r)modH)-f(u)<=q+r/H.

Reindex by the invertible residue multiplicationu=3z modH. For the row
seedsr=3*2^v this gives dyadic-circle inequalities with

    Q_v=q+3*2^v/H, 0<=v<=h-2,
    Q_(h-1)=3/2, from the actually helde.

Thus every cut of this SAME ordinary output satisfies

    Var(f) <= (1/4)[(h-1)q²+3q-6q/H+3-3/H²]
            <=h(q+3/4)²/4.                          RC2

These are actual column populations, not independently chosen binary
inputs. Finite boundaries are respected by the original column lengths;
the held-gap inequality remains valid at zero/full column cut heights.

## RC3. Exact physical inversion-area identity and rank stock

Let K=sum_u t_u=k+1. The binary inversion area M_k is the sum of its zero
positions minusK(K-1)/2. Evaluating the actual initial column segments
and completing the square yields the exact identity

    M_k=(H²/2)Var(f)-(H²-1)/24.                      RC3a

Consequently the actual q-row exit has

    M_k <= H² h(q+3/4)²/8 for EVERY original cutk,
    Qrank=2sum_k M_k
      <=(N-1)H² h(q+3/4)²/4.                        RC3b

This improves the earlier positive-semigroup diameter estimate'sh² to
h. All k arise from one actual permutation and the original Qrank, so
one may retain its REAL terminal stock rather than apply independent
maxima at subsequent records. The actual rank cut identity is also
valid when some H-columns have one fewer physical site.

## RC4. Across-row actual payment and rank-stream interface

The preceding2q-row provides the actual entry stock to q-row. Every
actual row success has physical gap>=qH and decreasesQrank by2gap*delta.
Therefore, with real entry/exit Q values retained,

    sum_(actual q-row) delta
       <=[Qentry-Qexit]/(2qH)
       <=(N-1)H h(2q+3/4)²/(8q).                   RC4a

For a SINGLE actual cut, the analogous actual binary fee is at most
its entryM divided byqH. The resulting safe whole-rectangle binary bill
hasO(BH h) for the nonexceptional rectangle, in place of the older
O(BH h²) diameter estimate, with the actual exceptional compilation
charged separately. The top row uses the genuinely vacuousC=BH tail
or its real supplied old-tail bound; it does not borrow a missing
previous row. If using a capacityC>=N, its initial rank/threshold stock
is the real current one.

All original rectangle passes remain executed. RC4 does not delete low
rank-span successes or turn binary fee into ordinary fee. Combined with
RG5 rank-packet entropy, it supplies an improved SHARED actual coarse
stock, but the immediate packet choice still yields logarithms involving
qH. A temporal rank-level/ordinary variation bound is still needed for
the final O(NlogB)-type special-module target.

## RC5. Variable residue coefficients are also allowed in the stock

The algebraic route's legal rotating-seed rectangle uses
r_(q,v)=c_q2^v modH, allv=0,...,h-1, with oddc_q. Its true row parents
are acquired by c_(2q)=3c_q modH, with actual positive H multiples.
No exceptional prefix is needed there. At each actual row output,
reindex by u=c_qz modH. RC1 applies with

    Q_v=q+r_(q,v)/H<=q+1,
    Var(f)<=h(q+1)²/4.

Changingc_q between rows does not change uniform variance; the actual
previous output is still the next input. This observation supplies a
concentration stock for that new legal word too. It does NOT assert its
move bound or treat separate coefficients as independent input samples.

The shared bitreverse tensor source was literally calibrated for the
rotating word throughh=b8, without resetting rows. At h8 fixed SS5 has
12.8737N rectangle moves and rotating has10.9908N; rotating row fees/N
are2,1.9870,1.9399,1.8215,1.5463,.8569,.3076,.5316. This is actual finite
source evidence that late rows change, not an all-size improvement:
early high rows still sustain large simultaneous traffic. All true2g/3g
parents were checked before each pass in that calibration.

## Fresh validation and remaining obligation

scratch-agent-oct27-joint-geometry-rectangle-concentration.py executes
real H-acquisition, actual exceptional compilation and EVERY actual
rectangle row. On each same output it extracts ALL original numeric
cuts, independently computes their physical binary inversion areas
from original rank positions, checks RC3a EXACTLY with Fractions, and
recursively checksRC1 and antipodal variance decomposition. It retains
all W/C/scans, including H acquisition and exceptional helpers.

The code and separate audit use this scratchprefix only, no frozen
validator/old audit or shared index. Exact finite audit counts are saved
in scratch-agent-oct27-joint-geometry-rectangle-concentration-audit.json
when the fresh run completes. The proofRC1--5 is all-size independent of
those counts. The final main goal remains active; this is a positive
shared stock strengthening, not a complete ordinary rectangle fee theorem.

Fresh audit completed:57 complete actual histories,192 actual q-rows,
27552 same-output original cut stocks, all exact circle/area checks pass.
Original actual totals remain34027 moves,95068 comparisons,65148 scans.
The test includes the common-source bitreverse tensor family, not
independently maximized rows. The initially slow diagnostic was stopped
and optimized to compute each cut area from rank-position prefix sums;
no old audit was overwritten or reused as a new result.

## RC6. Exact finite-boundary rank-time occupation/convolution identity

Let a be ANY distinct-rank H-sorted lengthN array, N>=1; H need not
divideN. Letp(k) be the actual physical position of original numeric
rankk,0<=k<N. For each rank-prefix lengthK=0,...,N, define

    t_u(K)=#{rank k<K:p(k)=u modH},
    b_u(K)=u+H t_u(K)-K.

Because a is H-sorted, the next insertion boundary in columnu is exactly
u+H t_u(K). The actual rankK occupies that boundary in its own column,
so b_(u(K))(K)=p(K)-K. Adding the next rank changes its own boundary by
H-1 and every other column's boundary by-1.

The finite endpoints close EXACTLY: writeN=mH+r,0<=r<H. AtK=0, b_u(0)=u.
AtK=N the actual column lengths arem+1 foru<r andm otherwise, so

    b_u(N)={H+u-r ifu<r; u-r ifu>=r}.

These are a permutation of0,...,H-1. No infinite extension or padded
array is needed, including empty columns whenH>N.

For any positive realz not equal1, putS_K(z)=sum_u z^(b_u(K)). The one-rank
update yields

    z S_(K+1)-S_K=(z^H-1)z^(p(K)-K).

Sum overK and useS_N=S_0. This gives the exact Laurent-polynomial identity

    [sum_(j=0)^(H-1) z^j]
       [sum_(k=0)^(N-1) z^(p(k)-k)]
      =sum_(K=0)^(N-1) sum_(u=0)^(H-1) z^(b_u(K)).   RC6

It extends toz=1 by continuity, or simply by comparing integer
coefficients. Thus this is an exact occupation histogram, not only a
moment inequality. The H-sorted condition is necessary for identifying
rankK's actual position with its current column boundary; without it
one would be describing the column-sorted output instead of a.

Equivalently, letD be the displacement of a uniformly sampled ORIGINAL
rank, and letJ be an independent uniform integer from0,...,H-1. LetB be
the boundaryb_U(K) for independent uniformK in0,...,N-1 and uniformcolumnU.
Then on the SAME fixed ordinary array,

    D+J has EXACTLY the distribution of B.           RC6b

All cut populations are linked through the actual monotone rank path;
this identity is precisely the shared occupation relation lost by
independently maximizing rank-cut states. There is no random INPUT or
algorithmic WORD inRC6b: the random variables only sample a deterministic
histogram to express the identity.

## RC7. All ordinary displacement moments inherit cut concentration

Each boundary's mean over columns is alwaysmu=(H-1)/2. SinceJ has that
mean and is independent ofD, Jensen gives, for EVERY convex realphi,

    (1/N)sum_k phi(p(k)-k)
       <= (1/(NH))sum_(K=0)^(N-1)sum_u
                              phi(b_u(K)-mu).        RC7a

This is a convex-order transfer with NO extraH factor, endpoint loss,
independent-cut maximization, or artificial source choice. In particular
if every actual cut has Gaussian moment bound

    (1/H)sum_u exp(theta[b_u(K)-mu])<=exp(theta² V/2),

then the ordinary permutation itself satisfies

    sum_keys exp(theta[position-rank])
       <=N exp(theta² V/2) for EVERY realtheta.       RC7b

ApplyingRC1b to the true SS5 row output, with physical scalingH, gives

    V=(H²/4)sum_v Q_v²
       <=(H² h/4)(q+3/4)²,
    #{keys: |position-rank|>=R}
       <=2N exp(-R²/(2V)).                          RC7c

For a rotating-coefficient row useV<=H²h(q+1)²/4. These are genuine
ordinary-key Gaussian tails at scaleH q sqrt(h), rather than the
former hard diameterH q h or a rank-cut-only estimate. No locality of
individual key ancestries is asserted.

A useful exact generating-function version ofRC7 is

    sum_keys exp(theta[position-rank])
      = [sinh(theta/2)/sinh(Htheta/2)]
           sum_(K,u) exp(theta[b_u(K)-mu]).

The prefactor is<=1/H for both signs oftheta, with limit1/H atzero.
It follows either fromRC6 or the independent centeredJ convolution.

## RC8. The acquired ordinary stock persists through the entire real batch

A successful actual inversion exchange of ranksa>b at physicali<j is
a two-point convex contraction of the displacement multiset. Before
it, the two displacements arei-a andj-b; after it they becomej-a andi-b,
with the same sum and both lying between the old extreme values.
Therefore the sum over keys of ANY fixed convex function of displacement
never increases under ANY subsequent actual successful insertion shift.
This does not require the later pass to be matching.

Consequently the ordinary Gaussian moment bounds inRC7, at each fixed
theta, remain valid throughout the ENTIRE subsequent actual batch of
nonmatching/matching full insertion passes. They need not retain the
same H-column shape, seed-row coefficients, or cutoff state. No free
restarting of the stock per helper is justified: one must use the real
current retained moment or an honestly shared batch estimate.

This allows an independently proved ordinary-runner inversion-count
fee to consume the same acquired Gaussian stock for a new sparse
acquisition schedule. The root is developing that actual nonmatching
fee/batch accounting; the present note supplies the exact same-input
finite-boundary transfer and its persistent moment premise.

The fresh checker now also compares the TWO entire integer histograms
inRC6 at every actual rectangle output, not merely numerical mgfs.
All original W/C/scans remain in the audit.
The latest completed audit checks192 exact ordinary/boundary histogram
convolutions in addition to27552 actual cut concentration/area stocks,
across the same57 full histories and192 rows. All pass; full costs remain
34027 moves,95068 comparisons,65148 scans. Each histogram includes ALL
prefixK=0,...,N-1 and allH physical columns, including finite uneven
column endpoints. No new numerical tolerance or random inference is used.

## RC9. Full generalization: arbitrary one-per-valuation forward steps

The common-coefficient restriction mentioned as a conservative boundary
in interim discussion is UNNECESSARY. The algebraic route observed, and
root and geometry independently checked, that RC1's same antipodal
proof gives the following strictly stronger all-size theorem.

Let H=2^h. Choose ANY physical residues p_v with v2(p_v)=v,0<=v<h.
No common odd factor, linear reindex, independence, or Gray ordering is
required. If a real circle function satisfies

    f(x+p_v)-f(x)<=Q_v for allx andv,

then EXACTLY as before

    Var(f)<=(1/4)sum_vQ_v²,
    Eexp(theta[f-Ef])<=exp(theta² sum_vQ_v²/8).        RC9a

Proof: the unique top-valuation residue is p_(h-1)=H/2 and is its own
inverse. Its antipodal fiber difference is therefore bounded in both
directions byQ_(h-1). Average those fibers. For each remainingp_v,
addition byp_v onZ/H projects to addition byp_v mod(H/2) onZ/(H/2);
the average difference is again the average of TWO true original
forward differences. The projected residues still have distinct
valuations0,...,h-2, one each. Induction applies WITHOUT reindexing the
circle by any coefficient. Both the exact variance decomposition and
conditional two-point mgf proof are unchanged.

Consequently suppose an actual H-sorted state holds ANY real seedtable

    g_v=q_vH+r_v, 0<r_v<H, v2(r_v)=v,

with allq_v>=1. Its actual cut-height functionf(u)=t_u+u/H obeys the
forward constraints withp_v=r_v andQ_v=q_v+r_v/H. All ofRC3 andRC6--8
therefore apply to that SAME current ordinary array with

    V=(H²/4)sum_v(q_v+r_v/H)².                       RC9b

This is a useful anisotropic seedtable stock: no uniformq-row, common
residual coefficient, original rectangle history, or common linear
reindex is needed. The seedtable orders may come from ANY actual paid
prefix, helpers or true positive semigroup acquisition, with their
original currentinput intact. Arbitrarily chosen rough seed residues
are allowed. The theorem does not grant their acquisition for free,
and it does not supply a small actual W/C/scans bound on an unsupported
bridge.

For a specialtable contained in[H,2H), Q_v<2 and henceV<H²h. This is a
real ordinary Gaussian stock after all those actual seed orders have
been acquired, even before all general residues are completed. A
future sparse nonmatching acquisition may use it through root's
ordinary insertion transport fee. Its subsequent inverted exchanges
retain the same fixed-theta convex moments byRC8.

## RC10. Root strengthening: exact cosh ratio and excess basis energy

The root supplied and independently proved the stronger retained-basis
formulation in scratch-root-oct27-digital-excess-concentration.md. That
note is the authoritative full proof; this section records only its
corollary for the present actual-stock interface, avoiding duplicate
presentation of the new root result.

If the ACTUAL array is H-sorted forH=2^h and genuinely holds any positive
gapsg_v withv2(g_v)=v,0<=v<h, let

    Vex=(1/4)sum_v(g_v²-4^v).

Then for ALL realtheta, its ACTUAL ordinary displacement satisfies

    sum_keys exp(theta[position-rank])
       <=N product_v cosh(theta g_v/2)/cosh(theta2^v/2)
       <=N exp(theta² Vex/2).

The chosen gaps may be belowH or arbitrarily aboveH. This usesRC6's
exact independent-uniform occupation convolution andRC9's arbitrary
one-per-valuation antipodal reduction, strengthened by root's exact
cosh ratio and its Gaussian excess bound. It is a genuine all-theta
proxy, rather than only a variance subtraction. WhenVex0 the actual
array is sorted, so the stock correctly vanishes.

All subsequent actual successful swaps preserve the fixed-theta
ordinary convex moments byRC8. One can choose any ACTUALLY held basis
from the current positive semigroup to reduce this real stock; missing
orders cannot be included and bases cannot be independently added.
Root's ordinary nonmatching insertion/batch transport can consume it.
The final acquisition optimization and optimal all-cost goal remain
open; no unexecuted seed is obtained from this analysis choice.

Supplemental same-history validation of the rootRC10 corollary is now
complete:384 exact rational cosh-ratio inequalities atw=2 andw=1/2
(theta=2logw) across the192 actual row outputs, plus their exact excess
second moments, all pass. This is additional actualhistory coverage of
the root theorem, not a separately claimed mathematical result. Counts
and fulloriginalW/C/scans are in the same fresh audit.
