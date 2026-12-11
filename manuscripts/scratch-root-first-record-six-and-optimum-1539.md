# Capacity five, normalized first-record deficits, and exact merger optima through length1539

2026-10-11. Root complete bounded certificate. No Lean or universal all-N optimum claim. The unrestricted Shellsort matching objective remains open. This note adds a new exact interval to the earlier N459 theorem without modifying its frozen artifacts.

## 1. A careful critical-prefix consequence

At M121, peak budget5, complete backward enumeration of move-dominated normal words visits18,266,820 nodes. It accepts504 normalized words, all with the SAME terminal curve on0,...,121: balanced-ternary weight T(e), of area405. Different normal words may be equivalent only on that radius; this enumeration does not assert global equality of their cost functions.

For an arbitrary original word with peak<=5 on this radius, the proved normal-form deletion produces a terminal curve A_normal<=A_original pointwise, still within budget. Therefore the valid all-word conclusion is

    max_(0<=e<=121) A_original(e)<=5
       implies A_original(e)>=T(e) for0<=e<=121,
       and sum_(e=1)^121 A_original(e)>=405.

We do NOT claim that every unnormalized original curve is exactly T; the normalized enumeration alone would not justify that stronger statement. The known rigidity through height4 retains its earlier independent all-subset certificate.

## 2. First-record six on normal words

Normalize a candidate word for the actual length2m or2m+1 using terminal move domination on all its feasible rank edges, so every input's moves weakly decrease. Nonterminal odd gaps are separated by at least4. The initial-gap bound used for this global normalization depends on m.

For such a word, let i be its first edge of fee6. Capacity5 gives i<=122. Positivity, unit slopes and parity imply i is even and i>=6. On tested edges0,...,i, every gap>=2i+1 is inert and can be cropped. Crucially, gap2i-1 is RETAINED in this record search: dominating it only on the smaller test radius could change costs on the actual larger input, and it need not have been deleted in the global normal form. Cropping preserves the separation condition among the remaining gaps.

For each even i=6,...,122, the backward solver uses the exact nonconstant budget b(e)=5 for e<i and b(i)=6. A candidate is accepted only when all prefix fees are at most their budgets and the last fee equals6. The first-bad pruning is valid for this budget too. The normalized gap range is3,...,2i-1, with spacing at least4 except terminal1. The canonical global cost congruence permits exact duplicate-state merging.

All59 first-index cases are completely exhausted. The largest first-record deficit is

    6*i-sum_(e=1)^i A(e) <=321.

Equality occurs at i122 for the pure-three word. The unmerged and quotient searches independently agree on the maximal deficits. The inequality is stated for the globally move-dominated normal class; a separate all-raw-word first-record claim is neither needed nor made.

For any original word and m>=122, its no-more-expensive normalized word has this first record i. The explicit rankpath template at i gives normalized worst moves at least6m-321, so the original word's worst is at least that too. Thus the resulting worst-move lower covers all legal common words, arbitrary order, repetitions and pass counts.

## 3. Exact interval through m769

The proven universal lower lines now have intercepts

    D_1,...,D_6 =0,1,6,25,92,321.

The fixed pure-three word's exact envelope attains their maximum until the next line7m-1090 takes over. That crossing is at m769. Therefore for every m=floor(N/2)<=769 the two-sorted move optimum is the earlier piecewise function through m229, extended by

    beta_(2,W)(N)=6m-321, 230<=m<=769.

Equivalently the last two ranges are5m-92 for68<=m<=229 and6m-321 for230<=m<=769. The tie at229 is consistent with both formulas. Even/odd lengths have the same worst moves, so this determines every N<=1539.

At m770 the certified lower is4299 while pure-three upper is4300. The optimum there is NOT asserted. Proving all higher ternary capacities/deficits or finding a different upper remains a genuine missing task.

## 4. Exact moments do not share one pointwise optimizer

The canonical terminal profile has a rational edge-fee generating function, but optimizing a weighted low-fee partition is different from optimizing its worst rankpath. For example at radius7 and t=1/2, the symmetric edge partition1+2sum_(e=1)^7 t^(A(e)) is23/4 for(7,3,1), compared with5 for the pure-three word(9,3,1). Their worst-move functions at m7 both equal15. Thus even a move-optimal pure-three word need not maximize this exponential low-fee statistic.

For M=2^h-1, the descending Mersenne word has positive-edge partition including zero exactly(1+t)^h: each new fold reflects the previous complete center with one extra fee. This infinite identity is a calibration, not a competing worst-move upper or an extremal partition theorem. The full permutation risk ensemble additionally depends on rankpath occupation; the edge moment alone is not a replacement.

## 5. Audit boundary

The new verifier compiles and runs the complete reverse certificates, independent of the prior forward implementation. It cross-checks small normal forms without memoization, checks all59 deficit witnesses by literal signed-fold arithmetic, compares unmerged and merged deficit maxima on a bounded differential range, and runs optimal input templates through actual insertion for even/odd sizes. It checks769 lower-envelope/pure-three equalities, including transition and endpoint cases. The raw earlier proof/verifier/audit files remain frozen.

These results give a larger exact interval and a general terminal-cost quotient, not the final all-schedules Shellsort complexity. The long-term goal remains active.
