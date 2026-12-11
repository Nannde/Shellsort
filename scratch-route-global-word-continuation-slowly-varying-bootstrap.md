# The paid bootstrap also preserves a loglog-factor gain

2026-10-17, conditional consequence of Root's paid compression bootstrap.
No acquisition fee or new Shellsort upper is asserted here. This keeps
the pass-count consistency restriction quantitatively precise.

Suppose a uniformly paid compression prefix fromFix(q,q+1) establishes
conductorO(q^a), a<sqrt2, and has actual per-key move price

    p(q)=O(log²(q+2)/(loglog(q+e^e))^delta), delta>0.

Use Root's bounded-log-ratio q-subsequence construction and choose
a<s<sqrt2 and constantk sufficiently large thatK1(s/k)^2<1. Its true
ordinary all-N recurrence has bounded coarse-cell coefficientK1+o(1),
source n=ceil(q^s), and paid finite window paddingo(n). For

    F_delta(N)=log²(N+2)/(loglog(N+e^e))^delta,

the exact limiting ratio is

    F_delta(n)/F_delta(N) -> (s/k)^2,

because loglog n/loglog N tends to1. The strict coefficient margin
therefore permits the same strong induction as the fixed-logpower
bootstrap, yielding actual movesO(NF_delta(N)). All parent acquisition
and source reconstruction terms remain those in Root's real recurrence.

If the prefix ALSO has at mostO(F_delta(q)) formal passes, the same
source construction gives formal passcountO(F_delta(N)): count every
coarse macro at its full finite word length, usingK1 rather than a
move-specific active-boundary discount. The complete ordinary family
then hasC<=W+N*passcount=O(NF_delta(N)).

The known Poonen comparison lower thus forbids these simultaneous
conditions fordelta>2. It also forbids any fixed logpowerb<2 prefix
passbound with that small conductor. It does NOT forbiddelta in(0,2],
including a single loglog-factor improvement. Thus 'few passes cannot
give a strict fixed-power gain' must not be enlarged into 'no little-o
log² pass compression can help'. A successful many-low-move prefix
need not have any short passcount and is unaffected by this restriction.
