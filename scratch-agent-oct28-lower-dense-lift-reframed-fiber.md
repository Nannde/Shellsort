# Denominator-cleared inverse fibers for the actual consecutive dense lift

2026-10-28. Local lemma and fresh audit supporting root's DC construction.
The executed word is exactly DL1: its current actual unit is c, its gaps
are H and g_j=H+(c B^j mod H), and its physical anchor ratio is R. Its
old/current unit lift is Lambda=rho-sum_(a=1)^K B^a. The reference frame
below defines an original hard input; it changes no executed gap.

## DF1. Parameters and the recent-old signed-digit certificate

Fix an EVEN positive integer A for the entire original-N word. The
P87 specialization below takes the absolute constant A=200. Set

    D=(B-1)^A,
    Z=(B-1)Lambda=-B^(K+1)+(rho+1)B-rho,
    C_A=(A+1) binom(A+2,2) (4A+1).

Assume 0<rho<B, B is dyadic, and H is dyadic. For 1<=k<=A,

    D Lambda^k=(B-1)^(A-k) Z^k.                 (DF1)

Expand the binomial and trinomial WITHOUT collecting or cancelling
terms. There are at most (A+1)binom(A+2,2) raw signed monomials in B.
Each coefficient has absolute value at most 2^A 3^A B^A, because
rho+1<=B. Since 6^A B^A<=B^(4A) for B>=2, each coefficient has at most
4A+1 ordinary base-B digits. Thus DF1 is a sum of at most C_A signed
digit terms +/-b B^ell, 1<=b<B. This is a representation certificate,
not an assertion about the canonical digit expansion. Its bound does
not depend on K, despite the huge exponents in Z.

For A=200, C_A=3268481301. Multiplication by B^j and reduction modulo
the possibly partial-top dyadic H preserve the same term bound: terms
above the top vanish, and a coefficient at the partial top is reduced
to one smaller digit, still below B. Signs may be retained separately.

## DF2. The exact physical inverse in the reference frame

Choose any dyadic M>=4 dividing B. Let c_ref=c D^(-1) modulo H, and
u(i)=c_ref^(-1)i modulo H. Select any set J of FULL digit places
d_j=B^j with B d_j<=H. Write

    p(0)=0, p(M-1)=M-1,
    p(z)=M-1-z for 1<=z<=M-2,
    delta(z)=p(z)-z,
    z_j(i)=floor(u(i)/d_j) mod M.

The actual current gap has leading reference quotient

    (c_ref^(-1) g_j/d_j) mod M =D mod M=1.      (DF2)

Indeed H/d_j is divisible by B, and D=(B-1)^A is 1 modulo M since A
is even. Therefore z_j increases by one on every step of the actual
physical g_j-runner. Define its true M-block inverse

    pi_j(i)=i+g_j delta(z_j(i)).

It permutes each consecutive M-key block of that runner. It is an
integer-line bijection of affine period H and has zero mean shift.
Its physical row fee is H Inv(p)/M per H-period. Here

    Inv(p)=(M-2)(M-3)/2 >=M^2/16.

The pi_j need NOT commute. Compose them by APPLYING HIGHER j FIRST.
A higher physical gap is divisible by B^j and fixes every lower digit
phase. Consequently every later lower map reads its ORIGINAL phase,
and the ordered composition is exactly

    Pi(i)=i+tau(u(i)),
    tau(u)=sum_(j in J) g_j delta(floor(u/d_j) mod M). (DF3)

This triangular identity does not require the higher digits to remain
fixed under a lower map.

Let Y be any distinct affine-periodic endpoint holding the current
table. Then X=Y composed with Pi is sent EXACTLY to Y by the same real
descending current row. Reconstruct backwards, undoing lower maps
first: every already undone lower pi commutes with each higher gap
translation, so it preserves the next gap order. Its M-block inverse
has exactly Inv(p) actual runner inversions, with none crossing blocks.
All unselected offsets and the H-anchor are inert. Thus

    W_row_per_H=H |J| Inv(p)/M >=H |J| M/16.    (DF4)

This is RF6's ordered physical inverse theorem specialized to (DF2).
In particular it applies to EVERY rank-separated repetition of ANY
ordinary H-permutation y. Such a Y holds every physical gap >=H, and
|X(i)-i|<=H(1+2mM), where m=ceil(log_B H).

## DF3. Uniformly holding EVERY actual old depth

Each full-digit summand in (DF3) vanishes when its full base-B digit
is 0 or B-1. Adding or subtracting one signed digit term b B^ell
changes at most its current summand and one final carry/borrow stopping
summand. All intervening full resets have displacement zero at BOTH
endpoints. Each changed summand has variation <4HM, hence

    |tau(u+/-b B^ell)-tau(u)|<=8HM.             (DF5)

An actual old depth-k gap G=R^k H+(c_old B^j mod R^k H) translates
the reference coordinate by D Lambda^k B^j modulo H. Combining DF1
and DF5 gives, simultaneously for all phases and all actual places,

    |tau(u+D Lambda^k B^j)-tau(u)|<=8HM C_A,
                         1<=k<=A.             (DF6)

Choose M as the largest power of two <=R/(64 C_A). When this is >=4
and M divides B, DF6 is <=RH/8<=G/8. Thus

    Pi(i+G)-Pi(i)>=7G/8>=H.

For k>A use the WHOLE displacement range, without any sparse expansion:

    |tau(u')-tau(u)|<=4HmM.                    (DF7)

If R^A>=8m, then R^(A+1)>=8mR>=8mM, so DF7 is <=G/2. Hence again
Pi(i+G)-Pi(i)>=G/2>=H. Old anchors have zero reference shift directly;
offset places >=H also have zero shift. These arguments cover every
older depth, rather than only the immediate parent.

For a rank-separated arbitrary Y, distance >=H implies its strict
numeric order. Therefore X holds EVERY actual old gap, uniformly in y.
The entire actual older prefix is inert on this SAME source. The source
is an integer bijection, so truncating and ranking it ONCE preserves
all those strict old orders on the finite ordinary input.

For P87's R=h0^(1/100+o(1)), m<=h0 and A=200,
R^A=h0^(2+o(1)) eventually exceeds 8m. Also M=Theta(R), M>=4, and
M divides B eventually. This proves the local uniform endpoint fiber
needed by [root DC](scratch-root-oct28-dense-lift-reframed-whole-word-lower.md).
Its existing finite guard and same-original-N recursion then supply
Omega(N R h0^2/(log h0)^2) for this specific dense-lift P87 word.
This is a candidate lower, not unrestricted Shellsort optimality.

The identities and bounds DF1--DF7 hold pointwise if A depends on the
ORIGINAL N but is kept fixed throughout that word and all its children.
Only the displayed P87 specialization uses A absolute. If the physical
ratios vary but are all at least2, let R_s be the nearest old/current
ratio and choose M_s<=R_s/(64 C_A). Recent depths still have G>=R_s H.
For k>A, G>=R_s 2^A H. Thus 2^A>=8m is a sufficient deep-depth guard,
since M_s<=R_s. For example A=2 ceil(log2 h0) gives this eventually
when m<=h0. This observation assumes the SAME Lambda at all depths;
no varying-Lambda sparse-product claim is made.

## DF4. Audit scope

The fresh sibling Python/JSON audit independently checks the exact
ordered composition, actual physical row execution and fees, all prior
orders and old-reference translation identities in literal periods, and one
finite ordinary complete dense word. The finite source is ranked only
once. Its protected endpoint blocks and subsequent isolated-child
trajectories are compared after every actual future pass.

Small materialized examples are mechanism checks outside the enormous
R/(64 C_A)>=4 production guard. Their required old orders are checked
exactly. Root's separate DC symbolic audit checks production A200 and
huge-K signed-polynomial identities without claiming to materialize
those arrays; it also checks the global calendar. That independent
root check is not repeated or counted as a sibling result here.
The uniform proof is DF1--DF7; finite checks do not replace its bounds.

Completed sibling audit, exit zero:109568 exact all-old gap/phase
separations and55 reference translation identities;3072 exact ordered
composition values and arbitrary endpoint values;7 actual periodic
row passes with1536 moves. One A2 example explicitly has noncommuting
inverse maps; the A200 example also executes its true reference row.

The finite SAME original has N262144,H1024,B32,R4,rho31,K3,c3,A200,M4.
It is ranked ONCE, then executes its actual dense word from a vacuous
top. All18 older-prefix passes are inert. Its exact raw envelope3164
gives Gamma46344 and164 retained complete blocks. All167936 raw and
ordinary endpoint values are exact, and prefix/suffix extrema verify
global rank separation around every retained block. All11 real future
passes match the SAME isolated child after every pass, for1847296 value
checks. Protected moves total1559476=164*9509. The whole32-pass word
finishes sorted after2565044 moves,9060742 comparisons,6496839 scans;
the selected current row itself pays130467 actual moves. These are
finite mechanism counts, not claimed production-parameter rates.

## DF5. A costly endpoint-fixed permutation with smooth displacement

This observation distinguishes a large inversion fee from a large
one-digit displacement jump. Choose a dyadic M whose binary exponent
is odd; then M=3L+2 for an integer L. The largest such dyadic below a
given bound loses at most a factor4. Define p by listing its values in
the following order:

    0,3,...,3L;
    3L-1,3L-4,...,2;
    1,4,...,3L+1.                              (DF8)

These are exactly the three residue classes modulo3, so p is a true
permutation. It fixes0 and M-1. Its displacement delta(z)=p(z)-z starts
and ends at0. Along the first/last blocks its successive differences
are+2, along the middle block they are-4, and the two connecting
differences are-2. The periodic wrap difference is0. Consequently

    |delta(z+1)-delta(z)|<=4 for every z modM. (DF9)

The inversion count is EXACTLY

    Inv(p)=L(2L+1)=Theta(M^2).                 (DF10)

Indeed the first block's inversions against each later block total
L(L+1)/2; the middle block has L(L-1)/2 internal inversions and
L(L+1)/2 inversions against the last block. Summing gives DF10.
Thus neither sign of a unit digit step need incur an M-sized drop.

For the irregular lift Lambda=rho-sum_(s in S)B^s, DF9 bounds one
actual signed chunk's field change by O(H(b+1)) for coefficient b:
the current digit changes by b, and at most one final stopping digit
changes by1; full carry resets have zero displacement. When
rho=Theta(K) and |S|=K, summing gives a first-old commutator O(HK),
independent of M. If M divides rho+1, the low rho-step can alternatively
be reduced moduloM to-1. This is useful local flexibility, but it
does not prove compatibility with deeper old orders.

## DF6. A depth-two limitation on EVERY independent per-digit inverse

The following exact obstruction includes arbitrary per-digit choices
p_j, including DF8 and arbitrary active-digit thinning. It concerns
the ACTUAL CURRENT frame c, not every possible reference multiplier
and not correlated lower-phase-dependent inverse fields.

Let K>=2 and put

    J=4K^2+1, s_a=J a+a^2 (1<=a<=K),
    S={s_a}, U=2 maxS,
    T={s_a+s_b:1<=a<b<=K}, |T|=K(K-1)/2.      (DF11)

All unordered pair sums, including diagonal sums, are distinct, and
S is disjoint from S+S. For equality of pair sums, the J-part first
forces equality of a+b, since the difference of the square parts has
magnitude below J. Equality of squares then forces equality of ab,
hence of the unordered pair. For equality s_a+s_b=s_c, the same
argument forces c=a+b and then 2ab=0, impossible.

This support is compatible with the actual positive-far architecture,
not merely a formal polynomial. Choose K=floor(rho/8) and assume
rho>=2R+2K. The true DL2 physical parent identity uses the K completed
higher offsets at places j+s, s in S, and has nonnegative anchor
coefficient; places above the period are repeated held anchors.
The complete row also supplies the usual place j+1 parent for Bg,
whether or not1 lies in S. The binary valuation stock still uses only
Lambda==rho modulo B. Under P87 all these guards hold eventually,
since rho/R tends to infinity. Here maxS=O(K^3)=h0^(3/20+o(1)),
whereas m=Theta(h0/logh0), so m>2U and all required support positions
fit inside the actual interior rows eventually. Also B>>rho^2+2rho+M
when M<=rho+1. These are premise checks for the obstruction, not an
arbitrary-input fee upper or a new resource ledger.

Take m full current digits (a possible extra partial top is ignored),
m>2U, any dyadic M>=4 dividing B, and

    B>rho^2+2rho+M.

For each full digit j choose ANY permutation p_j of0,...,M-1 fixing
0 and M-1. Identity choices represent inactive digits. Put

    delta_j(z)=p_j(z)-z,
    tau(u)=sum_(j=0)^(m-1) g_j delta_j(u_j modM),
    f_j=Inv(p_j)/M,
    C_j(2)=max_z[delta_j(z)-delta_j(z+2 modM)].

These are valid commuting physical inverse maps in the current frame;
their exact row fee per H-period is H sum_j f_j. Suppose this inverse
is full-prefix compatible for EVERY rank-separated child endpoint.
In particular it must hold every actual depth-two old gap when the
child endpoint is the IDENTITY, Y(i)=i.

The exact polynomial is

    Lambda^2=rho^2-2rho sum_(s in S) B^s
                     +sum_(s in S)B^(2s)+2 sum_(t in T)B^t. (DF12)

For every old offset start a=0,...,m-U-1, the actual old gap G_a lies
in[R^2H,2R^2H), and translates the current coordinate by Lambda^2 B^a.
The coefficient supports in DF12 are disjoint. Construct a current
phase u digit by digit, without any borrow or carry, as follows. At a
positive coefficient b choose u_digit=z in0,...,M-1, maximizing
delta(z)-delta(z+b modM). At a negative coefficient-b choose
u_digit=b+z, maximizing delta(z+b modM)-delta(z). Both maxima are
nonnegative, because a difference has zero mean on the M-cycle.
The guard on B makes the old and new FULL digit values valid. Every
coefficient lies inside the m full digits, so nothing wraps at H.

Thus all other coefficients can be made to contribute NONNEGATIVE
displacement drops, and every off-diagonal pair position contributes
exactly g_(a+t) C_(a+t)(2). Holding the actual old order for Y=identity
therefore NECESSARILY implies

    sum_(t in T) C_(a+t)(2)<2R^2,
                       0<=a<m-U.             (DF13)

This uses an actual physical old price, not a support-count surrogate.
It is a necessary constraint, not an upper bound on an arbitrary
Shellsort input's row work.

Every digit j in[U,m-U) appears in DF13 once for EACH t in T: use
a=j-t, which always lies in[0,m-U). Sum DF13 over all starts to get

    sum_(U<=j<m-U) C_j(2)<=2mR^2/|T|.         (DF14)

For completeness, f_j<= (M/2) C_j(2). Translation by2 has one even
and one odd cycle, each of length M/2. Their zero anchors are delta(0)
and delta(M-1). Walking either way around the directed cycle gives
|delta(z)|<=(M/2)C_j(2). Hence the footrule sum F_j=sum|p_j(z)-z| is
at most M^2 C_j(2)/2, and Inv(p_j)<=F_j. One elementary proof of the
last classical inequality sorts the leftmost misplaced value a>i by
swapping it with value i at position b>i. The inversion drop is1+2r,
where r<=min(a-i-1,b-i-1); the footrule drop is2min(a-i,b-i). Thus
each inversion drop is at most its footrule drop. Telescope to identity.

There are at most2U remaining boundary digits, each with
f_j<=(M-1)/2. Combining with DF14 gives the explicit necessary fee bound

    W_row_per_H/H=sum_j f_j
       <= M mR^2/|T|+U M
        = 2M mR^2/[K(K-1)]+U M.              (DF15)

For P87 K=Theta(rho)=h0^(1/20+o(1)), R=h0^(1/100+o(1)),
m=Theta(h0/logh0), and M<=rho+1=O(K), DF15 is

    O(mR^2/K+K^4)=o(m).                       (DF16)

So in this explicit irregular positive-far-polynomial family, no such
current-frame independent per-digit inverse, even with arbitrary
per-digit permutations and thinning, can have the uniform full-prefix
fiber's fee as large as Hm under this natural M restriction. This is
stronger than refuting one reversal, but it does not rule out M of
orderB, another reference frame, correlated fields, or another source.

For M of orderB the bound in DF15 can exceed Hm, so it supplies NO
target obstruction. A naive higher-depth no-carry extension cannot fix
that: B>>rho^d and B(R/K)^d=o1 are incompatible when K=Theta(rho)
and R grows. For d>=3, translation by d! also has more residue cycles;
the endpoint anchors no longer control all cycles without an additive
constant. These limitations are kept explicit rather than treating a
failed sparse-frame argument as a cheap-schedule theorem.

The sibling audit now additionally checks DF8--DF16's local mechanism:
3 exact smooth permutations at M8,32,128 and168 cyclic displacement
edges;822 endpoint-fixed permutation footrule/parity inequalities;
12 exact Sidon physical-depth-two phases, including2 strict old-order
violations using smooth p and10 arbitrary per-digit permutation cases;
103 independent signed-coefficient phase choices,61 pair-uniqueness
checks, and247 exact interior/window incidences with boundary count2U.
The huge Sidon periods are exact two-site integer calculations only;
their arrays are NOT materialized. The original finite dense-word
audit is still present and passes unchanged. Every check exits zero.

The local Sidon phase examples deliberately use m=U+1: that is enough
to exercise the exact coefficient phase lift and physical inequality
DF12--DF13, and does NOT satisfy the global summation premise m>2U.
DF14's incidence summation is checked separately at m=3U+7, including
all interior incidences and the exact2U boundary count. Neither set of
finite checks is presented as a full production-parameter test of
DF16; its P87 premises and conclusion follow from the proof above.

## DF7. Correlated triangular fibers: exact fee, energy, and necessary old-profile inequalities

This section enlarges DF6's current-frame inverse class. At digit j,
allow p_j(ell,z) to be ANY permutation of0,...,M-1 for EACH full lower
phase ell=u mod d_j. It may depend arbitrarily on those lower digits,
while its current-digit dependence is repeated moduloM. Identity
profiles are allowed. Put

    delta_j(ell,z)=p_j(ell,z)-z,
    pi_j(i)=i+g_j delta_j(u(i) mod d_j,
                         floor(u(i)/d_j) modM).

These are still true physical runner-block inverses: a g_j step fixes
the full lower phase and advances z by1. Applying higher maps first
gives the exact displacement

    Pi(i)=i+tau(u(i)),
    tau(u)=sum_j g_j delta_j(u mod d_j,floor(u/d_j) modM). (DF17)

Higher maps fix every lower phase before its inverse is applied.
Conversely, every lower inverse commutes with each higher gap
translation, so the backward exact-row argument is unchanged. Thus
for EVERY current-table-held endpoint Y, X=Y composed with Pi reaches
Y under the true current row. Its exact row fee per H-period is

    W_row_per_H/H=f
       =sum_j E_(uniform full lower phase ell) Inv(p_j(ell,.))/M.
                                                    (DF18)

No independent phase choice is available across j, which is why DF6's
Sidon maximum-drop construction does not automatically extend here.

There is nevertheless an exact energy interface. For a permutation p,

    (1/2)sum_z(p(z)-z)^2
       =sum_(a<b,p(a)>p(b)) [p(a)-p(b)]
       >=Inv(p).                                  (DF19)

The equality follows by sorting with adjacent inversion swaps: each
swap removes exactly its value difference from both sides. This is a
classical weighted-inversion identity, not a new inequality. Also,
each delta_j has mean zero conditionally on its lower full phase.
Under uniform u moduloH, the summands of DF17 are therefore martingale
differences in ascending full digits. Classical conditional
orthogonality gives

    E tau=0,
    E tau^2=sum_j g_j^2 E delta_j^2,
    f<= (1/2)sum_j E delta_j^2
      <=E tau^2/(2H^2).                           (DF20)

In particular, if the WHOLE displacement tau has range at most D, its
zero mean implies E tau^2<=D^2/4 and

    f<=D^2/(8H^2).                                (DF21)

For example a correlated/stopped field that preserves all old orders
solely by keeping its entire displacement range O(RH) can pay only
O(R^2) per key at that row. When m/R tends to infinity, this is o(mR)
and cannot restore GI's desired row fee. This is an actual limitation
on that proposed source strategy. It does not rule out correlated
sources whose total displacement is large but varies slowly along
the genuine old translations. The energy is that of the inverse Pi,
not the raw height of an arbitrary child endpoint. The local
contribution here is the exact physical fiber/fee interface to those
classical identities; it is not a new DEC stock or fee upper for
arbitrary Shellsort inputs.

One can additionally project actual old orders onto EACH correlated
profile. It is enough to choose the admissible child endpoint Y(i)=i.
Suppose X=Pi holds a genuine depth-k old gap at the SAME place d_a:

    G=R^kH+(c_old d_a mod R^kH),
    c_old==c Lambda^k moduloH.

In the current coordinate, T_G u=u+Lambda^k d_a moduloH. For each j
define the paired displacement drop

    D_j(u)=g_j[delta_j(u lower phase,u_j modM)
                     -delta_j(T_Gu lower phase,(T_Gu)_j modM)].

Addition is triangular and preserves conditional uniformity of the
current digit, even through carries. Thus the D_j are also martingale
differences in ascending full digits. The held old order says
sum_j D_j<G pointwise. Taking conditional expectations implies EVERY
conditional prefix sum is <G. In particular D_j=0 for j<a, so
conditioning through digit a gives D_a<G. At this same-place digit
the lower phase is unchanged and its low-M shift is rho^k, because
Lambda==rho moduloB and M dividesB. Therefore NECESSARILY, for every
lower phase ell and every z,

    delta_a(ell,z)-delta_a(ell,z+rho^k modM)<G/g_a<2R^k.
                                                    (DF22)

The exact G/g_a can be used instead of the displayed physical upper
bound. This applies simultaneously to every available old depth k,
irrespective of the irregular far support. DF22 is a necessary
profile constraint, not sufficient full-prefix compatibility: old
offsets at other places couple the profiles through their lower
phases. Likewise a large inversion count satisfying DF22 by itself
does not prove an actual source or any whole-word lower.

The O(R^2) bounded-range ceiling is attainable, up to absolute
constants, by a genuinely correlated source. Assume R>=16, use M=4,
and let m be the number of selected full digits. Set

    L=(R-2)H/2, b=L-2H.

Read the full digits in ascending order, maintaining the partial
physical displacement S. At digit j, choose p_j to swap1 and2 if
the process has not previously exited[-b,b], and choose identity
otherwise. This decision is a deterministic function of the FULL
lower phase, so it is an admissible correlated physical inverse.
Under uniform digits, an active increment is +g_j,-g_j,0 with
probabilities1/4,1/4,1/2. Its conditional mean is zero. Stop forever
after the first exit; since g_j<2H, the final displacement satisfies

    |tau|<=L, range(tau)<=2L=(R-2)H.

Consequently EVERY genuine old gap G>=RH satisfies
Pi(i+G)-Pi(i)>=G-2L>=2H. This holds for every old depth and for
ANY irregular lift: no digit-support or sparse-reference assumption
is used. Thus Y composed with Pi is a uniform arbitrary-child-endpoint
fiber, with the actual row and all original older orders unchanged.

Let T be the first exit time. Conditional variance and orthogonality
give

    E tau^2=sum_j g_j^2 P(T>j)/2,
    E min(T,m)<=2L^2/H^2.

Here j indexes the number of already read digits. Therefore
P(T>m)<=2L^2/(mH^2). If m>=(R-2)^2=4L^2/H^2, the process has
stopped with probability at least1/2. Since b=(R-6)H/2>=RH/4,

    E tau^2>=b^2/2>=R^2H^2/32.

The exact fee f=sum_j P(T>j)/4, and g_j<2H gives
E tau^2<=8H^2 f. Hence

    R^2/256<=f<= (R-2)^2/8=O(R^2).             (DF23)

This proves a genuine Theta(R^2) uniform full-prefix fiber, sharp in
order within the bounded-range strategy. Under P87, m/R tends to
infinity, so it is still too small to supply GI's mR row fee. Its
finite export uses the same ordinary once-ranked restriction and
protected-block argument as GI, with the stronger envelope
|X(i)-i|<=H+L=O(RH). No claim that this weaker lower pays or refutes
the proposed whole-word target is made.

Root's review gives a useful all-m strengthening without the displayed
rate premise. If P(T<=m)>=1/2, the same stopped-event variance argument
gives f>=R^2/256. Otherwise P(T>m)>1/2, so EVERY digit is active with
probability greater than1/2 and f>=m/8. Conversely f<=m/4 directly,
as well as the bounded-range upper in DF23. Therefore for EVERY m,

    min(m/8,R^2/256)<=f
       <=min(m/4,(R-2)^2/8).                     (DF24)

The same explicit source is thus a uniform full-prefix arbitrary-child
fiber with fee Theta(min(m,R^2)). This changes neither the P87 scope
nor the bounded-range obstruction to fee mR. The proof uses the same
stopping events; no additional finite experiment is required.

The exact row/energy audit has576 correlated ordered-map and arbitrary
endpoint values,2 energy identities and2 range-fee checks,7 actual
periodic passes with156 moves,10176 genuine old-gap/phase orders and
984 same-place profile inequalities. The small examples demonstrate
the local mechanism, not the m>=Theta(R^2) production regime. A
separate materialized stopped-field case below checks the actual
lower-phase stopping rule; the all-parameter rate is the proof above.

That stopped case uses H4096,B4,M4,c3,R16 and6 full digits. It checks
24576 conditional digit phases, including genuinely stopped profiles,
the exact ordered physical map and its zero-mean/energy identity, and
7 real periodic passes reaching all4096 arbitrary endpoint values
with6142 actual shifts. Its displacement range is49144, below
(R-2)H=57344, so every old gap >=RH has separation at least2H.
It deliberately has m6<(R-2)^2=196: the asymptotic rate condition is
proved above, not claimed executed in this small example. The expanded
sibling audit completes with exit zero, and previous audits still pass.
