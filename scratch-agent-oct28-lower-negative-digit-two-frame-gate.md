# A second rotating frame constrains the negative digit-sum source

2026-10-28. An exact full-prefix compatibility gate for the signed source
being analyzed by root. Root owns the positive one-old-frame whole-row
lower; this note records why that lower cannot simply be exported through
two actual old frames. It is not a counterexample to the rotating word,
nor a general upper for its actual cost.

## NF1. The negative digit-sum source really holds the last old table

Fix constant B=2^t and current H=2^h, with actual mixed-radix digits at
places d_j=B^j. Let the immediately previous ratio be R_1>=2 and put

    rho_1=2R_1+3<B, lambda_1=rho_1-B<0.

Use the actual new odd frame c, related to c_1 at old anchor R_1H by
lambda_1 c=c_1 modulo H. Write S(u)=sum_j u_j for the actual mixed
digit sum of u=(c^(-1)i mod H), and choose one original raw field

    X(i)=i+a S(c^(-1)i mod H),    a>0.            NF1

No integer-bijection claim is needed: a finite restriction is stably
rank-refined ONCE to an ordinary permutation. The raw description then
follows that same ordinary execution.

For each old gap G_1,j=R_1H+(c_1d_j mod R_1H), adding it changes the
new-frame coordinate by lambda_1d_j. For a full current digit, if the
negative addition does not borrow, the digit sum decreases by exactly
B-rho_1. If it borrows, the current digit increases by rho_1 and the
higher integer decrements by one; that higher decrement decreases its
digit sum by at most one. The TOTAL digit sum then increases by at
least rho_1-1. Whole-period wrap only increases the digit sum further.

For a top partial radix b|B, the same bound follows from
b-(rho_1 mod b)<=B-rho_1. Thus uniformly over all physical phases,

    S(u+lambda_1d_j)-S(u)>=-(B-rho_1).

Consequently ALL genuine last-table old orders hold whenever

    a(B-rho_1)<=R_1 H.                           NF2

Root's carried digit-translation Lipschitz argument gives a genuine
whole-row lower on this source class, rather than separate per-pass
maxima. NF2 alone, however, does not give membership in the full earlier
prefix image.

## NF2. Two negative unit updates produce a positive wrap direction

Let the preceding older ratio be R_2>=2 and put
rho_2=2R_2+3<B, lambda_2=rho_2-B<0. Its old unit c_2 at anchor
R_1R_2 H obeys c_2=lambda_2 c_1 modulo R_1H. Reducing to the current
modulus gives

    c_2=lambda_2lambda_1 c modulo H.

Set delta=lambda_1lambda_2. Then

    0<delta<B^2.                                 NF3

Assume H>B^2, and consider the genuine older j=0 gap

    G_2=R_1R_2 H+(c_2 mod R_1R_2H)<2R_1R_2H.

Choose the actual physical phase i in [0,H) whose new-frame coordinate
is H-delta. Adding G_2 carries it to coordinate zero. The raw difference
is EXACTLY

    X(i+G_2)-X(i)=G_2-a S(H-delta).              NF4

Therefore a necessary condition for this source to hold even this ONE
older order is

    a S(H-delta)<=G_2.                           NF5

No comparison trace, free sort, input replacement, or per-row maximizer
appears in NF4. It is one physical forward pair of the original source.

## NF3. The upper digits make the obstruction quantitative

The mixed-radix complement identity gives

    S(H-delta)=sum_j(b_j-1)-S(delta-1).

Because delta<B^2, delta-1 uses only the first two full B-digits, so

    S(H-delta)>=sum_j(b_j-1)-2(B-1).

If H=B^m, this is at least (m-2)(B-1). With an arbitrary top partial
digit and m=ceil(h/t), it is at least (m-3)(B-1). In particular,
full-radix membership in the older frame requires

    a(m-2)(B-1)<2R_1R_2 H.                       NF6

For a chosen near-maximal last-table scale
a≈R_1H/(B-rho_1), NF6 forces m=O(R_2) when B/rho_1 is bounded away
from one. The intended production regime has m much larger than R_2,
so this particular constant negative field cannot carry the same
one-frame lower through the last two genuine tables without modification.

## NF4. Finite ordinary scope

At original length N>=(2R_1R_2+1)H, both physical sites in NF4 exist.
Stably ranking the original raw keys preserves every old order in NF2.
If NF4 is negative, its pair is a genuine ordinary inversion at gap G_2;
the ordinary input is not fixed by the complete earlier prefix.

This is an explicit compatibility restriction on a proposed hard source.
It does not preclude nonlinear digit interactions, nonconstant negative
coefficients, or a different word-dependent input satisfying all recent
frames. PC's bounded recent-frame reduction still leaves this genuine
joint-source problem; two frames already matter.

The independent fresh audit checks 202,752 genuine last-table phase
orders, six exact second-frame phase-pair formulas and 185 large-integer
parameter choices with a strict older-frame inversion. A literal
ordinary once-rank-refined case has N=4,608,H=512,B=8,R_1=R_2=2:
all four complete last-table passes are inert and retain 10,825 key
comparisons and scans, while the genuine older gap 2,049 performs
445 shifts, 2,685 comparisons and 2,559 scans. All checks completed
with exit code zero. The older pass is counted as a real operation;
its failure to be inert is not silently deleted from a proposed whole
word or treated as a global lower by itself.
