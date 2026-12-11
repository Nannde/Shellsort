# Actual burst connectors dissipate the two-anchor source before its small-gap suffix

2026-10-14. Unregistered experimental follow-up to §340. The candidate
constructor remains unchanged. This note does not assert an all-input
upper, asymptotic source-class upper, or candidate counterexample.

The §340 lower excludes the isolated dyadic/minus-one backbone. It permits
only effective gaps<=G while all larger gaps belong to<k,k+1> and remain
inert on the original source. The burst candidate also has sampled cell
gaps which can lie outside this semigroup. Those gaps must execute before
using a lower for the remaining source reserve.

For each actual tested N, use the same k=m-1 near sqrt(N), with m selected
as in §340. Initialize the finite triangular source once, execute the
**entire original candidate word**, and record moves, comparisons, ordinary
inversion drops, and remaining reserve after every completed pass. All
retained k/(k+1) constraints are checked throughout the execution; every
semigroup gap truly costs zero moves. No source is reset after connectors.

The runner sorts each chain by merge sorting solely to count its exact
inversions and completed output. The move count equals standard insertion
shifts. Standard comparison cost is then computed from the original
chain's nonroot prefix-minimum records. Ordinary inversions are counted
independently before/after every complete pass. Thus merge-sort comparison
counts are never substituted for insertion comparisons.

| N | k | Whole-source moves/scans | First effective connector | Initial reserve removed there |
|---:|---:|---:|---:|---:|
| 128 | 7 | 0.1635 | none above anchor | — |
| 512 | 15 | 0.1661 | 27 | 72.16% |
| 2048 | 31 | 0.2763 | 110 | 79.37% |
| 8192 | 63 | 0.2208 | 466 | 77.87% |
| 32768 | 127 | 0.3293 | 960 | 51.92% |
| 131072 | 255 | 0.4208 | 4023 | 83.22% |
| 524288 | 511 | 0.2879 | 16276 | 89.25% |
| 1048576 | 511 | 0.3119 | 29406 | 79.41% |

These are source evaluations, not exact worst-input searches. In particular
the large fraction removed by a connector is only demonstrated on this
specific source; another input retaining the same anchors may behave
differently. Finite ratios are not extrapolated to a uniform bound.

`verify_root_burst_connector_reserve_evidence.py` independently constructs
and rank-compresses the raw finite source and literally replays all67
passes in the N128/512/2048 histories. It compares every move/comparison
fee and inversion drop with the C++ snapshots. All293 pass coordinates
across eight sizes also pass exact structural identities, including
W<=drop<=(2q-1)W, exact scans, records-compatible comparisons, semigroup
inertness, and final zero reserve. For the larger five rows these are
snapshot consistency checks, not a second independent complete replay.
The lab audit records the runner/driver/data SHA256 values.

Files are mutable and unregistered:

- `scratch_root_burst_connector_reserve_runner.cpp` and compiled `.exe`
- `scratch-root-burst-connector-reserve-probe.py` and `.json`
- `verify_root_burst_connector_reserve_evidence.py`
- `scratch-root-burst-connector-reserve-evidence-audit.json`
- `scratch-root-burst-two-anchor-connector-diagnostic.json`

This evidence changes the next action: the known triangular source already
has an honest mechanism for losing most of its reserve at a scheduled
nonsemigroup connector. A proof against the candidate must either survive
those actual connectors or start with a source fixed by the full prefix.
A proof for it must bound joint unit-rank traffic on **all inputs**, not
turn this measured source collapse into a universal contraction claim.
