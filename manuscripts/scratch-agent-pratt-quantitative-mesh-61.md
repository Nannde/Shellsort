# An explicit descending-Pratt successful-move lower without deep number theory

2026-10-11. Independent quantitative continuation of the frozen dense-record
entropy theorem. No registered file or shared manuscript is changed.
Natural logarithms are denoted ln. This proves a specified-order lower:

    W_(descending Pratt)(A_floor(N/2))
      =Omega(N ln N * ln ln N / ln ln ln N).

It does not prove a log-squared lower, an arbitrary-order Pratt lower,
or a universal super-N-log-N lower for all gap words.

## 1. A finite rotation net with a controlled nonnegative index

Put alpha=ln3/ln2. For every integer K>=1, pigeonhole the K+1 points
{j*alpha mod 1:0<=j<=K} into K equal intervals. Their difference gives
an integer 1<=k<=K and nearest integer m such that

    0<epsilon=|k*alpha-m|<=1/K.

Irrationality makes epsilon positive. Since m is nearest,
2^m<=sqrt(2)*3^k<2*3^k. The unequal integers 3^k and 2^m have absolute
difference at least one. Integrating 1/x between them yields

    epsilon*ln2=|ln(3^k)-ln(2^m)|
       >=|3^k-2^m|/max(3^k,2^m)>=1/(2*3^k),

so

    epsilon>=1/(2 ln2 *3^k).                    (QP1)

Let J=floor(1/epsilon). The indices b=j*k, 0<=j<=J, are all
nonnegative. Their fractional parts progress around the circle by
+epsilon or -epsilon. The points 0,epsilon,...,J*epsilon have gaps
epsilon except for their final remaining circular gap 1-J*epsilon,
which is smaller than epsilon. Reflection gives the negative case.
Thus the maximum circular gap is at most epsilon. All indices satisfy

    b<=B:=k*floor(1/epsilon)
      <=2 ln2 *K*3^K.                           (QP2)

There is no unjustified O(K) net bound: the exponential factor 3^K
is exactly the elementary price of the integer separation estimate.

## 2. A quantitative multiplicative mesh bound for Pratt gaps

Let G={2^a3^b:a,b nonnegative integers}. For a real threshold T put

    t=log_2 T,
    K=floor((ln t)/(2 ln3)).

Assume t>=729, so K>=3. Then 3^K<=sqrt(t), and QP2 gives

    alpha*B<=2 ln3 *K*3^K<=sqrt(t)*ln t<=t.

The last inequality holds for t>=16; it follows, for example, from
sqrt(t)-ln t increasing for t>=4 and positive at t=16.

For every R>=T, write u=log_2 R>=t. Select a point b*alpha mod 1
from the finite net immediately below u mod 1 in circular order.
Its backward circular distance is at most epsilon<=1/K. Because
u>=alpha*B>=b*alpha, the integer a=floor(u-b*alpha) is nonnegative.
Consequently

    u-1/K<=a+b*alpha<=u,
    R/2^(1/K)<=2^a3^b<=R.                       (QP3)

If p>q are consecutive Pratt gaps with q>=T, take R just below p,
apply QP3, and let R increase to p. The produced gap is at most q,
so p/q<=2^(1/K). Therefore the exact infinite tail mesh satisfies

    delta(T)<=2^(1/K)-1<=1/K.                   (QP4)

The last inequality follows from convexity of 2^x on [0,1], which
places 2^x below the chord 1+x. Thus

    delta(T)=O(1/ln ln T).

This proof uses only pigeonhole, integer separation, and logarithms.
It gives no claimed optimal mesh rate.

## 3. Quantify the actual entropy payment

Recall the already-proved dense-record coefficient

    c(T)=2(1+delta(T))*[
          2delta(T)ln(1/delta(T))+2delta(T)
          +(1+ln(2T))/T].

It upper-bounds potential drop per actual successful move in every
record pass q>=T of the SAME closed atom source. With K>=3 and
QP4, x ln(1/x) is increasing on [0,1/K], so

    delta(T)ln(1/delta(T))<=(ln K)/K.

Also (1+ln(2T))/T<=1/K at the stated threshold. Indeed T=2^t,
1+(t+1)ln2<=t for t>=729, 2^t>=t^2, and K<=t. Hence

    c(T)<=2(1+1/K)*(2ln K+3)/K
         <=14 ln K/K.                           (QP5)

The coefficient tends to zero at the explicit rate
O(ln ln ln T/ln ln T). All active-atom payments here are actual
whole-pass entropy payments from the exact fragmentation, not a
statistical claim about a prefix image distribution.

## 4. Choose a growing cutoff in one actual trajectory

Take H=floor(N/2), the original A_H source, and the actual descending
Pratt word G intersect [1,N). Let T=ceil(sqrt(H)) and let P_T be the
smallest Pratt gap at least T. Powers of two belong to G, so P_T<=2T.
For H sufficiently large, P_T<=H. The actual record prefix through
P_T has every record at least T and leaves all atom half-sizes<P_T.
Its initial potential is 2H ln(2H), and its final potential is at most
2H ln(2P_T). Therefore the already-proved prefix payment gives

    W_prefix>=2H ln(H/P_T)/c(T).

For H>=256, P_T<=2ceil(sqrt(H))<=4sqrt(H), so
ln(H/P_T)>=0.25ln H. Combining with QP5 proves the explicit bound

    W_Q(A_H)>=H ln H *K/(28 ln K),
    K=floor(ln(log_2(ceil(sqrt(H))))/(2 ln3)),    (QP6)

whenever log_2(ceil(sqrt(H)))>=729. This numerical threshold is
conservative and enormous; it serves the proof, not a practical
finite-size estimate.

As H grows, K=Theta(ln ln H) and ln K=Theta(ln ln ln H), yielding

    W_Q(A_H)=Omega(H ln H *ln ln H/ln ln ln H)
            =Omega(N ln N *ln ln N/ln ln ln N).  (QP7)

The final low-gap suffix is not assigned a hypothetical payment: QP6
already counts an actual executed prefix. The word's remaining passes
only add successful moves. Nonrecord insertions remain permissible
when they preserve the descending Pratt record profile, because they
are proved inert on this fixed source.

## 5. Scope and audit

This is a quantitative lower for descending Pratt records, including
compatible nonrecord insertions. The atom source still has a dyadic
O(N log N) schedule, whose record ratios remain near two. Arbitrary
reordering of Pratt gaps can change the record mesh, so QP7 cannot be
transferred to such reorderings without another argument. Nor does
this bound validate unrelated claimed average-case theorems.

The verifier uses high-precision logarithms to check the pigeonhole
choices, integer-separation bound and rotation-net geometry for bounded
K. It checks the threshold algebra on huge but manageable symbolic
integer sizes and verifies the coefficient domination. It does not
compute enormous insertion trajectories, fit a growth rate, or treat
these finite checks as the asymptotic proof.
