# Root continuation through §331

2026-10-11. ACTIVE long-term goal; optimum unresolved. Work alone, no spawning
or resuming subagents. User's average-case O(N log N) question was a side
question, explicitly not a task change. Answered briefly in Chinese: current
goal is optimal WORST-CASE standard insertion Shellsort over all fixed legal
gap words; average-case is separate. Continue research in Chinese.

Authoritative baselines remain Poonen comparisons
Omega(N(log N/loglog N)^2), Pratt O(N log^2 N), and §187 unrestricted moves
Omega(N log N). No average-case theorem or new universal lower proved here.

Read scratch-root-continuation-through-330.md for prior route, §§319–330,
and immutable-file rules. New registration §331, ledger182, indexes synced.
Aggregate 174–331: 555 paired unique tags, 562 matching source hashes,
zero controls. `python verify_registered_sections_root.py` passed.
No processes/jobs/tool cells remain live.

## Frozen new files

- scratch-root-temporal-rankdrop-occupation.md
- scratch_root_temporal_rankdrop_occupation.cpp
- verify_root_temporal_rankdrop_occupation.py
- scratch-root-temporal-rankdrop-occupation-audit.json

Their bytes are now registered and immutable. Corrections require a new
note and append. `scratch-root-register-331.py` is one-shot/non-idempotent;
NEVER rerun it. Running the verifier would rewrite registered audit bytes,
so do not run it routinely after freezing. Source, analytic proof, and exact
audit were checked before registration.

## §331 precise new consequence, explicitly uses OLD §228 lower

At fixed already completed m-anchor, complete q_j in [m/2,m) checkpoints
retain m-sortedness. For original rank a, k_j(a)=floor(p_j(a)/m).
Old §225 nonnegative threshold-square drops D_j satisfy

    D_j(a+1)-D_j(a)=2(k_(j-1)(a)-k_j(a)),
    TV(D_j)=2 sum_a |k_j-k_(j-1)|,
    W_j<=N+TV(D_j), TV(D_j)<=4(q_j/m)W_j+2N.

H=sum_j D_j=E0-Er. Define U_a and L_a as all positive/negative checkpoint
row-distances of this SAME original rank on this SAME m (no resets).
Occupation O_m=sum_a min(U_a,L_a). Then EXACT

    sum_j TV(D_j)=TV(H)+4 O_m.

Also O_m=sum_(rank a,row boundary b) min(u_ab,l_ab), where u/l count
complete-checkpoint endpoint crossings in each direction, each passed
integer row boundary counted. This is not microswap traffic: intermediate
arrays need not be m-sorted. Hence band actual moves satisfy

    (TV(H)+4O_m-2Nr)/4 <= W_band <= Nr+TV(H)+4O_m.

O is a precise history interface, NOT a proven small budget or an asymptotic
improvement. At N>=2m, mandatory band scans Theta(Nr).

NEW explicit fixed-anchor temporal cancellation consequence of OLD §228:
triangular periodic raw keys X_i=i+v_(i mod d), cap V<=md/4;
m,d dyadic, d|m/4, r>=128, d<=r/8, m>=r. r decreasing 1 mod d gaps
in (m/2,m), mesh and endpoint holes <=m/r. Finite source N multiple d,
N>=64(r+1)V. Old §228 gives W_band>=Nrd/3072.

All actual old gaps >=m-1 and residue 0,+1,-1 are inert on this source.
Anchor m, m-1 included; within band 3m/4 and m/2 (divisible d) inert.
Other arbitrary earlier gaps are NOT free/inert, so no all-prefix claim
without checking actual word. No all-word lower.

Raw error cap remains <=V under every actual inversion exchange. SAME raw
key moves <=2V between initial/final positions, even after rank compression.
Therefore netTV=TV(H)<=2N(2V/m+1)<=N(d+2), but temporalTV>=Nr(d/3072-1).
For d>=8192,r>=8d:

    temporalTV/netTV >= r/8192 (extended convention at zero),
    temporalTV/(Nr+netTV) >= d/8192,
    O_m >= Nrd/32768.

Explicit infinite actual finite witness: d=2^s>=8192, r8d, m32d²,
q_j=m-d+1-2d(j-1), last=m/2+d+1; choose dyadic N>=64(r+1)V.
Thus no constant uniform temporalTV<=C(Nr+netTV), even same m/same input/
descending actual passes/nonnegative drops. This strengthens §225's generic
warning to an actual family; explicitly an application of old cost lower,
NOT a new Shellsort worst-case lower. Explicit r8d isn't claimed optimal
target-budget pass count. Conditional use in older spectral/coset words
needs full selection existence and prefix congruence checks.

## Independent audit

11588 literal m-sorted histories,32321 actual complete passes,1094 positive
O histories. Literal insertion compared with independent chain inversion
enumeration; actual threshold heights reconstruct E/D; arbitrary order/
repeats included for the exact identity (descending only for counterfamily).

Fast C++ four finite coset orbits run representative real larger prefix
[2m-1,3m/2,m+1,m,m-1], and inserted divisible band anchors 3m/4,m/2,
all inert; audit retained m/d sortedness, raw cap, D>=0, derivative, moves
bound, telescoping, occupations. Uses merge chain inversion count + complete
output, no frozen verifier imports or changes.

Largest row: N1048576,m32768,d32,r256:
W1125126459, temporalTV1732971908, netTV2493328, O432619645.
Other old reproduced W at N524288,m8192,d16,r128 =150221123,
temporalTV244089228,netTV1191416,O60724453.

Margin honesty: small N262144,m512,d4,r8 example meets protection margin
but d/r below cost theorem; other three finite rows miss conservative
margin, so they're finite interface checks only. Asymptotic result uses
analytic old lower + explicit infinite parameters, NOT extrapolation.
Four exact huge integer parameter/constant checks. No Lean verification.

## Current next task

Still viable: control return occupation O_m using actual earlier history
and retained gap constraints, or alter word so coherent source cannot enter.
Must avoid merely renaming moves into a new potential. A valid positive
estimate must keep original rank labels and fixed boundary through time,
AND preserve full prefixes/all anchors when summing across bands.

Existing §241 half-period mixer kills specific coherent affine sources,
but there is no all-input return-occupation bound. Read its actual action/
budget if considering it; don't assert a general mixer theorem from source-
specific cancellation. §329 excludes fixed/polylog dyadic-affine patches
for a different full-grid family; §330 static independent lambda pricing
is proof-price barrier, not actual algorithm lower. Need new actual orbit
bound/candidate or universal adversary, not repeated static identities.

Continue long-term goal active; no genuine external blocker, no completion.
