# The paired support has genuinely costly full-prefix histories

2026-10-28. Exact ordinary-input construction for the new PN paired law.
It retains ALL earlier pairs, including their nondivisible companions.
Combined with PW it proves a sharp worst-over-support ceiling, NOT a
lower for every supported word and NOT the unrestricted minimax result.

## RP1. A deterministic target inside the actual production calendar

Use PN's fixed K=2^16,H=2^272 and its exact temperature recurrence
h_next=floor(K*h/(K+1))-2. For sufficiently large N let D be the largest
odd integer at most sqrt(N/(1024K)). Assume D>=H (an eventual condition).
Then

    1024K D² <= N <1024K(D+2)² <=4096K D²,
    D >= sqrt(N)/(64sqrt K).                        (RP1)

Let t be the index, starting at0, of the first temperature h_t<=32KD.
The first temperature is larger than that target. Since the cooling
ratio is at least alpha=1-2/K>1/2, it cannot jump below16KD on that step:

    16KD < h_t <=32KD, h_t>=H.                       (RP2)

Thus this is a genuine executed pair, not a request beyond the stopping
threshold. Let c be the SMALLEST odd multiple of D in J(h_t). It exists
because that interval has width at least16D. It is fixed by N before
random word sampling. Put g=c-2. In particular

    c<2h_t<=64KD, c>2D, N>=4Dg.                     (RP3)

Consider the event E_N that every earlier anchor q_j, j<t, is divisible
by D and the target anchor is EXACTLY c. The companions q_j-2 are not
divisible by D. Every previous anchor is an odd D-multiple larger than
c, so q_j>=c+2D and its companion satisfies q_j-2>c.

## RP2. One original permutation holds every earlier pass, not just the anchors

Let b be the inverse of -2 modulo D, and define for integer i

    j_i=b*i mod D, 0<=j_i<D,
    Y_i=i-c*j_i+c(D-1)/2.                            (RP4)

These are distinct integer keys: c is divisible by D, so distinct physical
residues have distinct Y residues; within one residue Y_(i+D)=Y_i+D.
Take ONLY Y_0,...,Y_(N-1) and rank them once to obtain an ordinary original
permutation x. No later reranking, padding or output installation occurs.

For any positive lag ell divisible by D, j_(i+ell)=j_i and
Y_(i+ell)-Y_i=ell>0. For ell congruent -2 mod D, the phase increases by1,
so the key difference is

    ell-c,       if j_i<D-1,
    ell+c(D-1), if j_i=D-1.                          (RP5)

On E_N every earlier anchor is a D-multiple and every earlier companion
has ell>c and residue -2. Both types are therefore sorted in x. The
complete actual prefix, including the target c-pass, fixes x EXACTLY.
All its moves are zero; its real comparisons equal its real scans and
are still paid. In particular gcd1 of every pair does not prevent this
growing-modulus original from surviving the whole earlier word.

At the next actual gap g=c-2, RP5 is -2 on D-1 of the D phase transitions.
More generally, for1<=k<D and j_i+k<D,

    Y_(i+kg)-Y_i=-2k<0.                              (RP6)

Rank compression preserves all these comparisons. They are simultaneous
inversions of ONE ordinary entry array, not independently chosen residues.

## RP3. A quadratic number of compatible runner pairs gives the true bill

Use the first M=floor((N-Dg)/D) complete D-blocks of starting positions.
RP3 gives M>=N/(2D). All positions i+kg in RP6 stay below N. Within every
complete physical D-block, j_i runs once through all D phases, so RP6
supplies

    sum_(j=0)^(D-1)(D-1-j)=D(D-1)/2

distinct g-runner inversions. Complete insertion's successful moves are
exactly its entry runner inversion count. Consequently on E_N,

    W_g(x)>=N(D-1)/4>=ND/8.                          (RP7)

Subsequent passes cannot erase the already paid bill. The complete word
still sorts all inputs by its final1; comparisons and TOTAL are at least
these same moves. This is a full-history lower with a specified real
charged pass and no unpaid acquisition assumption.

It also resolves the bare full-prefix certificate at this target. Before
g, all executed generators are either D-multiples or companions >g with
residue -2 mod D. If kg,1<=k<D, were their nonnegative sum, its number B
of companion summands would satisfy B congruent k mod D, hence B>=k.
But these B companions alone would sum to more than kg, a contradiction.
Vacuous distances>=N cannot occur in a sum below N. Thus ALL first D-1
multiples of g are holes of the ENTIRE retained semigroup, and its weighted
ray price is at least sum_(k=1)^(D-1)(N-kg)=Omega(ND). RP7 shows this
large local certificate is backed by compatible actual inversions here.

## RP4. Sharp over the support, with essential quantifier limits

Every narrow interval preceding the target contains odd D-multiples,
so E_N has positive probability. In particular at least one fixed word
in PN's support has worst moves>=ND/8. RP1 and the upper PW9 show, for
all sufficiently large N,

    max_(w in support PN_N) max_x W(w,x)=Theta(N^(3/2)),
    max_(w in support PN_N) max_x C(w,x)=Theta(N^(3/2)),
    max_(w in support PN_N) max_x TOTAL(w,x)=Theta(N^(3/2)). (RP8)

Constants may depend on the fixed production K,H, not on N. Scans remain
Theta(NlogN) for every support word. An explicit costly word can choose
the smallest odd D-multiple at each pre-target anchor, choose c at target,
and take arbitrary legal choices thereafter; this word is input-independent.

RP8 is a MAXIMUM OVER WORDS, not the requested minimum over words. It
does NOT prove every word in this support expensive, does NOT refute the
existence of a better deterministically selected member, and does NOT
bound the unrestricted optimum below by N^(3/2). Nor does it contradict
the pointwise WORD expectation O(NlogN).

## RP5. Growing-order WORD moments still cannot be free

Let M_j=|J(h_j)|. The list of odd candidates has D-divisibility period D.
For j<t, M_j>=h_j/(4K)>4D, so

    Pr(D divides q_j)>=1/D-1/M_j>=1/(2D).

At target, M_t<=17D, so Pr(q_t=c)=1/M_t>=1/(17D). With r=t+1,
independence of the actual anchor sampling gives

    Pr(E_N)>=(2D)^(-t)/(17D)>=(17D)^(-r).            (RP9)

This estimate is on the SAME original RP4, whose c was fixed before
sampling. There is no word-dependent adversarial choice after the draw.
The temperature bound gives

    r <= log(64D)/log(1+1/K)+2=O_K(log N).

The lower cooling bound likewise gives r=Omega_K(log N), since the
temperature travels from Theta(N) to Theta(sqrt N). Choose the integer
moment order p_N=2r=Theta_K(log N). Then RP7/9 yield

    ||TOTAL(w,x)||_(p_N)
       >=(ND/8)/sqrt(17D)
       =N sqrt(D)/(8sqrt17)=Omega_K(N^(5/4)).        (RP10)

Hence this UNCHANGED paired law does not satisfy a uniform bound
O(p_N N log N) at these growing orders. Its earlier fixed-d L-infinity
result does not extend uniformly to growing d. RP10 does not exclude
NlogN moments at every FIXED order; the event is too rare for that
conclusion. The old constant-D event and this growing-D event have
different probability scales and must not be conflated.

## RP6. Verification and constructive consequence

The independent verifier constructs and once-ranks three ordinary inputs,
executes125 actually held prefix passes, and measures the three target
passes. Counts are checked independently by explicit phase-lag inversion
enumeration. One case is executed through its entire final sorting suffix;
for the larger two, the recorded literal execution stops after the charged
pass, whose lower survives every legal completion. No unexecuted suffix
is reported as run. Exact rational probabilities are checked for all
three calibration events.

An additional144 calendar checks cover odd lengths between the square
thresholds defining D, exercising the all-N rounding and target fit.

With the TRUE production constants it also processes12,537,698 calendar
blocks before the target for D=H+1,N=1024KD², checking candidate counts,
target availability and finite-fit conditions. This manipulates integers
and schedules; it does not allocate the571-bit-size physical input.
All checks pass. The all-N and all-event conclusions follow from RP1--10,
not from these finite calibrations.

The constructive requirement has therefore sharpened: merely ensuring
each short block's gaps have gcd1 is insufficient to remove coherent
growing-modulus histories. A stronger fixed selection rule would need
to prevent this full-prefix resonance, or directly pay its ordinary
joint-rank cost. Whether such a rule achieves the main matching bound
remains unresolved. The active objective has not changed.
