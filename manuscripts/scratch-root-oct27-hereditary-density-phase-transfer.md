# From hereditary support density to a paid whole-phase move estimate

2026-10-27. Root continuation during parallel research. Unregistered; not
Lean verified. Priority correction: older PD6 already proves the cache-epoch
and offset mechanism, and PD3/4 already prove the product lift/tensorization.
This is an explicit reuse, not a new discovery of that argument.
This combines the algebra agent's explicit epoch fee EG1 with
the existing exact random-offset accounting IP3/IP8. It supplies an actual
all-input bound under stated support conditions, not a final schedule.

Fix one ordinary input and one complete matching gap phase Q. Each gap
occurs at most once; include ALL actual parent/helper passes. Let N be
the original length and let the FULL physical support graph satisfy

    e(S)<=|S|f(|S|) for every |S|<=2d,

where f is nondecreasing and d>=1 is an integer selected independently of
the input. EG1's proof partitions each actual numeric packet timeline into
epochs containing at most its size external arrivals. It bounds all
internal moves, including certified forced work, by

    W_internal <= 2(N+2 W_cross) f(2d).              HD1

Use numeric intervals of width d with offset o=0,...,d-1, intersected with
the finite original rank interval[0,N). The end packets may be shorter;
the same inequality holds. For every actual event e of original numeric
span delta_e, its endpoints are separated with probability
min(1,delta_e/d) under UNIFORM ANALYSIS OFFSET. This random offset does not
modify the actual word, source, or any intermediate array. Write

    D=sum_actual_events delta_e.

Since W=W_internal+W_cross for every offset, average HD1 to obtain

    W <= 2N f(2d)+(1+4f(2d)) sum_e min(1,delta_e/d)
      <= 2N f(2d)+(1+4f(2d)) D/d.                  HD2

This is pointwise in the ordinary original input. No WORD randomness,
uniform INPUT assumption, independent maxima or new phase-entry state is
used. The inequality is not circular: HD1 is a separate edge-density
theorem, with its one-service condition and proof, rather than the desired
ordinary total fee assumed for arbitrary rank intervals.

If every gap in this same actual phase is at least G>0, squared rank
displacement has exact drop2gap(e)delta_e. Hence

    D <= [Q(entry)-Q(exit)]/(2G),
    W <=2N f(2d)+(1+4f(2d))[Q(entry)-Q(exit)]/(2Gd).   HD3

All phase endpoint energy is retained. Across phases with different G,d,
the actual coefficients must be kept; the initial energy cannot be used
afresh at each phase.

For a genuinely held old tail C, entry |x_i-i|<=C-1, so Q(entry)<=N(C-1)^2.
If C<=B G for a chosen stage ratio B, a conservative corollary is

    W <=2N f(2d)+(1+4f(2d)) NB²G/(2d).             HD4

Thus d>=B²G gives W<=N[4f(2d)+1/2]. If d>N, the density condition need
only cover sets of at most N and the end packets still make sense; there
is no claim of an effective dimension reduction to N/d ordinary keys.

Two presently proved conditional choices clarify the constructive target:

1. Fullsupport with logarithmic hereditary density f(v)<=K log2(v+1)
   gives a true phase fee O(KN log(BG+2)) by HD4. This is one whole-phase
   budget, not one fresh fee per valuation bank. Producing and paying
   parent acquisition while retaining this density is still required.
2. The existing actual MC support has bounded codegree K0, yielding
   f(v)<= [1+sqrt(1+4K0(v-1))]/4. HD4 then gives O(N sqrt(K0 B²G)),
   which is a valid estimate but does not close the desired global scale.

The algebra agent is studying stronger density for full smooth tubes;
such a theorem and its finite-N selection costs must be independently
proved before substituting it into HD2--4. A subpower density should not
be described as logarithmic or sufficient for the final target.

Actual comparisons and scans remain C<=W+S and scans=S, with the original
S=sum_(g in Q)(N-g)_+. HD2 never deletes a scan or pays an unexecuted
parent. For fixed d it can be combined with an exact support-density
certificate and literal actual D to certify finite complete histories;
this note makes no new numerical asymptotic inference.

References internal to the research:
`scratch-agent-oct27-algebra-global-dynamic-packet-edges.md` EG1--7;
`scratch-route-actual-positive-interval-process-absorption.md` IP3/IP8--13
and its noncircularity guard. Their underlying tools are reused explicitly.
Final all-schedule matching bounds and the uniform-original-INPUT TOTAL
question remain open; the goal stays active.

Fresh finite validation: `scratch_root_oct27_density_phase_transfer.py`
enumerates all physical subsets to compute exact hereditary density for
its finite supports, then checks HD1--3 against actual ordinary complete
matching histories and EVERY offset for each tested d.1924 histories and
54384 offset checks passed, including actual energy identities. These
finite density certificates are not substituted for an all-N support
theorem. No old verifier/audit was rerun.
