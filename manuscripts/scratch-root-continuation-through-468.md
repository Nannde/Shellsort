# Root continuation through §468

2026-10-16. Main/ledger/README/roadmap registered through §468; goal ACTIVE. Safe aggregate: 1065 paired unique formula tags, 1084 matching hashes, zero controls/mismatches. §§466–468 are not Lean verified.

## §468 negative boundary

For retained S={3,4}, target g=1, N=11, the Apéry holes below N are {1,2,5}, with weighted hole mass U=25. The exact maximum target-gap-1 moves over all S-sorted linear extensions is 12, not at least ceil(U/2). A literal witness is x=(1,0,5,3,2,8,6,4,10,9,7): gap 3 and gap 4 are zero-move passes, gap 1 pays 12 moves and 21 comparisons. Exact DP and literal insertion agree.

Across six retained families and exhaustive small two/three-generator sets there were 243 exact DP cases; six strictly violated 2*Wmax >= U. This proves static Apéry-hole mass is semantic image data, not a universal actual-traffic lower. Multi-generator constraints must be represented by the joint rank poset, endpoint Green energy, and inherited signed deficits.

## Current interface

§467 handles strict record-low gaps by reverse H-block sources with exact moves t I(H,g)+I(r,g). Non-record gaps must stay in §433''s same-modulus retraction and signed-credit graph. §468 shows why replacing that graph by a static hole sum is invalid. The next main task is a structural bound on the joint non-record signed occupation across scales, retaining comparison records and initial acquisition cost. Full all-schedule matching and uniform-random-original-input expected TOTAL remain open.


## Unregistered binary move exploration

Using the exact §273 fold/action functional and a small local search over strict descending odd-gap subsets, exploratory candidates were:
m=20: V=55, word (9,7,3,1);
m=32: V=103, word (21,9,7,3,1);
m=48: V=167, word (21,9,3,1);
m=64: V=231, word (63,61,27,21,9,3,1).
The ratios V/m are 2.75, 3.21875, 3.47917, 3.609375. Full odd descending words at the same m give 7.75, 12.25, 18.25, 24.25. This is only a heuristic search, not an upper or lower theorem; it falsifies any assumption that pure-three or full odd descending is automatically move-optimal at these scales. The exact fold theorem remains the authoritative evaluation, and the move-only binary asymptotic optimum is open.

## Signed-basis capacity boundary

A reverse signed-digit capacity argument alone does not construct a low-action word. An explicit multi-basis test used q=2n+1 for all n in a short interval together with multiples of B, at m=B^2. Although the inverse representations have O(sqrt(m)) basis size, the complete actual fold word has max edge action 2B-1 and worst functional about Theta(B*m). The unused intermediate gaps create real quotient action. Thus any constant-action binary construction must control every scheduled gap's actual orbit, not just provide sparse representations.

## Canonical signed-action oracle boundary

For a descending odd word, reverse recursion must allow signed quotients d and must enforce the canonical output condition |v| <= (q-1)/2 at each inverse q-step. With these two conditions, the inverse reachable set under action budget K exactly matches the forward fold action set for tested words (3,1), (9,3,1), (27,9,3,1), and a sparse eight-gap word.

Exact all-subset search through m=30 found the smallest maximum edge action needed to sort all binary edges: K=2 reaches m=4, K=3 reaches m=13, and K=4 reaches m=30. This is exploratory finite evidence only; no asymptotic extrapolation or registered theorem. It provides a correct combinatorial oracle for the next moves-only occupation proof.
