# Mixed divisor chains: ordinary excess-energy concentration

2026-10-27. Root continuation of DEC, not Lean verified or registered.
The dyadic restriction is removed by a directed-cycle simplex argument.
This is a retained-order theorem for every finite ordinary input; it does
not pay for acquiring the stated orders or solve the full complexity goal.

## MDR1. Exact assumptions and the ordinary moment certificate

Fix integers b_0,...,b_(s-1)>=2, d_0=1, d_(j+1)=b_j*d_j, H=d_s.
Suppose the actual permutation x of length n holds H and each positive

    g_j=d_j*u_j,   gcd(u_j,b_j)=1.                      (MDR1)

No coprimality with OTHER radix factors is required. These are literal
held gap orders, either executed, positively implied, or vacuous.
For integer b>=2 define the centered-digit moment

    U_b(t)=(1/b) sum_{a=0}^{b-1} exp(t*(a-(b-1)/2)).

Let D be position-minus-rank of a uniformly sampled ordinary key. Then
for every real theta,

    E exp(theta D)
      <= product_j U_(b_j)(theta*g_j)/U_(b_j)(theta*d_j).
                                                               (MDR2)

This gives the exact second-moment bound

    E D^2 <= V_var
       =sum_j (b_j^2-1)*(g_j^2-d_j^2)/12,              (MDR3)

and the all-theta Gaussian certificate

    E exp(theta D)<=exp(theta^2 V_G/2),
    V_G=sum_j (b_j-1)^2*(g_j^2-d_j^2)/4.               (MDR4)

MDR4a below strengthens this: the EXACT variance certificate V_var in
MDR3 is itself a valid all-theta Gaussian proxy. V_G is retained as
the simpler first proof, but need not be used by a constructor.

For binary radices both constants coincide and recover DEC. In general
V_G/V_var<=3 whenever V_var>0. In particular neither certificate loses
a factor growing with the number or size of radix factors. These are
certificates, not a statement that the bounds are attained jointly.

## MDR2. A directed cyclic fiber has a sharp centered moment bound

If real y_0,...,y_(b-1) satisfy y_(a+1)-y_a<=Q around the directed
cycle, Q>=0, then

    average_a exp(t*(y_a-average y)) <= U_b(t Q).       (MDR5)

For Q=0 all y are equal. Otherwise let slack_a=Q-y_(a+1)+y_a.
These are nonnegative and sum to bQ. Conversely each such slack vector
determines the centered y uniquely, affinely, by taking cyclic partial
sums. Thus the feasible centered vectors are an affine image of a
simplex. The exponential average is convex, so its maximum is attained
at a simplex vertex. At a vertex all but one slack vanish. The y values
then have exactly the centered multiset Q*(a-(b-1)/2), proving (MDR5).
The directed cycle may be traversed by any coprime step; its permutation
of the fiber changes no average.

## MDR3. Actual finite columns, repeated quotienting, and deconvolution

Use the same actual rank-prefix counts t_u(K) and f(u)=t_u+u/H as RC6
and DEC. Held g_j gives the forward bound

    f(u+g_j mod H)-f(u)<=g_j/H.

The top step g_(s-1) cycles through each coset modulo d_(s-1) in
exactly b_(s-1) steps by (MDR1). Apply MDR5 within each fiber to the
physical-scale variable H*f. Its conditional exponential factor is
at most U_(b_(s-1))(theta*g_(s-1)). Average over the fiber to obtain
a function on Z/d_(s-1)Z. Each lower forward inequality is inherited
by averaging all its true translates. Repeat through the actual divisor
chain. For every fixed rank prefix K this yields

    average_u exp(theta*(H*f(u)-average H*f))
      <= product_j U_(b_j)(theta*g_j).                 (MDR6)

RC6's finite occupation identity works for ANY H, with unequal runner
lengths allowed: the boundary B=u+H*t_u(K)-K, uniformly over K and u,
has the law D+J for an independent uniform J in{0,...,H-1}. Each K
has mean B=(H-1)/2. Mixed-radix uniform digits give exactly

    E exp(theta*(J-(H-1)/2))=product_j U_(b_j)(theta*d_j).

Divide this positive factor out of (MDR6) averaged over the SAME actual
K to prove MDR2. There are no independent inputs behind different cuts.

## MDR4. Variance and Gaussian bounds with the endpoint energy removed

All variables are finite. The two sides of MDR2 equal1 at theta0 and
have first derivative0, so their second derivatives give MDR3, using
the exact digit variance(b^2-1)/12.

For completeness a uniform all-theta estimate needs no special-function
inequality. Let L_b(t)=log U_b(t). Its second derivative is the variance
of a tilted digit distribution supported in an interval of length b-1.
For any distribution in an interval of length r, variance<=r^2/4:
center at the interval midpoint to bound the second moment. Therefore

    0<=L_b'(t)<=t*(b-1)^2/4   for t>=0,

because L_b'(0)=0. Since g_j>=d_j and L_b is even, integration from
|theta|d_j to |theta|g_j proves

    L_b(theta*g_j)-L_b(theta*d_j)
       <=theta^2*(b-1)^2*(g_j^2-d_j^2)/8.

Summing establishes MDR4. The endpoint subtraction is retained before
this estimate; discarding it would fail to recognize zero excess bases.

### MDR4a. The exact variance certificate is also subgaussian

In fact L_b''(t)<=L_b''(0)=(b^2-1)/12 for ALL real t. Here is an
elementary proof, including the uniformity in arbitrary radix b.
For t>0 setz=t/2. The closed finite geometric sum gives

    L_b''(t)=(csch²z-b²*csch²(bz))/4,
    L_b'''(t)=(-cosh(z)/sinh³(z)
                    +b³*cosh(bz)/sinh³(bz))/4.

The function F(z)=z³*cosh(z)/sinh³(z) decreases for z>0. Its logarithmic
derivative is3/z+tanh(z)-3coth(z). Negativity is equivalent to

    z(3+2sinh²z)-3sinh(z)cosh(z)>0.

The left side vanishes at0 and has derivative
4sinh(z)*(z cosh(z)-sinh(z))>0, because the last parenthesis also
vanishes at0 and has derivative z sinh(z)>0. Thus L_b'''(t)<0 for
t>0. Evenness of L_b and the finite-sum value at0 prove the assertion.

Integrate L_b''<= (b²-1)/12 from0, then integrate L_b' between
|theta|d_j and |theta|g_j. This strengthens the difference estimate to

    L_b(theta*g_j)-L_b(theta*d_j)
        <=theta²*(b²-1)*(g_j²-d_j²)/24.

Consequently the sharper final certificate is

    E exp(theta D)<=exp(theta² V_var/2)                 (MDR4a)

for every real theta. The same exact V_var now feeds either the Gaussian
or second-moment suffix, without the factor up to3. This is an upper
certificate sharp for the one-fiber digit moment near theta0, not a
claim of attainability by a whole Shellsort history.

## MDR5. Complete-cost interface and scope

One may choose the divisor chain and actually held basis using only the
fixed prefix's retained-order certificate. MDR3 feeds SP4's second-moment
complete suffix; MDR4 feeds SP5's sharper cutoff and CTB's arbitrary
nonmatching transport bank. Both are ordinary whole-input statements,
with actual scans and comparisons retained by those interfaces.

Radices need not be fixed across n or across successive modules. But
rechoosing a certificate does not pay its acquisition and does not reset
the real displacement bank. No schedule with a better global asymptotic
has yet been obtained merely by changing the radix. This theorem removes
a restriction on the constructive search; it is not the final solution
of the user's all-divisor, all-history obligations.

Fresh exact validation completed:7668 actual retained basis states,
30672 rational moment checks (two bases and both signs),280 actual
mixed-prefix checkpoints,111 zero-energy cases. It covers all permutations
through N6 on ten ordered radix families, including(2,3)versus(3,2),
(4,3)versus(3,4), and(2,5)versus(5,2), with larger actual histories
through N65. All exact ratio and variance checks passed. Source and audit
are the companion underscore-named Python file and new audit JSON.
