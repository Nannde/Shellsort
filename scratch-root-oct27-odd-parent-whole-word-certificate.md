# A complete direct-word certificate at H=8

2026-10-27. Exact finite-state certificate for a whole ordinary word,
with a real sequence of common-input witnesses. Unregistered and not
Lean verified. This calibrates OP's direct-word fee; it is not an
asymptotic estimate as H grows or a final optimal-complexity result.

## OW1. The actual word and all-length bound

The OP constructor ath=t=3 gives the direct target word

    Q=(12,14,11,12,10,9).

On the actual classFix(8,9), initial9 and the repeated12 are held whenever
encountered. Delete them to obtain U=(12,14,11,10), with the SAME actual
endpoint and successful moves for every ordinary finite input. All scans
of retained requests remain paid. The exact certificate below proves

    W_U(x)=W_Q(x)<=11n/8                            (OW1)

for EVERY ordinary lengthn and every x inFix(8,9).

Consequently C_U<=11n/8+sum_(g inU)(n-g)_+, and TOTAL_U<=11n/4+
2sum_(g inU)(n-g)_+. These words are partial acquisition prefixes, not
complete sorters; no claim that their output is identity is made.

## OW2. Exact whole-rank graph certificate, not independently summed maxima

Reuse the registered rank-count map and whole-word marker theorem from
`verify_root_residue_congestion_potential.py` and the corresponding
residue-congestion/marked-rank results. It is imported READ-ONLY; its
main and audit-writing functions are never run.

A rank-prefix ideal has8 runner counts a_r. Each next key increments
one count, subject to actual9-order. Subtract their common minimum to
normalize the state. Whole-word rank fees are translation invariant.
The reachable normalized graph has11440 states and51480 edges; each
edge's weight is the fee of THAT same marked key through the entireQ.
Thus one ordinary input traces one graph path with exactly its actual
whole-word move cost, rather than choosing separate worst inputs for
different passes.

The new JSON stores rational potentials phi for ALL reachable states
and a rational circulation. Exact integer/Fraction checks establish

    edge_fee(u,v)<=11/8+phi(v)-phi(u)              (OW2)

on every edge. The origin potential and every possible flat finite
terminal potential agree: all8 terminal differences are0. SummingOW2
over the n actual ranks provesOW1, with no additive boundary allowance.
The circulation has mass1, balanced vertices, nonnegative rational
weights and exact weighted fee11/8, proving sharpness of the graph rate.

Floating-point linear programming is used ONLY to propose the candidate
certificate. Neither its objective nor its solver status is accepted as
the proof: all51480 inequalities and every primal flow constraint are
checked exactly with Fraction. Failure of rational reconstruction would
abort without an exact result. The read-only source hash is also verified
unchanged after the computation.

## OW3. Ordinary finite witnesses, with no warm-start array omitted

The nonzero circulation is a16-edge cycle with totalfee22. Take its
initial admissible count state, list all keys in its finite initial ideal
in physical order, follow T copies of the actual cycle's residue sequence,
then fill the remaining physical sites up to the next flat boundary.
Assign ranks in this single listing order. This constructs ONE ordinary
Fix(8,9) input, of length16T+40, with no reset between word passes.
The cycle portion contributes22T moves; the real initial and terminal
keys have nonnegative fees. Hence

    W_U(x_T)>=22T,
    liminf_T W_U(x_T)/(16T+40)>=11/8.               (OW3)

Combined withOW1, this proves sharp leading coefficient11/8 for this
fixed word and fixed entry class. Finite input boundaries and all keys
outside the repeated cycle are part of the actual array.

The independent literal checker constructs these arrays forT1,2,4,8,
16,32,64 and uses ordinary insertion, no old rank map. It observes
W=22T+13 on those seven arrays, and verifies the certified lower and
upper. It also generates120 independent random linear extensions of
the actual position poset at lengths9 through257, checking retained
entry orders, Q/U endpoint equality and OW1.

## OW4. Scope for the growing OP program

At this small scale even the direct target passes happen to have genuine
2g/3g parents from the actual old semigroup. For example2*14=12+8+8
and3*14=12+12+9+9. Thus this case does not yet expose the difficult
nonmatching traffic of the growing-ell OP family. It must not be used
to extrapolate a linear per-target bound for arbitraryh or t.

The useful calibration is a certified whole-history rate strictly below
the independent per-pass allowance, with a real common-source witness.
The missing global theorem is quantitative control of the analogous
joint ordinary fee across growing OP rows, while retaining its existing
uniform output proof and low direct scan count.

Files: `scratch_root_oct27_odd_parent_rank_certificate.py` generates
only its new certificate JSON; `verify_root_oct27_odd_parent_rank_certificate.py`
performs the independent literal replay and writes a new literal audit.
The graph computation and both checks completed successfully. No frozen
verifier or registration was rerun.
