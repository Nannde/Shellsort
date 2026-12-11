# Exact amplitude laboratory after the arbitrary-word resonance theorem

2026-10-14. Unregistered diagnostics; registered state is §371/ledger222.
Work alone. No Lean verification. No live process remains.

`scratch-root-general-resonance-balanced-amplitude-probe.py` reads the frozen
balanced constructor without modifying it and chooses the largest guaranteed
certificate amplitude of §370 at the actual middle negative anchor d=m-1.
It removes phase-exact multiples of d from the conservative occupied-box
product, then performs integer exponential bracketing and binary search.
The whole prefix, true suffix maximum and physical size cap are retained.

Completed values saved in
`scratch-root-general-resonance-balanced-amplitude-probe.json`:

| K | H | B | largest certified amplitude |
|---:|---:|---:|---:|
|5|160|32|57|
|6|384|64|174|
|7|896|128|605|
|8|2048|256|2048|
|9|4608|512|6615|

K4 had no positive certificate at A>=32. These finite values are diagnostic
recognition only; §371's analytic proof supplies its ALL-K>=12 scope and
does not extrapolate these amplitudes. The recorded values are not the
actual worst movement count or all exact triangular source maxima.

The first driver used a needlessly huge physical upper bracket N/d;
it was explicitly interrupted to terminal exit1 after K9. The laboratory
was revised to exponential bracketing and incremental writes, then rerun.
The second run also completed K5..9; its K10 constructor expansion was
explicitly interrupted to terminal exit1 after the general analytic
proof and independent parameter audits had finished. The five saved
diagnostic rows are complete; K10 is NOT saved or asserted. Neither
interruption changed registered bytes or any old evidence. Do not restart
these jobs based on an old session id (3173/95166); both are terminal.

For any future finite profiling, bound the requested actual-word sizes and
record each completed row before proceeding. Avoid constructing a huge
word merely to test a product bound already established analytically.
