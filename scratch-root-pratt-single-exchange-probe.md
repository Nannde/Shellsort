# Bounded single-exchange probe: no new cross-scale saving found

The main fixed-word optimum is still open. This finite experiment tests
deleting one Pratt request and optionally inserting one nonsmooth request,
always executing the resulting support in decreasing order. Gap1 is retained.
It does not optimize the true worst-case cost or cover multi-gap substitutions.

At every actual prefix the scoring code computes its positive additive
closure, with distances>=N vacuous. A held gap costs exactly2(N-g) TOTAL.
A parent-ready matching gap has the OLD valid upper3(N-g). Otherwise, for
a runner of length l let H be its missing positive lags. The OLD pair-count
and half-hole degree bounds give

    W_runner<=min(sum_(k in H)(l-k), floor(l*|H|/2)).

The half-hole proof is the previously registered section304: for the left
and right inverted-partner lags A,B at one center, A,B,A+B are holes. If
A is nonempty, A and max(A)+B are disjoint subsets of H; the empty case
is immediate. Thus each center has inversion degree<=|H| and summing
degrees counts each inversion twice. This is an upper, not a simultaneous
attainment assertion. Unequal runners are counted separately; actual
comparisons obey C<=W+(N-g). These facts justify the entire TOTAL score
on every input, though it need not be sharp.

For N=32,64,128,256 the finite best certificates found within the specified
class are737,2115,5780,15069 versus Pratt baselines762,2172,5901,15318.
The winning edit at each size is deletion of gap2 with no addition.
The savings N-7 come from the final {3,4}-sorted entry and its holes{1,2,5},
an OLD local mechanism. They are not evidence of an improved logarithmic
order. The stronger existing exact {3,4} cubic certificate was not the
objective of this probe and should not be called a new result here.

Run python probe_root_pratt_single_exchange.py. The JSON records every
size's exact candidate count, all tied best edits, scan bills and15 literal
histories per selected edit. Random histories only calibrate the cost
implementation; the analytic upper is the held-order argument above.
No optimizer status, random test, or finite minimum is used to assert an
all-size optimum. A meaningful next construction needs a coupled family
of substitutions with a paid cross-scale bound, rather than repeating this
single-edit experiment at larger sizes without a new structural hypothesis.
