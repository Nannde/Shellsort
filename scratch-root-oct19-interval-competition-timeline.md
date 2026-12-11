# Interval competition on one timeline

2026-10-19. A proved elementary sublemma for the live global threshold-field investigation. It is not a Shellsort total-cost theorem and does not establish external monotonicity of the proposed field. No frozen registered file is changed.

Let intervals have integer start times in \(0,\ldots,T-1\), at most one interval per start time, and ends in \(1,\ldots,T\). Write an interval as \([i,e_i)\), its length as \(l_i=e_i-i>0\), and let \(b_i\) count earlier intervals still active immediately before time \(i\). Then

\[
 \sum_i\log\left(1+\frac{l_i}{b_i+1}\right)\le T.
\]

Indeed the contribution of interval \(i\) is at most
\(\sum_{s=1}^{l_i}(b_i+s)^{-1}\). At time \(t=i+s-1\), the actual active population \(A_t\) is at most \(b_i+s\): only the intervals active at entry, the present interval, and at most one newly starting interval per intervening time can be present. Thus the preceding summand is at most \(1/A_t\). Summing over intervals at each time gives at most one. Empty times contribute zero.

An immediate permutation version is useful. For a permutation \(p\) of \(0,\ldots,q-1\), let

\[
 D_i=\#\{j\ge i:p_j<p_i\},\qquad
 B_i=\#\{j\ge i:p_j<i\}.
\]

For \(p_i>i\), \(D_i-B_i\le p_i-i\), while \(B_i\) is at least the number of earlier intervals \([j,p_j)\) active at \(i\). Consequently

\[
 \sum_{p_i>i}\log\frac{1+D_i}{1+B_i}\le q.
\]

This pays one side of the candidate field by taking the threshold at the \(i\)-th ordered right key, since vertical order \(L_i<R_i\) bounds the eligible source numerator by the right-key permutation numerator. It does not pay the opposite side under that same threshold field. Selecting the mirrored field separately and summing would violate the requirement of one shared threshold field; that bridge remains open.

The candidate field also is not monotone under arbitrary real external left decreases/right increases. The live transport branch supplied an explicit ordinary counterexample, so no robust rectangle-service conclusion is drawn from this lemma. The target is the complete bank's actual whole-color drift and a simultaneous two-sided initial budget.
