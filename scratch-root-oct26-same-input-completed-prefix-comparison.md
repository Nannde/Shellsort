# A complete-word calibration on one retained-pair source

2026-10-26 solo continuation. FINITE diagnostics only, no global upper,
lower or optimality claim. Acquiring the entry q,q+1 remains an outer
cost; every pass after that SAME entry is included here.

For i=kq+r,0<=r<q define y_i=q(k-r)+r and rank-normalize on0<=i<N.
These values are distinct because y_i modq=r. Addingq raises y byq.
Addingq+1 raises y by1 for r<q-1, and byq²+1 at the wrap. Therefore
this is a literal ordinary Fix(q,q+1) input for every finiteN.

Two complete schedules were executed on copies of that SAME input:

* Binary hierarchy: for d=q/2,q/4,...,1, execute all d3^j<N in
  descending j. Before the phase,2d-order truly holds; afterward
  d-order holds because the phase ends ind. The final output is sorted.
* Arithmetic compression: the exact genus-greedy fundamental prefix
  to conductor<=ceil(q^1.3), then EVERY missing2,3-smooth gap below
  that actual conductor, descending. The missing smooth suffix has
  actual2g,3g parents and ends with1. Orders already held are omitted
  by exact semigroup membership, independently of realized key values.

N=4q², all actual complete insertion shifts and key comparisons:

| q | Prefix W | Suffix W | Complete W | Binary W | Complete C | Binary C |
|---:|---:|---:|---:|---:|---:|---:|
|16|1407|1527|2934|4160|16000|24403|
|32|10315|10595|20910|37878|118112|158120|
|64|42059|37457|79516|183570|632311|855559|
|128|261105|202753|463858|894746|3789374|4464105|

The observed benefit survives paying the whole suffix; it is not a
comparison of closure prices alone. But it is only a source-specific
finite comparison. No assertion about the max over all ordinary input
keys is made, and no polynomial/conductor exponent is extrapolated.
Binary phase fees remained comparable across several layers on this
same source; that does not establish an asymptotic lower for that family.

Pure reproducible scripts: scratch_root_oct26_joint_binary_history.py
and scratch_root_oct26_prefix_actual_completion.py. The latter records
each actual pass's W/C in scratch-root-oct26-prefix-actual-completion-lab.json.
All actual parent orders, complete final sorted arrays and matching
move caps were checked. These diagnostics do not change registered544.
