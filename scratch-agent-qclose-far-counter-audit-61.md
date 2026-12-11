# Audit of q-close/far binary-anchor counterexample

For Q=8,N=Q^2=64, assign one rank block per Q-residue chain:
`x[r+tQ]=p(r)Q+t`, with p(0)=6, p(7)=5, p(2)=4 and the remaining p-values filled bijectively. Every binary anchor Q,2Q,4Q,8Q,16Q,32Q sorts each parity/subchain because t is increasing. At q=Q−1=7, the first comparison is positions 0 and 7, with ranks 48 and 40; it is an actual far swap and has elementary stall score 1. A direct insertion simulation gives 129 target moves (>N), confirming that the previous record gap Q and binary anchors do not enforce a constant per-pass cap. The exact number of child-half net crossings depends on the specified remaining p-bijection; that count should be checked against retree’s prescribed fill, not inferred from an arbitrary fill.
