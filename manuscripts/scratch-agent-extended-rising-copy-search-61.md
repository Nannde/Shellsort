# Extended rising-complement copy search

This finite diagnostic targets the positive-pass copy statement on generic
odd-reflected profiles with global-extremum plateaus. The profiles are
independent static states and are not claimed to be points on the registered
source orbit.

For each dyadic `d` in `{8,16,32,64}`, each odd `L <= d/2-1`, and 80 seeded
profiles, the falling edge block starts at `(C-L)/2`, where `C=d/2-1`, and has
the constant gradients `-d*t`. The rising complement has length `P=d-L`; its
edge gradients are `d*u_j`, with a palindromic unit sequence, total unit mass
`sum u_j=tL`, and each `u_j` in `[0,2(t-1)]`. The two endpoint units are forced
to zero, producing possible long global-minimum/maximal plateaus. The search
uses `t=100000+17*trial+3d+L`, so `t` is much larger than `dL` throughout.

Integrating the gradients and subtracting the mean gives an integer affine
profile: all increments are multiples of `d`, so `a+v_a` is congruent to `a`
plus a constant modulo `d`. The old gap is `p=dt+1`; the tested positive gap is
`q=p-d`. The old profile is p-sorted, and the q-pass is executed using the exact
cycle fold (`cycles_fold`).

For each profile, the “extended rising complement trim-one” sequence is the
rising complement after removing its first and last edge. The audit checks that
the new q-folded trim-one sequence is a contiguous sublist of the old sequence,
and separately checks odd reflection of the output. Across 2,400 valid profiles:

\[
\text{violations}=0,
\qquad\text{all 2,400 outputs retained odd reflection}.
\]

The audit is `scratch-agent-extended-rising-copy-search-61.json`; it records the
exact old/new gradient sequences and vectors for a violating profile if one is
ever found. The script is
`verify_agent_extended_rising_copy_search_61.py`.
