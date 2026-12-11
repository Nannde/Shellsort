# Sharp exponential word risk already controls every non-negligible support atom

2026-10-18. Exact elementary interface for positive risk research. It
does not give a global Shellsort upper or lower. Its purpose is to state
what a proposed sharp uniform risk theorem would actually need to prove,
and to avoid treating it as a cheaper mean-to-fixed-word conversion.

Let R_N be ANY input-independent finite word distribution. Let W(w,x)
be actual successful insertion shifts on the same ordinary input x.
Suppose a proposed theorem says, uniformly over all x of length N,

    E_(w~R_N) exp(lambda_N W(w,x)) <= exp(A_N).       (RS1)

For EVERY support atom w with positive probability p_w, positivity of
the summand immediately gives

    max_x W(w,x) <= [A_N+log(1/p_w)]/lambda_N.       (RS2)

The word and its worst input may be chosen after fixing the distribution;
RS1 is uniform in x, so this use preserves its exact quantifiers. It
requires neither a union over N! inputs nor independence of input costs.

For the intended parameters

    A_N=O(NlogN), lambda_N=Theta((loglogN)^2/logN),

every atom with log(1/p_w)=o(NlogN) is ALREADY a deterministic all-input
word satisfying W=O(Nlog^2N/(loglogN)^2). An exponential risk proof at
this precision must therefore control all such support atoms, including
rare bad gap histories. A fixed small moment or an expected fee theorem
does not do this.

If a law makes at most P_N independent uniform choices from sets of at
most N gaps, every atom has p_w>=N^(-P_N). Thus for P_N=polylogN all
its atoms meet the condition above. This includes the temperature-word
type of construction with P_N=O(logN). Such a sharp risk theorem would
not merely extract one good short word: it would prove the same sharp
worst bound for EVERY supported short word. Any independent known
short-pass lower must be checked against that much stronger conclusion
before using this particular distribution as a risk target.

The positive choices left by RS2 are explicit: construct a support
whose non-negligible atoms all have the required deterministic quality;
allow enough genuine passes to meet the sharp pass-count constraints;
or formulate a weaker/truncated risk that can ignore bad atoms while
still proving a concrete deterministic selection certificate. Changing
the risk target must preserve the same actual word cost and cannot
reset the numerical input at a sampled checkpoint.
