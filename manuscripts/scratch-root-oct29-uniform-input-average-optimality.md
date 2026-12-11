# Information-theoretic optimality of the uniform-input secondary result

2026-10-29. The audited dyadic construction already gives a deterministic
strictly decreasing word w_N with uniform original-input expected
TOTAL=Theta(N log N). The matching lower order for the secondary objective
is elementary and applies to EVERY fixed input-independent Shellsort word.

A fixed complete-insertion word is a deterministic comparison decision tree
whose leaves must distinguish all N! permutations. Under the uniform input
law, the leaf depth is the actual key-comparison count (failed and successful
comparisons are both counted). The entropy bound for a binary decision tree
therefore gives

    E_X C(w_N,X) >= log_2(N!).

Since TOTAL=W+C+scans >= C,

    E_X TOTAL(w_N,X) >= log_2(N!)
      = N log_2 N - (log_2 e)N + O(log N).              AVG1

Thus the existence theorem in dyadic-shellsort-average/06-main-theorem.md
is order-optimal over all deterministic input-independent words for uniform
original permutations, even though its selected word is defined by finite
Fubini/lexicographic minimization rather than an efficient selector. This
lower is about the secondary INPUT-average objective only; it gives no
worst-case moves or comparisons lower beyond the standard information bound.
