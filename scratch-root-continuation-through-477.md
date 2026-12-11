# Root continuation through §477

2026-10-16. Main/ledger/README/roadmap registered through477, ledger328.
Safe aggregate scratch-root-sections-174-477-audit.json:
1112 paired unique tags,1099 matching hashes,zero controls/mismatches.
All registrations through477 succeeded; NEVER rerun registration.
Registered files frozen; safe aggregate is nonmutating except aggregate output.
Goal ACTIVE. No agents, no concrete Lean source, no high-school guides.
New results not Lean verified. No live processes from this turn.

This continuation is PROGRESS: positive analytic all-growth-parameter theorem
§477, besides §476's positive all-N quantile theorem. These are actual proved
results, not only status hygiene or finite examples. Full ALL-schedule matching
and secondary uniform ORIGINAL INPUT expected TOTAL remain open.

User termination rule remains: reverse results/counterexamples cannot be the
reason to end the conversation. It is recorded verbatim in the goal addendum,
README/roadmap. No partial positive theorem completes the full goal.
Goal API cannot edit objective; do not complete/recreate it to edit scope.

## §476 reference

See scratch-root-continuation-through-476.md for complete proof/state and
unregistered comparison/bit-reversal exploration. Positive §476:
N=hL+a, actual old residue chains have lengthsL+1(firsta) andL(rest).
ONE uniformU, representative floor(U*chainlength) in each chain, gives
one common rank-block order. Its expected distance-inversion vector
dominates the actual state's vector. Thus every nonnegative distance
energy's ALL-entry maximum is attained by a whole-chain block input,
exact for everyN, no old padding error. Integer subset-DP oracle;
UNKNOWN on limits. First-two-pass moves exact U_h+M_(N,h,g), with
one paid original from reversing everyhchain of a block maximizer.
Comparison is only the stated envelope, not averaged quantile transfer.
The N6 comparison average counterexample and whole-suffix compression
counterexample in through476 remain valid and must be retained.

## §477 positive analytic theorem

Frozen:
- scratch-root-adjacent-gap-all-heights.md
- scratch_root_adjacent_gap_all_heights.py
- verify_root_adjacent_gap_all_heights.py
- scratch-root-adjacent-gap-all-heights-audit.json

This closes §429's explicit L congruence restriction. For everyq>=2,L>=2,
N=qL, allqsorted entries, targetp=q+1:

L=m(q+1)+v,0<=v<q+1,

 M(q,L)=q(q-1)(q+1)m(3m+1)/12
       +q(q-1)mv/2+v(v-1)(3q-v-1)/6.

This is the exact maximum actual next-pass moves, attained by
x*_(kq+r)=L(q-1-r)+k. It is NOT only a source lower or a finite DP guess.

### New all-size proof

For p>=v>=1, distinct cyclic keysz, define

 F_(p,v)(z)=sum_i sum_(d=1)^(v-1)(v-d)[z_i>z_(i+d)].

Uniform cyclic monotone order minimizes it at v(v-1)(v+1)/6.
Whenp=v, excess=sum_(a<b<c)(a_ab+a_bc-a_ac)>=0.
Whenp>v, rotateglobalminimum to0 and delete:

 F_(p,v)=F_(p-1,v)+v(v-1)/2-T,
 0<=T<=v(v-1)/2.

Exactlyd remaining arcs of new lengthd cross the deleted position;
each increases weight by1, so T counts their actual inversions.
Iterating gives nonnegative deletion fees plus nonnegative base triple
certificate. Module outputs this full exact certificate. v0/1 havezeroenergy.

For qsorted block orderpi andd=s-r,
A_d=F_p(L-d),B_d=F_p(L-p+d), where scalar F_p(u)=sum_b(u-bp)+.
Difference=m(p-2d)+f_v(d),
f_v(d)=(v-d)+-(v-p+d)+.

K=sum_a_rs, Q=sum_triples(a_rs+a_st-a_rt)>=0, wherea_rs says
r<s butr's block key is lower than s. Attach one maximum anchor to
z_r=q-1-pos_pi(r), makingp=q+1 cycle nodes. Exact penalty:

 W_p(x*)-W_p(b_pi)=m(K+Q)+kappa_v(pi)>=0,
 kappa=F_(p,v)(z)-v(v-1)(v+1)/6.

Anchor pairs havezero reversal, so cyclic residual has exactly the old
pair coefficients; no independently incompatible maxima.
Thus the previously unhandled remainder of arbitraryL is provednonnegative.
For an actual entryx, common quantile rounding gives exactsame-input

 M-W_p(x)=D_round(x)+E_U[m(K+Q)+kappa_v]>=0.

This is a genuine positive compatibility/stability interface for future
cross-scale use; do not replace it by independent stage extrema.

### Paid original and comparisons

U=q binom(L,2). Reverse x* in eachqchain toone ordinary originalz*.
Firstqpass W=C=U, actual outputx*, secondpass movesM:

 max_z W_(q,q+1)(z)=U+M.

Source target-pass records exact:

 R*=q(q+3)/2-binom(max(q+2-L,0),2),
 C_(q+1)(x*)=M+N-R*.

ForL<=q+1 this isR*=N-binom(L-1,2); forL>=q+1,
R*=q(q+3)/2. Restores424/429 boundaries. Actualsameoriginal comparison:

 U+M+N-R* <= max_z C_(q,q+1)(z) <= U+M+N-(q+1).

No claim thatx* maximizescomparisons; no completedsort lower or upper.

### Independent checks

46230 complete smallcyclic certificates;
98372 completeblockorder penaltyidentities;
72 independent subsetDP maxima;
2808 literal sourcemoves/records;
143 sameoriginal paidprefixhistories;
4380 ALLsmallentry jointstabilityidentities;
500 larger cycliccertificates;
1584 old429congruence formulas recovered.
All verifier/registration/safeaggregate commands terminal0.

## Additional unregistered all-N adjacent observations

Actual all-N §476 oracle scan: q2..11, N=q+2..20q (1225cases),
descendingresidue blocks attain DP maximum in everycase. A cyclicrotation
cutata=Nmodq also attains, often tiedwithstandarddescending. Earlier concern
that N17/q4 descendinglostone was false: both standarddescending and
rotationcut0 attain14. No all-N analytic descending theorem yet.

For unequalchains, N=qL+a, eps_r=[r<a], p=q+1:

 M_rs=F_p(L+eps_s-d), M_sr=F_p(L+eps_r-p+d).

WritingL=mp+v:
 Delta_rs=m(p-2d)+f_v(d)
          +m(eps_s-eps_r)
          +eps_s[d<=v]-eps_r[d>=p-v].

Relative todescendingblock, its exact penalty is

 m(K_within_long+K_within_short+Q)
 +sum_(r<s) a_rs { f_v(d)
          +eps_s[d<=v]-eps_r[d>=p-v] }.

Linearpart provednonnegative. Remainder is the remaining analytic gate.
v0 remainder0, vq remainderK_within_long+K_within_short+Q, so those
congruence cases extend to arbitrarypartiallastrow with a directcertificate.
Generalv nonnegativity is observed but not proved; do NOT claim the entire
all-N closedform basedon1225cases. §476 exactfinite oracle remainsvalid.

## Next main work

Return to whole-word actual compatibility and transport, avoiding endless
single-stage/registration work. The new positive sharedquantile+cyclicdefect
can constrain near-maximal acquisitions acrossgrowingscales, but do not
assert these constraints suffice to build a sharedbadinput or a finalbudget.
All divisoratoms, rank×residue congestion, blockstitching, deterministic
ALL-input schedule selection and actual comparisons remain required.

If the all-N adjacent remainder admits a short proof, complete it rather
than spendingcontinuations on morefiniteexamples. Otherwise use477exact
stability as input to the truecross-scale question.

Known comparisons Poonen lower Omega(N(logN/loglogN)^2), Pratt upper
O(Nlog²N) remain unmatched. Worst O(NlogN) comparisons already excluded.
Arbitrary-pass moveoptimum remains independent. Secondaryuniformoriginal
input must include scans and trueprefixpushforward. No goal status change.
