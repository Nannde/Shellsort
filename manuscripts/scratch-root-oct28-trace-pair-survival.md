# Same-trace pair survival: a weaker sufficient lower-bound condition

2026-10-28. Continuation of TC on the actual mixed CT histories. This
replaces the unproved maximum-fiber hypothesis by a weaker second-moment
condition, and records counterexamples to simple proposed induction rules.
Neither condition is currently proved uniformly in m. Main goal remains
active; no asymptotic mixed-word or unrestricted lower is claimed.

## PS1. Exact refinement inside one real band

Label the R incoming token orbits at a band entry. After j matching
passes, group tokens by their ENTIRE signed motion record so far, with
each coordinate -1,0,+1. Let these groups have sizes n_G. Define

    C_j=sum_G n_G².

C_j counts ordered pairs of tokens with identical partial records,
including equal-token pairs. Equivalently C_j/R² is a probability under
two independent uniform samples of token labels from this FIXED history.
This probability introduces no randomness in the executed word or input.
Initially C_0=R²; always C_j>=R.

At the next actual pass, let n_(G,-),n_(G,0),n_(G,+) count each group's
tokens by their ACTUAL left/no/right movement. Updating the old records
by that next coordinate gives EXACTLY

    C_j-C_(j+1)
      =2 sum_G [n_(G,-)n_(G,0)+n_(G,-)n_(G,+)+n_(G,0)n_(G,+)] >=0. (PS1)

The number of moves in the same pass is

    (1/2)sum_G[n_(G,-)+n_(G,+)].                     (PS2)

Groups are kept by incoming token identities, not current positions.
The positions are updated through the actual swaps. Equal final positions
modulo a smaller modulus, equal net travel, or equal output ranks are
not substitutes for equality of the full motion record.

## PS2. A direct unweighted lower using the final pair count

Let C be C_L at the end of a length-L band. Let V_L(t) be the signed
weight-ball volume from TC, sum_(j<=t)binom(L,j)2^j. If A_t tokens have
record weight<=t, then Cauchy--Schwarz on at most V_L(t) record groups
gives A_t<=sqrt(V_L(t) C). Every other token has weight>=t+1. Since
the sum of ALL token record weights is twice the actual move count b,

    b >= (t+1)/2 * max{0,R-sqrt(V_L(t) C)}.          (PS3)

This is an unconditional finite inequality for every actual matching
band. The implementation uses an integer ceiling of the square root,
weakening it safely rather than using floating-point rounding.

The following uniform statement WOULD suffice for the target lower:

    C_(m,k) <= R²*2^(-m/2)
      for ceil(m/2)<=k<=m and all sufficiently large m. (PS4)

PS4 IS NOT PROVED. With t=floor(m/128) and L<=6m, TC's exact volume
estimate gives V_L(t)<2^(m/3). PS4 then implies
sqrt(V_L(t) C)<=R*2^(-m/12)<=R/2 for m>=128. Thus PS3 gives
b_k>=Rm/512 on at least m/2 layers, and hence

    E_(m,m)>=Rm²/1024.                              (PS5, conditional on PS4)

The nonnegative tail in CT need not be discarded in a stronger argument;
it is simply unused here. RF supplies the finite-original transfer ONLY
after a uniform periodic lower such as PS5 is actually proved.

PS4 is weaker than TC3's maximum-fiber bound: if every fiber is at most
2^(m/2), then C<=R*2^(m/2)=R²2^(-m/2). But the latter allows an exceptional
fiber as large as sqrt(C)=R*2^(-m/4), substantially larger. Thus proving
the stronger maximum bound is not necessary. This does not itself make
the pair-survival estimate automatic; PS1 depends on the same physical
state's movement split in each evolving record group.

## PS3. Actual counterexamples to the simplest across-layer induction

PS1 is monotonic INSIDE a band, whose incoming tokens and records are
fixed. It gives no monotonicity between the final collision counts of
DIFFERENT layers. Each CT lift changes the entry array, and the next
band starts a fresh movement record. These are different partitions.

The exact same CT orbit has:

* m12, layers5 and6: both largest record fibers have size16. Thus the
  rule 'each new layer halves the largest fiber until size2' is false.
* m8, layers5 and6: C increases from256 to262. Layer5 is fully injective,
  but layer6 is not. Thus eventual trace injectivity need not persist,
  and the final C_k is not monotone in k.
* m12, layers8 and9: C increases from4454 to4522, another nonmonotone
  pair above the diagonal floor R.
* m5, layer2: a largest same-record group has initial labels
  {1,5,10,14,19,23,28}. It contains BOTH physical parities, so same-record
  classes are not each confined to one nontrivial dyadic residue class.

These disprove the stated shortcuts, NOT TC3 or PS4. In particular a
global bound in terms of m,k can hold despite occasional noncontraction
between successive layers. A valid proof must connect the evolving
entry states rather than assume their new partitions refine the old ones.

## PS4. Executed checks and the unresolved proof boundary

The independent label-partition tracker executes78 actual bands through
m12, totaling336961 moves. It verifies2028 exact within-band refinements
PS1,2106 exact finite bounds PS3, and actual token-state agreement with
CT. PS4 is checked on the47 applicable late-half bands with2<=m<=12.
All these checks pass. At m1,k1, C=4 violates the displayed PS4 threshold;
this small exception was found during the audit and is not suppressed
as a passing case. The sufficient theorem only uses large m>=128.

The JSON stores every within-band survival curve and its pass-by-pass
pair losses, moves, largest fiber and counterexamples. The cross-layer
increase and mixed-parity examples are reconstructed from the actual
original CT states, not abstract partitions invented for the argument.

The audit is finite evidence only. The new proved result is PS1--3 and
the conditional implication PS4=>PS5. A uniform actual-history PS4,
or another adequate collision estimate, is still missing. Main goal
completion cannot be inferred from the finite checks or from the exact
identity of the recurrence. No frozen source or earlier audit is changed.
