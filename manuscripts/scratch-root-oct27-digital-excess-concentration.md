# Retained digital bases: exact deconvolution and excess-energy concentration

2026-10-27. Root extension of geometry RC1/RC6--8, with the arbitrary
valuation-step observation independently supplied by algebra. Unregistered,
not Lean verified. This is an all-input certificate for actual retained
orders; obtaining those orders remains payable. It is not a final sorting
complexity bound.

## DEC1. Arbitrary retained basis, not a common odd multiplier

Let H=2^h. A genuine finite permutation x of ranks0,...,n-1 is H-sorted
and also g_v-sorted for each0<=v<h, where g_v>0 and v_2(g_v)=v.
The gaps may be larger than H or n. Vacuous orders are legitimate.
No common odd coefficient, execution order, or matching premise is needed.
Let D be position-minus-rank of a uniformly sampled ordinary key.
Then, for every real theta,

    E exp(theta D)
      <= product_{v=0}^{h-1}
           cosh(theta*g_v/2)/cosh(theta*2^v/2)
      <= exp(theta^2 V_ex/2),

    V_ex = (1/4) sum_v (g_v^2-4^v).                    (DEC1)

In particular E D^2<=V_ex. All gaps in a basis are at least2^v, so
V_ex>=0. When the actual retained basis is g_v=2^v, this certificate
has V_ex=0, exactly consistent with the already held gap1 order.
The subtraction is valid for the ENTIRE moment bound, not just variance.

## DEC2. Antipodal induction with the cosh factors retained

At a rank prefix K (keys strictly below K), let t_u(K) be the number
of such keys on physical H-runneru. Put f(u)=t_u+u/H on Z/HZ.
If p_v=g_v modH, actual g_v-order gives

    f(u+p_v)-f(u) <= g_v/H.                           (DEC2)

This remains valid for unequal finite runner lengths, including a
vacuous g_v. The top p_(h-1)=H/2 is self-inverse. Thus the two values
in each antipodal fiber differ by at mostg_(h-1)/H. Conditional
centering on that fiber gives an exponential factor at most
cosh(theta*g_(h-1)/2) for H*f. The antipodal average is a function
on Z/(H/2)Z. Every other forward inequality is inherited by averaging
its two true translates. The reduced steps p_v mod(H/2) still have
valuationsv. Induct without any change to the carried bounds.

Consequently, for EVERY actual K, with mu_K=average_u H*f(u),

    average_u exp(theta*(H*f(u)-mu_K))
        <= product_v cosh(theta*g_v/2).               (DEC3)

There is no need to express all p_v as one common multiplier of2^v.
The induction uses their nested valuations and the actual cyclic quotient.

## DEC3. Ordinary-key transfer removes the exact endpoint factor

Reuse RC6's exact finite-boundary identity. For K uniform in0,...,n-1
and u uniform in0,...,H-1, set B=u+H*t_u(K)-K. Its law equals D+J,
where J is independent uniform on0,...,H-1. For each fixed K,
average_u B=(H-1)/2; this follows from sum_u t_u(K)=K.
Thus averaging (DEC3) over those SAME rank prefixes gives

    E exp(theta D) * E exp(theta*(J-(H-1)/2))
       <= product_v cosh(theta*g_v/2).

The independent binary digits of uniform J give exactly

    E exp(theta*(J-(H-1)/2))
       = product_v cosh(theta*2^v/2).

Division proves the first inequality of DEC1, for either sign of theta.
For0<=a<=b, logcosh(b)-logcosh(a)=integral_a^b tanh(t)dt
<= (b^2-a^2)/2. Apply this with a=|theta|2^v/2 and
b=|theta|g_v/2 to obtain the second inequality. This retains the
endpoint cancellation lost by replacing the numerator with a Gaussian
before dividing out J.

## DEC4. A usable certificate along an actual acquisition history

At any actual checkpoint one may select ANY genuinely retained dyadic H
and minimize the basis bound by selecting, for eachv<h, a smallest
positive retained g of valuationv. Sums of retained gaps are held by
positive transitivity, so those least representatives can be certified
arithmetically; a hypothetical unexecuted gap cannot be used otherwise.
Vacuous gaps guarantee that a finite candidate always exists.

The resulting V_ex is a deterministic uniform bound for every input
consistent with that actual prefix. It feeds CTB1--4's complete-pass
and whole-history nonmatching charges. Every convex displacement sum
remains nonincreasing after this checkpoint, even if intervening
microstates no longer have the same runner representation. A newer
smaller certificate is a new upper bound on the current state, not
permission to repeatedly spend several copies of the old bank.

This supports irregular acquisitions and previously retained joint
constraints. It does not assume small valuation generators are free,
nor prove that an inexpensive prefix reaches the desired V_ex. All
scans, actual comparisons and eventual full sorting still need payment.

The fresh checker uses ordinary finite arrays, independently detects
held gaps, compares exact rational exponential moments with the product
ratio, and checks the subtracted second moment. It does not invoke an
old verifier or infer any full schedule asymptotic from samples.

Fresh run completed: 7130 actually held basis states, 28520 exact rational
moment comparisons (two exponential bases, both signs), and240 actual
mixed-prefix checkpoints. All subtracted variance checks passed;75 tested
states have zero excess energy. The exhaustive part covers all permutations
of lengths2 through7, using each actually held H among2,4,8; larger true
prefix histories extend through length65 and H64. These are implementation
checks, not the proof of DEC1.
