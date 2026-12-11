# A sharp nonmatching three-pass conditional budget from a 56-state rank potential

2026-10-14. This establishes an all-length, same-input conditional suffix
bound beyond the one-exchange matching regime. It reuses the normalized
rank-count graph and exact marked-threshold transition developed earlier
in `scratch-root-residue-congestion-potential.md`, together with the
whole-word common-rank interface. The graph, max-cycle, and potential
tools are classical; no priority claim is made. The new certificate is
independently checked using physical binary sets rather than importing
the old map or any optimizer. No Lean verification.

## The result

For any finite genuine permutation x sorted at gaps4 and5, run the fixed
suffix (3,2,1). For N>=4,

    W_(3,2,1)(x) <= floor(7N/5),
    C_(3,2,1)(x) <= floor(7N/5)+3N-6.

The leading coefficients are sharp over this anchored domain:

    max_(Fix4,5) W_(3,2,1) = (7/5)N+O(1),
    max_(Fix4,5) C_(3,2,1) = (22/5)N+O(1).

The O(1) deficits are proved by an explicit sequence of actual original
inputs, not inferred from graph cycles alone. A large enough instance of
that sequence contains an insertion at gap3 which shifts twice; this
suffix does not belong to the all-pass one-exchange class.

The same theorem scales to entries sorted at4d and5d and suffix(3d,2d,d).
The residue classes modulo d are independent. Thus moves <=7N/5, and for
N>=3d comparisons <=7N/5+3N-6d. The scaled suffix ends d-sorted, rather
than globally sorted when d>1. None of these statements pays to establish
the anchored entry conditions.

## Exact state and fee, with one common original rank path

At a rank cut, smaller ranks of a4-sorted input occupy prefixes in the
four physical residue chains. Write their lengths a=(a0,a1,a2,a3).
The gap5 condition is equivalent to

    a_((r+5) mod4) <= a_r+floor((r+5)/4), r=0,1,2,3.

Remove a common minimum to normalize. The admissible nonnegative vectors
with minimum0 have coordinates<=4, and there are exactly56. A next
original rank of residue color r occupies physical position z=r+4a_r;
increment a_r, require admissibility, and normalize again. There are140
legal directed rank edges.

For a state a form the exact smaller-rank set

    B(a)={r+4j:0<=r<4,0<=j<a_r},

and mark z. At each actual suffix gap q:

1. Charge the number of smaller keys in B strictly to the right of z on
   its q-chain. This counts inversions by their **larger endpoint**.
2. Sort B and B union{z} as binary sets along every q-chain. Their
   difference is one position; it is the marker's actual output site.
3. Continue the same marker and smaller set into the next gap.

Let G(a,r) be the total of those actual inversion credits over(3,2,1).
Summing G along an original rank-revelation path counts every exchange
once at its larger endpoint and preserves the whole-word source. This
is a different endpoint convention from §306's smaller-endpoint fee,
and the two are not identified rank by rank; their whole-input totals
are the same actual moves.

Adding s to all four a-coordinates puts the initial low keys on the
physical prefix[0,4s) and shifts the unknown tail by4s. That low prefix
stays full under each complete pass, while the tail undergoes the
translated pass. Consequently the marked larger-endpoint fee is invariant
under common translation. This justifies using normalized states even
when the original array is long. The verifier checks this identity at
four positive shifts on every edge; the all-shift argument is prefix
padding, not finite extrapolation.

## The integer potential and exact upper

The saved56-state certificate assigns an integer H(a) satisfying

    5 G(a,r) <= 7+H(normalize(a+e_r))-H(a)

on every one of the140 edges. Its values are in[-7,6]. The origin
(0,0,0,0) and all possible normalized terminal count states

    (0,0,0,0), (1,0,0,0), (1,1,0,0), (1,1,1,0)

have the same H=4. Therefore every finite input rank path telescopes to
5W<=7N, with **zero endpoint correction** for every N modulo4.

All potential values and the edge definition are explicit in
`scratch-root-anchor45-nonmatching-selected-certificate.json`. The
standalone verifier enumerates all admissible states independently from
the inequalities, reconstructs every fee using actual physical sets,
and verifies every integer potential inequality. Floating LP output was
used only in discovery, never as the proof of the bound.

For the first pass alone a separate56-state integer certificate proves
W3<=4N/5, again with zero terminal corrections. Combining that bound
independently with the two following matching bounds would pay9N/5:
after3,4,5, the gap2 pass has only distance2 inversions, and after2,3
the unit pass has only adjacent inversions; each costs at most N/2.
The joint whole-word certificate pays7N/5 instead, saving2N/5 from this
valid independent-stage budget. This comparison does not claim that
those coarse bounds are the individually exact stage maxima under every
retained constraint.

## An actual infinite family attaining the joint density

Use original-rank color word

    [2] + c^t + [0,1],
    c=(3,0,3,0,1,0,1,0,1,2,1,2,1,2,3,2,3,2,3,0).

A color r places the next rank into the next unused site of residue r
modulo4. Every prefix satisfies the admissibility inequalities. The
cycle starts at normalized state(0,0,1,0), visits20 legal edges, has
five occurrences of each color, returns to the same normalized state,
and accumulates exactly28 move credits. The initial color2 costs0.
After t cycles the unnormalized counts are(5t,5t,5t+1,5t), covering
physical sites through20t+2 except20t and20t+1. The final colors0,1
fill precisely these two holes, with respective suffix fees1 and1.
Thus a genuine contiguous permutation of length N=20t+3 is obtained,
sorted at4 and5, with actual moves

    W3=16t, W2=8t+1, W1=4t+1,
    Wtotal=28t+2 = (7/5)N-11/5.

The first pass has3 nonroot prefix-minimum records, the second has2,
and the third has0; these follow from the explicit finite boundary keys
and the repeated monotone translated color cycle. Exact scans total
3N-6=60t+3. Therefore

    Ctotal = (28t+2)+(60t+3)-5 = 88t
           = (22/5)N-66/5.

These exact fees and the fixed initial records are also independently
replayed on complete actual arrays for nine values t up to100. The
general family formulas come from the explicit legal cycle, common
translation of its rank fees, and the two terminal fillings.
For arbitrary lengths, append larger keys to the next shorter family
length; at most19 additional positions alter the moves/comparisons
by a bounded amount, so the stated sharp O(1) asymptotics hold for all
large N, not just the subsequence20t+3.

At scale d, put disjoint consecutive rank intervals into the d residue
classes and place this same family inside each class. On one global
input of length d(20t+3), the complete3d/2d/d passes have d times all
the stated costs, proving the same normalized sharp leading rates.

## What this advances and what remains

This gives an explicit same-input temporal certificate with a real
linear saving against a stagewise budget, in a domain admitting two-shift
insertions. It demonstrates that exact normalized rank potentials can
handle nonmatching transitions, rather than only the matching cases of
§338. It is a conditional local result and supplies no sub-Pratt uniform
whole-sort bound. A useful final construction still needs a sequence of
such domains with affordable entry costs and a bound on their combined
multiscale potentials as the anchor dimension grows.

Independent audit:56 states,140 whole-word edges,140 first-pass edges,
560 translated edge-fee checks; all47378 genuine anchored arrays at
N5,...,11 with142215 total literal pass checks including the actual
periodic and scaled families;18 scaled actual instances; a genuine
gap3 insertion with exactly two successful exchanges. The verifier
does not import SciPy, the old normalized map, or the discovery script.
No final complexity claim follows from these fixed-anchor results.
