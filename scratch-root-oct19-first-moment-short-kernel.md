# A short exact gap-sort kernel with only a first-moment hypothesis

2026-10-19, root continuation. This strengthens the hypotheses and
scan scope of LA and RK. It is not a final asymptotic improvement.
It uses the established runner normalization and classical
Inv<=Footrule bound, not a new claim about those classical inequalities.
No registered note or audit is modified.

## FM1. A direct complete pass paid by global footrule

For an ordinary permutation x put F(x)=sum_i |x_i-i|. Every actual
inverted exchange decreases this convex displacement sum. For any
gap h, the RK/LR runner normalization at p=1 gives

    sum_actual_h_runners F_local <= 2F(x)/h.

A complete insertion pass has exactly the entry runner inversion
count. The classical Kendall--footrule inequality on the actual
normalized runner permutations therefore gives

    W_h(x)<=2F(x)/h.                                    (FM1)

No matching or semigroup hypothesis is used in FM1. The inequality
uses the true local numeric ranks, not the false identification of
these ranks with global rank divided by h.

## FM2. Separate a truncated Pratt word into boundary and interior

Fix integers K>=1,m>=2, and execute the literal fixed word

    K*Pratt_<m = (K h: h=2^a3^b<m, in descending order).

Delete only gaps at least the actual N. Let P_m be its formal seed
pass count, Q_m the number of smooth seed gaps in [m/3,m), and
I_m=P_m-Q_m. This word ends in K, and every earlier gap is a
multiple of K. Thus its EXACT final output is Q_K x, even when
the actual K-runners are much longer than m.

For an interior h<m/3, both2h and3h are smooth and less than m.
Their scaled passes have already completed, or were vacuous for
the actual length. All later complete insertion passes preserve
these orders. Consequently the Kh-pass is genuinely matching,
and costs at most N/2.

For a boundary h>=m/3, make no matching assumption. FM1 on its
actual entry, together with the persistence of F<=F0, gives

    W_(Kh)<=2F0/(Kh)<=6F0/(Km).

The interval [m/3,m) has multiplicative width3. For each fixed a
it contains at most one2^a3^b. Hence

    Q_m<=1+floor(log_2(m-1)),
    P_m<= (1+floor(log_2(m-1)))(1+floor(log_3(m-1))).

Summing EVERY actual pass, including its genuinely nonmatching
boundary passes, proves

    W <= N I_m/2 + [2F0/K] sum_boundary (1/h)
      <= N I_m/2 + 6F0 Q_m/(Km).                      (FM2)

This is a real finite word, not an infinite compiler with free tail
scans. Boundary gaps already held from the earlier prefix may be
deleted, but are not required to be held in this proof.

## FM3. All costs and the first-moment adaptive scale

The deterministic actual scan count is

    B=sum_smooth_h<m (N-Kh)_+ <= N P_m.

For standard insertion, 0<=C-W<=B. Therefore

    W+C+B <= N I_m+12F0 Q_m/(Km)+2N P_m
           <=3N P_m+12F0 Q_m/(Km).                    (FM3)

Suppose a previously PAID actual checkpoint has F<=N R, where
the numerical cap R is chosen before the input. Put d=R/K and
choose m=max(2,ceil(d)). Then F0/(Km)<=N and FM3 gives

    exact output Q_K x,
    W+C+B=O(N log^2(2+R/K)),
    number of formal passes=O(log^2(2+R/K)).           (FM4)

Only first-moment localization is needed. No exponential cap, hard
maximum displacement, reference repair, far-helper scan, or
pass-count factor depending on N/K is used. A nonintegral R and
unequal actual runner lengths cause no change. If K>=N all real
passes are vacuous. The word depends on the predetermined cap R
and K, never on the realized input's observed footrule.

## FM4. Consequence and remaining whole-word obligation

FM4 can replace RK's exponential-localization kernel by the shorter
cutoff m=O(2+R/K), instead of O((R/K)log(2+R/K)). In particular the
digital-anchor whole construction DA can use a first-moment entry
F<=NR, initially true with R=N. Its acquired semigroup gives a hard
next-scale displacement cap and hence the next first-moment cap on
the SAME input. All DA stages and scans remain genuine.

Paying each anchor independently still yields the existing
O(Nlog^2N) whole-word order. The unresolved growing shared-anchor
saving is NOT proved by this cutoff argument. The conditional
finite-image bridge IK remains useful for partial words whose
cheap behavior depends jointly on the retained entry constraints.
Research continues toward that joint ordinary cost.

Fresh literal verification in
scratch_root_oct19_first_moment_kernel_check.py finished with42,031
ordinary histories and11,992 genuinely nonmatching boundary passes.
It checks persistent first moment, actual direct-pass prices, true
interior2g/3g deadlines, the exact K-sort endpoint, and moves,
comparisons and deterministic scans. Concentrated outlier families
through length1025 and actual runners longer than the seed are
included. The all-size proof remains FM1--3 above.
