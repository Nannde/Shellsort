# Exact endpoint displacement certificates for a matching band

2026-10-28. A history-independent EVALUATION of a lower certificate for
two endpoints of the SAME actual band. The endpoints themselves still
depend on the true CT history. This does not prove their required
uniform anti-concentration, nor the main Shellsort optimum.

## ED1. Recover each token's full integer travel from the endpoints

Let the affine band entry and exit be U(i)=i+u_i and V(i)=i+v_i, with
common period R, each an integer bijection. Define j(i) to be the unique
residue0<=j<R such that

    j+v_j congruent i+u_i modR.

The physical exit position of the token initially at i is exactly

    p(i)=j(i)+[i+u_i-j(i)-v_(j(i))],
    Delta_i=p(i)-i=u_i-v_(j(i)).                     (ED1)

The bracket is an integer multiple of R. Thus V(p(i))=U(i), and affine
bijectivity proves uniqueness on the WHOLE integer line. No arbitrary
choice of wrap or nearest residue is permitted. For zero-charge endpoints
sum_i Delta_i=0, since j(i) is a permutation of the residue set.

This recovers the same integer sum of signed actual gap movements as
token tracking. It does not recover the full ordered record; several
different records can have the same signed sum.

## ED2. Minimum signed-subset cost is a valid per-token lower

Let g1,...,gL be the ordered actual band gaps and define

    ell(d)=min{number of nonzero e_j:
                 d=sum_j e_j*g_j, e_j in{-1,0,1}},  (ED2)

with infinity if no such representation exists. Each coordinate is an
actual PASS and may be used at most once. If physical gaps repeat they
still occupy separate coordinates; replacing this by unrestricted coin
change would describe a different relaxation.

The matching property guarantees that every actual token motion is a
legal vector in ED2. As each successful swap moves two tokens, the exact
endpoint certificate is

    b >= (1/2)sum_(i=0)^(R-1) ell(Delta_i).          (ED3)

No compatibility is required between the independently minimized token
representations: dropping that compatibility only makes a lower bound
weaker. ED3 is not an algorithm that realizes all those routes together.
It may be strict, and is not asserted to characterize the minimum cost
of a legal complete insertion band with those endpoints.

For a fixed finite band, ED2 is computed EXACTLY by
dp0(0)=0, infinity elsewhere, and

    dp_j(d)=min{dp_(j-1)(d),
                1+dp_(j-1)(d-g_j),1+dp_(j-1)(d+g_j)}.

All values lie on[-sum g,sum g]. This is a pseudo-polynomial finite
certificate algorithm; no polynomial-in-logR complexity is claimed.

## ED3. A sufficient endpoint anti-concentration inequality

Define Z(d)=#{i:Delta_i=d} and C_end=sum_d Z(d)^2. There is also the
direct correlation description

    Z(d)=#{0<=i<R: u_i-v_((i+d)modR)=d}.             (ED4)

The number of integer sums representable by signed vectors of weight<=t
is at most V_L(t)=sum_(j<=t)binom(L,j)2^j. Therefore Cauchy gives

    b >= (t+1)/2 * max{0,R-sqrt(V_L(t)*C_end)}.       (ED5)

This is also a consequence of ED3, by separating tokens of price<=t.
It uses no detailed record group beyond the actual endpoints.

For the real CT layers, a sufficient UNPROVED statement is

    C_end(m,k)<=R²2^(-m/2), ceil(m/2)<=k<=m,
       for all sufficiently large m.               (ED6)

The existing signed-volume estimate with t=floor(m/128), L<=6m makes
ED6 imply E_(m,m)>=Rm²/1024, just as PS4 does. This condition is MORE
DEMANDING than PS4, not a relaxation: full-record equality implies
equal net travel, so C_trace<=C_end. It exchanges a stronger required
bound for a quantity expressible directly by two state vectors in ED4.

The weaker first moments and raw energies in LE/DC do not establish
ED6. Nor do zero mean, bijection or retained sortedness alone. Actual
late-state information remains essential, as the cold-band theorem shows.

## ED4. Counterexample to copying the maximum-record-fiber claim

At the actual m=k10 band, complete token records are all distinct, but
some net travel occurs4 times; C_trace=1024 and C_end=1384. Already
m=k3 has a net-travel fiber of size3. Thus the candidate eventual bound
'maximum fiber at most2' for full records cannot be copied to endpoints.
No contradiction with their common sufficient second-moment threshold
is implied. The finite run tests that threshold separately.

## ED5. Executed certificates and their limit

The independent verifier solves five small digit-price problems by BOTH
the exact recurrence and complete signed-vector enumeration, including
a repeated gap. It then computes77 true band histories with2<=m<=12,
1<=k<=m. All90112 incoming token travels recovered by ED1 are compared
with separate chronological token tracking. Their individual prices are
checked against the actual participation counts. All endpoint states
agree with CT and all tests pass.

At m=k12 the actual band fee is23497, while sum_i ell(Delta_i)=15481.
Thus ED3 certifies at least7741 integer moves on that band. The endpoint
collision count is4928 (compared with4272 for complete records). The
finite endpoint second-moment threshold has no failures in this range.
These are finite lower certificates, not an asymptotic extrapolation.

The JSON stores endpoint multiplicities, minimum-price histograms and
actual fees for every case. No ordinary finite array is run here; RF's
separate proof transfers a periodic UNIFORM bound if one is established.
The outstanding claim is still a structural bound such as ED6 or PS4
along the actual late-layer states. The main goal stays active/incomplete.
