# Balanced additive parent stencils for matching passes

2026-10-27. Solo, unregistered, not Lean verified. This is a connector
interface after the failure of the naive deferred-center chain; it does
not yet give a sparse global schedule.

Let g<N and choose positive a,b with valid gaps

    u=g-a, v=g+a, s=g-b, t=g+a+b.

If the current array holds u,v,s,t, positive closure also holds

    2g=u+v,   3g=u+s+t.

Therefore the actual g-pass has both 2g and 3g held at entry. Every
g-chain has its positions at distance at least two already ordered, so
successful g exchanges are disjoint. The actual pass is matching and

    W_g<=floor(N/2), C_g<=floor(N/2)+N-g, scans=N-g.

No abstract gap is used: u,v,s,t must have been acquired by earlier real
passes or be universally held. Repeated summands are legitimate positive
order consequences, not free execution.

With b=a, the support reduces to g-a,g+a,g+2a. For g=3p, a=p, the
support is 2p,4p,5p and gives 6p=2p+4p and 9p=2p+2p+5p. Thus 5p can
replace the explicit 9p parent in the failed deferred chain. This does
not claim that 5p is cheap; its own acquisition remains a real obligation.

The parent-ready compiler can use this arithmetic DAG to interleave
nonmultiples without executing every 2,3-smooth gap. Any support pass
without a stencil remains subject to GS/DA/DR actual complete-insertion
pricing. The global DAG size, bridge acquisition, comparisons and scans
are open.
