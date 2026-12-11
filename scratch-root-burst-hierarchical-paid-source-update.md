# Hierarchical sources retain the entire paid execution

2026-10-14. Unregistered continuation after §342. No candidate rejection,
new all-input complexity upper, or Lean verification is claimed.

Instead of beginning with a source fixed by an entire early prefix, place
several separated amplitudes in one periodic source. For d=2^B, define
f(r)=sum_j epsilon_j*2^e_j*bit_(b_j)(r), and use centered affine offsets
v_r=d*f(r)-sum_s f(s). Increasing/decreasing bit order, alternating signs,
and Gray-coded bits give four genuinely single-source variants. The raw
keys i+v_(i mod d) have distinct residues, zero mean offset, and a protected
finite margin64*(passcount+1)*cap<=N. No array is reset between stages.

The original candidate word executes from its first gap through its final1,
recording every move and rank-span sum. All output arrays have their original
key residues retained; no common-residue approximation is applied to later
states. The exact squared-offset ledger sum_j2q_j*A_j=sum_r v_r² is checked
against all the actual stage fees. This ledger is a consistency test, not
an upper bound of scan order.

| H (N=2^H) | B | d | Highest source W/N | W / whole scans | Active passes, highest source |
|---|---:|---:|---:|---:|---:|
|32|6|64|193/8|0.282710|34|
|64|10|1024|36607/256|0.692419|118|
|96|12|4096|446799/2048|0.587379|242|

All12 sources have positive fees at many different gap sizes; the most
active variant has243 nonzero passes. Their period move density remains
below the entire candidate scan budget in these tests. This is evidence
that paying one common input across many scales does not immediately yield
a counterexample. It does not bound other sources, all periods, arbitrary
finite arrays, or the asymptotic candidate cost. No extrapolation from these
three H values is valid.

`verify_root_burst_hierarchical_paid_source.py` imports no candidate, search,
or affine kernel. It reconstructs all12 source laws and independently
replays the highest-density H32 and H64 histories, using direct quadratic
pair counts and weighted positive span sums. All310 passes agree, including
final identity, cap preservation, and independently recomputed energy drop.
For H96 the audit checks source reconstruction and ledger structure only;
it is not an independent complete orbit replay.

Mutable files:

- `scratch-root-burst-hierarchical-paid-source-probe.py/json`
- `verify_root_burst_hierarchical_paid_source.py`
- `scratch-root-burst-hierarchical-paid-source-audit.json`

Data SHA256:5a28ee147870c214449c3cf8e47a469d3588e5eb899b07acc769963c4839e264.
All launched processes finished exit0. Registered state remains§342,
ledger193, goal active. The next proof obligation remains a uniform paid
prefix budget or an honest whole-word adversary with quantitative growth.
