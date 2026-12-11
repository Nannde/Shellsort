# Corrected weighted-kernel scope

The earlier kernel search must not be described as a complete enumeration: its
`if found: break` exits the kernel loop after the first witness for a fixed
`(N,d,q)`. Random (N\le20) probes were also external experiments. This artifact
checks four explicit witnesses directly:

* constant kernel: (N=6,d=2,q=3), `[1,3,2,4,5,0]` gives (2\to3);
* normalized dyadic-LCA kernel: (N=4,d=1,q=3), `[2,0,3,1]` gives (1.5\to2);
* square-root span: (N=7,d=2,q=3), `[3,0,2,4,5,1,6]` gives
  (2.732...\to2.828...);
* logarithmic span: (N=7,d=2,q=3), `[4,2,0,3,5,1,6]` gives
  (4.906...\to5).

The universal linear-span monotonicity is supplied by the separate §247 theorem;
this artifact does not downgrade it to finite evidence.

A sufficient rearrangement condition is the usual oriented Monge/submodular
quadrangle inequality for

\[
K(a,b)=0\quad(a\le b),\qquad K(a,b)=\phi((a-b)_+)
\]

under a simultaneous increasing rearrangement of the paired endpoint sequences.
The inequality yields contraction for that paired rearrangement. A q-pass can use
this theorem only after proving that its fixed physical-lag pairing is exactly
such a rearrangement; arbitrary residue reassignment does not supply this for
free. Convex span functions grow at least linearly, so they cannot lower the
rank-span capacity obstruction even when the Monge condition applies.
