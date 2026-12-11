# Exact nested-divisor moment support and stronger complete-word occupation

2026-10-17. Forward research, unregistered scratch. No frozen imports or
writes. Not Lean verified. This strictly improves the whole-Pratt cut
bound in scratch-route-all-n-pratt-cut-occupation.md, while preserving
the distinction between binary-cut / rank-span work and ordinary W.
It is an all-state analytic theorem, not a small-state extrapolation.

## 1. One-sided cyclic variance has an exact simplex bound

Let z_0,...,z_(e-1) be real values, cyclically indexed, satisfying
z_(j+1)-z_j<=g. Then

    Var_uniform(z) <= g^2(e^2-1)/12.                 (1)

After subtracting the mean, write the nonnegative deficits
d_j=g-z_(j+1)+z_j, whose sum is eg. This centered polytope is the
affine image of the simplex d_j>=0, sum d_j=eg. Its vertices have one
deficit eg and all others zero, hence cyclically shifted staircases
g*(0,1,...,e-1), centered. Variance is convex, so its maximum is their
common variance g^2(e^2-1)/12. This proof covers real values and any
cyclic relabeling, not just integer test points.

## 2. Exact variance support for a telescopic retained semigroup

Let S=<g_0,...,g_k> be cofinite, q=g_0, and set

    d_i=gcd(g_0,...,g_i), d_0=q, d_k=1,
    e_i=d_(i-1)/d_i >1.

Assume the generators are telescopic in the precise form needed here:
e_i*g_i is a nonnegative integer combination of earlier generators,
and the canonical Apéry set modulo q is the box

    w_r = sum_(i=1..k) c_i g_i, 0<=c_i<e_i,

one box value for each residue r. The usual nonnegative carry proof
establishes this condition for the smooth and compound sequences below;
it is not asserted for arbitrary generators merely from gcd data.

An S-held q-chain LOW ideal has boundary positions

    beta_r=r+q*a_r, 0<=r<q.

For every held generator g_i, its actual boundary inequalities are

    beta_((r+g_i) mod q) <= beta_r + g_i.            (2)

Then the exact all-state support is

    sup Var_uniform_r(beta_r)
       = sum_(i=1..k) (e_i^2-1)g_i^2/12.           (3)

Upper proof: use the nested residue sigma-fields r mod d_i, from the
finest d_0=q down to d_k=1. Let m^(d) be the conditional means of beta.
Translation by g_i permutes the e_i subclasses mod d_(i-1) inside each
class mod d_i in a single cycle, because gcd(g_i,d_(i-1))=d_i. Averaging
(2) over a fine class gives the same one-sided bound on its conditional
mean. Applying (1) in each coarse class yields

    Var(E[beta | r mod d_(i-1)])
      - Var(E[beta | r mod d_i])
         <= (e_i^2-1)g_i^2/12.

These are the TRUE orthogonal martingale variance differences of one
shared boundary vector. Sum over i; the two endpoints are Var(beta)
and zero. No independent per-level maximizer is selected.

Attainment: beta_r=w_r is a genuine S-held boundary, since
w_(r+s)<=w_r+s. The box-to-residue map is bijective, so for a uniform
residue its digits c_i are independent uniforms on 0,...,e_i-1 even
when the residue GROUP itself is cyclic and is not a CRT direct product.
Its variance is precisely the right side of (3). Thus one actual state
simultaneously attains all the martingale upper bounds.

This extends the earlier CRT variance tensorization to cyclic carry
systems. The upper proof is a conditional-mean argument on actual
physical divisors; independence is used only for the explicit attainer.

## 3. Exact binary moment and an ordinary attainer

For an actual finite q-sorted LOW ideal with tau=sum a_r, direct
expansion gives

    M=sum_r[r*a_r+q*a_r(a_r-1)/2]-tau(tau-1)/2
     = Var(beta)/2 - (q^2-1)/24.                   (4)

Hence the exact intrinsic maximum over ALL finite S-held binary inputs,
with no fixed N imposed, is

    G(S) = [sum_i(e_i^2-1)g_i^2 - (q^2-1)]/24.    (5)

In the telescopic box setting it is an integer. Formula (5) is also an
upper for EVERY finite N, but its attainer may need more than N sites;
finite-size equality is not claimed when N is too small.

For the Apéry boundary, a_r=(w_r-r)/q>=0 and min a=0. Let
T=sum_i(e_i-1)g_i and c=T-q+1 be the conductor. All LOW sites lie below
c, because the largest LOW site is max_r(w_r-q)=c-1. The binary input
of length c with LOW exactly at r+q*j for 0<=j<a_r is a literal attainer.
It has c/2 LOW keys. To obtain distinct ordinary keys, assign increasing
low ranks to the LOW positions and increasing high ranks to HIGH sites;
all S-orders remain true, and the selected numeric cut still has moment
G(S). Thus this is an ordinary numeric construction, not merely an
abstract variance point or a free output distribution.

## 4. Smooth-threshold Pratt prefixes and their exact leading support

For S_h=<2^a3^b >= h>, use the frontier in the preceding research note:
g_b=2^a_b3^b, a_b minimal giving g_b>=h, from pure 2-power q to pure
3-power. Consecutive a_b decrease by 1 or 2. The ratios e_b are therefore
2 or 4. The nonnegative carry relation e_b*g_b=3*g_(b-1) proves the
telescopic hypothesis, so (3)--(5) apply without a q-state array.

In particular,

    G(h)= [sum_b(e_b^2-1)g_b^2-(q^2-1)]/24,
    G(h)=[1/(2 ln2 ln3)+o(1)] h^2 ln h.            (6)

For the asymptotic, let theta=log_2 3, beta=2-theta, and
u={log_2 h-b theta}. Away from the O(1) boundary terms, g_b/h=2^(1-u).
The summand (e_b^2-1)g_b^2/h^2 is

    3*4^(1-u),  0<u<=beta;
    15*4^(1-u), beta<u<1.

Its circle average is

    [12(1-4^-beta)+60(4^-beta-1/4)]/ln4
       =12/ln2, since 4^-beta=9/16.

The same uniform-in-starting-phase irrational-rotation argument as in
the conductor note gives B~ln h/ln3 terms with that mean. The q^2
subtraction is O(h^2), proving (6). Numerically h=1024 gives exact
G=4,902,535; the earlier conductor-square stock was floor(18090^2/4),
over sixteen times larger. This numeric comparison is illustrative;
the all-height improvement is the log h versus log^2 h exponent.

A convenient completely explicit bound is

    G(h)<=6h^2 ceil(log_2 h), h>=2; G(1)=0.         (7)

Indeed there are at most ceil(log_2 h) nontrivial digits, every e<=4,
and every g_b<3h. Then Var<=15*9h^2/12 per digit, and G<=Var/2<6h^2
per digit. The omitted -(q^2-1)/24 is nonpositive.

## 5. Improved complete-word cut occupation

Use the exact actual-history identity and running-record Abel envelope
from scratch-route-all-n-pratt-cut-occupation.md. For the complete
numerical-descending Pratt word P_N and ANY ordinary input x, replace
its conductor-square checkpoint stock by the stronger support (5):

    K_tau(P_N,x)
       <= M_tau(x)/g_first
          +sum_(successive g>g') min(M_tau(x),G(g))*(1/g'-1/g). (8)

Here K counts actual successful swaps crossing that one numeric cut;
every pass starts from the actual earlier output. There is no resetting
of a cut state and no summation of independently optimized stage costs.
Because consecutive Pratt gaps have ratio at most 2, (7) and Abel give

    K_tau(P_N,x)=O(sqrt(M_tau(x)*log(M_tau(x)+2))).  (9)

For an explicit integer version, put b=bit_length(M+1). If M/b<4, use
K<=M<2sqrt(Mb). Otherwise choose H=floor(sqrt(M/b)), so H>=sqrt(M/b)/2.
The passes with g>=H cost at most M/H<=2sqrt(Mb). In the remaining tail,
the preceding gap is at most twice the current gap. All logarithms in
(7) are at most b; their initial tail stock divided by its first gap is
at most 24Hb. The remaining Abel terms are at most

    6b sum g^2(1/g'-1/g) <=12b sum(g-g') <=12Hb.

Thus K<=38sqrt(Mb), and the conservative implemented bound
64 ceil(sqrt(Mb)) is valid for all lengths and all actual initial M.
As before, M<=N^2/4 and g_first>=N/2 handle the top boundary honestly.

Consequently:

* Every binary-input complete Pratt execution has successful moves
  O(N sqrt(log N)). Its actual comparison / scan total still contains
  Theta(N log^2 N) compulsory scans.
* For every ordinary distinct-key input, the SAME entire execution has
  sum_(actual successful pairs A>B)(A-B)
  <=sum_tau O(sqrt(M_tau(x)*log(M_tau(x)+2)))
  =O(N^2 sqrt(log N)).
* Its occupation of numeric spans at least R is therefore
  O(N^2 sqrt(log N)/R), with source-sensitive refinements retained.

These statements do not bound ordinary unweighted W by N sqrt(log N).
Small-numeric-span exchanges remain the missing main occupation. The
known descending-record ordinary lower omega(N log N) is unaffected.

## 6. Verification and ongoing final-goal research

Pure module: scratch-route-all-n-telescopic-moment.py.
Verifier: scratch-route-all-n-telescopic-moment-verify.py.
Dedicated audit: scratch-route-all-n-telescopic-moment-audit.json.

Final exit 0: 600 exact rational cyclic-simplex variance checks; 120
ordinary binary support attainers / 9899 literal Apéry coordinates;
46853 independently enumerated S-held binary inputs and 47 exhaustive
attained supports; 228720 actual numeric-cut checkpoint supports;
11280 complete-word stronger occupation bounds; 180 common-input
ordinary rank-span histories; 36 growing scalar envelopes; and one
thousand-bit exact support without a q-array. The variance/martingale/
digit-box proof gives all-size validity, not the finite checks.

This result is being retained as a whole-word joint budget, not used to
end the research round. The final ALL-legal-fixed-word ordinary moves /
comparisons matching problem remains ACTIVE. The next main obligations
are the small-span occupation and truly growing global constructions;
fixed tile constants and the present binary proxy alone do not solve it.
