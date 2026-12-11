# No inputwise cost domination by aligned replacements: an all-size family

2026-10-28. This resolves the specific replacement question left open in
the scale-separation note. It is a proved obstruction to that reduction,
not a new all-schedule complexity lower bound. The main goal stays active.

## AD1. Quantifiers and ordinary input

Fix k>=2, L=3^k, r=(L-1)/2, q=3L+2, and the fine ternary word
v=(3^(k-1),...,3,1). Consider the fixed legal word

    w=(q,L) followed by v.

It has A_w(L)=A_w(q)=1. In particular, its prefix obeys the forced-unit-gap
constraint q>=2L+1, and its entire suffix starting at L is already ternary.

For EVERY m>=q+k+1, choose the SAME original two-sorted permutation x of
length2m, or2m+1, whose rank-color path is

    B^q (AB)^(m-q) A^(q+epsilon), epsilon in{0,1}.

Place increasing A ranks in even-indexed physical positions and increasing
B ranks in odd-indexed positions. This is an explicit ordinary input,
independent of the competitor word. The existing exact rank-path identity
gives for every complete odd word z

    W(z,x)=sum_(e=1)^q A_z(e)+(m-q) A_z(q).           (AD1)

An aligned competitor is ANY z=(Lu)v, where u is any decreasing odd word
ending1. Gaps may depend on the input length; they need not have a bounded
number or bounded leading value. Allowing gaps larger than the physical
length only adds inert passes and does not invalidate the proof.

## AD2. Exact minimum over ALL aligned competitors on this one input

Put S=k*3^(k-1). The established scale identity gives
A_z(Lb+t)=A_u(b)+A_v(t). On e=1,...,q=3L+2, the centered blocks comprise
the initial positive half-center, full coarse blocks1 and2, and the part
t=-r,...,2 of coarse block3. For k>=2 these are genuine centered phases.

Every complete odd word has A_u(1)=1, A_u(2)=2 and A_u(3)>=1. Write
a=A_u(3). Direct summation of the SAME word's blocks gives

    sum_(e=1)^q A_z(e)=6S+3L+3+(r+3)a,
    A_z(q)=a+2.                                     (AD2)

Here A_v(1)=1,A_v(2)=2, and the negative half-center has area S.
Since the coefficient r+3+(m-q) of a in AD1 is positive, the exact minimum
occurs at a=1, which is attained by u=(3,1). Thus, with

    S_min=((4k+7)L+11)/2,

we have the exact all-competitor result

    inf_(aligned z) W(z,x)=S_min+3(m-q).              (AD3)

This is an exact minimization on ONE original input, not a minimax or a
claim that the same competitor optimizes all inputs.

## AD3. The unaligned word is strictly cheaper

Let B be the action of the ternary suffix (L)v. The leading q has center
radius R=(q-1)/2=L+r+1. Its profile on1,...,q has the exact area

    S_w(q)=2 sum_(e=1)^R B(e)+R+1.

The symmetric block formula gives sum_(e=1)^(L+r) B(e)=(k+1)L.
The next start L+r+1 has coarse coordinate2 and fine coordinate-r, so
B(L+r+1)=k+2. Substitution yields

    S_w(q)=((4k+7)L+4k+11)/2=S_min+2k,
    A_w(q)=1.

Therefore the gap on this SAME original input is exactly

    inf_(aligned z) W(z,x)-W(w,x)=2(m-q-k)>0.         (AD4)

This proves that there is NO aligned z with W(z,y)<=W(w,y) for every
two-sorted input y of that length. The witness x works simultaneously
against ALL aligned words, even if z is chosen separately for each N.
It is stronger than merely finding incompatible scalar actions or
different asymptotic slopes.

For example k4 gives L81,q245. At N500 (m250), word
(245,81,27,9,3,1) costs950 moves on the explicit x; EVERY aligned competitor
costs at least952. The aligned ternary word(243,81,27,9,3,1) attains952.
At larger m the exact advantage grows as2(m-249).

## AD4. What this excludes, and what it does not

The proposed all-input, cost-nonincreasing normalization from arbitrary
prefixes to multiples of a forced suffix scale is FALSE. This remains
false even when the original word already has that literal ternary suffix.
One cannot apply the exact aligned capacity recursion to every word by
asserting such a normalization.

The proof does NOT exclude an aligned replacement that only improves the
WORST over inputs, nor one under additional genuine near-optimality
hypotheses. Indeed at m770 the word(245,81,27,9,3,1) has worst moves4947
(attained by the template at j123), whereas the aligned ternary word has
worst4300. Thus the family above is not an improvement of the finite
minimax frontier and does not contradict a possible weaker minimax
normalization. The nonaligned word pays its advantage at q with much
higher fees at other starts. This distinction is material.

The same-input theorem concerns successful moves. The ordinary verifier
also records comparisons/scans, but no all-aligned comparison optimum is
claimed. General input sorting, all divisor atoms, prefix acquisition,
cross-rank congestion and whole-history matching remain unresolved.

## AD5. Independent checks

`verify_root_oct28_fold_alignment_domination.py` imports no existing
solver. It checks15 original profile identities,320 coarse competitor
words across k2,...,6,640 strict same-input inequalities, and192 literal
complete-insertion histories including both even and odd lengths. The
minimum is independently attained by the ternary coarse word. All pass.
The universal competitor quantifier follows analytically from AD2 and
a>=1, not from enumerating these320 words.

Numerical calibration at k2,3,4 gives respectively N64,174,500 and
original/minimum-aligned moves80/82,272/274,950/952. Their concrete ternary
competitor comparison counts differ by5 and scans by2, but this finite
observation is not substituted for a universal comparison theorem.
