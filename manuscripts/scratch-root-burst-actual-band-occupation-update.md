# Actual candidate return traffic and the still-unpaid prefix

2026-10-14. Unregistered continuation after §343. This measures §331's
original-label return traffic on the unchanged candidate. It does not prove
a uniform prefix bound, a candidate counterexample, or the final optimum.
All launched jobs are terminal exit0. No subagent was used.

## Exact periodic original-label averaging

For an actual affine checkpoint X_i=i+v_(i mod d), original integer label
a has position a+u_(a mod d), where the inverse window is obtained from
u_((r+v_r) mod d)=-v_r. Later v windows need not have a common residue;
the inverse original labels are retained exactly at every checkpoint.
For an old dyadic anchor m and a fixed physical row floor(position/m),
the joint label period is L=lcm(m,d). Put g=gcd(m,d). For any two original
label shifts U,V, the exact averaging identity is

    sum_(t=0)^(m/g-1) |floor((U+td)/m)-floor((V+td)/m)|
       = |floor(U/g)-floor(V/g)|.

To prove it, assume U>=V. Each summand is nonnegative; td modm runs
through every multiple ofg exactly once. Averaging floor differences over
these residues counts precisely the crossed g-grid intervals. The common
quotients cancel. For U<V reverse the two arguments. Thus astronomical
joint periods do not require enumeration or floating approximation.

Within one actual band[m/2,m), compute h_j(a)=floor((a+u_j(a))/g) for
original label residues0<=a<d. Then

    sum_j TV(D_j)/N = 2/L *sum_(j,a)|h_j(a)-h_(j-1)(a)|,
    TV(sum_jD_j)/N = 2/L *sum_a|h_last(a)-h_first(a)|,
    O_m/N = [sum_(j,a)|delta h|-sum_a|net h|]/(2L).

These are exact periodic densities, including odd d and original-label
residue permutations. They verify §331's time-cancellation identity and
§225's complete-pass cost/variation inequalities on each actual checkpoint.
They do not turn periodic density into a complete finite-array upper.

## Six original sources, every candidate pass retained

Use the highest-density hierarchical sources atH32/d64,H64/d1024,
H96/d4096, and earlier full-prefix odd-anchor sources atH64/d511,
H128/d2047,H256/d2047. Sources are initialized once. The entire saved
candidate word executes through gap1; all connectors and anchor costs
remain paid. In particular no source is reset at a band boundary.

| Source | H | d | max band O_m/(N*band passes) | Selected m |
|---|---:|---:|---:|---:|
|hierarchical increasing|32|64|275/1024|256|
|hierarchical Gray|64|1024|261343085119/412316860416|68719476736|
|hierarchical increasing|96|4096|787881783896995985297/2361183241434822606848|295147905179352825856|
|odd-anchor two-outward|64|511|94843/112128|256|
|odd-anchor two-outward|128|2047|263217/262016|512|
|odd-anchor two-outward|256|2047|41449/131008|32|

The largest ratio is about1.004584. This rejects the literal coefficient1
for the periodic band bound O_m<=N*passcount on this saved source; it does
not reject an absolute larger constant, show asymptotic growth, or imply
a super-budget whole word. Time-cancellation fractions at the chosen bands
are substantial (approximately23–54 percent) despite these moderate ratios.

Independent `verify_root_burst_actual_band_occupation.py` imports neither
fast kernel, candidate, discovery driver nor old verifier. It brute checks
2300 joint-period identities and163185 original-label row coordinates,
and independently directly replays THREE entire periodic candidate histories:
hierarchicalH32, odd-anchorH64 and odd-anchorH128;820 passes. For other three
sources only source/ledger/band structural checks are independent, not a
second complete cost replay. All640 band ledgers are structurally checked.
Data SHA2565eef97c9fab63ce13c3f2beabb63e028b72e29366a1fdb6e78450dcb002259f2.

## Real prefix/tail split at the §343 checkpoint

The report intersects the unchanged saved word with the uniform paid-tail
budget§343. At each source's largest dyadic cutoff whose U_N is <=wholeword
scans, the fees are split from the SAME actual history:

| Source | H | Cut m | Actual prefix W/N | Actual tail W/N | Prefix fraction of source moves |
|---|---:|---:|---:|---:|---:|
|hierarchical|32|64|317/16|69/16|317/386|
|hierarchical|64|128|70713/512|2501/512|70713/73214|
|hierarchical|96|128|855589/4096|38009/4096|855589/893598|
|odd-anchor|64|128|21725/511|1791/511|21725/23516|
|odd-anchor|128|128|165018/2047|6534/2047|27503/28592|
|odd-anchor|256|1024|2797/2047|41683/2047|2797/44480|

For five sources,82–97 percent of actual cost lies in the still-unpaid
prefix; the sixth is chiefly a tail source. The label-row TV sum of the
hierarchicalH64 prefix is about1.8696 times whole scans; the coefficient1
prefix variation estimate is also too small even on this source. This is
not a failure of an O(scans) estimate with unspecified constant. The relevant
gate remains uniform control over ALL inputs, all periods and allN.

Complete-band return totals do not partition a band sliced inside by the
cut. The report explicitly lists partial bands; it never assigns their
endpoint occupation to both sides. Per-pass variation does split exactly,
and pays actual prefix moves plus its baseline via§225. Tail density is
bounded by§343 by taking protected finite realizations to arbitrarily large
length; this does not assert finite equality from one periodic computation.

Mutable files:

- `scratch-root-burst-actual-band-occupation-probe.py/json`
- `verify_root_burst_actual_band_occupation.py`
- `scratch-root-burst-actual-band-occupation-audit.json`
- `scratch-root-burst-occupation-paid-cut-report.py/json`

Registered manuscript remains§343, ledger194. The next meaningful action
must address joint temporal admission/return payment on arbitrary inputs,
or construct an honest family with growing whole-word budget ratio.
