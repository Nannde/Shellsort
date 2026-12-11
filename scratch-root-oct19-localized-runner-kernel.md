# A finite runner kernel pays moves AND all scans at the localization ratio

2026-10-19 root construction, combining the actual runner normalization
proved independently with global_construction_oct19 and that agent's
color-block-localization.md CB3a and CB7--9. This is an all-N paid
acquisition theorem. It is not an improved unrestricted Shellsort
asymptotic upper, and is not a stopping result. No frozen registration,
old verifier or Lean source is changed/read.

## RK1. Normalize actual runner ranks with a proved moment bound

Fix an ordinary permutation x of length N and an integer K>=1. In
physical residue r mod K let positions be r+Kk, 0<=k<n_r. For key a
on that runner, let ell_a be its actual rank among the SAME runner's
keys, starting at0, and put t_a=(a-r)/K. Its physical runner coordinate
is k_a. Thus

    k_a-t_a=(position_x(a)-a)/K.

The numbers t_a are strictly increasing in a, and ell_a is their
sorted index. Since k_a runs through the permutation of0,...,n_r-1,
the rearrangement inequality for any nondecreasing convex function
Phi of absolute distance proves

    sum_runner Phi(|ell_a-t_a|)
       <=sum_runner Phi(|k_a-t_a|).                       (RK1)

No assertion that t_a equals ell_a or has unit spacing is made.
The sorted pairing of the t values to the integer coordinates is
simply no worse than their original pairing. For p>=1, triangle
Minkowski and RK1 imply

    sum_ALL_runners |k_a-ell_a|^p
        <=2^p K^(-p) sum_ALL_keys |position_x(a)-a|^p.    (RK2)

One may apply Minkowski separately then sum, or directly on all
coordinates. The analogous bottleneck sorted-pairing argument gives
max |k_a-ell_a|<=2 max_global_displacement/K.

There is also the aggregate exponential form. If

    sum_keys exp(c |position_x(a)-a|/R)<=A0 N,

put d=max(1,R/K). By triangle and Cauchy--Schwarz, summed over ALL
runner keys, and RK1 for Phi(z)=exp(cz/d),

    sum_keys exp(c |k_a-ell_a|/(2d))
       <=sqrt[(sum exp(c|k_a-t_a|/d))
               (sum exp(c|ell_a-t_a|/d))]
       <= A0 N.                                          (RK3)

Only one aggregate cap is used. It is not legitimate to assert that
each runner separately has the same cap A0 n_r: the original global
entry need not give that stronger distribution among residue classes.

## RK2. One fixed small word implements the whole real K-pass

The constants A0,c are fixed. Choose H=ceil(C0 d log(2d)) with a
sufficiently large constant C0 depending only on them, and an integer
m>=8H. Let w be ANY one fixed legal word sorting every ordinary
length-m input. Let A_m=max_(z in S_m) W_w(z) and P_m=|w|. Execute
the literal fixed global word

    K*w=(K g:g in w),

omitting only gaps >=N. This is a standard complete-insertion word,
not a locally adaptive operation. On each physical K-runner it is
exactly w on that runner's actual normalized permutation.

A universally sorting w contains gap1, hence w actually sorts any
runner length when the SAME word is applied there: the first1-pass
sorts, all later passes are inert. Therefore K*w has EXACT output
Q_K x for arbitrary N and unequal n_r. No matching hypothesis or
physical padding is needed. Longer actual runners do not require
additional gaps to obtain this exact output.

Use CB7's bad-key analysis reference separately in each normalized
runner at the common H. Their new maximum normalized displacement
is at most2H. By RK3 their squared-tail costs sum to

    sum_r sum_(|k-ell|>H) |k-ell|^2
        <= C N d^2 exp(-cH/(4d)) <= C' N.                 (RK4)

For clarity the first inequality follows from
z^2 exp(-cz/(4d))<=C d^2 and RK3; C0 is large enough for the last.
The reference errors are compared ONCE for the complete word on
each runner, by the original whole-word adjacent-numeric-label
Lipschitz theorem. The labels in this application are local runner
ranks, which preserve that runner's actual comparison outcomes.

For the hard references, CB3a removes finite endpoints and gives
W_w(reference_r)<=n_r A_m/(m-4H). Sum over all actual runners;
sum n_r=N, so no fresh m-endpoint or fresh N bank is charged for
each residue. RK4 and CB7 thus prove

    W_(K*w)(x) <= 2N A_m/m+C N.                          (RK5)

The algorithm executes only K*w on x. The references are not
executed, no favorable output keysets are substituted, and every
runner is charged at its true population. If K>=N the operation
is vacuous and the same bound is automatic.

## RK3. Comparisons, scans and an explicit finite kernel

Each of the P_m global requests has scan budget (N-Kg)_+<=N.
For actual standard insertion 0<=C-W<=B, hence

    B_(K*w)(N)<=N P_m,
    C_(K*w)(x)<=2N A_m/m+C N+N P_m,
    TOTAL_(K*w)(x)<=4N A_m/m+C N+2N P_m.                (RK6)

These pay actual comparisons and all scans, including those through
long K-runners. The proof does not compile all multiples up to N;
doing so would reintroduce far scan requests without necessity.

For an explicit unconditional kernel take w to be the descending
2,3-smooth Pratt word below m. On its ORIGINAL length m each pass
is matching, so P_m=O(log^2(2m)), A_m<=m P_m/2. The same w applied
to longer runner lengths need NOT be matching. Its genuine costs
are instead controlled by RK5--RK6. Since m=O(d log(2d)), this gives
the fully paid all-N conclusion

    EXACT output Q_K x,
    W+C+B=O_(A0,c)(N log^2(2+R/K)),
    #global passes=O_(A0,c)(log^2(2+R/K)).              (RK7)

For R/K<1 the constant choice covers it. No prefix creating the
exponential checkpoint has been omitted: RK7 is a conditional
acquisition on an actually obtained entry. The actual prefix's
cost must be added on the SAME input. Choosing another finite w
is allowed only with its own genuine ALL-input finite certificate,
and remains a single input-independent kernel for this R,K.

This improves the previously unpaid scan scope in LA6's full parent
compiler, whose move bound was already O(Nlog^2(2+R/K)) but whose
request count could depend on N/K. It does not by itself show how
to contract the GLOBAL localization scale at this price. Acquiring
K-order leaves freedom between K-runners; silently replacing R by
K after this call would discard that remaining population. The
final constructive task remains a paid cross-runner contraction
or a genuine whole-history ordinary upper. Research continues.

Fresh scratch_root_oct19_runner_kernel_check.py completed 46,232
actual rank-normalization cases and 1,152 literal short-kernel
histories, including 276 genuinely nonmatching histories with
runners longer than their finite seed. All tested moments,
aggregate exponentials, exact K-sort outputs and actual scan and
comparison identities passed. This is separate from frozen audits.
