# Root continuation through section420

2026-10-14. Supersedes through416 as the registration checkpoint.
Main matching bounds and secondary uniform-INPUT expected TOTAL
O(N log N) remain OPEN; the goal is ACTIVE. Work alone. No concrete
Lean source or high-school guides. New results are not Lean-verified.

## Authoritative frozen state

- Main through420, ledger271; README and roadmap synchronized.
- Safe aggregate: scratch-root-sections-174-420-audit.json, with819
  paired unique formula tags,898 matching file hashes and no controls
  or mismatches. Safe command: python verify_registered_sections_root.py.
- ALL registrations through420 succeeded. Never rerun them.
- Registered notes, algorithms, references, verifiers, audit JSON and
  registered labs are frozen. Their standalone verifiers can overwrite
  registered files; do not routinely rerun them.
- No421 was registered at this checkpoint. No live verification process.

## Goal scope and critical boundaries

Main: matching worst-case successful shifts and comparisons for standard
insertion Shellsort over ALL legal input-independent fixed gap words,
including arbitrary ordering, repetitions and pass counts.

Secondary: does a fixed gap-word family, depending on N but not input,
have expected TOTAL O(N log N) on uniformly random distinct-key inputs?
Count moves, comparisons and deterministic scans. The goal API cannot
edit objective text; scratch-root-goal-average-case-addendum.md and the
front README/roadmap carry this explicit user extension. Keep ACTIVE.

Poonen's worst-comparison lower Omega(N(log N/loglog N)^2), Pratt's
O(N log^2 N) upper and187's unrestricted move lower Omega(N log N)
remain the baselines. No final matching theorem has been obtained.
Random WORD is not random INPUT. A resonant worst input has no proven
average-case mass. Independent position/rank maxima cannot be added as
the cost of one input; WORD mean does not choose one ALL-input word.

Through416 checkpoint retains the detailed earlier statements. In
particular387 gives the actual full-history band matching reduction;
386 blocks a free fixed-lambda derandomization;408 excludes fixed
Phi/forest scaling;412 disproves graph-universal linear competition;
413 shows support additions can lower actual moves;414's scalar law is
source-specific;415/416 refute numeric density as a generic remedy.

##417: quotient/residue priorities can reverse numeric gap order

Frozen note: scratch-root-quotient-residue-order-reversal.md, with its
numeric C++ reference, independent verifier and audit. On the q-major
profile with q=t=16^p, n=tq and offsets
a_j=(p-1-j)q+4^j, effective displacements are
b_j=2t4^j-(p-1-j), opposite the numeric offset ordering.
An all-size finite-core induction gives wordwise error o(n): numeric
DESC has W=pn+o(n), numeric ASC W=n+o(n), uniform WORD mean
n h_p+o(n). The q-grid is genuinely inert; selected scans are
Theta(N log N). Compatible with416's retained-q lower-band embedding.
Not a lower for every descending full schedule or an ALL-input ASC
upper. Omitted band colors cannot be declared inert.

##418: one central pass repairs the explicit profile

Frozen note: scratch-root-central-residue-pass-kills-record-orbit.md,
with independent verifier/audit. For q-major x_(kq+r)=2t(q-1-r)+k,
n=tq, prepend n+ceil(q/2). Exact W=t floor(q/2), C=n-ceil(q/2).
ALL later gaps in[n,2n) are inert, arbitrary order/repeats. The result
also holds in416's guarded lower-band construction, using H+ceil(q/2).
Only this explicit stronger profile; not generic q-sorted entries and
not a complete-sort or smaller-suffix bound.

##419: retained-q universal band closure has q-1 obligations

Frozen note: scratch-root-retained-divisor-universal-band-closure.md,
with independent verifier/audit. N>=2H, q divides H,2<=q<=H. For
ALL q-sorted entries and band-only words, universal output closure of
[H,2H) iff the support includes H+1,...,H+q-1. Missing representatives
have ordinary fixed-point witnesses, even holding all older orders.
Paid upper O(Nq) with oldlong span barrier; N=2H gives exact total
C=(q-1)H-q(q-1)/2. Acquiring q-order is not free. Universal closure
at each band is a method requirement, not compulsory for all algorithms.

##420: joint retained constraints share an exact Apéry-window basis

Frozen note: scratch-root-retained-semigroup-band-apery-basis.md, with
independent verifier/audit. S is the retained positive additive closure,
q=min S<=H, N>=2H. Universal band-only closure for ALL S-sorted entries
iff support contains B_S(H)=[H,H+q) minus S. Different retained divisors
must share these obligations, rather than separately summing q-1.

Apéry thresholds w_r (infinity for unreachable residues) give
|B|=#{r:e_r<w_r}, where e_r is the first representative in[H,H+q).
For S=<q,q+1>, H=tq, |B|=max(q-1-t,0). This is ordinary semigroup
arithmetic applied to an exact paid Shellsort obligation, not a claim
of a new general numerical-semigroup principle.

Mandatory scans on EVERY input are at least sum_(b in B)(N-b).
Executing the basis once minimizes this scan component. At N=2H it
also gives the exact comparison optimum for this generic closure task.
With longer chains and all old gaps>=2H actually held,
W<=floor(N/2)|B| and C<=floor(N/2)|B|+sum_(b in B)(N-b).
Prefix acquisition and cross-scale SAME-input costs remain unbounded.

Audit420:960 retained-support/band cases,6400 independent Apéry checks,
4584 ordinary omitted-hole witnesses,115849 true held zero-move passes,
2541 complete small retained inputs,4576 basis histories with exact
comparisons,3397 consecutive-generator identities. All passed.

## Next work

Joint semigroup obligations are now priced, but obtaining that retained
S and controlling actual rank/residue traffic across scales remain the
main tasks. Generic connectors must satisfy419/420 or use a proved
stronger paid entry class.418 is a calibration, not an all-image theorem.
General full-support random-WORD linear macro mean is still open;
full-support scans are quadratic. Maintain the separate average-INPUT
scope, including the true pushforward distribution after a paid prefix.
