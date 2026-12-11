# Two boundary flags close the exact growing nondivisor (2,1) tail

2026-10-14. Root working alone. Analytic proof, with an independent exact
verifier; not Lean-verified. This closes the conditional formula left open
in §§154–156. The optimum over all Shellsort words remains open.

## Statement and the original input domain

Let k>=1, N=4k. On the set of permutations x simultaneously sorted at gaps
2k and 2k+1, the actual standard-insertion tail has the exact maximum

    max_x [W_2(x)+W_1(F_2 x)] = (7k^2-3k)/2.                 (A)

The upper uses the original input's rank order throughout. Let A_r be the
token at site r and B_r the token at site 2k+r, 0<=r<2k. The domain is exactly
the rank-order poset A_r<B_r, and A_{r-1}<B_r for r>0. These inequalities
come from the two physical gaps; no descending-layer normal form is assumed.

Write R=W_2(x), S=Inv(F_2 x). Let C count second-layer tokens of smaller rank
than first-layer tokens of the same parity. Let L_A and L_B count ascending
physical-index pairs within their respective layers and parity classes.
They are precisely the deficits from fully reverse order. Then

    R = 2k(k-1) - L_A - L_B + C.                            (B)

Define the much smaller loss

    L_0 = #{i>0: A_0<A_{2i}} + #{i>0: B_0<B_{2i}},  i<k.    (C)

Every counted pair is one of the ascending pairs in L_A+L_B, so
L_A+L_B>=L_0. We prove the stronger common-input certificate

    S+C-L_0 <= (3k^2+k)/2.                                  (D)

Thus (B) implies the upper in (A). Layer losses cannot simply be omitted:
the old boundary-carry family has S+C exceeding this right side by k-2.

## Rank path and its valid count relaxation

Select tokens in increasing rank order. Counts a,b,c,d respectively record
even A, even B, odd A, odd B. Set alpha=1 iff A_0 was selected, beta=1 iff
B_0 was selected. Every original path satisfies

    0<=beta<=alpha<=1,  0<=a,b,c,d<=k,
    alpha<=a, beta<=b, a-alpha<=k-1, b-beta<=k-1,
    b<=a, d<=c, d<=a, b<=c+beta.                             (E)

Indeed, same-index predecessors inject selected B into selected A of its
own parity. Each selected odd B also has a distinct even A predecessor.
Each even B except B_0 has a distinct odd A predecessor. The exceptional
predecessor release therefore occurs exactly when beta switches to 1.
B_0 also requires A_0, giving beta<=alpha. Availability of k-1 nonanchor
even tokens gives the two strengthened count caps in (E).

Each transition increments exactly one count and keeps (E) at its endpoint.
An ordinary even A pays loss alpha; an ordinary even B pays loss beta.
Selecting the actual anchor toggles its flag and has zero loss. Odd tokens
have zero boundary loss. Write delta=a+b-c-d at the source. Exact S rewards
are (-delta)_+ on either even category and (delta-1)_+ on either odd category.
Exact C rewards are b on even A and d on odd A, and zero on B categories.
The resulting path reward is exactly S+C-L_0.

To see the S formula literally, a new even token has sorted parity index
E=a+b and final site 2E. Of the O=c+d smaller odd ranks, exactly (O-E)_+
have their final sites to its right. A new odd token has final site 2O+1;
exactly (E-O-1)_+ smaller even ranks are to its right. Each ordinary inversion
is credited once when its larger rank is selected. These credits describe
the completed gap-2 output, and gap-1 insertion costs exactly S.

## An explicit discrete potential

The following base V is continuous and piecewise quadratic on all counts.
For delta>=0 use these three branches:

| cell | condition at an interior point | V |
|---|---|---|
| P | a>=c, b>=d | ac+ad-b^2/2+bc-c^2/2-d^2/2 |
| Q | a<c | ab-b^2/2+c^2/2+cd-d^2/2 |
| T | b<d | ac+ad-b^2+bc+bd-c^2/2-d^2 |

For delta<0 apply this same rule after exchanging (a,b) with (c,d).
The two strict alternatives cannot hold together when delta>=0, so the
branches cover the domain. They agree at a=c and b=d. Across delta=0,
the positive Q and exchanged negative T agree, and vice versa; at their
intersection both agree with P. These are polynomial boundary identities.

Define two continuous piecewise linear corrections

    H_0 = (a+c-|b-d|-|delta|)/2,
    H_1 = 2k-(a+c)/2-3|b-d|/2+|delta|/2,
    Phi_k(a,b,c,d,alpha,beta) = V + H_beta/2.                (F)

The potential needs only beta, although alpha remains necessary to bound
the loss reward and to enforce the legitimate anchor transition. Its
endpoint values are

    Phi_k(0,0,0,0,0,0)=0,
    Phi_k(k,k,k,k,1,1)=(3k^2+k)/2.                           (G)

We will establish, for every admissible transition s->z with reward w,

    Phi_k(z)-Phi_k(s) >= w.                                 (H)

This is an exact discrete inequality. There is no integral approximation,
asymptotic linear slack, or inference from a finite DP table.

## Ordinary transitions: complete difference table

For a unit edge, the three boundary expressions delta, a-c and b-d have
integer endpoint values and change by at most 1. None can change sign
strictly inside the edge. Choose the branch containing its midpoint;
continuity makes that branch polynomial valid at both endpoints. Strict
conditions below mean the midpoint satisfies the corresponding strict sign.

For fixed flags, subtract the exact reward from the exact unit increase of
Phi. Each row gives the residual in category order (a,b,c,d). These rows
are polynomial differences, not directional derivatives.

| sign/cell | beta | a residual | b residual | c residual | d residual |
|---|---:|---|---|---|---|
| positive P | 0 | alpha+c+d-b | c-b-1 | 1 | c-b+1 |
| positive P | 1 | alpha+c+d-b | c-b | 0 | c-b+1 |
| positive Q | 0 | alpha | a-b-1 | 2c+d-a-b+2 | 2c-a-b+1 |
| positive Q | 1 | alpha | a-b | 2c+d-a-b+1 | 2c-a-b+1 |
| positive T | 0 | alpha+c+d-b | c+d-2b-1 | 1 | c-d |
| positive T | 1 | alpha+c+d-b | c+d-2b+1 | 0 | c-d-1 |
| negative P | 0 | alpha | a-d | a+b-d | a-d-1 |
| negative P | 1 | alpha-1 | a-d+1 | a+b-d | a-d-1 |
| negative Q | 0 | alpha+2a+b-c-d+1 | 2a-c-d | 0 | c-d-1 |
| negative Q | 1 | alpha+2a+b-c-d | 2a-c-d+1 | 0 | c-d-1 |
| negative T | 0 | alpha | a-b-1 | a+b-d | a+b-2d-1 |
| negative T | 1 | alpha-1 | a-b-1 | a+b-d | a+b-2d |

For positive edges the S reward is 0 for a/b and delta-1 for c/d. For
negative edges it is -delta for a/b and 0 for c/d. Those source expressions
are valid even when an endpoint has delta=0: an odd positive edge starts
at delta>=1, and an even negative edge starts at delta<=-1.

Here is a uniform check that EVERY table entry is nonnegative:

* Positive P: b<=c+beta and alpha>=beta give the a and d bounds.
  A b-edge has b+1<=c+beta at its endpoint, giving c-b-1+beta>=0.
* Positive Q: on c-edges, midpoint a<c+1/2 gives a<=c at the source;
  b<=c+beta then gives 2c+d-a-b+2-beta>=d+2-2beta>=0.
  On d-edges a<c is unchanged, so a<=c-1 and b<=c+beta give
  2c-a-b+1>=2-beta>=1. The b column follows from b+1<=a.
* Positive T: a-edges have b<d, so c+d-b>=0. On b-edges b+1/2<d
  gives d>=b+1 and c>=d; hence c+d-2b-1+2beta>=1+2beta.
  On d-edges the endpoint d+1<=c pays c-d-beta>=0.
* Negative P: alpha>=beta, d<=a, and the d-edge endpoint d+1<=a
  directly give all entries.
* Negative Q: on a-edges c<a+1/2 gives c<=a, and d<=a; hence
  alpha+2a+b-c-d+1-beta>=alpha+b+1-beta>=0.
  On b-edges c<a is unchanged, giving 2a-c-d+beta>=1+beta.
  The d-edge endpoint gives c-d-1>=0.
* Negative T: alpha>=beta and d<=a handle a/c. The b-edge endpoint
  gives a-b-1>=0. On d-edges d+1/2<b gives b>=d+1, while the
  endpoint requires a>=d+1, so a+b-2d-1+beta>=1+beta.

The same fixed-beta table covers an A_0 selection: its source has alpha=0,
beta=0, its fee has no loss penalty, and Phi does not depend on alpha.
No penalty is incorrectly assigned to the anchor itself.

## The B_0 flag jump, including the exceptional carry

At any fixed counts with 0<=a,c<=k,

    H_1-H_0 = 2k-a-c-|b-d|+|delta|
            >= 2k-a-c-|a-c| = 2(k-max(a,c)) >=0.            (I)

The first inequality is the reverse triangle inequality for
delta=(a-c)+(b-d). Thus switching beta normally increases the potential.

For a B_0 selection whose endpoint still has b<=c, first perform its b
increment with beta=0. The ordinary beta=0 table pays this zero-penalty
step, and (I) pays the subsequent flag switch. Endpoint availability for
ordinary nonanchor B is not needed: the proof of the beta=0 table uses
only b+1<=a and b+1<=c in this case, not the k-1 nonanchor cap.

The only remaining case is an endpoint b=c+1. Its source has b=c,
and its endpoint requires a>=c+1, c<=k-1, d<=c. Both endpoint formulas
and the edge midpoint use positive P. Its beta=0 residual is exactly -1.
At the new counts, H_1-H_0=2(k-c), so Phi's flag jump is k-c. The entire
anchor edge therefore has residual

    -1+(k-c)=k-c-1>=0.                                    (J)

This pays the ACTUAL exceptional predecessor release, including its
integer correction. It does not discard the anchor order or turn the
boundary carry into an unrestricted +1 corridor.

Equations (H) telescope along the same original rank path. By (G) the
sum of exact rewards is bounded as in (D), completing the analytic upper.

## Equality, and the limits of this result

Use the closed all-k token rank word from §154:

    A_{2k-1}, A_{2k-3}, ..., A_1;
    (A_{2i}, B_{2i+1}) for i=k-1,k-2,...,0;
    B_{2k-2}, B_{2k-4}, ..., B_0.

Give tokens successive ranks in this word. All old arcs hold. Every layer
and parity class is reversed, so L_A=L_B=L_0=0; also C=0. Its parity word
is O^k(EO)^kE^k, giving S=(3k^2+k)/2 and R=2k(k-1). This reaches (A).
It also proves that the flagged COUNT relaxation itself has exactly the
same maximum reward for all k, since this true original path is feasible.

For arbitrary input to the full word Q=(2k+1,2k,2,1), the completed prefix
puts the actual output in this common fixed image, by preservation of
old sortedness. Its two passes cost at most 4k-1 moves. Thus

    (7k^2-3k)/2 <= max_x W_Q(x) <= (7k^2+5k-2)/2.           (K)

This improves the previous upper's linear slack and leaves the established
leading coefficient 7N^2/32 unchanged. It does NOT determine the exact
unconditional maximum: the prefix costs and the conditional tail maximum
have not been jointly optimized on the same preimage. Standard key
comparisons lie between moves and moves+12k-4 for this specified word;
their leading coefficient is likewise unchanged. No optimality over gap
words, balanced-constructor upper, or final complexity claim follows.

The useful methodological gain is precise: a finite labeled obstruction
can sometimes be compressed to boundary flags plus a small LOSS reserve,
with an exact potential on the shared path. Here four counts alone missed
the boundary release, while these two flags pay it without storing the
whole rank ideal. General nondivisor paid-prefix fibers and multiscale
stitching still need their own proofs.

## Independent verification

`verify_root_exact_flagged_nondivisor_tail.py` imports no old constructor,
potential laboratory, DP, or verifier. It independently derives V from
the old backward polynomial representation, checks all difference-table
identities symbolically, checks branch continuity, and checks admissible
integer transitions with exact arithmetic. It also uses literal gapped
insertion and ordinary inversion counts on original compatible inputs,
the closed equality family, saved original-DP witnesses, and arbitrary
four-pass inputs. The all-k proof is the table and inequalities above;
finite checks are independent diagnostics only.

The completed run passed 48 symbolic edge identities, 7 branch-continuity
identities and the exceptional anchor-birth identity; 276,913 admissible
count states and 1,150,326 exact integer edges, including 5,416 exceptional
anchor births; 1,838 original compatible inputs and their 57,052 rank-path
edges; all-k equality witnesses for k=1,...,64; and 256 arbitrary inputs
through the complete four-pass word. The count audit covers k=1,...,16
and k=20, and literal compatible inputs include every compatible
permutation at N=4 and N=8. The audit is
`scratch-root-exact-flagged-nondivisor-tail-audit.json`.
