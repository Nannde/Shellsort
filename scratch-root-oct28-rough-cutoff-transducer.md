# Exact finite-state recursion with nonnegative paid-prefix accumulation

2026-10-28. This strengthens CR's difference-of-residuals interface to
a single deterministic state process with actual nonnegative rewards.
It gives an exact algorithm for every fixed binary period and all column
counts. CT30--33 below now prove canonical quadratic prefix growth for
this fixed priority family; RF7 gives its direct ordinary all-N transfer.
The unrestricted main optimum remains unproved.

## CT1. Fix one actual cutoff, and retain its entire state

Fix m>=1,R=2^m,P=11(R/2)^2. Let Y_k be the affine array obtained from
the rectangular original X_k after ALL mixed priority requests pi>P/9.
Here pi(r2^a3^b)=r(2^a3^b)^2, r in{1,5,11}, with the established order.
Store its displacement vector v_k(i)=Y_k(i)-i on i=0,...,R-1. Let v_0=0.

Define T0(z)=z+(R-1)-2*((3^(-1)z) modR). The column-lift map on vectors is

    Lift(v)(i)=T0(i+3v((3^(-1)i) modR))-i.            (CT1)

This is CR1 with its runner translation written in one residue formula.
It maps the ACTUAL lower-level cutoff state to the higher-level state
after priorities>P. No source reinstallation or independent optimization
of ranks occurs.

Let B_m be the finite word of all requests with P/9<pi<=P, in original
priority order. Let A_m be the remaining word with pi<=P/9. Set

    v_k=F_(B_m)(Lift(v_(k-1))),
    b_k=actual periodic moves of this B_m execution,
    t(v)=actual periodic moves of A_m on state v.     (CT2)

All executions count one physical period R. The proved CR paid-prefix
identity shows that its earlier prefix fee is precisely the lower-level
prefix fee. Starting at X0=id, induction therefore gives

    F_k(P/9)=sum_(j=1)^k b_j,
    E_k=sum_(j=1)^k b_j+t(v_k).                      (CT3)

Unlike subtracting two unrelated nonnegative residual bounds, CT3 has
ONLY actual nonnegative terms. It is an equality for the full mixed
history. The band transition repeats the same finite word at each k,
but its entry state is evolved, never reset.

For each core and fixed binary exponent, pi increases by9 when the
ternary exponent increases by1. Thus the half-open priority band contains
at most one such ternary exponent. Its gaps satisfy g<=11R/2, so it has
at most3(m+3) requests. Every pass is matching on reachable states, giving
b_k<=3R(m+3)/2. This is an upper; it does not prove b_k has positive size.

## CT2. The reachable state set is genuinely finite, uniformly in k

The affine maps retain period R, integer values, distinct residues and
zero displacement sum. For CT1, the intermediate map i+3v(inv3*i modR)
is an affine bijection: its residues are3Y(inv3*i), a permutation, and
its mean displacement is0. Composition with T0 preserves zero sum since
the intermediate residues visit every residue exactly once. Matching
passes preserve the same properties by actual pair swaps.

Every Y_k holds every smooth gap s with s²>P/9. In particular it holds
R and q=3^ceil(log_3 R), where R<=q<3R and gcd(q,R)=1. These are genuine
earlier requests or initially inert large orders, so neither is unpaid.
The q-order gives, for each residue i,

    v_k(i)-v_k(i+q)<q.

The directed q-cycle visits all R residues. Summing at most R-1 such
inequalities bounds every pairwise difference by(R-1)q. Zero mean then
implies |v_k(i)|<(R-1)q<3R² for every i. Thus all reachable vectors belong
to a finite integer set of size at most

    (6R²+1)^R.                                     (CT4)

No assertion is made that every vector in this box is reachable or
satisfies the held orders. The deterministic transition is needed only
on the reachable orbit, where CT1--2 and matching are proved.

Consequently for each FIXED m the orbit from0 eventually repeats. If
v_(s+d)=v_s, its future states and rewards repeat with period d. If
C=sum_(j=s+1)^(s+d) b_j, then

    E_(k+d)=E_k+C for every k>=s.                    (CT5)

An unbounded exact search is therefore a terminating algorithm for this
fixed-m orbit and its all-k eventual formula. The supplied bounded search
reports UNKNOWN if its limit is reached; it never promotes that outcome
to a cycle certificate. The enormous bound CT4 gives no useful uniform
transient or positive reward estimate as m grows.

## CT3. Completed exact cycles, not a conjectured all-m stabilization

The saved run completely certifies the reachable orbit for m1,...,10.
All these orbits enter a FIXED POINT (cycle length1). The preperiods are

    m:           1  2  3  4  5  6   7   8   9  10
    preperiod:   1  1  2  2  4  7  10  21  35  71.

For each certified fixed point the exact per-step reward is R*m/2.
The certificate saves its full displacement vector, exact band, all
transient rewards, tail fee and a hash; direct reapplication verifies
both the vector equality and the reward. Hence these FIXED ten m cases
have an all-k eventual linear formula, not merely a finite observed trend.
No extrapolation to m11 or larger is part of the certificate.

Independent direct replay from original X_k for m1,...,8,k1,...,12
checks96 full cutoff-state identities and96 full-fee identities CT3.
The diagonal examples split as follows:

    m=k:          5       6       7       8
    sum b_j:     272     768     2117    5515
    tail t:      124     352      921    2305
    full E:      396    1120     3038    7820.

These finite splits show the prefix is already paying a substantial
part of the fee, but do NOT establish its uniform asymptotic fraction.

## CT4. The actual remaining all-size obligation

To close the RF lower on square originals it would suffice to prove

    sum_(j=1)^m b_j >= epsilon R m²                 (CT6)

uniformly in m, for some fixed epsilon>0. A weaker route may use the
nonnegative t(v_m) as well. Either must be proved along this one reachable
state process; arbitrary per-step extrema are not substitutable.

The fixed-point data does not prove CT6: at m10 stabilization occurs only
after71 layers, whereas the needed diagonal has10 layers. Letting k tend
to infinity at fixed m, then asserting a bound at k=m, would reverse
the required order of parameters. Even a theorem asserting all-m fixed
points of reward Rm/2 would still need a uniform transient-cost estimate.

This finite-state interface keeps the original rank/residue correlations,
the same actual prefix and every paid reward. It removes the artificial
sign problem of separately bounded residuals, but does not solve CT6.
The candidate's actual move order and the unrestricted objective remain
active and unresolved; comparisons/TOTAL for this candidate were already
Theta(Nlog²N) from scans, independently of this experiment.

## CT5. Files and scope

scratch_root_oct28_rough_cutoff_transducer.py implements the reachable
state transition and bounded cycle finder. Its JSON contains complete
cycle entries for the ten certified periods. The independent direct
original replay is verify_root_oct28_rough_cutoff_transducer.py; its
output reports PASS96 state identities,96 fee identities,10 fixed points
and30 repeated-cycle checks. No finite ordinary array was executed by
this audit; that transfer is the separate already proved RF theorem.

## CT6. Layer-dependent exact truncation and a uniform early-prefix upper

The fixed-m cycle certificate is not needed for this deduction. The
original X_j holds both R-order and3^j-order (PR3), and actual complete
passes preserve both orders. Thus throughout the j-th real history every
request r2^a3^b with a>=m OR b>=j is a true identity. In particular the
j-th band can be restricted exactly to

    B_(m,j)={g in B_m : R does not divide g and3^j does not divide g}.

This is an equality of actual entry, exit and moves. It is not an
omission of a pass merely because that pass was inactive on another
source. At fixed core r and ternary exponent b, the band inequality is

    P/9 < r4^a9^b <= P.

Its possible a values lie in a half-open interval of length log_4(9)<2,
so there are at most two. Since b<j and there are three cores,

    |B_(m,j)|<=6j,
    0<=b_j<=min(3Rj,3R(m+3)/2).                    (CT7)

Every pass in this count is matching on its actual entry. Combining CT7
with the paid-prefix identity CT3 gives the uniform upper

    F_k(P/9)=sum_(j=1)^k b_j <=(3/2)R k(k+1).       (CT8)

Thus a lower b_j>=c Rm for ALL j>=1, with c fixed independently of m,
cannot hold. This early-layer obstruction does not refute CT6's target
sum through j=m: that target and CT8 both allow quadratic accumulation.

## CT7. Exact binary compression keeps the phases and the charges

Define

    L_j=floor(log_2(6*3^(j-1))),
    D_j=2^max(0,m-L_j).                            (CT9)

EVERY nonidentity request in the ENTIRE actual prefix above P/9 on X_j
is divisible by D_j, not just those in its last band. Indeed a<m,b<j,
and its priority inequality implies

    2^(m-a)<6*3^b<=6*3^(j-1).

The right endpoint is not a power of2, so m-a<=L_j. All requests not
divisible by D_j in this prefix are identities by the retained orders;
they cannot mix the physical D_j-runners.

Write D=D_j and r=R/D. Modulo D, each original row T_b is an affine map
with slope3^(-1); hence X_j(Dt+c) has one constant key residue e_c modulo
D for each c=0,...,D-1. These residues remain attached to their runners
through the actual prefix. At any genuine prefix checkpoint Z, define

    Z_c(t)=(Z(Dt+c)-e_c)/D,  0<=t<r.              (CT10)

These are integer affine states with Z_c(t+r)=Z_c(t)+r. They need not be
the unphased smaller rectangle, and their mean displacements need not
be zero. For every nonidentity requested gap Dh, ordinary insertion on
the parent restricts EXACTLY to insertion of h on all these child
states, because the key maps y -> Dy+e_c are strictly increasing. This
equality persists at every actual pass boundary. Consequently

    parent moves per R = sum_c child moves per r.  (CT11)

The reduced period satisfies r<=2*3^j, independently of the original m.
There is also an explicit bounded description of its original phase
family. For one source row with q=3^b, let I=(3q)^(-1) mod R, and let c be
the input key residue for that row. Put

    eta=I*c mod D,
    c'=(c+q(R-1)-2q*eta) mod D,
    phi=((I*c-eta)/D) mod r,
    d=(c-c'+q(D-1)-2q*eta)/D.

All divisions are exact, |d|<=q, and the restricted row is exactly

    T_b(Dt+c)=D[t+d+q(r-1)-2q*(I*t+phi mod r)]+c'. (CT12)

Propagate c' into the next original row, in the genuine composition
order b=j-1 down0. The resulting child has its actual phases, mean
charge equal to the sum of these d, and displacement bounded by

    |Z_c(t)-t| <= r*(3^j-1)/2.                     (CT13)

Indeed a restricted row moves any integer by at most qr; summing the
row bounds proves CT13. Subsequent actual matching passes preserve this
displacement interval, by the same elementary swap argument used in RF2.
For each fixed j this is a finite family of bounded integer affine child
states with period at most2*3^j, uniformly over every m. It is a family,
not a single canonical unphased source.

No child input is selected independently to attain a maximum. CT10
retains the actual phases and raw-label charges whose omission was
disproved in PR2. It can be applied directly to the actual lifted band
entry, as that entry is the real checkpoint above P.

This removes redundant high binary levels during the early layers.
It does not settle the diagonal lower: once L_j>=m the guaranteed
divisor is1, and earlier children still form a nontrivial phase family.
A useful next lower must control these simultaneous child fees, or a
sum of their actual threshold-mask occupations, uniformly in j.

## CT8. Verification and the boundary of the stronger per-layer guess

The existing independent checker now verifies96 exact band truncations,
253 omitted passes individually having zero moves, and254 simultaneous
compressed child histories for m1,...,8 and j1,...,12. Among those children,
120 have nonzero mean displacement: their charges are explicitly kept.
Reconstruction matches every parent raw displacement, and child fees sum
to the actual parent fee. The direct row formula CT12 is independently
checked against6120 original raw keys, including its mean-charge and
displacement bounds. The original96 direct-original and whole-fee
identities,10 fixed points and30 repeated-cycle checks still pass.

The stronger working guess

    b_j >= R*(min(j,m)-1)/2                        (UNPROVED)

has also been subjected to a targeted finite diagonal check at m24.
That check is not a proof and is not a refutation. The reproducible entry
point is

    python scratch_root_oct28_rough_cutoff_transducer.py --diagonal 24

The int64 recheck completed successfully and saved the24 exact fees and
SHA256 hashes in scratch_root_oct28_rough_cutoff_transducer_diagonal_m24.json.
It gives R=16,777,216, b_24=192,982,074 and total prefix fee3,250,597,880.
The proposed lower at j=m has positive slack44,090, only about0.002628R;
this positive finite slack supplies no uniform control for larger m.
The vector
implementation is independently compared with the original scalar
transition for every layer on m1,...,10:55 exact states and their fees.
It uses the proven identity
truncation, checks every matching's disjoint endpoints, and bounds the
integer range using CT4; the diagnostic does not execute the huge finite
ordinary array from RF. No extension to m25 or m26 is part of this check.

CT7--11 are all-size statements. The stronger guessed lower and the
required uniform quadratic diagonal lower remain unproved. The general
Shellsort optimum is not closed by these reductions.

## CT9. The simultaneous child distribution has an exact one-parameter form

Fix j and m>=L_j, so r=2^L_j and D=R/r. The row composition has residue
map X_j(c)=3^(-j)c-j modulo D: each original row has residue map
c ->3^(-1)c-3^b, and its charge is attenuated by the subsequent rows.
Index the D simultaneous children by their FINAL raw-key residue
e=0,...,D-1. Their original physical runner residues are then

    c=3^j(e+j) mod D.                             (CT14)

This is a permutation of all physical runners. Immediately before row b,
the residue is [3^(b+1)(e+b+1)]_D; after it, [3^b(e+b)]_D. Substituting
these into CT12 eliminates inverses modulo the growing D. Set q=3^b and

    A_b=floor(3q(e+b+1)/D),
    B_b=floor(q(e+b)/D),
    E_b=floor((e+b+1)/D).

The ACTUAL child row descriptors, in order b=j-1,...,0, are exactly

    d_b=q-A_b+B_b+2qE_b,
    phi_b=(E_b-(3q)^(-1) A_b) mod r.               (CT15)

For example, write I=(3q)^(-1) mod R and
c=3q(e+b+1)-D A_b. Then eta=(e+b+1)-D E_b and
(I*c-eta)/D=(multiple of r)-I*A_b+E_b, proving the phase formula.
The charge formula follows directly by substituting c and c' in CT12.
All phases and all charges remain part of the source. No arbitrary-phase
minimum is taken; CT14 gives their exact simultaneous distribution.

## CT10. For each fixed j, the prefix fee is eventually affine on residue classes

Put Q=3^j. Every descriptor in CT15 changes only at an integer breakpoint

    e=ceil(hD/Q)-u, 0<=h<=Q, 0<=u<=j.             (CT16)

More precisely A_b supplies h/Q=t/(3q),u=b+1; B_b supplies
h/Q=t/q,u=b; E_b supplies h/Q=t,u=b+1. Include the physical endpoints0,D.
For D>jQ all irrelevant t outside0,...,denominator are outside the domain.
Breakpoints with unequal slopes h/Q are strictly ordered by h, since
for D>=(j+1)Q their unshifted separation is at least floor(D/Q)>j. At equal h, their
order is by decreasing u. Duplicate identical labels are removed.

At e=0 all three floors are zero when D>jQ. Crossing the ordered labels
increments exactly the indicated floors. Thus every interval's complete
child descriptor tuple is INDEPENDENT OF D throughout this stable range.
The actual normalized prefix word is also independent of D:

    h=core*2^a*3^b,
    core in{1,5,11}, 0<=a<L_j, 0<=b<j,
    9*core*4^a*9^b > 11*(r/2)^2,                 (CT17)

in decreasing priority/tie order. CT7 proves that these are precisely
the nonidentity parent requests divided by D. So an interval's child
fee is a fixed nonnegative integer, obtained by executing its ACTUAL
state under this one word.

If D=s mod Q, a breakpoint has the symbolic affine form

    (h/Q) D + ceil(hs/Q)-hs/Q-u.                  (CT18)

Multiply each interval's exact length (the difference of its two CT18
expressions) by its actual child fee, and sum. This proves

    F_j(P/9)=A_(j,s) D+B_(j,s), D>=(j+1)Q.        (CT19)

The coefficients are exact rational numbers from a finite computation;
the result is integer on its stated residue class. This is an all-m
formula for fixed j, justified by a fixed breakpoint order and constant
actual child states, not a two-sample fit. Since D is a power of2, only
unit residue classes modulo Q can occur. The certificate checks all of
them. As j grows the family and its fees still require control; CT19
alone gives no uniform growing-j lower.

## CT11. Certified early-layer formulas and their exact binary thresholds

The symbolic distribution certificates for j1,...,4 give coefficients
independent of s in all80 unit residue classes. Restoring R=rD gives

| j | actual cumulative prefix F_j(P/9) | valid for every m at least |
|---|---|---|
|1|R/4|2|
|2|11R/8|3|
|3|29R/8-3|5|
|4|13R/2-21|7|

The analytic stable-partition range directly gives the conservative
thresholds m5,9,12,16. A finite exact bridge checks EVERY intermediate
binary period from the smaller displayed threshold through that analytic
range. Each immediately preceding m fails the corresponding formula, so
the displayed eventual thresholds are exact, not inferred from a trend.
CT3 then gives

    b_1=R/4                    (m>=2),
    b_2=9R/8                   (m>=3),
    b_3=9R/4-3                 (m>=5),
    b_4=23R/8-18               (m>=7).            (CT20)

These formulas explain the approach to fixed early-layer normalized
fees, including the nonzero finite corrections. Their derivation sums
all simultaneous children. It never assumes the independent worst-case
fee of a child is attained by every runner.

The generator's --phase-distribution j command saves interval labels,
each full phase/charge tuple, its actual fee, and the exact slope and
intercept, in scratch_root_oct28_rough_cutoff_transducer_phase_j1.json
through phase_j4.json. The existing independent verifier reconstructs
the breakpoint set, verifies descriptor constancy at both ends of each
interval, constructs raw children directly from the original uncompressed
rows, and replays literal matching swaps. It checks7340 intervals,
178 distinct actual child histories, all80 residue classes, four direct
large-period prefixes, and the finite threshold bridge. These finite
certificates supplement the all-size breakpoint-order proof CT16--19.

The next open task is a uniform lower on the actual coefficients and
boundary corrections as j grows, or a lower before D>=(j+1)3^j. The range
condition matters: one cannot set j=m in CT19, since then D is not in
its stable range. Neither CT19 nor CT20 proves the diagonal CT6 bound.

## CT12. All bulk children are translations of ONE explicit modular source

The equal bulk fees in the certificates have an all-j algebraic reason.
Assume D>=(j+1)Q. Outside the at-most jQ integer positions lying within j
sites before a breakpoint ceil(hD/Q), put h=floor(Qe/D). Then CT15 has

    A_b=floor(h/3^(j-b-1)),
    B_b=floor(h/3^(j-b)), E_b=0.

Let T_b now denote the original row at the reduced period r. The actual
child row is exactly

    z -> T_b(z-A_b)+3^b+B_b.                       (CT21)

The first A_(j-1) equals h, the last B_0 equals0, and each B_b equals the
next row's A_(b-1). Hence these intermediate translations cancel in the
composition, retaining the actual raw-label charges. The whole child
source is Y_j(t-h), where

    Y_j=(T_0+1) composed (T_1+3) composed ...
                            composed (T_(j-1)+3^(j-1)).

This single canonical source has the closed form

    u=(Q^(-1)i mod r),
    Y_j(i)=i+((Q-1)/2)*(r-2u).                    (CT22)

To prove it, each row has residue slope3^(-1), with zero added residue
because its additive term is3^b*r. At row b the internal residue index
is always [Q^(-1)i]_r, regardless of b. Sum its displacement
3^b*(r-2u) over b. The mean displacement is (Q-1)/2 and is NOT dropped.
The affine raw map satisfies Y_j(i+r)=Y_j(i)+r.

Provenance: the modular sawtooth itself is an OLD source. CT22 equals
CI1 in scratch-root-oct28-coprime-column-inverse.md with A=r,q=1,D=Q,
plus the constant key translation (Q-1)/2. Its uncentered form also
has the same Apéry profile as466.2 in scratch-root-coprime-apery-actual-atom.md.
The source is not claimed as a new construction. The deduction here is
that the actual rough-history bulk consists precisely of its translated
copies, with CT23's uniform correction. The old single-pass inversion
fee cannot be substituted for the new chronological prefix fee f_j.

Every complete gap pass commutes with an integer translation of physical
positions. Therefore all these bulk children have exactly the same
actual prefix fee f_j under the word CT17, including every nonidentity
request. This statement holds for every j; it does not use an empirical
equality of independent maxima. The remaining children have their own
real inputs and contribute their actual nonnegative fees.

Write p_j for the number of requests in CT17. Directly p_j<=3L_j*j.
All child histories are matching, so each fee lies in[0,r*p_j/2]. At most
jQ exceptional children differ from the canonical translated source.
Consequently the true simultaneous sum satisfies the uniform estimate

    |F_j(P/9)-D*f_j| <= jQ*r*p_j/2
                     <=(3/2)r L_j j^2 Q.         (CT23)

In particular the coefficient A_(j,s) in CT19 equals f_j for EVERY unit
residue s. Only the bounded additive boundary correction can depend on s.
This removes the need to prove a fee lower for every arbitrary phase.
The canonical source is a raw modular sawtooth, executed under the real
normalized chronological prefix, rather than an independently optimized
child state.

## CT13. A sufficient growing-j route that does not substitute j=m

The new remaining lower is

    f_j >= c r j^2 for all sufficiently large j,   (OPEN)

for one absolute c>0 on CT22 under CT17. If this holds, take
j=floor(m/4). Then r<2Q, R=2^m, and
2(j+1)Q^2<=R for every sufficiently large m, so the stable-distribution
condition D>= (j+1)Q really holds. Moreover

    (jQ*r*p_j/2)/(R*j^2) <= 3L_j Q^2/R ->0,

because Q^2=9^j<=9^(m/4) and9^(1/4)<2. Thus CT23 would prove
F_j(P/9)>=c' Rm^2. The actual later rewards b_(j+1),...,b_m are
nonnegative, so the full diagonal prefix has at least this same fee.
RF would then transfer it to the ordinary all-N lower for this fixed
rough-core candidate. The comparisons/scans bills remain those of the
entire original word, as in RF; they are not removed by this periodic
prefix analysis.

No lower of order r*j^2 for CT22 has been proved here. The precise gain
is reducing the correlated phase distribution to ONE explicit source
with an exponentially negligible boundary correction in a legitimate
growing-j range. The full deterministic optimum remains open.

The independent checker additionally reconstructs bulk raw sources from
their full stored phase/charge tuples, compares them with CT22 translated
at every physical position, verifies their actual fees, and verifies the
exceptional-child count and CT23 in all80 certified residue classes.

## CT14. Direct canonical-history obligation and a failed digit-state shortcut

The canonical prefix was examined directly, with the binary exponent L
and ternary height j independent. Put r=2^L,Q=3^j and use the same CT22
raw source and CT17 word (replace L_j by L). A targeted finite audit of
L2,...,10 and j1,...,8 checks72 complete prefix histories and3708 passes.
All1026 actually requested core1 passes satisfy the observed fee pattern

    r/2 if a = L-1 mod2, and r/4 otherwise.        (FINITE OBSERVATION)

More strongly, for the556 passes in the first class, the ACTUAL entry
inversion mask s_g(i)=1{Z(i)>Z(i+g)} satisfies

    s_g(i)+s_g(i+g)=1 for every i mod r.           (OPEN all-parameter invariant)

Thus those measured passes are perfect matchings on all physical sites.
All1377 core11 passes in the same finite audit have zero moves. Neither
statement has an all-parameter proof here. These observations concern
the genuine intermediate states after all earlier rough passes, not
freshly substituted sources or separately maximized entries.

The perfect-mask statement on only this every-other-a subset would
suffice. For L=L_j, choose b=ceil(j/2),...,j-1 and
a=L-floor(j/2),...,L-1 with a=L-1 mod2. Every such pair is in CT17:
2^a3^b/r>=3^ceil(j/2)/2^floor(j/2)>=1, hence its priority is above P/9.
There are at least floor(j/4)*floor(j/2) pairs, so the UNPROVED mask
invariant would give the adequate bound

    f_j >= (r/2) floor(j/4) floor(j/2).            (CONDITIONAL ONLY)

This explains why proving the mask invariant would close CT13; the
finite pass counts do not prove that invariant.

A tempting simpler invariant is FALSE: the actual inverse-position map
does not remain additive in separate base4 digits. For L6,j4,r64, execute
the real prefix

    9504,4320,4752,2160,3168,864,2376,1440,1080.

After the last core5 pass (which pays8=r/8 actual moves), its inverse
raw-key position window has

    P(0)=-1264, P(8)=-616, P(16)=-400, P(24)=-832.

Independent base4-digit additivity would require
P(24)=P(8)+P(16)-P(0)=248, contradicting the real -832. All these
positions refer to the same unnormalized raw labels in the actual affine
history. This excludes the simple digit-weight induction, not the
perfect-mask assertion itself. The mask already ceases to be a single
affine bit after several ternary layers, so its shape needs a richer
state invariant even though its observed occupation remains one half.

The existing verifier records this exact counterexample together with
the finite canonical-mask diagnostics. No extrapolation, single-pass
Apéry substitution, or general source-reinstallation is used. The
uniform canonical-prefix lower and the rough-core diagonal lower remain
unproved.

## CT15. Canonical four-runner restriction closes only above an explicit threshold

For this section write R=2^L, Q=3^j and
Y_(R,Q)(i)=i+(Q-1)R/2-(Q-1)[Q^(-1)i]_R. Unlike the original multirow
source X, this SINGLE canonical modular source has a simple restriction
to every power-of-two divisor D of R. Let r=R/D, I=Q^(-1) mod R,
C=(Q-1)R/2. For physical runner c define

    eta=I*c mod D, phi=((I*c-eta)/D) mod r,
    e=(c-(Q-1)eta) mod D,
    delta=Q*phi mod r,
    K=(c+C-(Q-1)eta-e)/D,
    kappa=K-delta-(Q-1)r/2.

All these are integers and direct substitution gives

    Y_(R,Q)(Dt+c)=D[Y_(r,Q)(t+delta)+kappa]+e.     (CT24)

Thus all D original children are translated copies of the same canonical
source, with the specified raw-key charge. Every subsequent multiple-of-D
complete pass preserves this identity between the REAL evolved children.
Its parent fee is D times the canonical smaller-period fee. This statement
does not permit inserting a fresh child after a nonmultiple pass.

For D=4 and j>=1, set Z_j=44*9^(j-1). A nonidentity request not divisible
by4 must have a<=1,b<j and consequently priority<=Z_j. Hence if
F_(R,j)(z) denotes the actual canonical prefix fee for priority>z,

    F_(R,j)(z)=4 F_(R/4,j)(z/16),  z>=Z_j.        (CT25)

All omitted requests are real identities by R- or3^j-order; all actual
nonidentity requests are divided by4 with preserved priority/tie order.
The cutoff inequality in CT25 is essential. The desired CT17 cutoff is
11R^2/36, which need not be at least Z_j when R is comparable to Q.
No unconditional L-to-L-2 fee induction follows from CT25.

There is an explicit actual-history obstruction to extending the same
pure-child state below that threshold. For R64,Q81, run the prefix

    9504,4320,4752,2160,3168,864,2376,1440,1080,1584,432,1188,
    720,1056,288,540,792,216,480,594,360,528,144.

At this real checkpoint physical c mod4 runners each contain only raw
key residue c. The next request270 is core5,a1,b3 and pays8 moves, with
left endpoints0,1,16,17,32,33,48,49. Afterwards physical runner0 contains
key282 at site0 and key512 at site4, hence two different raw-key residues
mod4. The four runner residue sets are respectively

    {0,2}, {1,3}, {0,2}, {1,3}.                   (CT26)

A translated/scaled canonical child in CT24 has ONE fixed raw-key residue
e modulo4; no choice of its phase or common charge can represent CT26.
Therefore even the enlarged class of four independently shifted canonical
children is not preserved through the actual nonmultiple rough prefix.
The example does not refute the perfect-mask conjecture: it pinpoints why
the direct four-runner recursion cannot prove it without a mixed-residue
state. Arbitrary boundary re-ranking would change the real comparisons.

The independent checker verifies CT24 before and after30 true high-priority
prefixes at L3,...,8 and j1,...,5, with literal canonical smaller histories,
and verifies CT26's exact raw keys and last-pass fee. These checks accompany
the all-parameter algebraic proof of CT24--25. No whole-prefix quadratic
lower is claimed from this restricted recursion.

## CT16. Half-period displacement transport and the exact cone test

Let Z(i)=i+v(i), v R-periodic, R=2H. Set D_H(i)=v(i+H)-v(i).
Then D_H(i+H)=-D_H(i). For an odd-multiple gap g=(2t+1)H,
the two possible inversions in one opposite pair are exactly
D_H(i)<-g and D_H(i)>g. Therefore its actual matching pass is perfect
iff |D_H(i)|>g for every i. Under this top pass the absolute opposite
difference changes pointwise by

    |D_H| -> |2g-|D_H|| when |D_H|>g,
    |D_H| -> |D_H| otherwise.                    (CT27)

For another actual matching pass, let sigma be its simultaneous swap
map on integer physical positions, so Z'=Z composed sigma. If sigma
commutes with translation H, then

    D'_H(i)=D_H(sigma(i)).                        (CT28)

Indeed the full raw difference Z(i+H)-Z(i)=H+D_H(i) is transported by
sigma without alteration. Thus this condition preserves the ENTIRE
opposite-difference distribution and every magnitude cone. An actual
inversion mask periodic in H is sufficient for the swap map to commute
with H. This is a conditional transport fact, not an assertion that all
rough masks have this period.

The magnitude cone alone, even together with selected matching parents,
does not determine the next rough/smooth macro. At the actual R8,Q27
entry before gap30, the displacement is

    v=(34,24,17,9,2,-8,50,-24).

The H-equivariant rearrangement swapping positions2/3 and6/7 yields

    z=(34,24,10,16,2,-8,-23,49).

It retains the exact D_H distribution and orders24,36,60,90. Yet the
macro(30,12) has fees(2,4) on v and(2,0) on z. The rearranged z is NOT
claimed reachable in the original history: it violates earlier held
orders45 and18, and the original27-order. In particular this example
does not refute a cone condition augmented by the full actual held
closure. The missing18-order is essential in the lemma below.

## CT17. A paid four-cycle macro maps one exact cone to the next

Let R=4h, q>=3 odd. Suppose the ACTUAL entry Z has distinct affine keys,
holds3qh-order, and satisfies

    (6q-2)h <= |v(i+2h)-v(i)| < (6q-1)h
    for every physical i.                       (CT29)

Then the contiguous complete-pass macro

    5qh, 2qh, qh

is matching at each real entry, pays exactly R/4,R/2,R/4 moves per R,
and its real output holds qh-order and satisfies

    (2q-2)h <= |v_out(i+2h)-v_out(i)| < (2q-1)h.  (CT30)

For q divisible by3, CT30 is precisely CT29 with q replaced by q/3.
Every successful move of all three passes is included. This conditional
lemma has no independently chosen intermediate state.

Proof: decompose into physical four-cycles under the residue step qh
modulo R. Write y_0,...,y_3 for their displacements in that cyclic order.
The held3qh-order is d_t=y_(t+1)-y_t<3qh, because3q=-q modulo4.
Opposite differences are d_t+d_(t+1). Rotate so d_0+d_1 is positive.
By CT29, d_0,d_1>(3q-2)h. If d_1+d_2 is positive then d_2 is also
>(3q-2)h; otherwise d_3=-(d_0+d_1+d_2)>(3q-2)h. Thus after a rotation
the four successive differences are

    a,b,c,-(a+b+c),
    (3q-2)h<a,b,c<3qh,
    (6q-2)h<=a+b,b+c<(6q-1)h.                   (CT31)

Subtract one common displacement and write the entry y=(0,a,a+b,a+b+c).
Only its last edge inverts at gap5qh: a+b+c>(9q-6)h>=5qh since q>=3.
It therefore pays one swap per four-cycle and produces

    (a+b+c-5qh, a, a+b, 5qh).                   (CT32)

Its two opposite differences are5qh-c and5qh-a, both strictly between
2qh and(2q+2)h. Thus the2qh-pass swaps both opposite pairs and yields

    (a+b-2qh, 3qh, a+b+c-3qh, a+2qh).           (CT33)

In CT33 only the last cyclic edge inverts at gap qh: its difference is
b-4qh<-qh. The other edges are5qh-a-b, a+b+c-6qh, and5qh-b-c, all>-qh
by CT31 and q>=3. The resulting four displacements are

    (a+qh, 3qh, a+b+c-3qh, a+b-qh).             (CT34)

Their opposite differences are b+c-4qh and a+b-4qh. CT31 proves CT30.

These simultaneous swaps really equal complete insertion. Initially the
displacement range on each qh-runner is less than9qh, so10qh and15qh
are ordered. At CT32 every pairwise displacement difference is less than
4qh: the candidates are bounded by3qh,(2q+2)h,(q+6)h, all<4qh for
q>=3. Hence4qh/6qh are ordered before the second pass. At CT33,
2qh-order was just acquired and3qh-order was
preserved throughout. These are exactly the parents for the last qh
pass. Thus every matching prerequisite is genuine. Last-pass sorting
establishes qh-order, as claimed.

The actual canonical original begins in CT29 for q=Q/3, since its
opposite magnitude is(Q-1)R/2=(6q-2)h and it holdsQh=3qh-order.
However the real mixed word interleaves other requests between the
three macro passes. This contiguous-macro lemma does NOT yet show those interleavings preserve
CT31--34. Even CT28 alone preserves only opposite differences, not
the four-cycle pairings used in the explicit macro proof. Controlling
these actual interleavings remains the missing global induction.

The cone checker first tests825 admissible(a,b,c) triples and2475 actual
macro passes. Separately, without assuming the derived three-positive-edge
form, it exhausts ALL normalized integer tuples y0=0 for q in{3,5,9},
h1,...,4 satisfying the entry cone and3qh-order. The latter implies all
four cycle increments lie in(-9qh,3qh), which supplies a finite exhaustive
range for y1; y2 and y3-y1 range over the two signed cone intervals.
All1440 admissible tuples pass literal macro replay. They include768
cases on the included lower cone edge and600 on the last integer below
the strict upper edge. This checks q3 and the strict endpoints, rather
than sampling random tuples. The all-size proof remains CT31--34.

## CT18. Full retained closure and a magnitude cone do not force lower-mask periodicity

Unlike the selected-parent counterexample in CT16, the following pair
preserves EVERY earlier requested order, both original retained orders,
and the same post-top cone. Moreover both entries arise from fully paid
original histories under exactly the same prefix.

Take R16,Q27,h4 and the canonical original Y_(16,27). It is a bijection
of all Z, so replacing each raw numeric pair(16t,16t+1) by its swap is
a well-defined periodic adjacent-label perturbation of that original.
Keep every other raw label fixed. Execute the common earlier prefix

    P=(792,360,396,180,264,72,198,120,90,132,36,99,60,88,24,45,66).

Both original histories pay exactly34 moves per period. Their real
displacement outputs are, respectively,

    v=(27,-5,8,18,31,-1,12,32,7,13,-12,38,13,19,-6,14),
    z=(27,-5,8,18,31,-1,12,32,7,13,-12,37,13,20,-6,14).

Thus the adjacent labels have not yet coalesced. Both states have the
same mean charge13 and all16 distinct key residues. Both hold16-order,
27-order, and EVERY gap in P. Consequently both hold the entire additive
closure of those generators; no earlier-order exception is hidden.
They also both satisfy the real post-top magnitude condition

    16<=|v(i+8)-v(i)|<24,
    16<=|z(i+8)-z(i)|<24 for every i.

The next actual smooth gap18 has mask

    v: 1,0,0,1, 1,0,0,1, 1,0,0,1, 1,0,0,1,
    z: 1,0,0,1, 1,0,0,1, 1,0,0,0, 1,0,0,1.

The first mask is h-periodic; the second is not. Both gap18 passes are
genuine matching passes with their full held parents. They pay8 and7
moves, and their COMPLETE outputs are identical: this is the first
coalescence of the perturbed adjacent numeric labels. Every subsequent
actual state and fee is therefore identical under the common suffix.
The entire CT17 cutoff word pays56 and55 moves, respectively.

This is an exact counterexample to proving lower-interloper h-equivariance
from only the full retained closure plus the stated post-top magnitude
cone. It is NOT a counterexample to h-equivariance on the precise
unperturbed canonical history, nor to a lower Omega(r*j^2). It also does
not assert a general periodic rank-Lipschitz theorem: the particular
paired originals, equal earlier fees, first coalescence, and exact total
loss1 are all directly replayed and checked here. The result instead
suggests that an invariant robust to paid mask defects may be sufficient,
whereas exact mask symmetry needs additional canonical-history data.

The existing independent checker stores both raw displacement windows,
the complete held-generator list, both masks, and all three paid fee
comparisons in its full_closure_mask_counterexample field. It reconstructs
both original inputs, executes P and the target pass literally, verifies
all retained orders and the cone at every residue, and checks coalescence
before replaying the remaining common cutoff suffix. All assertions pass.

## CT19. The first actual exception injects a quadratic numeric-rank distance

Consider the specific coupled-reference proposal that begins at the SAME
canonical original and skips its first exceptional rough request. Write
R=8s, Q=3q, q=3^(j-1), j>=2, L>=3. The exceptional request is5qs
(core5,a=L-3,b=j-1). Its actual entry and action are explicit for every
such L,j, not extrapolated from the finite diagonal probes.

Requests with a>=L or b>=j are identities by the original retained
orders, and stay so. Among the others, every request with priority
strictly above5q^2s^2 is in the following fixed list, in actual order:

    44qs,20qs,22qs,10qs,(44/3)qs,4qs,11qs,(20/3)qs.

Indeed b<=j-3 has maximal priority176q^2s^2/81<5q^2s^2.
For b=j-2 only a=L-1,core5/11 qualify; for b=j-1 direct enumeration
of a gives the displayed remaining six requests. No unpaid earlier
nonidentity request is omitted.

To describe all actual comparisons at these passes, write physical
positions as i=Qt+sz, 0<=t<s, z in Z. Let C=(Q-1)R/2. The original
displacement there is

    v(Qt+sz)=C-(Q-1)t-s(Q-1)[Q^(-1)z]_8.         (CT35)

All listed gaps are multiples of s, so t is fixed throughout this
actual prefix; each of its s histories has only eight residue states.
After dropping the common displacement C-(Q-1)t and dividing by s,
the window is w_z=-(3q-1)[(3q)^(-1)z]_8. All gaps are fixed rational
multiples of q. Since q=3^(j-1), its residue modulo24 is3 or9; each
comparison and transported raw displacement is affine in q on either
class. The exact eight-state symbolic replay gives paid counts

    0,0,0,2,0,4,0,0,1

per packet for the eight displayed requests followed by5qs. Its two
branches certify every comparison sign for ALL q=rho+24n, n>=0, by
checking the affine value at rho and the sign of its slope. All2g/3g
parents are separately certified in the same way. Thus the only earlier
active requests are10qs and4qs, and5qs pays exactly s moves per R.

Just before the exceptional pass its only inverted packet edge starts
at z=0. The larger raw label is

    t+C+s(-8q+4),

and the smaller one is exactly s less. Since C and8qs are multiples
of R, the pass exchanges, for every0<=t<s, the labels of residues
4s+t and3s+t. Hence its numeric label action is exactly the adjacent
block transposition

    [3s,4s) <-> [4s,5s) in every R-period.        (CT36)

There are no cross-period boundary pairs: both adjacent blocks lie
strictly inside one numeric period and their union remains in place.
All s^2 pairs with one label in each block reverse order; no other pair
does. Thus the exact adjacent-numeric-label distance per period is

    Kendall=s^2=R^2/64,
    raw L1=2s^2=R^2/32,
    raw quadratic=2s^3=R^3/256.                 (CT37)

This is an ordinary finite permutation identity on each rank period;
on any aligned union of full numeric periods the distances add. It is
also the exact per-period affine charge, with no seam correction. It
does not assert a boundary-free equality for a short finite physical
Shellsort execution; RF remains the separate physical transfer rule.

Consequently a reference that skips this real pass and pays its generic
numeric-adjacent injection has ALREADY incurred Omega(R^2) at its first
exception. It cannot have a uniform O(Rj) injection budget on R~3^j.
Replacing individual transposition decompositions by optimal block
cancellation saves only a constant, not the required order. The actual
exception itself still costs only R/8 moves; no lower on the mixed
word's remaining moves follows merely from its large rank-distance
charge.

The existing generator's --first-exception command writes the two affine
comparison branches to scratch_root_oct28_rough_cutoff_transducer_first_exception.json.
The independent checker verifies144 affine sign certificates and288
actual parent inequalities, then replays30 original-source cases,
including315 actual rank pairs, and independently counts the finite
adjacent-block inversion distance s^2. All assertions pass.

## CT20. Why a margin-weighted coupled bank is still a viable narrower target

CT37 rejects the small generic numeric-distance bank, not every coupled
reference. An exactly uniform four-cycle in CT31, a=b=c=(3q-1)h,
is sent by CT34, after changing from q to q/3 orientation, to the SAME
uniform form with a=b=c=(q-1)h. Thus an ideal sequence of contiguous
macros, with only h-equivariant interleavers, has top-pass raw inversion
margin exactly h=R/4 at every layer. It pays R/2 per top pass.

For one skipped first exception, the raw-L1 injection R^2/32 divided by
that margin is only R/8. Under subsequent COMMON complete passes the
old centered-contraction theorem CD1 retains this bank. The old CD4
selected-edge estimate would therefore retain at least3R/8 moves at
each such top comparison while that is the only injection and the
reference retains its margin. This is a conditional application of the
old transfer theorem, not a new general Lipschitz bound.

For a long actual history, later injections and their chronological
contraction must both be proved. In particular skipping the first two
exceptions can itself cause later reference masks to lose h-periodicity;
one cannot certify the reference by observing periodicity on the actual
state alone. A reference that skips every non-main request whose OWN
swap map fails h-equivariance preserves the uniform macro form, but its
raw injection sum need not stay bounded. A useful proof must charge the
actual contraction at common passes, or prove a margin-specific defect
bound, rather than repeatedly spend the first bank.

The missing concrete task is to bound this specific evolving bank at
the top-pass checkpoints and then localize it to enough chosen columns.
No such uniform bank theorem, canonical prefix Omega(r*j^2), or full
rough-core lower is asserted here.

## CT21. Local uniformity still omits the cross-runner rank arrangement

A possible targeted transfer is to collapse the middle numeric interval
[h,3h) of each R=4h period monotonically to2h. Every comparison between
quarter0/1 or quarter2/3 stays strict. Complete sorting commutes with any
monotone map on numeric labels, so if every skipped reference exchange
were inside one collapsed interval, actual and reference coarse arrays
would remain identical. This could retain named top inversions without
paying CT37's generic Kendall distance. The actual support of all skipped
exchanges, however, must be proved on the evolving reference.

The following counterexample shows that preserving the local uniform
four-cycle shape, its anchor quarter, and ALL held orders still does
not force the required weak sign coherence. Take R16,h4,q3 and

    v=(-3,-3,17,37,1,1,-7,41,17,17,-3,17,21,21,13,21).

This is a distinct affine integer bijection with sum displacement208.
It holds16,27 and every earlier gap P from CT18. Thus P fixes it
exactly, with zero moves; it is NOT asserted to be the output of P on
the canonical original. Its opposite displacement magnitude is exactly20
at every site. Each of its four h-runner cycles has precisely the uniform
post-top shape CT33 for q3,h4:

    (40,36,60,56) plus a common displacement,

in qh-cycle order. The four(phase,common displacement,original anchor raw
label) descriptors are

    (1,-39,-35), (1,-39,-34), (2,-43,-33), (3,-19,-4).

All anchors lie in numeric quarter3 modulo16, as required by the local
reference shape. Thus neither nonuniform tuple lengths nor a missing
held order accounts for the following failure.

After the monotone middle-half collapse, the entry comparison differences
Z(i)-Z(i+18), i0,...,15, are

    (-38,-58,-5,16,-7,-56,-41,8,0,-20,-41,-22,-7,-22,-5,10).

On the physical3 mod4 orbit they have BOTH strict signs. No choice of
how to swap tied labels can make this actual gap18 comparison map
4-equivariant. The uncollapsed genuine gap18 pass pays4 rather than8.
The independent checker verifies every raw key residue, the entire held
generator list, the uniform shape descriptors, and this coarse sign
failure. It does not infer reachability from the canonical source.

Therefore a reference proof using weak comparisons must additionally
retain the ACTUAL arrangement of the anchored four-cycles across physical
h-runners, or prove a paid loss when that arrangement changes. Local
tuple shape, a common magnitude cone, anchor-quarter membership and full
retained semigroup closure jointly leave this information undetermined.
The candidate's canonical top-perfect observation and its quadratic
prefix lower are not refuted by this alternate initial state.

## CT22. The actual lifted anchor positions determine every comparison

The uniform ENTRY class of CT17 admits a precise state retaining the
cross-runner arrangement omitted in CT21. Let R=4h,q>=3 odd. Assume
each h-runner four-cycle has displacement increments(3q-1)h in qh
orientation, with its anchor raw label in numeric quarter3. For
u=0,...,h-1, let P(u) be the actual integer physical position of raw
label3h+u. These are INTEGER LIFTS, not just residues. Their residues
modulo h form a permutation. The complete inverse map is exactly

    Pos(u+d h+Rn)=P(u)+Rn-3q(3-d)h,
    0<=d<4, n in Z.                              (CT38)

Proof: starting at the anchor, advancing t qh physically advances the
raw key by t(4q-1)h for t0,...,3. Its numeric quarter is3-t and its
numeric-period carry is tq. Subtract that carry's R translation to
obtain CT38. Distinct raw residues give the permutation property of P.
Thus CT38 retains every key, physical position, phase and integer charge.

For a requested gap g, fix an anchor u and let v be the unique index
with P(v)-P(u)=g modulo h. Put

    w=(g-P(v)+P(u))/h,
    e=-(3q)^(-1)w mod4, 0<=e<4,
    A=v-u+h[w+(3q-1)e].

For the four left raw labels3h+u-th, t0,...,3, the corresponding right
minus left KEY differences at physical distance g are exactly

    A                     if t+e<4,
    A-4(3q-1)h            if t+e>=4.             (CT39)

This follows by solving for the partner's quarter and numeric-period
carry in CT38. In particular g-order on this entire cycle means A>0
when e=0, and A>4(3q-1)h otherwise. For distinct keys, the actual g-mask
is h-periodic exactly when all four signs agree. Thus, if e>0, the
cycle is coherent precisely when A<0 or A>4(3q-1)h. A value strictly
between those bounds causes actual phase mixing. This is an exact
criterion in the lifted anchor differences, not a guessed periodicity
consequence of the retained semigroup.

When an actual h-equivariant matching swaps whole cycles, P(u) moves
by the real token displacement +g or-g, or stays fixed. This gives its
exact update. A complete uniform macro has a different explicit update:
the new anchor of the same physical cycle has raw key K+4qh and
physical position p+qh. Reindexing by the fixed raw labels3h+u gives

    P_new(u)=P_old(u)-3qh.                        (CT40)

Here the old anchor of raw label K-qR is at p-qR; the actual macro
moves it to p-qR+qh. This proves CT40 including the integer lift.
For the canonical ORIGINAL with Q=3^j, the initial anchors are

    P_initial(u)=(Q+2)h+Q u.                     (CT41)

So the reference's cross-runner dynamics are a concrete evolution of
this one initial integer anchor map. It is not an arbitrary independent
choice of a valid cycle at each checkpoint.

## CT23. A genuine ternary token-residue invariant excludes the last counterexample

Consider the actual prefix immediately before the top rough request
5qh, where q=3^b and h=R/4. Every nonidentity earlier request is a
multiple of q. Indeed a>=L is an R-multiple identity, and b'>=j is
a Q-multiple identity. For a<L,b'<b the maximum possible priority is

    11*(R/2)^2*(q/3)^2=(44/9)h^2q^2<5h^2q^2.

Such requests cannot precede5qh. Hence each original token has kept
its physical residue modulo q throughout this REAL prefix. For the
canonical inverse map, a raw label y=u+Rn,0<=u<R, initially has
position Q*u+R[n-(Q-1)/2]. Since q divides Q, at this checkpoint

    Pos(y)=R[n-(Q-1)/2] mod q.                    (CT42)

In particular all quarter3 anchors in numeric period0 satisfy

    P(u)=2h mod q.                               (CT43)

This is information about original-token traffic. It is stronger than
a sorted-gap closure and cannot be replaced by gcd1 as a static label.
It holds even without any unproved perfect-mask assertion. A reference
that deletes some passes has the same invariant at this checkpoint.

For the uniform reference of CT20, it also persists through the current
three-pass macro. The only potentially nonidentity non-q requests in
the intervening priority interval are

    (22/3)qh between5qh and2qh;
    (10/3)qh and(11/3)qh between2qh and qh.

This is the direct a,b/core enumeration; b'<=b-2 has priority at most
(44/81)h^2q^2 below the whole interval. The first gap acts on one
h-runner cycle whose post-rough displacement range is below4qh, so
its larger distance makes it inert. For the uniform post-top shape the
range is(3q-3)h<3qh, so the latter two gaps are inert as well.
h-equivariant interleavers preserve these cycle ranges. Thus CT42 is
preserved through this reference macro with all non-q requests paid as
real identities. This argument is not asserted for an arbitrary state
that happens to satisfy only a magnitude cone.

CT42 excludes the exact CT21 counterexample. Its fixed raw anchors
12,13,14,15 have physical positions(-5,16,17,22), residues(1,1,2,1)
modulo3. The genuine invariant at R16,q3 requires residue2 for ALL four.
Thus that alternate state satisfies all local shape/order tests but
violates the original-token congruence actually retained by the word.

The independent audit checks432 inverse raw-label identities and249168
literal comparisons against CT38--39. It also executes the adaptive
uniform reference on four canonical sources, verifies1488 individual
token congruences at10 macro entries and30 real nondivisible identity
requests, and independently reconstructs the excluded counterexample's
anchor positions. All pass. No assertion is made that CT42 alone
already forces the needed sign of every A in CT39; this is the next
specific arithmetic obligation on the ACTUAL evolving P map.

## CT24. An exact three-stage integer anchor machine for the uniform reference

The lifted-anchor description extends through the two intermediate macro
states, so no source is reset at an interleaver. The three inverse-rank
offset vectors are

    S_entry=(-9,-6,-3,0),
    S_after5=(1,-1,2,0),
    S_after2=(-3,-1,-2,0).                        (CT44)

At the relevant stage s, every actual reference key has inverse position

    Pos(u+d h+Rn)=P(u)+qh S_s(d)+Rn.              (CT45)

The5qh macro pass moves the four raw quarters by their actual swaps and
updates P ->P-5qh; the2qh pass updates P ->P+2qh; the qh pass leaves P
fixed and changes the last vector to(-3,-2,-1,0), precisely S_entry with
q replaced by q/3. These are equalities of raw-label positions, including
integer-period carries. They follow either from CT32--34 or directly by
following the four numeric quarters through the three actual swaps.

For ANY requested gap g, including a signed g for checking an incoming
swap, let v be selected by P(v)-P(u)=g modulo h and set
w=(g-P(v)+P(u))/h. For each left quarter d, there is exactly one right
quarter e satisfying

    w=q(S_s(e)-S_s(d)) mod4.

Its exact right-minus-left raw-key difference is

    Delta_(u,d)=v-u+h[e-d+w-q(S_s(e)-S_s(d))].     (CT46)

Each S_s is a permutation modulo4, so this determines all comparisons.
The actual swap map is h-equivariant iff the four signs at each u agree.
When it is equivariant and matching, the exact anchor update is

    P_new(u)=P(u)+g if Delta_(u,3)(g)<0;
             P(u)-g if Delta_(u,3)(-g)>0;
             P(u) otherwise.                    (CT47)

Matching makes the first two cases mutually exclusive. Thus an adaptive
reference that executes the main macro passes and every other pass whose
ACTUAL2g/3g parents hold and whose mask is equivariant, skipping the rest,
has a completely specified integer state
machine starting from CT41. CT46 retains the original cross-runner
arrangement that CT21's local descriptors omitted.

The parent test is itself exact: evaluate CT46 at2g and3g and require
every raw difference positive. A skipped pass does not automatically
grant its order to a later reference pass. The finite audit checks the
actual parents before every pass; a general implementation must retain
this gate instead of relying on the full original word's precedence.

For the q-divisible requests, CT43 gives P=2h+qB. Write

    k=(g/q-B(v)+B(u))/h,
    n=(k-S_s(e)+S_s(d))/4.

The right quarter e depends only on k,q modulo4 and the stage. Formula
CT46 reduces to

    Delta_(u,d)=v-u+h[4qn+(e-d)].                 (CT48)

If n>0 this is strictly positive, and if n<0 it is strictly negative:
|v-u+h(e-d)|<4h while4q|n|h>=12h. If n=0 the sign is that of
v-u+h(e-d). Therefore the entire comparison decision, including whether
to execute or skip an interleaver, depends only on B, the normalized
gap g/q, q modulo4, and the stage; it does NOT depend on the magnitude
of q. This is an exact reduction, not a fitted sign pattern.

Under an executed interleaver B moves by the actual +/-g/q of CT47.
Across a complete main macro, after reexpressing P in the next
q'=q/3 normalization, the state becomes

    B_next=3B-9h.                                (CT49)

The first entry is B_initial(u)=3(h+u). The three non-q identity requests
in CT23 are retained as paid zero-move steps; they are not forced into
the q-divisible formula. The normalized chronological request list must
also be kept, rather than replaced by arbitrary machine transitions.

The independent audit reconstructs223 actual reference arrays from
CT44--45, checks111760 individual raw comparisons, verifies183872
sign identities under changes q->q+4 and q+8 with B fixed, and checks
163 actual whole-cycle anchor updates and15 main macros. Every check
agrees with direct periodic matching execution on the same reference.

This supplies the requested richer, checkable state: the FULL integer
anchor map B and a three-valued macro stage. The remaining lower task
is to control its actual non-equivariant skip support, or the paired
actual/reference defect, along this particular integer trajectory.
No uniform support/bank bound or actual-candidate lower is yet proved.

## CT25. Fixed-skip coupling proves every actual top-column pass is perfect

This closes the TOP COLUMN interleaving problem on the canonical source.
Let R=2^L with L>=3, h=R/4, Q=3^j with j>=2, and start at the ONE
canonical original Y_(R,Q). Execute the full actual mixed priority prefix
CT17, with cutoff11R^2/36. Then for EVERY b=1,...,j-1, its actual
smooth request2h*3^b pays exactly R/2 moves per R-period. Consequently

    F_(R,j)(11R^2/36)>=R(j-1)/2.                 (CT50)

The conclusion concerns the real mixed history, with all preceding rough
requests retained and paid. It proves only this one column, not the
quadratic j^2 canonical-prefix lower.

Define a fixed REFERENCE word from the same original by omitting just
the two requests(5/2)qh and(11/2)qh in each complete main macro interval
q=3^(j-1),...,3. Keep every other actual request in chronological order,
executing genuine COMPLETE insertion even if a previously omitted parent
is not known. The actual word still executes every request. Define a
single monotone numeric map Phi, for all integers n and0<=t<R, by

    Phi(Rn+t)=Rn+2h when h<=t<3h,
              Rn+t otherwise.                   (CT51)

The proof below shows every omitted reference pass sorts only keys with
the same Phi value. Thus the actual and reference Phi-arrays coincide at
EVERY corresponding checkpoint. This is common-word monotone sorting
commutation; no input or state is re-ranked. For affine arrays one may
apply the ordinary finite-runner statement on long restrictions and
take the bounded-displacement, zero-flux limit, as in CD1/RF. Raw ties in
the Phi-array are allowed; only strict inversions transfer back.

### The reference invariant

At every main entry q>=3, the reference has uniform CT45 entry shape,
quarter3 anchored keys, and all P(u) congruent modulo3q. This is true
initially by CT41. At intermediate macro stages the anchors are still
all congruent modulo3q, though their common residue can change. After
the complete macro q->q/3, CT40/49 retains this property at the next
modulus. Whole-cycle passes whose gap is divisible by3q also retain it.

For ANY distance g divisible by3q, k=(g/q-B(v)+B(u))/h in CT48 is a
multiple of3 (h is a power of2). At each of the three shapes, its four
quarter contributions have the sign of k, and for k!=0 magnitude at
least h, too large for v-u to reverse. For k=0 all contributions vanish
and all signs are the same sign of v-u. This elementary fact follows
by checking k=0,3,6,9 for CT44; adding12 to k adds12q to every normalized
contribution, and negative cases follow by reversing the compared pair.
The finite certificate checks the48 quarter cases with affine positive
coefficients; it is not a bounded-k assumption.

The SAME reasoning applies to EVERY multiple ng, not only adjacent
g-pairs. Thus translation by h preserves the complete comparison order
along corresponding g-runners. Complete insertion sorts those runners
by order-isomorphic position permutations. Equivalently, its destination
index is initial index plus later-smaller count minus earlier-larger
count; these finite counts agree under h translation. Therefore the
complete pass's physical token map commutes with h, even if it has many
successful shifts. It permutes whole four-cycles, preserves CT45, and
moves each anchor by an integer multiple of g. Missing matching parents
do not invalidate this whole-runner argument.

### Exhaust the requests not divisible by3q

Within the priority interval from5qh to qh, requests at ternary exponent
greater than b are divisible by3q and are covered above. At exponent b,
the only requests besides the three main passes are
(11/2)qh and(5/2)qh, both between2qh and qh. At exponent b-1, the only
possibilities are(22/3)qh,(10/3)qh,(11/3)qh. Their zero fees follow from
the within-cycle ranges proved in CT23. Smaller exponents cannot reach
this priority interval. Before the first main pass, the same-b large
h-multiple requests are inert because the initial cycle range is below
9qh and their gaps are at least10qh. Between one macro's bottom and
the next macro's top, this same classification relative to the new q
gives divisible3q passes or the same harmless large cycle requests.
Thus there is no unclassified successful request in the induction.

At reference stage2 all anchors are congruent modulo3q. For either omitted
gap g, its earlier smooth predecessor p=g-qh is respectively3qh/2 or
9qh/2. That request is divisible by3q and has been genuinely executed
in the kept reference prefix. The order is preserved afterward. Its
partner anchor is the same as g's, and its k parameter is k_g-1 in3Z.
The preceding sign lemma and p-order imply k_g-1>=0, hence

    k_g=1,4,7,... .                              (CT52)

For k_g>=4, CT48 is positive in every quarter, so there is no inversion.
For k_g=1, the four pairs(e,n) for d0,...,3 are exactly

    (2,0),(3,0),(1,0),(0,1).

Only d2->e1 can invert: its key difference is v-u-h<0. Its two keys
therefore lie in quarters2 and1 of the SAME numeric period. Phi makes
them equal. All other comparisons are ordered.

These omitted passes really are matching, so the adjacent-pair statement
accounts for their entire output. Their2g-order is held from the main
5qh pass or from the earlier inert11qh request. To obtain3g-order, do
NOT assume the previous macro's corresponding rough request was kept:
it may have been omitted. Instead p-order and the genuine3qh-order
from the original or previous macro give3g=3p+3qh in the held additive
closure. Consequently2g and3g are actual parents, and all their possible
inversions are exactly the disjoint central-half pairs just described.
Each omitted pass is an identity after Phi, which completes the coupling
and the reference invariant without an unpaid parent or state reset.

### Transfer the reference's paid top inversions

The reference main macro is the uniform special case of CT17, with
arbitrary whole-cycle interleavers. At its2qh pass every position belongs
to a matching inversion, so it pays R/2. Directly from the uniform raw
quarters, one pair joins numeric quarters0 and1 and the other joins2 and3,
within the same numeric period, and each has raw margin h. Both pairs
remain STRICT inversions after Phi: collapsing quarters1 and2 cannot
identify either pair's two endpoints. The actual Phi-state equals the
reference Phi-state at that checkpoint, so the actual raw state has
these same R/2 strict named inversions. Its original priority word has
actual matching parents, hence at most R/2 successes. Equality follows.
No sum of separately chosen entry maxima or independent sources occurs.

The fixed-skip audit executes six canonical sources j2,...,7. It checks
300 kept complete reference passes,42 omitted passes containing3898
actual inverted pairs,599184 checkpoint coarse-key equalities,149796
anchor congruences, and21 actual top perfect passes. The reference also
passes literal parent checks in these finite cases; the all-size proof
above does NOT require matching for every kept divisible3q interleaver.
The formula CT50 follows from the analytic exhaustive request classes,
full-runner equivariance and fixed monotone coupling, not these counts.

The next missing multiplicative factor is the number of binary columns.
CT50 must not be summed over independently chosen smaller canonical
sources. A quadratic lower needs analogous compatible contributions
from Theta(j) columns of the SAME original history, or another direct
whole-prefix argument. The unrestricted optimum remains unproved.

## CT26. Exact virtual anchor quotient, with all integer carries retained

At any uniform reference stage, choose a common anchor residue c modulo
3q and define C(u)=(P(u)-c)/(3q), u0,...,h-1. Its residues modulo h form
a permutation. Define a VIRTUAL affine inverse permutation independently
by C(u+hn)=C(u)+hn, and let A=C^(-1). This extension is a proof object;
it is NOT a claim that the actual P(u+h) is P(u)+3qh or that the next
numeric quarter is another quarter3 anchor.

For g=3q*d, compare every actual pair at physical distance n*g. CT46
has k=3ell, where ell is exactly the quotient carry in the virtual pair
at distance n*d from the token at C(u). CT25's sign calculation shows
that all four actual quarter pairs have the same sign as the virtual
key difference v-u+h*ell. This holds for every positive n, not only
adjacent pairs. All inversion counts are finite because the states
have bounded affine displacements. Therefore

    W_reference(g)=4 W_virtual(d).               (CT53)

For each actual token, the net complete-insertion displacement equals
g times(later-smaller count minus earlier-larger count). The two counts
equal the corresponding virtual counts on its d-runner. Consequently
the updated actual anchors are precisely

    P_new(u)=c+3q*C_new(u),                       (CT54)

where C_new is the inverse of the genuine complete d-sort of A.
This proves state AND fee conjugacy, including nonmatching passes,
without identifying virtual period copies with the wrong actual keys.

One additional elementary inverse-dilation fact will align whole histories.
For gcd(n,h)=1, define a lifted affine inverse by C_n(u)=n*C(u) on
u0,...,h-1 and extend it with period h, not nh. A complete gap n*d pass
on C_n^(-1) is conjugate to the gap d pass on C^(-1), with the SAME fee
per period h and updated inverse n*C_new. Indeed in a physical n-runner
the numeric labels have form u+h(t0+n*t), with the same t0 for all u;
their positions are n*C(u)+h(t0+n*t). Dividing physical positions by n
identifies a translated virtual d-runner. The numeric embedding
u+h*t ->u+h(t0+n*t) is strictly increasing, so all comparisons and
destinations agree. Counting all n physical runners over n periods
gives the stated per-h fee, with no free flux or unproved scaling factor.

The independent all-inversion destination oracle verifies54 arbitrary
quotients, including genuinely nonmatching entries and gaps, and108
inverse dilations. It counts all finite runner inversions and reconstructs
each output from token destinations, without using the matching-only
execution formula for this audit.

## CT27. Chronological quotient is a smaller canonical history, not a fresh source

Run CT25's fixed reference through the bottom3h pass of its last q=3
macro. This is the actual prefix ending at priority9h^2. Put
K=3^(j-1). The quotient's endpoint is exactly

    D(u)=(P(u)-2h)/3 = C_small,after(u)+h,         (CT55)

where C_small,after is the inverse of the smaller canonical original
Y_(h,K), after its ENTIRE actual mixed priority prefix with priority>h^2.
The possible equality endpoint is gap h, a true period-h identity.
Moreover for each binary exponent a<log_2 h, the total reference fee
of these non-main requests is FOUR times the smaller history's actual
fee at the SAME exponent a. The smaller inputs are not independently
chosen: they are forced by the one larger source and CT53--54.

To prove the identity chronologically, send an original gap with ternary
exponent at least1 to gap g/3. Priority divides by9 and tie order is
preserved, giving exactly the smaller cutoff h^2. The retained original
gaps with ternary exponent0 in this prefix are the inert within-cycle
requests already classified in CT25. Mapped gaps with binary exponent
at least log_2 h are true h-multiple identities on the virtual source.

At a current macro q, the global quotient D is q times CT26's current
virtual inverse plus a common translation. Thus CT53--54 and the inverse-
dilation fact conjugate EVERY divisible3q interleaver to the genuine
smaller gap g/3 pass, with the same fourfold fee. All main macro requests
map to h-multiples and are identities in the smaller word; their actual
effect on D is only a common integer multiple-of-h translation, harmless
for every subsequent comparison.

The omitted reference requests map to the smaller word's highest-binary
rough requests(5/2)h*3^b and(11/2)h*3^b. They are genuinely inert in
the smaller canonical history: the first is the sum of the earlier
smooth(3/2)h*3^b and the retained period multiple h*3^b; the second is
the sum of the earlier smooth(9/2)h*3^b and h*3^b. If a required ternary
exponent reaches the original height, its order is initially held as a
multiple of K. Hence these omitted requests introduce no unmatched
smaller-source operation. No unexecuted rough parent is assumed.

Initially D(u)=K(h+u), whereas the smaller canonical inverse is
K*u-(K-1)h/2. The common translation is(3K-1)h/2. A complete macro q
changes D by-qh. The actual q values sum to3(K-1)/2, leaving exactly h
at the endpoint. This proves the integer lift in CT55, not merely a
modular equality or a fit up to an unspecified phase.

## CT28. A second distinct physical column on the SAME actual original

Assume j>=3 and L>=5, so h>=8. CT25 applied to the smaller canonical
history says every top smooth request(h/2)3^b, b1,...,j-2, pays h/2.
All these requests already occur above the smaller cutoff h^2, since
their least priority is9h^2/4. By CT27 their total lifted reference fee
at binary exponent L-3 is

    4*(h/2)*(j-2)=2h(j-2).                       (CT56)

Transfer this fee through the ONE outer Phi of CT25. For every virtual
runner inversion, CT53 supplies four actual reference inversions, one
for each left numeric quarter d. At least the copies whose left keys
are in quarters0 and3 remain STRICT after Phi, because Phi is injective
outside the flattened middle half and no outside value equals its flat
value. Thus at least two of each four named inversion copies survive.
Actual and reference Phi-states coincide at these real checkpoints, so
the same named inversions are present on the actual original. Summing
the actual fees at this ONE physical binary exponent proves

    sum_(actual smooth a=L-3 above priority9h^2) W_g
          >= h(j-2)=R(j-2)/4.                    (CT57)

All the counted original requests are in the original CT17 prefix, whose
cutoff11R^2/36=44h^2/9 is lower than9h^2. Their gaps have binary exponent
L-3, whereas CT50 counts L-1. The two sets are disjoint and may therefore
be added on the SAME ordinary affine source history. This is not the
invalid division/scaling argument that maps every smaller top back to
the same R/2 column.

The chronological audit independently compares five larger reference
histories j3,...,7 with the five smaller ACTUAL canonical prefixes. It
checks32 per-binary-column fee equalities,1384 exact endpoint inverse-key
positions including CT55's+h,6408 strict surviving named pairs and15
second-column actual passes. These supplement the full insertion
conjugacy and chronological proof; no finite observation supplies the
all-size multiplicative factors.

Only TWO distinct columns are proved here. Iterating CT57 naively loses
a factor2 for every factor4 in period, and would not give the missing
quadratic rate. A multi-column closure must account for survival under
a common monotone map, or another compatible transport, without paying
this density loss afresh at each level. The final optimal complexity
and the rough-core quadratic diagonal lower remain unproved.

## CT29. Exact conditional packet-order test isolates the remaining risk

This is a CONDITIONAL algebraic lemma, not yet a proof of the observed
actual/reference packet evolution. Suppose the reference-to-actual raw
label permutation is identity outside each numeric central half and,
inside that half, acts on eight packets of size m=h/4 by

    [0,1,2,3,4,5,6,7] -> [0,2,4,6,1,3,5,7],

preserving the offset inside each packet. Here h is divisible by4.
This is rho^(-1) under the convention actualPos(y)=referencePos(rho(y)).
It preserves each full R=4h numeric period, is increasing within each
quarter, and is identity in quarters0 and3. Thus the ONLY possible
order changes are between quarters1 and2 of the SAME numeric period.
Pairs in distinct numeric periods cannot reverse, regardless of offsets.

For reference labels h+u and2h+v in one period, write u=A m+a and
v=B m+b with0<=A,B<4,0<=a,b<m. Their mapped right-minus-left difference is

    (2(B-A)+1)m+b-a.

It is negative exactly when B<A, positive exactly when B>=A. This is
an exact strict criterion, including packet endpoints, for every m>=1.

For a reference comparison at g divisible by3q, CT48 gives k in3Z and
raw difference v-u+h[4qn+e-d]. A potentially reordered central pair
in the SAME numeric period requires n=0 and(d,e)=(1,2) or(2,1).
Hence k=S_stage(e)-S_stage(d) exactly. In stages0 and1 these values are
+3 and-3. In stage2 they are-1 and+1, incompatible with k in3Z.
It follows WITHOUT any assumption on the anchor map beyond CT45 that
the stipulated packet permutation preserves every stage2 comparison
at every distance divisible by3q, including all multiples of a runner
gap. In stages0/1 it preserves all such comparisons except possibly
the k=+/-3 central pairs satisfying the packet reversal criterion above.

This reduces an all-distance, all-integer-k order question to a specific
actual-history obligation. It does NOT assert that k=+/-3 is absent,
that the packet permutation is the actual one at every stage, or that
the exceptional requests establish it for arbitrary parameters. Those
are precisely the remaining trajectory facts needed before a lossless
multicolumn recurrence can be used.

Root's independent diagnostic replays the actual and fixed-skip reference
for ALL rectangles L3,...,10 and j2,...,8, through the final q3 macro.
It finds identical masks at every one of2795 common passes, covering
849024 individual comparison positions over56 rectangles. Separately,
1360 packet pairs and the six exact central quarter equations check
the lemma. Results are stored as root_common_mask_audit in the existing
verifier/JSON. The common-mask equality in this paragraph is finite
evidence only; the all-parameter statement here is the conditional
packet-order lemma, not a quadratic lower for the actual source.

### A cutoff-safe consequence IF lossless common-pass transfer is proved

The stronger missing trajectory assertion would have a concrete global
payoff; it must not be replaced by a recurrence with mismatched cutoffs.
Assume, in addition to the already proved CT26--27 conjugacy, that actual
and reference fees agree for every common request needed at each quotient
depth. Set

    D=min(floor((j-2)/4),floor((L-3)/2)).

For every d=0,...,D select the depth-d small source's top requests with
ternary exponent d+1<=b<=j-d-1. Their ORIGINAL physical gaps are

    g_(d,b)=2^(L-1-2d)*3^(b+d).

These lie in different binary columns for different d. At quotient
level ell<d, its period is R_ell=R/4^ell and its gap is g_(d,b)/3^ell.
The normalized ratio is

    g_ell/R_ell=(1/2)*3^b*(3/4)^(d-ell)
       >=(3/2)*(9/4)^d*(4/3)^ell >=3/2.

Thus every selected smooth request occurs BEFORE each required CT27
stopping point, whose priority is9R_ell^2/16, and also before the
original cutoff11R^2/36. There is no missing late-band assumption.
The small source has height j-d, so the chosen b range really falls
within its proved top-column range1,...,j-d-1. Its binary period has
L-2d>=3, as required by CT25.

Under the stated LOSSLESS transfer hypothesis, each such request pays
4^d*(R/4^d)/2=R/2 on the same original history. Their number is exactly

    sum_(d=0)^D(j-2d-1)=(D+1)(j-1-D).

Consequently that hypothesis would give a prefix lower
R(D+1)(j-1-D)/2. For the actual canonical family
L=floor(log_2(2*3^j)), D=Theta(j), yielding Omega(Rj^2) and fitting the
previously proved CT13 growing-j transfer. The unresolved premise is
precisely lossless actual/reference transfer at all needed depths, not
the cutoff counting or a sum over independently selected originals.

## CT30. Two actual exceptions produce one fixed central packet shuffle

Assume L>=5,j>=3. Put s=R/32 and q=3^(j-2), so Q=9q. Through the
SECOND exceptional core5 request5qR/8, all relevant requests reduce to
21 packet requests. After removing only genuine R-multiple or Q-multiple
identities, write the gaps as core*2^a*3^t*q*s, with0<=a<5,t in{-1,0,1},
and keep exactly core*4^a*9^t>=80 in actual priority/tie order. Lower t
cannot reach the threshold; higher t are original Q-multiple identities.
Reference omissions are core5/11,a2,t0/1, precisely the CT25 rule.

For i=Q*u+s*z,0<=u<s, the ORIGINAL raw key is exactly

    Y(i)=u+s[z+(9q-1)(16-[(9q)^(-1)z]_32)].      (CT58)

Every physical s-runner therefore executes the same32-packet comparisons
under a strictly increasing key embedding, with its true physical and
raw-key translations kept. For q=3^(j-2), its residues modulo96 are
3,9,27,33,51,57,75,81. In each class every transported displacement and
comparison is affine in q. The certificate checks each comparison's
strict sign at the branch minimum and its slope sign, proving that sign
for ALL q in the arithmetic progression. It separately certifies strictly
positive2g/3g parents on actual AND reference states at every pass.

All COMMON passes through this prefix have identical full masks. Its
endpoint has the exact relation

    ActualPos(y)=ReferencePos(rho(y)),            (CT59)

where rho is identity outside[h,3h) modulo R and preserves each numeric
period. On the eight central packets of width h/4 it is

    rho:       0,4,1,5,2,6,3,7,
    rho^(-1):  0,2,4,6,1,3,5,7.                 (CT60)

Offsets inside packets are unchanged. Actual/reference affine raw-label
coefficients have the same slope, and their96-step increment is a multiple
of32 packet ranks. This verifies all integer-period carries in CT59.
The first exceptional state is CT36's block swap; the second is CT60.
No prefix fee or numeric carry is discarded.

The --two-exception-shuffle command saves the eight branches in
scratch_root_oct28_rough_cutoff_transducer_two_exception_shuffle.json.
The independent verifier reconstructs the21 requests and checks10752
strict affine comparisons,21504 actual parent inequalities,136 common
mask identities and256 endpoint label maps without calling the generator.
All pass. The reduction is for L>=5, not fractional packets at R8/R16.

## CT31. Pre-top anchor congruence excludes dangerous common comparisons

This uses only the already proved CT25 coarse coupling and CT27 quotient,
not a smaller lossless-shuffle hypothesis. Immediately after a previous
macro3q, reference anchors are all congruent modulo9q. Before and between
the current5qh and2qh passes, every active non-main request is divisible
by9q, except one possible request

    g=(33/4)qh, core11,a=L-4,exponent b+1.        (CT61)

It is inert, as proved below. The classification is finite: exponent at
least b+2 implies9q divisibility; exponent b+1 allows only large cycle
identities and CT61; current-exponent requests are main steps or large
cycle identities; the lower-exponent identities are those of CT25.
Common translations by main steps preserve anchor-pair congruence.

Map CT61 by CT26--27 to four times the SMALLER ACTUAL fee at11qH,
where H=h/4. At this smaller checkpoint the macro3q is in stage2:
its top6qH has executed and its bottom3qH has not. Its uniform reference
within-cycle displacement range is(9q-3)H. Every gap11qH raw difference
therefore exceeds2qH, larger than the smaller flat interval width2H.
These comparisons stay strictly positive under the smaller Phi, so CT25
proves the smaller ACTUAL pass inert. CT53 transfers zero moves to CT61.
This does not assume any new mask equality on the smaller actual source.

After the initial two-exception prefix, pre-top stages0/1 thus retain
P(v)-P(u)=0 mod9q. For9q-divisible requests, CT48's k lies in9Z, excluding
the only dangerous k=+/-3 from CT29. CT61 itself has k=6 mod9; inertness
excludes k=-3 and the congruence excludes k=+3. Stage2's3q-divisible
comparisons are unconditionally safe by CT29. Main comparisons are safe
as well: their pairs are outside the central quarter1/2 reversal or have
the same anchor packet index. The non-q cycle identities have raw margins
larger than2h, so rho, supported inside one central interval of width2h,
cannot reverse them.

Accordingly CT59, once established at the second exception, persists
through every following COMMON pass, with identical full masks and fees.
For the divisible requests the same safe-sign argument applies to EVERY
runner distance ng: it is still9q-divisible in stages0/1 or3q-divisible
in stage2. Thus rho preserves the ENTIRE runner comparison order, and
complete sorting of these order-isomorphic runners preserves CT59 even
without initially assuming matching on the reference. The main passes
have separately proved matching parents, and the remaining common
identity passes have no actual or reference adjacent inversions. Omitted
passes must still be checked, which is the next step.

For clarity, a main gap and all its multiples connect labels with the
SAME anchor index u, since they are multiples of h. At fixed u, rho^(-1)
preserves the increasing order of all four numeric quarters: its central
quarter image difference is m=h/4>0, and the outer quarters stay fixed.
Numeric periods also stay in order. Thus every main-runner comparison,
not only a selected matching edge, is order-isomorphic under rho. This
separately justifies the complete common main outputs in CT59.

## CT32. Later omitted requests are ordered under the stable shuffle

CT25 leaves only the k=1 possible reference inversion at an omission:
2h+u -> h+v in the same numeric period, with u<v. The last inequality
comes from the genuinely held predecessor p=g-qh, whose k parameter is0.
Put m=h/4. The rho^(-1)-image of h+v minus that of2h+u is

    [2(floor(v/m)-floor(u/m))-1]m+(v mod m)-(u mod m).

Given u<v, this is positive exactly when u,v lie in different m-packets.
The required packet separation follows from the ACTUAL smaller canonical
history fixed by CT27, not an independently selected smaller entry.

For g=5qh/2, k=1 means P(v)-P(u)=3qh/2. In the smaller ACTUAL source
this is a same-numeric-period pair u<v at separation qh/2=2qH. Its current
q macro is in stage2, between top and bottom. In the smaller UNIFORM
reference such a pair is either quarter0->1 or quarter2->3 within one
numeric period, with margin H, or has margin(4q-1)H and spans different
periods. The smaller Phi fixes the outer-quarter endpoint and allows the
central endpoint to move only inside that SAME period's middle half.
Hence a smaller ACTUAL same-period pair must have endpoints in different
H-quarters. Since H=m, this proves the packet separation above. The
common physical translation in CT27 cancels; numeric labels u,v are not
shifted. Stable rho therefore turns all possible reference inversions of
this omission into ordered actual pairs. It cannot create a new inversion
from a reference-ordered adjacent pair: rho can reverse only central
quarter1/2 keys in the same numeric period. In the stage2 formula this
requires k=1,d2->e1 or k=-1,d1->e2. The latter is excluded by CT52.
For k=1, the only such pair was the reference inversion just shown to
become ordered; all other quarter pairs retain their signs. Thus EVERY
adjacent actual g-pair is ordered and the complete actual omitted pass
is inert, without needing an assumed actual matching premise.

For g=11qh/2, k=1 would instead give smaller separation3qh/2=6qH for
u<v in the same numeric period. That smaller checkpoint is stage1 of
the q macro, after5qH and before2qH. Its uniform reference6qH-separated
differences are at least(4q-1)H>h. Both endpoints cannot belong to one
numeric period, even after Phi, which preserves period blocks. Thus this
k=1 case is impossible. The same no-new-inversion argument excludes all
other possible sign changes, so both reference and actual omission are inert.

These arguments are applied AFTER the second exception, so the required
smaller q macros exist. The first two boundary layers, including earlier
core11 omissions, are handled by CT30's complete symbolic prefix.

Together CT30--32 prove persistent CT59 with only three successive numeric
permutations: identity, first adjacent central block swap, and fixed CT60
shuffle. Every COMMON pass has exactly the same actual/reference mask;
every later omitted actual pass is inert. Consequently the kept non-main
smooth fees transferred in CT27 are LOSSLESS on the actual large original,
rather than only half surviving via Phi. This removes CT28's repeated
2/4 loss. The quadratic consequence must still use the explicit distinct
columns and safe cutoffs in CT29; it is not obtained by counting one
top physical gap repeatedly under rescaling.

## CT33. The canonical actual prefix has a quadratic column lower

The lossless common-pass theorem CT30--32 supplies the premise left
conditional in CT29. For safety keep every quotient inside the symbolic
base range: assume L>=5,j>=3 and set

    D=min(floor((j-2)/4),floor((L-5)/2)).

Execute the original canonical mixed prefix on ONE Y_(2^L,3^j), with
cutoff11R^2/36 and all its actual rough requests retained. For each
d=0,...,D and d+1<=b<=j-d-1 select the smooth physical request

    g=2^(L-1-2d)*3^(b+d).

At quotient depth d the source is the forced smaller ACTUAL canonical
source with period R_d=R/4^d and height j-d. Its selected request is
the top smooth gap (R_d/2)3^b, whose fee is R_d/2 by CT25. The height
and period satisfy the hypotheses of that theorem and of CT30--32 at
every enclosing level: L-2d>=5 and j-d>=3.

At each enclosing level the selected request is a kept, non-main smooth
request. Its binary exponent is strictly lower than that level's two
main smooth exponents. CT27 identifies its reference fee with FOUR
times the smaller ACTUAL fee; CT30--32 identify that reference fee with
the enclosing ACTUAL fee. The cutoff inequalities proved in CT29 put
each selected request before every required quotient stopping point.
Iterating these exact fee equalities, not independently choosing sources,
therefore gives exactly R/2 moves for each selected ORIGINAL request.

Different depths use distinct binary exponents, and within a depth
the ternary exponents are distinct. All other actual fees are nonnegative.
Thus the actual canonical prefix satisfies the explicit lower

    F_(R,j)(11R^2/36)>=R(D+1)(j-1-D)/2.           (CT62)

For the canonical family used in CT12--13,
L=floor(log_2(2*3^j)), one has D=floor((j-2)/4) for all sufficiently
large j. In particular j>=8 gives D+1>=j/8 and j-1-D>=j/2, hence

    f_j>=R j^2/32,  j>=8.                        (CT63)

The crude matching upper from at most3Lj requests is O(Rj^2) in this
family. Therefore its canonical chronological prefix fee is Theta(Rj^2).
This is a lower for the SPECIFIED {1,5,11} priority schedule on its
specified actual sources. It does not prove an unrestricted Shellsort
optimum or allow a lower to be transferred to arbitrary gap families.

The formerly open canonical premise of CT13 is now supplied. Its
growing-j bulk estimate can be applied with j=floor(m/4); its stated
exceptional-child error is o(2^m m^2). The separate finite-original RF
bridge and its full array-length choices must still be retained when
using this periodic result to report an ordinary all-N theorem. No
finite-array boundary cost is silently deleted here.

Validation combines the all-parameter symbolic initial certificate,
the chronological quotient proof, the persistent packet-order proof,
and the explicit cutoff inequalities. Direct finite replay additionally
checks the named selected requests, rather than just the total prefix
fee, in the existing root audit. Finite replay is a regression check;
the growing-j conclusion is CT30--32 plus the count above.

## CT34. An open interval of core5 priority weights has the same move lower

Vary the actual schedule, not the input source. Keep all physical gaps
g=c*2^a*3^b<N, c in{1,5,11}, but sort them by descending

    pi_lambda(g)=w_c(lambda)*4^a*9^b,
    w_1=1, w_5=5lambda, w_11=11,                 (CT64)

with decreasing physical gap as the tie rule. Let

    J=(44/45,81/80).                             (CT65)

For EVERY real lambda in J, the canonical selected smooth requests of
CT33 still each pay exactly R/2 on the SAME canonical original. All
constants in CT62--63 are uniform in lambda. Thus, for the canonical
family and j>=8,

    f_(j,lambda)>=R*j^2/32 for every lambda in J.  (CT66)

This is not based on equality of the complete chronological words. They
can and do have different orders inside J. Only the finite exceptional
slots are fixed; arbitrary higher-level interleavings are treated by
the already proved invariant and conjugacy mechanisms.

### Exhaustive critical window

Fix a main scale q=3^b,h=R/4. Write a'=a-log_2(h), t=b'-b. Requests
with t>=2 are divisible by9q and may occur in ANY relative order.
For t<=1, a'<=1, the entire list with normalized priority in[1,9] is
the following13-slot chain:

    9 > 99/16 > 5lambda > 44/9 > 4
      > (45/16)lambda > 11/4 > 9/4 > (20/9)lambda
      > 99/64 > (5/4)lambda > 11/9 > 1.          (CT67)

The lambda-independent endpoints9 and1 are the previous macro's bottom
and current macro's bottom. The three main requests have priorities
5lambda,4,1. Every inequality in CT67 holds strictly on J. Conversely
its sharp parameter gates are lambda>44/45 and lambda<81/80.
There are no omitted low-level slots: t<=-2 has maximum priority
44/81<1; with t<=1, a'<=-4 has maximum99/256<1. Since5lambda<11,
these tail bounds hold uniformly throughout J. The actual period order
makes all a>=L requests inert regardless of their chronological position.

Thus the same finite requests remain between each main macro pass,
the same non-q identities remain in their cycle-range stages, and the
same core11 request33qh/4 is the sole pre-top exception to9q divisibility.
The two omissions remain stage2 requests, with their smooth predecessors
truly earlier. All other arbitrarily high ternary requests still carry
the factors3q/9q required for full-runner equivariance and the anchor
congruence. Their mutual order is never assumed unchanged. Crossings or
ties involving these higher requests do not remove their divisibility,
and the original proof applies to each actual chronology separately.

### The initial symbolic boundary and recursive timing

The21-request32-packet prefix of CT30 also keeps its entire order and
membership on J. Every pairwise priority difference is affine in lambda.
Its signs at44/45 and81/80 are nonnegative in the original direction,
and strictly positive at1; hence they are strictly positive throughout
the OPEN interval. All excluded requests remain below the second
exceptional threshold80lambda in packet units. The source and physical
gaps do not change, so the original eight affine-in-q packet certificates,
their true2g/3g parents, and their endpoint shuffle carry over exactly.

The further mechanisms depend only on CT67, not on lambda=1:

* Same-core parents2g,3g still have priorities4pi,9pi. Every actual
  pass remains universally matching.
* Dividing a physical gap by3 still divides its priority by9, with
  the SAME lambda. CT27's chronological smaller source has exactly
  the perturbed smaller word, not the unperturbed one.
* In CT31, the smaller gap11qH remains inside the preceding3q macro's
  stage2; this timing uses priorities independent of lambda. The
  strict smaller-Phi inertness argument still excludes33qh/4.
* The core5 omission maps to smaller priority(20/9)lambda, in stage2
  between4 and1. The core11 omission maps to44/9, in stage1 between
  5lambda and4. These are exactly CT67's strict gates, so CT32's
  same-period packet-separation arguments remain in their proved stages.
* The selected requests in CT33 have core1. Their priorities, distinct
  binary exponents, all quotient stopping cutoffs and R/2 fees are
  unchanged. Hence its no-repeated-counting sum applies verbatim.

This establishes CT66 for the full open neighborhood, rather than
extrapolating a finite sample of lambda values.

### Ordinary all-N scope and endpoints

The gap SUPPORT is independent of lambda. RF7's centered canonical
source, effective-gap bound U, summed radius T and all-N size selection
therefore have the same constants. The finite coupling remains matching
in the perturbed chronology. For N>=4*81^8 it gives uniformly

    W*_(N,lambda)>=N(ln N)^2/[256(ln81)^2].       (CT68)

Together with the common support's matching upper and scan count,
worst W, worst C, B and TOTAL are Theta(Nlog^2 N), uniformly on J.
The same pointwise uniform bound even allows a deterministic choice
lambda_N in J at each length. It does not cover another rough support,
arbitrary reordering of the exceptional slots, or parameters outside J.

The OPEN endpoints are intentional. At44/45, core5 main priority5lambda
collides with44/9 (and related slot pairs); at81/80, the smaller core5
slot(20/9)lambda collides with the smooth9/4 slot. Their tie order and
any changed dynamics have not been folded into this theorem. Failure
of this exact proof order outside J is not evidence of an improved
move order; those schedules would need separate actual-history analysis.

## CT35. Exact chronology certificate, and genuinely changing full words

--weight-stability saves the rational interval, complete13-slot list and
unchanged21-request prefix to
scratch_root_oct28_rough_cutoff_transducer_weight_stability.json.
The independent audit checks142 exact rational endpoint inequalities,
reconstructs the prefix against the old symbolic certificate, and verifies
the geometric tail bounds. It then executes18 perturbed actual/reference
histories (j3,...,8 at1 and strict rational points near both endpoints),
with1584 literal passes,117 selected smooth R/2 fees and5606304 coarse-key
identities. These executions calibrate the mechanism; the open interval
claim follows from the affine inequalities and arbitrary higher-level
invariance proof above. These small canonical prefixes happen to have
the same order at the checked parameters; that is not used as a premise.

For an explicit different FULL schedule inside J, compare smooth gap
2^17=131072 and rough gap5*3^10=295245 at any N>295245. Their relative
order changes at

    lambda_*=2^34/(5*3^20)=17179869184/17433922005,

which lies strictly in J, between49/50 and1. Thus the certified family
already contains distinct chronological words. More generally powers
4^x9^y are dense on the positive logarithmic scale: log4/log9 is
irrational, and the elementary pigeonhole small-increment argument for
the additive subgroup gives arbitrarily close log ratios. Exponent
differences can always be realized by two nonnegative exponent pairs.
Consequently no open parameter neighborhood freezes the entire infinite
schedule order. CT34 explicitly handles the unlimited high-level order
changes, rather than assuming a finite search saw every possible crossing.

## CT36. Weight2 changes a named lower-column fee on every canonical scale

Now take the genuinely different fixed schedule lambda=2 in CT64, so
w5=10. This is outside CT65. The old selected-pass equality R/2 is FALSE
on the canonical source, with an explicit all-parameter violation:

    L>=5,j>=3,
    g=2^(L-3)*3^(j-1) (core1),
    W_g(Y_(2^L,3^j);lambda2)=R/4.                 (CT69)

For lambda1 the same named pass on the SAME ordinary affine original
pays R/2 by CT30--33. Thus this is a real change in actual trajectory
fees, not merely failure to certify a perturbed chronology. It does NOT
show a smaller asymptotic total, still less an all-input upper bound.

Put R=32s,Q=9q as in CT58. At weight2 the complete nonidentity-support
prefix through this target has20 packet requests. In units of qs their
gaps and actual counts per32 positions are

| gap/(qs) | actual moves per32 |
|---|---|
|528|0|
|240|0|
|264|0|
|120|8|
|176|0|
|80|0|
|48|16|
|132|0|
|60|4|
|88|0|
|40|8|
|24|8|
|66|0|
|30|6|
|176/3|0|
|80/3|0|
|16|16|
|44|0|
|20|4|
|12|8|

The last gap12qs is exactly CT69. The preceding30qs request has
core5,a=L-4,ternary exponent j-1 and pays3R/16, compared with R/4 at
lambda1. All earlier work in this chronological list is included.

The first structural cause is an overlap of consecutive main macros.
At a scale q0, the next-level core5 request5(q0/3)h has normalized
priority5lambda/9. It moves before the current smooth bottom q0h as
soon as lambda>9/5. At lambda2 it is9^-1*10>1, and it actually pays
R/4 before that bottom. Thus the old sequence of completed three-pass
macros does not give the true current cone when the next macro begins.
This is a new chronological mechanism, not the harmless slot crossings
that happened inside the smaller certified interval.

### All-parameter certificate, rather than a growing-scale guess

The generator's --weight-two-boundary command writes
scratch_root_oct28_rough_cutoff_transducer_weight_two_boundary.json.
It enumerates exactly those packet requests with a0,...,4, relative
ternary exponent t in{-2,-1,0,1}, and weighted priority>=144 in q^2s^2
units. Exactly20 qualify, ending in core1,a2,t1. Lower ternary exponents
cannot reach the threshold, and higher ones are original Q-multiple
identities. Original R-multiple requests are inert throughout.

At each of the eight q modulo96 branches from CT30, every raw value and
every comparison is affine in q. The independent verifier checks strict
comparison signs at the branch minimum and nonreversing slope signs;
it separately checks all actual2g/3g parent inequalities throughout the
branch. Hence the listed actual move counts hold for every q=3^(j-2),
not only for the eight residue representatives. CT58's s-runner order
embedding multiplies each packet fee by s, proving CT69 for all L>=5.

The independent certificate checks5120 strict affine comparisons and
10240 actual parent inequalities. It also executes18 full canonical
prefixes at j3,...,8 under lambda1,5/4,2, paying1603 complete passes in
total. For each j, all schedules start from exactly the same raw original;
no retained entry or prefix cost is supplied for free. All assertions pass.

### Precise remaining question at weight2

The finite ratio f_(j,2)/(Rj^2) falls from17/48 at j3 to9821/32768 atj8.
At j7 onward some formerly selected perfect smooth passes have densities
15/64 and67/256 as well as1/4 and1/2. Therefore replacing every old
selected fee by exactly R/4 would also be an incorrect invariant. The
same finite cases have zero core11 moves, but no all-size core11
inertness is asserted for this new history.

These measurements neither prove a positive quadratic lower nor show
subquadratic growth. CT69 rules out carrying over the old lossless
packet-shuffle proof unchanged. A lower for lambda2 must control the
overlapping main macros, possibly by a larger packet state and a bound
on their CUMULATIVE paid occupancy. Any improved algorithmic upper must
separately bound every ordinary input, not just this canonical source.
No unrestricted optimal-complexity conclusion follows from this example.

## CT37. Weight2 admits a full-state inverse-dilation band recurrence

The unfinished bottom of one macro and the already started next macro
are retained together in one actual cutoff state. Fix R=2^L,L>=2 and
P=11(R/2)^2. Let B_R be the complete weight2 band P/9<pi_2<=P in actual
priority order. This finite word has at most3L non-R-multiple requests,
each gap at most11R/2. It includes the actual gap g0=5R/4.

For an affine bijection Z of period R, let C(u) be the INTEGER inverse
position of raw label u,0<=u<R. Define a new affine inverse by

    LiftInverse(C)(u)=3C(u)-(R-1),
    LiftInverse(C)(u+Rn)=LiftInverse(C)(u)+Rn.     (CT70)

The extension has period R, not3R. Since R is coprime to3, the window
residues remain a permutation. If Z has zero mean displacement, CT70
also has zero mean displacement. Write L(Z) for its forward raw array.
Starting at Z0=id, execute the REAL recurrence

    Z_j=CompleteSort_(B_R)(L(Z_(j-1))),
    b_j=all actual moves of this band.           (CT71)

Its state is not reduced to a cone or independent optimized entry.

Let A_j be the normalized canonical original with inverse window
C_j(u)=3^j*u-(3^j-1)(R-1)/2. It is the canonical Y_(R,3^j) translated
in physical positions by(3^j-1)/2, so periodic comparison fees agree.
The actual weight2 prefix above P/9 on A_j has endpoint Z_j and fee

    F_j(P/9)=sum_(t=1)^j b_t.                    (CT72)

Proof: every nonidentity request above P is divisible by3. Requests with
a>=L are period-R identities; a<L and ternary exponent0 have priority
at most11(R/2)^2=P. Divide the remaining actual high prefix by3, which
divides every priority by9 with the same weight2 order. CT26's inverse-
dilation conjugacy identifies it with the ACTUAL smaller-height prefix
above P/9, including its full fee and evolved inverse window. The common
physical translation in CT70 fixes the mean and commutes with each pass.
The remaining band is then exactly B_R. This proves CT71--72 by induction,
without reinstalling a fresh source or treating pending bottom passes
as free. Initially held3^j-order makes the formal sufficiently high
requests inert, so all histories in this argument are finite.

## CT38. Every band must pay a constant fraction of R in actual rough moves

For EVERY real band in CT71, independently of j and of the detailed
reachable cutoff state,

    b_j^(non3)>=3R/32, hence b_j>=3R/32.          (CT73)

Here b_j^(non3) counts only successful shifts at gaps not divisible by3.
After discarding period-R identities, these gap choices in B_R are
11R/2,5R/2,11R/4,5R/4. They are actual rough passes; their fees are not
inferred from a counterfactual smooth suffix.

Immediately after CT70, the inverse positions of ALL base raw labels
u=0,...,R-1 have the SAME residue modulo3. During the band let M be the
set of numeric residue classes modulo R whose tokens participate in a
successful non-3-divisible gap exchange. Every successful insertion
shift is one adjacent-runner exchange in its standard realization, so

    |M|<=2 b_j^(non3).                            (CT74)

This is also valid per affine period: each periodic exchange touches
at most two numeric classes. A class outside M may move at3-divisible
gaps, but its inverse physical residue modulo3 remains unchanged.

At the REAL end of the band, g0=5R/4-order holds, since that actual
request has been executed and complete later passes preserve it. For
each of the R physical left endpoints i, write its two endpoint raw
keys as u+Rn and v+R(n+ell), with u,v in[0,R). Since the edge is ordered,

    v-u+R*ell>0, hence ell>=0.                   (CT75)

If both u,v are outside M, inverse-position congruence gives
g0=R*ell modulo3. Since R=4*(R/4) and4=1 modulo3, this forces

    ell=2 mod3, hence ell>=2.                    (CT76)

At most2|M| physical edges have an endpoint class in M: each class
occurs exactly once as a left residue and once as a right residue.
Thus at least R-2|M| edges satisfy CT76. Finally the full affine slope1
identity and the two residue permutations give the EXACT carry sum

    sum_(i modR) ell_i = g0.                     (CT77)

Indeed sum_i[Z(i+g0)-Z(i)]=R*g0 and sum_i(v_i-u_i)=0. Combine
CT75--77 to obtain5R/4>=2(R-2|M|), so |M|>=3R/16. Equation CT74
now proves CT73. No sign, mixing or fixed-point assumption about the
band entry is used beyond its genuine inverse-dilation residue property.

More generally, if a real operation starts with all base-label positions
equal modulo m, preserves affine period R coprime to m, and ends with
g-order, write a=(g*R^(-1) mod m). If a>g/R and W_escape counts successful
shifts at non-m-divisible gaps, the identical carry argument gives

    W_escape >= (aR-g)/(4a).                     (CT78)

This is a token-residue transport lemma, not a sufficient sorting-cost
upper or a replacement for the actual original-source construction.

## CT39. Uniform cumulative payment, and the remaining missing factor

For any consecutive K layers of CT71, with arbitrary starting index s,

    sum_(t=s+1)^(s+K) b_t^(non3) >=3KR/32.        (CT79)

Thus the requested fixed-window occupancy statement holds with K=1.
In particular the SAME canonical original prefix satisfies
F_j(P/9)>=3Rj/32. Pending macro bottoms, every earlier lifted fee and
every intervening rough pass are retained in CT72. This does not rely
on eventual cycles at fixed R or on extrapolating a diagnostic ratio.

The new audit compares56 recurrence histories (L2,...,8,j1,...,8) with
direct execution from56 normalized canonical originals. Every endpoint
and whole-prefix fee agrees exactly. It separately checks4064 lifted
token congruences and4064 end-state edge/carry inequalities, counts
the actual classes touched ONLY by non3 moves, and verifies the lower
for each complete band. All checks pass. The general lower is the
analytic count CT74--77; the finite audit checks its interpretation.

The bound is linear in j, not quadratic. It establishes a mandatory paid
rough contribution at EVERY overlapping layer of the weight2 history,
but does not supply simultaneous independent contributions at Theta(L)
binary scales. Applying CT78 independently to separately selected
periodic inputs would be invalid, and adding nested class-disruption
bills requires a proved bounded overlap. That compatible multiscale
payment, or a stronger actual band fee of order R*min(j,L), remains
the weight2 canonical-growth problem. No improved schedule upper or
unrestricted optimal-complexity conclusion follows yet.

## CT40. Uniform paid residue transport across a larger weight interval

The CT37--38 residue argument survives the chronological bifurcation
at lambda=9/5; it does not require the old three-pass cones. Keep
w_1=1,w_5=5lambda,w_11=11, and suppose

    44/45<lambda<=11/5.                            (CT80)

For every R=2^L,L>=2, set P=11R^2/4 and let B_(R,lambda) be the
actual full band P/9<pi_lambda<=P. Then the SAME normalized inverse
dilation3 recurrence CT70--72 holds with that weighted band, and

    b_j^(non3)>=3R/32 for every layer j>=1,
    F_(j,lambda)(P/9)>=3Rj/32.                     (CT81)

Here non3 means physical gaps not divisible by3. Their actual requests
and locations in the band can change; no fixed mask or identical word
is required for the statement.

Only two arithmetic conditions are needed to reuse the proofs. First,
among non-period-multiple requests with ternary exponent0, the largest
possible priority is max(1,5lambda,11)R^2/4. Condition lambda<=11/5
makes this at most P. Thus EVERY nonidentity request strictly above P
is divisible by3. Dividing it by3 gives the same-lambda smaller-height
word above P/9, exactly as CT37 requires. At the included upper endpoint,
the core5 request with priority P belongs to the band, not to this
strict high prefix, so no tie exception invalidates the reduction.

Second, the actual gap g0=5R/4 has priority5lambda R^2/16. It belongs
to this band because lambda>44/45 gives priority>P/9, and the displayed
upper bound gives priority<=P. Its order therefore holds at the true
band endpoint. Immediately after inverse dilation, base inverse labels
all have the same physical residue modulo3. Apply CT74--77 to this
actual endpoint: untouched endpoint pairs force carry2 modulo3 while
the total carry is5R/4. This proves the same non3-move lower3R/32,
irrespective of how the preceding band requests interleave.

The lower endpoint is intentionally excluded: at lambda=44/45 the
chosen g0 lies exactly on the lower cutoff and is not executed in the
band. This is a boundary of this particular argument, not a claimed
zero-fee or faster algorithm. The theorem is only LINEAR in height j.
It does not extend CT34's quadratic bound to this larger interval,
and does not infer a full all-input upper from canonical-source costs.

Root's independent interval audit checks216 actual recurrence histories
against direct original-prefix execution for six rational weights,
including both9/5 and the admitted11/5 endpoint, periodsL2,...,7 and
heightsj1,...,6. It verifies9072 lifted-token residue constraints and
9072 endpoint edge-carry checks, paying only actual non3 successes.
All comparisons of states and total fees agree. The interval conclusion
follows from the two inequalities and carry proof above, not from the
finite weight sample. The audit is stored in the existing verifier/JSON
as root_weight_interval_transport_audit.

## CT41. A genuine pending-bottom pipeline state for weight2

The next structural task concerns actual binary-column fees, beyond
CT73's one rough-residue bill per ternary layer. There is an exact
small-state description of the OVERLAPPING main passes, provided their
interleavers preserve the whole four-cycle arrangement. This is a new
conditional mechanism; old CT25's order of completed macros is not used.

Let R=4h and r>=1 odd. Suppose at the top2(3r)h output the inverse
quarter positions have the actual form

    Pos(u+d h+Rn)=P(u)+rh T(d)+Rn,
    T=(-9,-3,-6,0), 0<=u<h.                      (CT83)

The old bottom3rh is still pending. At weight2 the next rough5rh has
priority10r^2h^2, exceeding that pending bottom's9r^2h^2. Execute the
REAL contiguous pipeline in its correct order

    5rh, 3rh, 2rh.

It pays respectively R/4,R/4,R/2 successful moves. Its successive exact
inverse-quarter vectors, all expressed in the SAME r-units, are

    S_C=(1,2,-1,0),   P -> P-5rh;
    S_A=(1,-1,2,0),   P stays P-5rh;
    S_B=(-3,-1,-2,0), P -> P-3rh.                (CT84)

Thus the pipeline returns to the previous top-output form, now with
scale r instead of3r. The new S_C is the state with both the next rough
pass completed and the previous bottom not yet executed. It cannot be
silently replaced by the old independent-macro entry cone.

This is an all-size algebraic identity for any actual integer anchor
map P whose residues modulo h form a permutation. Each main gap is an
h-multiple, so the four comparisons stay in a single actual h-runner
cycle. On one such cycle and r=1 or3 mod4, the raw displacements are
affine functions of r. Direct substitution in CT83 gives one inverted
pair for5rh, one for3rh, and two for2rh, and CT84 gives their outputs.
The two2g/3g parent gaps at each step have strictly positive affine
differences for the whole branch. Thus these swaps equal complete
insertion, not merely a prescribed permutation. The independent audit
checks48 all-branch parent inequalities,24 strict comparison signs and
24 exact output inverse-key identities; branch minima and slope signs
prove every odd r, including r1. No growing-scale numerical extrapolation
is involved.

## CT42. The new pending state needs a stronger interleaver congruence

The raw comparison formula CT46 remains valid with S=S_C. Suppose
anchor positions have a common residue modulo3r and a requested gap is
3r-divisible. As before its k parameter is in3Z. Unlike S_A and S_B,
this is NOT sufficient for whole-cycle comparison coherence in S_C.
At k=3 the four normalized quarter contributions are

    (4r+3, 4r-1, -1, 4r-1).                     (CT85)

Since |v-u|<h, the third quarter is strictly reversed and the others
strictly ordered for every r>=1. Therefore blindly carrying the old
3r-divisible equivariance argument through pending-bottom states would
be false. This is a symbolic state obstruction, not a claim that k3 is
actually reached on the canonical orbit.

There is a precise stronger sufficient gate. If all anchor PAIR
differences are divisible by9r, and the interleaver gap is also9r-
divisible, then k is in9Z. For nonzero k, |k|>=9 while every S_C
difference has magnitude at most3. In CT48 the carry contribution then
has magnitude at least8rh; it cannot be reversed by the quarter/index
term of magnitude less than4h. The four comparisons are coherent, with
the sign of k. At k0 they are all the same sign of v-u. The same applies
to every runner multiple ng, proving FULL complete-insertion transport
of whole cycles under this stronger gate, without a matching assumption.

The pending window is9<pi_2/(r^2h^2)<10. No non-main request at relative
ternary exponent t<=1 can fall into it: enumerate core1/5/11 and binary
offset a-log_2h<=1. Thus every potential interleaver in that window is
9r-divisible. There are nevertheless arbitrarily high-layer interleavers;
they must not be dropped by a finite small-period experiment. For example
t5,core5,binary offset-8 has normalized priority

    10*9^5/4^8=590490/65536,

strictly between9 and10, with physical gap(1215/256)rh. It exists when
the original binary period and ternary height are large enough. CT85
explains why its effect cannot be justified from3r congruence alone.

If the preceding S_B interval preserves anchor congruence modulo9r,
then the next rough main pass shifts all anchors together, and the
stronger gate above propagates that congruence through this entire
pending window. The unresolved part is proving that antecedent in the
FULL actual/reference history, especially for the earlier same-layer
half-rough requests. At weight2 those requests occur before the smooth
predecessor used in CT25's exclusion, so that old argument is unavailable.

This isolates the current multiscale induction: retain the full anchor
map and the new pending phase, prove which half-rough actions preserve
or locally disrupt the stronger congruence, and pay any actual disruption
without counting the same high-binary rough successes at every scale.
CT84 alone proves no multiple-column lower, and CT85 is not a counterexample
to the canonical quadratic growth. CT73/CT79 remain the proved uniform
linear-in-height payment for weight2.

## CT43. The half-rough gate has a real period8 failure, not just a hypothetical entry

Consider the proposed weight2 reference which omits every core5 orcore11
request with binary exponent L-3 and executes every other request in its
actual priority order. The intended coarse map is still CT51. This
reference DOES NOT share the coarse actual state for all R and heights.

At R8,Q27, the actual canonical original displacement is

    (104,26,-52,78,0,-78,52,-26).

Run the same actually ordered requests, omitting the stated half-rough
passes only in the reference:

    396,180,198,90,132,60,36,99,45,66,30,18,44,20,12,33,15.

All coarse states agree through the request33. Immediately before15,
the two actual evolved displacement windows are

    actual:    (32,4,20,6,22,-6,29,-3),
    reference: (32,4,20,6,22,-6,30,-4).

Gap15 is core5,a0,b1 and is omitted by the reference. The ACTUAL pass
pays4 moves and produces

    (12,5,19,7,21,14,9,17).

The reference keeps its previous window. At physical site0 their raw
keys are12 and32; both are fixed by Phi, so the coarse equality fails
there. Their total prefix fees are19 and14, including all earlier
requests and the actual target. This is a true paired-original-history
counterexample, not a state merely satisfying local cone constraints.

The mechanism is at the preceding omitted core11 request33. On the
reference it WOULD pay1, whereas the actual33 pass is inert. Omitting
it leaves33-order unavailable. The following reference15 pass, if it
were executed, would also pay4 and affect keys outside the flat middle
half. Thus the hoped-for argument that every half-rough inversion is
central cannot be based solely on deleting both types. The old lambda1
smooth-predecessor proof does not apply at this changed chronology.

The counterexample excludes a blanket all-period coarse-coupling claim.
It does not refute such a theorem with a larger minimum period, the
canonical R~3^j asymptotic family, or a different reference. In particular
period induction must supply its actual bases and cannot silently pass
through R8 using finite large-rectangle evidence.

## CT44. Complete paired-state certificates give all-height bases at R16 and R32

For these two FIXED periods the proposed reference does admit an exact
all-height coarse-coupling base certificate. Both histories use the
normalized inverse-dilation lift CT70, starting from the identical identity
array, and each uses its actual entire weight2 band. The reference omits
precisely the half-rough requests from CT43; omitted orders are not assumed
held. Every executed reference complete pass is directly checked.

The deterministic state is the PAIR of full integer displacement windows
(actual,reference), including every numeric phase and charge. Neither
window is reduced modulo R. At every lift and every subsequent band
checkpoint, the same raw Phi map is applied and equality is verified.
The exact paired orbits have

| R | transient length | exact pair cycle length |
|---|---|---|
|16|2|2|
|32|4|4|

The terminating pair is identical as an integer vector to its saved
cycle-entry pair. Determinism therefore proves every subsequent band,
not just the sampled heights. The JSON saves every whole pair, every
actual/reference intermediate output, every actual fee, and the omitted
flags, allowing independent replay of the complete transition.

The inverse-dilation argument CT37 applies to the reference as well:
its omission predicate is preserved when gaps are divided by3; every
high-prefix non3 request is a genuine R-period or originally Q-held
identity. Therefore the pair cycle represents the two full original
histories at every height, not an unrelated recurrence. The verifier
also directly executes normalized canonical originals for every recorded
state and beyond a cycle boundary, checking exact endpoint windows and
Phi at every real pass. This calibrates the inverse-dilation alignment.

These fixed-period cycles are used ONLY as complete induction bases.
They are not extrapolated to a uniform transient bound in R, to the
diagonal fee, or to a higher-period coupling theorem. A putative induction
reducing L by2 could stop at L4 orL5 and use these bases, instead of
crossing the false period8 case. Its higher-period step is still required.

## CT45. Exact missing gate in the weight2 S_B half-rough interval

At a uniform S_B stage with anchors congruent modulo3q, the candidate
half-rough gaps11qh/2 and5qh/2 have k in1+3Z. For S_B the four signs
are uniformly negative for k<=-2, mixed only at k=-1 or1, and positive
for k>=2. Thus within1+3Z the possible behaviors are

    k<=-2: full-cycle inversions, not central-only;
    k=1: only quarter2->1, central and same-period;
    k>=4: no inversion.                          (CT86)

At weight2, smooth3qh/2 is later than5qh/2, so its order cannot be
borrowed to exclude the first line. The earlier core11 half-gap differs
from the core5 half-gap by3qh and has the SAME partner anchor. If it
is genuinely inert, its k must be at least4; subtracting3 then forces
the core5 k>=1. In that case all core5 inversions are indeed the middle
half pairs and Phi-coupling survives. CT43 is the exact failure when
the core11 gate is not inert on the reference.

A possible higher-period induction can use the exact virtual quotient:
let H=h/4 and use the smaller ACTUAL state at its corresponding cutoff.
One must NOT transfer a zero fee for its mapped gap22qH/3 directly to
the larger half-gap: the latter is not divisible by3q, so CT26's
fourfold fee conjugacy does not apply. The correct conditional route
uses the k=1 endpoint positions. They would require a smaller ACTUAL
same-numeric-period pair u<v at separation6qH. At this smaller S_A
checkpoint the uniform reference's6qH-separated raw differences are
at least(4q-1)H>4H when q>=3. If the smaller coarse coupling is already
proved, numeric-period preservation rules out that pair. The genuinely
earlier smooth9qh/2-order gives k_11>=1 in1+3Z, so eliminating k1
then proves the larger reference half-core11 inert. This uses specific
paired positions, not a nonexistent fee conjugacy at the half-gap.

However the quotient's own chronological alignment must retain the
additional S_C phase and prove that mapped omitted highest-binary rough
requests are genuinely inert. Its common shift is a PHYSICAL integer
translation, which cancels from the two endpoint separation; it is not
a license to shift numeric Phi-period blocks. The current work has
verified this alignment in finite actual histories but has NOT yet
completed that inductive implication with every boundary height/time.

The new weight_two_reference_base_audit stores the full R16/R32 pair
cycles and the explicit R8 failed prefix. Both are PASS as stated. The
reference's general higher-period coarse coupling and the compatible
multi-binary-column fee lower remain open; the cycle certificates alone
do not supply either conclusion.

## CT46. A restricted-cutoff period induction closes weight2 coarse coupling

For R=2^L,L>=4 and every height j>=1, start both histories at the SAME
canonical Y_(R,3^j). The actual word is the weight2 priority word. The
reference omits exactly the core5/11 requests with a=L-3 and executes
all other requests as genuine complete insertion. For the SAFE prefix

    pi_2(g)>10h^2=(5/8)R^2, h=R/4,              (CT87)

the two histories have identical Phi-arrays at EVERY checkpoint, where
Phi is the fixed middle-half map CT51. The reference has the exact
initial/S_A/S_B/S_C pipeline shapes described below. This theorem is
restricted to CT87; it does not assert the failed period8 case or an
unproved extension to the complete tail.

The safe cutoff is chosen before the next q1 rough5h (priority10h^2).
Every active pipeline scale is therefore at least3, and all main
physical anchor shifts used in the global divide-by3 quotient are
integer multiples of3. All q1 half-rough requests and the terminal tail
are outside the claimed prefix. For j1 this prefix contains only
identities. No q1 macro is secretly used as an induction base.

Proof is by period exponent L in steps of2, for ALL heights at once.
For L4,5, CT44's full integer pair cycles and their per-pass outputs give
all-height bases at the longer cutoff11R^2/36, so in particular at CT87.
The inverse-dilation restriction transports each earlier checkpoint's
coarse equality as well as its endpoint: on a physical3-runner its
numeric embedding is u+Rt ->u+R(3t+c), with c fixed for that runner.
It commutes with Phi because it preserves each within-period residue u.
This justifies using the pair-cycle certificate for every checkpoint
of every original-height history, not only band endpoints.

For L>=6 and heights j<=2, use an exact16-packet reduction instead of
descending to height0. Above CT87 every nonidentity gap has a>=L-4:
with b<=1, the largest weight is11 and2^a>R*sqrt(10/99)/4>R/16.
Writing R=16s and i=Q*u+s*z,0<=u<s, the original raw key is exactly
u+sY_(16,Q)(z). Every gap divides by s, the reference omission predicate
is preserved, and Phi_R(u+s*y)=u+sPhi_16(y). Hence the R16 base supplies
every checkpoint, with no independent child input or shifted rank seam.

Now take L>=6,j>=3 and assume the theorem for period h=R/4 at ALL
heights. The rest of the proof is chronological within the larger prefix.

### Reference shape and genuine whole-runner interleavers

Initially q=Q/3 and the uniform entry offsets are(-9,-6,-3,0). The first
5qh pass produces S_A. The top2qh pass produces S_B. From S_B at q=3r,
the next5rh, pending3rh and top2rh follow CT83--84, producing S_C,S_A,S_B
at scale r with their exact anchor shifts. At S_A/S_B the anchor PAIR
differences are multiples of3q; at S_C they are multiples of9q. Main
passes shift all anchors together and do not disturb these congruences.

Every interleaver with higher ternary exponent is respectively3q- or
9q-divisible. The all-distance comparison-sign lemmas for the current
shape make its COMPLETE insertion position map h-equivariant, so it
permutes whole cycles and preserves shape and anchor congruence. This
uses every ng-runner comparison and token destination, not an assumed
matching parent order after deletions. The S_C priority window9..10
contains only the9q-divisible interleavers, as CT42 proves.

Exhausting the remaining current/lower ternary exponents gives just the
two half-rough omissions in S_B and within-cycle identities. In S_A,
the lower-exponent gaps22qh/3 and20qh/3 exceed its displacement range;
in S_B the lower-exponent11qh/3 is similarly inert, and5qh/3 is the NEXT
main rough that opens S_C. The top current-exponent large h-multiple
requests are inert as well. The pair of omissions is handled below.

### Chronological virtual quotient, with the mapped omissions truly inert

The exact CT26 quotient applies in S_A and S_B for interleavers divisible
by3q. In S_C, actual interleaver gaps are9q-divisible; its k is in9Z,
so ALL-distance signs agree with the virtual quotient signs by CT42.
The same finite inversion/destination proof therefore applies there too.
Thus the global virtual inverse D=(P-2h)/3 follows, up to a common
PHYSICAL integer translation, the smaller ACTUAL canonical history
Y_(h,3^(j-1)) with every chronological gap divided by3. All main requests
map to period-h identities; their role in D is a common physical shift.
They do not translate the numeric labels or change the smaller Phi seam.

The only missing smaller operations are the mapped highest-binary rough
requests5rh/2 and11rh/2. Put H=h/4. Their physical gaps are10rH and22rH,
and their weighted priorities are40r^2H^2 and44r^2H^2. At those smaller
checkpoints the reference is S_A at scale3r (after its pending bottom
and before its top). Its range is(9r-1)H. Both gaps therefore have strictly
positive raw margins exceeding2H; the smaller Phi cannot hide an
inversion. By the PERIOD INDUCTION HYPOTHESIS, the smaller ACTUAL passes
are inert. At the highest-height boundary, that prior3r macro has not
begun: the smaller reference is still the original with height3r and
range3(3r-1)H, which satisfies the same upper range bound. The margin
argument holds also at r1. This proves the needed mapped omissions
inert; they are not assumed free merely because the large reference
omits them.

All these smaller checkpoints lie in the induction's safe range: the
smallest mapped prefix priority is10h^2/9=(160/9)H^2>10H^2. In particular
40r^2H^2 and44r^2H^2 are inside it. Thus the smaller theorem is not
invoked below its cutoff. Period strictly decreases; there is no
circular assumption of the larger coarse coupling or lossless theorem.

### The S_B half-rough gate

At g11=11qh/2, the earlier smooth p=9qh/2-order is genuinely held: the
pass is a kept higher-ternary request, or is initially a Q-multiple.
It has the same partner anchor and k_p=k_11-1 in3Z. Its positive
comparison therefore forces k_11>=1 in1+3Z. Only k_11=1 can invert.

Do NOT transfer a zero smaller fee at g11/3 to this gap: g11 is not
3q-divisible. Instead, k_11=1 would imply P(v)-P(u)=9qh/2 and therefore
a smaller ACTUAL same-numeric-period pair u<v at physical separation
3qh/2=6qH. At this smaller checkpoint the reference is S_A at scale q.
Its6qH-separated raw differences are at least(4q-1)H>4H. The smaller
Phi preserves numeric periods, so the induction hypothesis rules out
that same-period actual pair. At the highest-height boundary the smaller
source is still the original of height q, with range2(q-1)H; its6qH
differences are even larger. Hence k_11=1 is impossible: the larger
REFERENCE g11 is inert:11qh/2-order is truly present on this reference
state and is preserved by subsequent complete passes. This is a
source-specific order, not a new universal semigroup generator.

The following g5=5qh/2 has k_5=k_11-3 for the same partner. The newly
held g11-order implies k_5>=1 in1+3Z, so CT86 leaves only the central
same-period quarter2->1 inversions at k5=1. Its2g5-order comes from
the main5qh pass. Its3g5-order follows from the REAL earlier9qh/2-order
and3qh-order, since3g5=9qh/2+3qh. The pending3qh bottom has truly been
executed in this S_B phase. Thus g5 is matching on the reference and
its entire output changes only Phi-equal keys. Omitting it is an
identity after Phi. This proves both omission steps without inventing
a missing reference parent.

### Close the coupling and charge the top column

Every kept complete pass commutes with the monotone numeric map Phi;
every omitted reference pass is Phi-identity by the previous paragraph.
Starting from the same original, chronological induction therefore gives
actual/reference coarse equality throughout CT87. All reference main
top2qh passes are perfect with R/2 inversions between quarters0/1 and2/3.
These named pairs remain strict after Phi, so the actual array has all
R/2 inversions; its original matching priority word gives the reverse
upper bound. Consequently on the SAME weight2 original,

    W_(2h*3^b)=R/2 for b1,...,j-1,
    F_(R,j)(10h^2)>=R(j-1)/2.                    (CT88)

This closes the restricted coarse-coupling period induction and a TOP
COLUMN lower only. It does not restore the old lossless central shuffle,
which CT69 disproves on another column. Recursive transfer through Phi
still retains only part of the lower-column fee, so no quadratic
all-column bound follows from CT88 alone.

The independent safe-prefix audit reconstructs the full reference
initial/S_A/S_B/S_C inverse shape and the applicable anchor congruence
at every checkpoint on30 sources L4,...,8,j1,...,6. It executes1015
actual passes, verifies107504 reference raw-key identities and107504
coarse-key equalities, checks75 omitted-core11 identities and930 named
central pairs at omitted-core5 passes, and verifies75 actual top perfect
passes. These checks calibrate the all-parameter period induction above;
the general result does not come from the finite sample.

## CT47. The relevant redistribution quantity is a signed whole-prefix saving

For weight2 keep the actual original and safe prefix CT87 fixed. Denote
the actual word by A and the word deleting both half-rough classes by F,
as in CT46. The difference

    Delta=W_F(original)-W_A(original)             (CT89)

measures the NET fee saved by all the actual omitted-class work. It can
have either sign. Reverse chronological deletion gives an exact ledger:
at each omitted request g take its ACTUAL entry x, actual output y and
actual fee w_g. Let T_g be its original suffix with only later omitted
requests deleted. Then

    Delta=sum_g [W_(T_g)(x)-W_(T_g)(y)-w_g].      (CT90)

This is the old reverse-deletion identity OB8, specialized here rather
than claimed as a new transport theorem. Reversing the deletion order
keeps every earlier prefix and every chosen x,y on the original actual
history. No independent worst-case entry or unsigned sum is substituted.

A concrete canonical case shows that a seemingly useful small local
coefficient already fails. At j6,R1024, safe cutoff655360, the complete
actual prefix pays10320 moves; the fixed deleted reference pays11584.
Actual omitted-class moves total640, while the net saving is1264.
For the core5 omission at ternary exponent3, binary exponent7, the
actual pass fee is128 but its individual signed saving in CT90 is464:

    464=(29/8)*128 > 3*128.                       (CT91)

Thus the proposed bound `each deletion saves at most3 actual pass moves`
is false even on the specified canonical trajectory. The stored audit
retains the complete actual prefix, each retained suffix, its two fees,
and all signed terms, whose sum is exactly1264. It executes each suffix
from the two ACTUAL related states, not from new optimized inputs.

The counterexample concerns the local coefficient3. It does not refute
a coefficient4 bound on the total saving, a smaller average bound, or
a different paid redistribution inequality. Conversely finite observed
ratios below such bounds do not establish them. No new ordinary finite-
array counterexample is claimed here; this ledger is exact per affine
period on the same explicit raw source.

## CT48. The signed budget needed to recover a quadratic recurrence

The new pipeline gives an explicit reference contribution on CT87.
There are j-1 rough main passes, j-1 top main passes and j-2 completed
pending bottoms. Their respective fees are R/4,R/2,R/4, so the reference
main contribution is EXACTLY

    R(j-5/4).                                    (CT92)

This count retains the last pending bottom rather than treating it as
already executed. Every other retained reference fee is nonnegative.
The quotient mechanism attributes these other fees to a smaller ACTUAL
canonical history; each true quotient move has four reference copies.
Hence a proof that the NET redistribution saving CT89 is bounded by
a strictly smaller linear-in-j term than CT92 would retain a positive
Rj contribution at each compatible quotient level. With explicit
cutoffs, that kind of recurrence could provide the missing Rj^2 total
without proving every lower-column mask perfect.

For example, the candidate estimate

    Delta <= (R/2)(j-1)                           (OPEN)

would leave R(j/2-3/4) from CT92. It has not been proved. A related
candidate `Delta<=4 times the actual omitted-class moves` also needs an
independent upper bound on those actual moves; the observed exact
R(j-1)/8 omitted fee is not presently a theorem and must not be assumed.
Using only the universal matching cap is too weak for that implication.

The key new requirement is a signed, same-history redistribution bound,
with later fee increases available to offset earlier savings. Generic
numeric Kendall distance is already too large by CT19, and repeatedly
discarding half the named inversions leads to geometric density loss.
Neither failure is repaired by replacing one finite observed constant
by another. The particular aggregate budget above, or an alternative
paid bound with positive retained main surplus, remains the next proof
obligation for the weight2 multiscale route.

## CT49. A central reciprocal-span potential has cheap birth but real repricing production

The following investigates a SPECIFIC possible payer for CT89, rather
than postulating another unverified aggregate constant. At a checkpoint
where CT46's actual/reference coarse equality holds, define the relative
numeric permutation rho by ActualPos(u)=ReferencePos(rho(u)). It acts
inside each numeric period's middle half I=[h,3h) and fixes the outside.
Consider the symmetric reciprocal-span discordance potential per period

    H(rho)=sum_(u<v in I, rho(u)>rho(v))
                  1/max(v-u,rho(u)-rho(v)).        (CT93)

This discounts the many long-rank pairs charged by ordinary Kendall
distance. In fact for an adjacent block transposition of two blocks of
length s, its birth cost is EXACTLY

    H_block=1+2 sum_(t=1)^(s-1) t/(2s-t),
    s/2 <= H_block <= s.                          (CT94)

The count at raw separation t is t for t<s, s for t=s, and2s-t for
t>s, and the two spans are t and2s-t. Pairing t with2s-t proves CT94.
Thus CT19's first exception would inject only Theta(R), rather than
Theta(R^2), in this potential. This is a genuine benefit, but the common
pass dynamics below invalidate the naive descent argument.

Use the ACTUAL weight2 history at R16,Q27. Starting from the same
canonical original in both runs, execute

    792,360,396,180,264,120,72,198,90,132,60,36,99,45,88,40,24,66,30,

with reference omissions exactly as in CT46. Immediately before the
next common smooth gap18, the two real displacement windows are

    A=(24,-5,8,18,31,2,12,29,7,16,-12,38,10,19,-3,14),
    F=(27,-5,8,18,31,-1,12,34,7,15,-12,38,11,19,-8,14).

Their relative permutation fixes every label outside[4,12); on that
middle interval its images are

    before: (9,5,7,4,11,8,10,6),
    after:  (8,4,6,5,10,9,11,7).

The gap18 pass pays4 actual moves and8 reference moves, a net saving4.
Ordinary central discordant-pair count decreases13->9. There are NO
new discordant pairs: exactly(4,9),(5,7),(6,11),(8,10) disappear. But
the weighted potential has

    H_before=863/210,
    H_after =181/42=H_before+1/5.                 (CT95)

The local accounting is explicit. The four disappearing pairs release
total OLD weight7/5. The nine surviving pairs change their transported
reference endpoints, increasing their total weight by8/5. Therefore

    H_before-H_after=7/5-8/5=-1/5.               (CT96)

So neither new discordant-pair births nor cross-period escape explains
the failure. It is production from REPRICING SURVIVING discordant pairs.
In particular no inequality of the form positive net move saving <=
K*(H_before-H_after), K>0, can hold on every common pass of this very
canonical history. Both the source and all earlier fees are genuine;
this is not an arbitrary local-state counterexample.

For any candidate time-dependent pair weight, the exact decomposition
is disappearing OLD weights minus newly appearing NEW weights minus
the weight increase of surviving pairs. CT96 shows why the last signed
term cannot be discarded. Freezing a pair's birth weight removes this
production term but leaves tiny weights on pairs whose disappearance
saves a unit move; a separate payment for that gap would still be needed.

The independent central_reciprocal_potential_audit reconstructs both
original histories, checks the two relative permutations and exact
rational sums, and verifies CT94 against explicit pair counts for
s1,...,32. All assertions pass. This rules out the uncorrected CT93
potential as a local payer; it does not refute a signed correction or
the aggregate CT48 bound. A useful next potential must retain and pay
this surviving-pair repricing on the same chronological history.
