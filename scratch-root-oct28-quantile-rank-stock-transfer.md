# Transfer a raw endpoint certificate to the SAME original ordinary rank trajectory

2026-10-28. A scope-correct bridge for the nonlinear raw-height convex
certificate NR. A sorted raw profile can retain holes or ties and have
nonzero height range even when the ordinary rank array is sorted. The
quantile correction below is fixed by the ORIGINAL raw keys and follows
their actual identities. It is not a fresh ranking at every checkpoint.

## QR1. Exact finite ordinary identity

Start with N original raw values, resolving ties by their original
physical indices. Write their sorted raw values as y_0,...,y_(N-1).
Rank these original keys ONCE, assigning ranks0,...,N-1, and execute
the same arbitrary complete-insertion word on raw keys X and ranks Z.
All comparison outcomes and named-key destinations agree at every
actual pass, because the original rank map is strictly order preserving.

Put

    mu=mean_i(X_0(i)-i),
    q_k=y_k-k-mu.

The raw multiset, mu, and q are fixed throughout. The actual relation is

    X_t(i)=y_(Z_t(i)),
    D_t(i)=Z_t(i)-i=[X_t(i)-i-mu]-q_(Z_t(i)).     (QR1)

Each Z_t is a permutation, so the distribution of q_(Z_t(i)) is the
SAME fixed uniform quantile distribution, with mean zero. The actual
ordinary displacement D_t also has mean zero. Dependence between the
two terms on the right is retained; they are not independent noise.

## QR2. Convex quantile contraction and a symmetric certificate

Write F_t(i)=X_t(i)-i-mu. Sorting X_t completely at gap1 would produce
the fixed y list. Convex sorted matching against the increasing target
i+mu therefore proves, for EVERY convex phi,

    mean_k phi(q_k)<=mean_i phi(F_t(i)).          (QR2)

This is an analytical comparison, not an extra executed pass. It uses
the same original multiset and the existing convex Monge principle.

Suppose a centered SYMMETRIC random variable S is an established convex
order upper certificate for the actual current raw heights F_t:

    mean phi(F_t)<=E phi(S) for every convex phi.

Then QR2 gives q<=_cx S as well. Pointwise convexity and QR1 imply

    mean phi(D_t)
      <=(1/2)mean phi(2F_t)+(1/2)mean phi(-2q_(Z_t))
      <=E phi(2S).                              (QR3)

The last step uses only symmetry of the certificate S, not symmetry of
the actual input or quantile correction. Thus the ordinary displacement
on the SAME original ranked trajectory is convex-dominated by 2S.
If S has an all-theta Gaussian proxy V, this supplies the legitimate
ordinary proxy4V. In particular NR's independent centered discrete
uniform SUM is a symmetric analytical certificate and meets this premise.

Without a symmetric certificate one still obtains, for every p>=1,

    ||D_t||_p<=2||F_t||_p,                      (QR4)

by triangle inequality and QR2 for |.|^p. An all-theta sub-Gaussian
bound on F_t also bounds q by QR2; Cauchy--Schwarz applied directly to
QR1 yields ordinary proxy4V. None of these arguments substitutes a raw
height range for ordinary displacement without paying the correction.

## QR3. Exact affine-periodic version and its finite boundary

For an original affine-periodic source X(i+H)=X(i)+H with bounded raw
height and original-index ties, its complete gap1 order statistics have
the canonical zero-flux enumeration y_k=k+mu+q_(k modH). Assign each
original named key its index in that sorted enumeration ONCE. The rank
array Z is a genuine integer bijection of Z with affine period H; its
mean displacement over a period is zero. The actual raw and rank
histories satisfy QR1 exactly, and the H rank residues are permuted at
each checkpoint. Periodic convex matching proves QR2, so QR3--4 hold
per period without assuming the original raw source was an integer
bijection or was free of ties.

There is a second optional bound for the periodic quantile correction:
q_k-q_(k+1)<=1 and mean q=0. The existing directed-cycle majorization
therefore gives q<=_cx U_H-(H-1)/2, where U_H is uniform0,...,H-1.
For dyadic H its all-theta Gaussian proxy is V_q=(H^2-1)/12. If the
raw current proxy is V, optimized Holder applied to QR1 gives ordinary
proxy at most (sqrt(V)+sqrt(V_q))^2, or4V from QR2, whichever is smaller.
Actual dependence still is not removed.

The periodic conclusion is NOT an automatic empirical all-N estimate
for an independently once-ranked finite truncation. Finite original
ranking has a boundary, and NR's finite simulation establishes agreement
only in its stated common interior. Either prove the needed finite raw
certificate before invoking finite QR1--3, or retain that boundary and
its cost explicitly. This bridge supplies no missing all-N boundary
argument and no actual coarse-fee upper by itself.

## QR4. Application and exact independent verification

NR6--7 proves a raw convex certificate by conditional comparison with
analytical sums of independent centered uniform ladders. Independence
belongs to that certificate, never to actual input residuals. QR3 now
allows the ordinary rank interpretation at the same periodic checkpoint
with the explicit factor2, rather than silently identifying raw heights
with ranks. It does not make NR's class invariant after a row, pay
arbitrary high-bit residuals, or solve the whole-word cost.

The new checker verifies finite QR1--2 and centered moment consequences
on actual common histories with raw ties and fixed original ranks.
Separately it constructs nonlinear periodic low-bit sources, ranks each
ONCE using its exact initial gap1 order statistics, executes the same
actual row on both representations, verifies identical fees and original
key identities, and checks the ordinary convex bound2S at every call-
function breakpoint. The finite and periodic scopes are kept separate.
