# Exact pure-three record envelope and its second-order asymptotic

2026-10-11. Root independent proof and audit of the agent conditional variational findings. Original agent notes and audits remain frozen, including their formatting defects. This note supplies a complete signed-ternary argument and precise maximizer convention. No Lean or universal odd-word optimality claim.

For any nonnegative profile A(1),...,A(m), let V(j)=sum_(e<=j)A(e)+(m-j)A(j). If i is the first index of the maximum K of A on [1,j], then

    V(i)-V(j)=sum_(e=i+1)^j(K-A(e))+(m-j)(K-A(j))>=0.

The inclusive endpoint is correct. An equivalent disjoint version uses the sum through j-1 and coefficient m-j+1. Thus the exact worst functional needs only first-record positions of the fee profile. This lemma uses no realizability or Lipschitz assumption and does not itself bound all profiles.

For the fixed descending powers-of-three word ending in 1, centered division successively recovers the unique balanced ternary digits in {-1,0,1}. Reversed processing gives the same absolute digit count: after a fold the sign reflection preserves all remaining digit weights. The action H(e) is therefore exactly the number of nonzero balanced digits. It obeys H(3u)=H(u), H(3u+1)=H(u)+1, H(3u+2)=H(u+1)+1.

A positive number with leading balanced digit at exponent h has value at least 3^h-sum_(i<h)3^i=(3^h+1)/2. If H(e)>=k, its leading exponent is at least k-1. Conversely e=j_k=(3^(k-1)+1)/2 has leading +1 followed by k-1 negative digits. Hence the first occurrence of fee k is exactly j_k.

The interval [-(3^(k-1)-1)/2,(3^(k-1)-1)/2] contains every (k-1)-digit balanced word exactly once. For each coordinate, exactly 2*3^(k-2) such words have a nonzero digit. By evenness, its positive half has total action (k-1)3^(k-2). Adding e=j_k of fee k gives

    sum_(e=1)^j_k H(e)=(k-1)3^(k-2)+k,
    D_k=k*j_k-sumH=((k+2)3^(k-2)-k)/2.

For k=1 take D_1=0 separately. Record reduction now proves the exact envelope

    V_3(m)=max_(k:j_k<=m)(k*m-D_k).

Successive intercept differences are Delta_k=D_(k+1)-D_k=((2k+7)3^(k-2)-1)/2, with Delta_1=1. They increase strictly. Among active records, a maximizing k is where Delta_(k-1)<=m<=Delta_k, allowing ties and an active boundary. Equivalently, if Delta_l is the last increment not exceeding m and the next record is active, its index is l+1; the last increment index itself is not the maximizing record index.

For large m, this active boundary does not intervene: at the optimizing scale Delta_k=Theta(k*3^k), while j_k=Theta(3^k). Thus k=log_3 m-log_3(log m)+O(1), and D_k=O(m). The sharp family asymptotic is

    V_3(m)=m[log_3 m-log_3(log m)]+O(m).

The logarithm inside the second log can use any fixed base, changing only the O(m) term. In particular the pure-three family has Theta(m log m) worst moves. This does not prove pure-three is optimal among all fixed odd words. Pointwise domination is false: (5,1) has fee 1 at edge5 whereas H(5)=3.

The Root verifier independently checks balanced digits against fold trajectories, all-j versus record-only maxima, the exact prefix sum and intercept formulas, active maximizing records, and arbitrary nonnegative profile record reduction. It also captures the prior agent audit and compares its parsed result exactly without overwriting it. The prior audit is only credited for its actual finite scans and recurrence checks; the new closed-form checks belong to this Root audit.
