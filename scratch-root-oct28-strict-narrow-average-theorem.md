# Strictly decreasing Shellsort: a computable fixed family with optimal uniform-input mean

2026-10-28. New narrow-band extension of the existing517--519 proof.
This addresses the user's explicit upgrade to CLASSICAL STRICTLY DECREASING
gaps. It does not settle the unrestricted deterministic worst-case main goal.
Constants are explicit and enormous; efficient deterministic synthesis is
not claimed. No external peer review, Lean verification, or priority claim.

## SN1. Statement and the two distinct randomness quantifiers

For every N there is an input-independent finite distribution R_N supported
entirely on strictly decreasing legal words ending1 (empty for N=1), with
O(log(N+1)) passes, such that for every fixed original ranked input x,

    E_(w~R_N) [W(w,x)+C(w,x)+B(w)] = O(N log(N+1)).       (SN1)

There is consequently a fully specified, computable deterministic family
q_N, with strictly decreasing gaps, for which

    E_(X uniform S_N) [W(q_N,X)+C(q_N,X)+B(q_N)]
          = Theta(N log(N+1)).                          (SN2)

Here W counts every successful insertion shift, C is actual key comparisons,
and B is all outer insertion scans. Every support word sorts ALL inputs.
SN1 is a pointwise WORD expectation. SN2 fixes one word BEFORE the original
uniform INPUT is drawn. Neither states a fixed-word worst-case N log N bound.
The fixed family may depend on N; it is not asserted to be the truncation
of one infinite gap sequence independent of N.

## SN2. Constants and complete descending word law

Use the absolute integers

    K=2^16, D=2^128, T=D²=2^256, H=K T=2^272,
    A=2^100, B0=2^86, delta0=1/2048.

For N=1 use the empty word. Otherwise set h0=floor((N-1)/2).
While h_j>=H, independently select a uniform odd integer from

    J(h_j)=[h_j, h_j+floor(h_j/K)) intersect odd integers,

execute that complete pass, and set

    h_(j+1)=floor(K h_j/(K+1)).                         (SN3)

Append the ordinary gap1 pass. If h0<H this simply uses gap1.
The whole word can be generated before any input is supplied.

Each band has at least h/(4K) odd members for h>=4K. Its gaps are
<2h<=N-1, hence legal. Also

    h_next+floor(h_next/K)<=h.

The half-open upper endpoint implies EVERY gap from the next band is
strictly smaller than EVERY gap from the current band. There are no
repeats, and the final1 is smaller than every earlier gap. This constructs
strict descent directly; it does not reorder the old519 random word.

For h>=H,

    alpha h <= h_next <= beta h,
    alpha=1-2/K, beta=K/(K+1)<1.                       (SN4)

The lower follows from floor(y)>=y-1 and h>=K. Thus the number L of
high-temperature passes is O(K log(N+1)) and, for N->infinity, also
Omega(log N). A safe uniform upper is L<=2^17 bitlength(N).

## SN3. Reused analytic facts, applied to one actual finite binary input

Let low indicators have total count tau. Relative to the packed low
prefix, shift the boundary to0 and let f_i be the signed difference:
negative coordinates take values0,-1, nonnegative coordinates0,+1,
sum f=0. Let m be the number of positive sites and

    M=sum_i |i| |f_i| >=m².

This M is the actual binary inversion moment. Define
F(theta)=sum_i f_i exp(2pi sqrt(-1) i theta) and primitive energies
Phi_d=sum_(1<=a<d, gcd(a,d)=1)|F(a/d)|²>=0.
The SAME f is used for every denominator throughout the argument.

The following proved facts are reused from
`scratch-root-binary-large-sieve-drift.md` (518.1--4) and
`scratch-root-dense-band-digit-drift.md` (517.9):

1. For a complete gap g,
   M(F_gx)=1/2 sum_(d|g,d>1)Phi_d+ell_g, with |ell_g|<=g m.
2. For a1/L-separated finite frequency set, L>=2,
   sum |F(theta)|² <=16384[log2(2L) M+L m].
3. For uniform odd gaps in[T,2T), with t=ceil(log2(2T))=257,
   E M(F_gx)<=(1-delta)M+delta(282T)², delta=1/[3(t+2)]=1/777.

Fact2 is the moment-restricted Fejer large sieve, not a claim for arbitrary
small-amplitude real signals: it uses binary site density. Its proof splits
the same f into the core|i|<=L, dyadic shells through ceil(sqrt M), middle
shells, and the far tail. The resulting norm bound is
8sqrt(Lm)+(41+sqrt(48J))sqrt M, J=ceil(log2 L)+1, which is bounded by
the stated squared expression. No input-span logarithm is inserted.

Fact3 is a genuine same-entry acquisition argument. At reference T, a
binary digit-offset set of size<=t+2 and each odd anchor q in[T,3T/2)
gives real gaps q+2b in[T,2T). Their positive semigroup contains every
distance>=2(t+25)T. After this proof-only word, the mixed binary interval
has width<=2(t+25)T and moment<=(t+25)²T². The already-proved simultaneous
monotonicity of each gap's binary moment drop bounds the whole drop by
the sum of its entry drops. Averaging anchors, each gap has multiplicity
<=t+2 and the band/anchor cardinality ratio<=3, giving delta=1/[3(t+2)].
This auxiliary word is used to PROVE the reference single-pass inequality;
it is not an unpaid prefix in SN3's executed schedule.

For completeness, the binary monotonicity used in that argument can be
checked directly. Use LOW0/HIGH1 encoding and extend the finite array
by0 on the left and1 on the right, so no boundary inversions are added.
For each physical lag d, consider sum(x_i-x_(i+d))_+.
Sorting x and its translated copy along the same g-runners commutes with
translation. The Monge inequality for(a-b)_+ shows that pairing their
sorted runner lists cannot increase that sum. Finite padding suffices for
each comparison. Summing over d,2d,... proves monotonicity of d I_d;
telescoping a whole proof-only word then bounds its drop by the sum of
the corresponding entry inventories. This is a binary statement, not
monotonicity of unweighted numeric runner inversions on arbitrary ranks.

When we use these facts below, N>=2h and h>=H>=T, so EVERY reference gap
is a legal gap of the SAME original finite array. No padding, new binary
input, or separately maximizing threshold is introduced.

## SN4. Narrow-band divisor weights: exact low and high estimates

Let w_h(d) be the fraction of gaps in J(h) divisible by d. Even d have
weight0. For odd d, odd candidates form an arithmetic progression whose
divisibility indicator has period d. With M_h=|J(h)|>=h/(4K),

    w_h(d)<=1/d+1/M_h<=1/d+4K/h.                      (SN5)

If w_h(d)>0 then d<2h, hence also

    w_h(d)<=10K/d.                                  (SN6)

Let w_T^broad(d) denote the reference law on odd[T,2T). Its count gives
w_T^broad(d)>=1/d-3/T. For odd d<=D and h>=K D²,

    w_h(d)/w_T^broad(d)
       <=(1+4d/D²)/(1-3d/D²)
       <=1+10/D.                                   (SN7)

The last inequality holds for D>=10. In particular the large K multiplier
does NOT multiply the low-denominator contraction; the cutoff h>=KT is
what makes that possible.

For d>D split into[R,2R), R=2^j, j>=128. Primitive fractions in one
block are1/(4R²)-separated. Apply SN3 fact2 with L=4R², multiply by
half the maximum weight10K/R, and sum. The finite sums obey

    sum_(j>=b)(3+2j)/2^j=(4b+10)/2^b,
    sum_(2^j<2h)2^j<4h.

Therefore

    1/2 sum_(d>D)w_h(d)Phi_d
      <= [81920K(4b+10)/2^b] M+1310720K h m,
      b=128.                                       (SN8)

This is518.4 with its weight bound multiplied by2K. It counts ALL primitive
divisor atoms, including non-coprime gaps; no gcd condition is omitted.

## SN5. Uniform contraction for the new narrow law

Set epsilon=10/D and a=81920K(4*128+10)/D. SN7 bounds the low quadratic
part by(1+epsilon) times the FULL reference quadratic part. Since that
reference quadratic part is its mean residual moment minus its linear
term, SN3 and the linear bound give

    E_(J(h)) M_next
       <=(1-delta+epsilon+a)M
          +(1+epsilon)delta*282²*T²
          +[1310720K h+2h+4T]m
       <=(1-delta+epsilon+a)M+256h²+2^21 K h sqrt M. (SN9)

Every term occurs once: the high quadratic estimate already includes its
hm term; the other two linear terms are the new band's<=2hm and the
reference's<=(1+epsilon)2Tm<=4Tm. T<=h and m<=sqrt M justify the last line.

The exact constants satisfy

    epsilon+a<=delta/4,
    2^21 K h sqrt M <=(delta/4)M+777*(2^21 K)² h²,
    256+777*(2^21 K)²<2^85,
    delta/2=1/1554>=1/2048.

Thus, for EVERY binary input of the same finite length N>=2h,

    E_(g uniform J(h)) M(F_gx)
         <=(1-1/2048)M(x)+2^85 h², h>=H.            (SN10)

For M=0 the input is already sorted and the inequality holds directly;
the Young bound does not divide by M. No estimate is claimed for narrow
bands below H. Those scales are handled by the actual final pass.

For a ranked array Q(x)=sum_i(x_i-i)²=2sum_(tau=1)^(N-1)M_tau(x).
Threshold projection commutes with the SAME selected g-sort. Summing
SN10 over its actual thresholds yields

    E_g Q(F_gx)<=(1-delta0)Q(x)+B0 N h²,
    delta0=1/2048, B0=2^86.                         (SN11)

This is a pointwise conditional statement for every real prefix state.
It needs neither independence of rank cuts nor uniformity of the current
input distribution. It covers all rank/residue correlations by summing
valid bounds for the actual cuts of the same ranked input.

## SN6. Full history, cooling invariant, and all actual fees

The chosen gap at stage j is independent of earlier random choices and
of the original input. Conditional on the whole actual prefix, SN11
therefore applies. Initially Q<=N(N-1)² and N-1<=3h0 in the high branch,
so Q0<=A N h0². Further,

    1-delta0+B0/A = 1-7/16384
         <=(1-2/K)²=alpha².

Together with h_next>=alpha h, induction proves

    E_WORD Q(x_j)<=A N h_j²                         (SN12)

at EVERY actual checkpoint, including the exit temperature h_L<H.
This uses the actual changing prefix, not an independent worst state
at each stage and not a free reinstallation of a residue profile.

For every ordinary complete pass the proved inversion/footrule bound is
W_g(x)<=2sqrt(NQ(x))/g. With g>=h_j, Jensen and SN12 give

    E W_g<=2sqrt A N=2^51 N.

One elementary justification of that cost bound: an inverted pair at
positions i<j with keys a>b satisfies j-i<(a-i)+(j-b). Charge it to an
endpoint whose signed displacement toward its sorted position is at least
(j-i)/2. A key displaced to the left is charged only from its right side,
and one displaced to the right only from its left side; on its g-runner
it can receive at most2|position-rank|/g charges. Hence W_g<=2Footrule/g
and Cauchy--Schwarz gives the stated bound. All entry inversions are
counted, including the ones causing long insertion scans.

Actual comparisons satisfy W_g<=C_g<=W_g+N-g, and scans equal N-g.
Hence every high pass has expected TOTAL<=2^53 N. With
L<=2^17 bitlength(N), its complete acquired prefix costs at most
2^70 N bitlength(N).

The final gap1 really executes on the residual state. By SN12,

    E W_final<=2sqrt A N h_L<2^51 H N=2^323 N,
    E TOTAL_final<2^325 N.                          (SN13)

If h0<H, then N<=2H and the actual single insertion pass has
TOTAL<=N(N+1)<=2^274 N. Thus all N, including the finite base range,
are covered by a common absolute constant. One safe bound is

    sup_x E_WORD TOTAL(w,x)<=2^328 N bitlength(N), N>=2. (SN14)

The constants are huge but independent of N and the input. No production
array of astronomical size is required by the proof. Counts of successful
moves, failed comparisons, root termination and scans refer to the actual
standard insertion algorithm, not to an imaginary comparison network.

## SN7. One fixed descending word: exact original-INPUT selection

Let Omega_N be the finite support of SN3, with a single empty or gap1
word in the base cases. For each w in Omega_N compute its exact original-
uniform mean TOTAL mu_N(w). Define

    q_N = lexicographically first argmin_(w in Omega_N) mu_N(w). (SN15)

This is an explicit finite algorithm depending only on N: enumerate the
finite odd choices, evaluate their means exactly, and break ties by
lexicographic order. The previous marked-key formula permits each mean
to be evaluated using N*2^(N-1) weighted originals and integer arithmetic
over N!, without enumerating N! ordinary permutations. Enumerating the
WORD support can still be enormous. Efficient offline synthesis is not
claimed; the fixed-schedule execution cost is the objective here.

Finite averaging over the ORIGINAL uniform input and then SN14 gives

    mu_N(q_N)<=E_(w~R_N)mu_N(w)<=2^328 N bitlength(N).

All words have the same high-pass count L. For large N, SN4 gives
L=Omega(log N), since h0 grows linearly with N and H is a fixed constant.
Every sampled gap is<h0(1+1/K)<2N/3, so every high pass pays>N/3 scans.
The pass upper gives B=O(N log N). Thus for every supported word,

    B(w)=Theta(N log N), C(w,x)>=B(w) on EVERY input. (SN16)

This establishes SN2 with matching mean comparisons and TOTAL. It does
not assert that mean successful moves alone areTheta(N log N).

Uniform odd sampling is implementable by unbiased rejection sampling of
an index among |J(h)| choices. Expected bit work per pass is O(log N),
so the random algorithm's word generation is O(log² N), also within the
claimed TOTAL order. The deterministic exhaustive offline selection has
no comparable efficiency guarantee.

## SN8. Verification, completion scope, and unresolved main goal

The new source `scratch_root_oct28_strict_narrow_schedule.py` implements
the production constants, integer intervals, cooling, and finite-support
word sampling. `verify_root_oct28_strict_narrow_schedule.py` independently
checks4930 exact weight inequalities,1500 rational cooling/invariant cases,
and all seven constant absorptions. It generates FIVE complete production
words, including317987 passes at N=2^280, and checks strict decrease,
legal endpoints, scans, and word digests without allocating those arrays.
It also executes508 finite ordinary binary histories in the TRUE base
branch. It does not replace the production cutoff with convenient toy
constants or claim exhaustive evaluation of SN15 for huge N.

These tests audit the new arithmetic and construction. The all-size
contraction is proved in SN3--5 using the stated517/518 lemmas; finite tests
are not substituted for those lemmas. Their existing source proofs were
reread, including binary density, same-input low-frequency transfer, legal
reference gaps, and the reference acquisition/noise constant282T.
Frozen registered sources/audits were not modified or rerun.

This closes the requested CLASSICAL STRICTLY DECREASING average-execution
existence target within this model, via a computable fixed family. It does
not supply a practical gap formula or efficient deterministic synthesis.
The unrestricted worst-case matching problem, all-schedule actual-move
optimum and comparison upper/lower gap remain open. In particular the
expectation in SN1 cannot be moved outside the maximum to assert a fixed
word with worst-case N log N. The overall active goal is NOT complete.
