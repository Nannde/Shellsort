# A schedule-independent endpoint-energy tradeoff from the comparison lower

PROVENANCE/STRENGTH CORRECTION: directly C_Q(x)<=W_Q(x)+B_Q implies
max_x W_Q(x)+B_Q>=L_N (coefficient1, not2). The endpoint proxy is not
needed for this consequence. All weaker formulas below remain true for
universally sorting words, but are not a new asymptotic result. This
cannot justify an O(NlogN) worst-moves AND O(NlogN) scans target.

2026-10-27. Solo, unregistered, not Lean verified. This is a consequence
of the primary comparison theorem and the exact joint endpoint proxy.

For any fixed legal gap word Q on N keys define its deterministic scan bill

    B_Q=sum_j (N-g_j)_+.

For an actual input x let E_Q(x) be the temporal joint endpoint energy

    E_Q(x)=sum_j (1/g_j) sum_t |p_(j,t)-p_(j-1,t)|,

with vacuous gaps contributing zero. Complete insertion gives

    W_Q(x)<=E_Q(x)<=2W_Q(x),
    C_Q(x)<=E_Q(x)+B_Q,
    C_Q(x)>=B_Q.                              ET1

Let L_N be a universal worst-case comparison lower. Poonen supplies

    L_N=c N (log N/log log N)^2

for sufficiently large N. For the particular input x attaining
C_Q(x)>=L_N, ET1 gives the same-input tradeoff:

    if B_Q<L_N, then W_Q(x)>=(L_N-B_Q)/2;
    if B_Q>=L_N, then C_Q(x)>=B_Q>=L_N.       ET2

Equivalently every fixed word satisfies

    max_x C_Q(x)>=max(B_Q,L_N),
    max_x W_Q(x)>=(L_N-B_Q)_+/2.              ET3

The same statement can be written without cases as the weighted lower

    2 max_x W_Q(x)+B_Q >= L_N.                 ET4

Thus any family with B_Q=O(N log N) has worst moves
Omega(N(log N/log log N)^2). This is a lower for the combined
move-plus-scan objective, not a move-only lower for unrestricted words.

The result handles arbitrary gap order, repetitions, vacuous gaps and
complete insertion chains because E_Q is taken on the literal actual orbit.
It is not a final move-only lower: a word may choose large B_Q and escape
the first branch, while comparisons/scans then pay that deterministic bill.
It also says nothing about uniform-original-input expectations.
