# The exact missing lemma for a logarithmic paid Apéry prefix

2026-10-26 solo continuation. This note isolates the next proof obligation
after AR1--AR3. It makes no asymptotic claim and does not close the goal.

For a finite Apéry vector w modulo q, each least residue fundamental gap g_r
has the exact min-plus update

    w^r_s=min(w_s,g_r+w_{s-r}).

Define the exact genus G(w)=(sum_s w_s-q(q-1)/2)/q,
and let Delta_r=G(w)-G(w^r). A deterministic
genus-greedy prefix is legal and input-independent: choose the least r that
maximizes Delta_r, execute g_r, and update w. Its actual complete pass is a
matching because2g_r,3g_r are held at that checkpoint.

The precise all-N lemma that would yield a useful paid prefix is a statement
of the form

    max_r Delta_r >= c G(w)/log(2q)                         GD1

through the orbit of vectors reachable from the special entry
w_r=r(q+1). CORRECTION 2026-10-26: GD1 gives only O(log^2 q)
acquisitions to reduce genus by a polynomial factor, NOT
O(log q loglog q). The old implication is withdrawn. Initially
G=q(q-1)/2; reaching G<=q^a/2 suffices for conductor<=q^a because
every numerical semigroup has conductor<=2G. Thus the logarithm of
the required reduction factor is Theta(log q), for fixed 1<a<2.

The quantitatively appropriate stronger target is

    max_r Delta_r >= c G(w) (loglog q)^delta/log q,      GD2

uniformly along the actual greedy orbit until G<=q^a/2, where
1<a<sqrt(2) and 0<delta<=2 are fixed. This would yield
O(log^2 q/(loglog q)^delta) matching passes. Each pass pays at most
N/2 moves and O(N) scans/comparisons. The ALREADY EXISTING
scratch-route-global-word-continuation-slowly-varying-bootstrap.md
then transfers this to a complete all-N total-cost bound of that order.
It remains conditional; neither GD1 nor GD2 has been proved here.

That existing note also excludes a uniform O(log q loglog q) PASS
bound for such compression: its recursive whole-word comparison
consequence would contradict Poonen's arbitrary-order lower bound.
This restriction is not a restriction on a many-pass MOVE certificate.

GD1 is deliberately restricted to the reachable orbit. It is false for an
arbitrary subadditive Apéry vector: a vector with w_0=0 and nearly constant
nonzero entries can have every one-step update improve only one residue.
Any proof must use the q,q+1 initial slope and the exact min-plus history,
not a generic numerical-semigroup inequality.

The first attempted route uses only the one-sided consequence of q+1∈S,
`w_(r+1)<=w_r+q+1`; a reverse local Lipschitz bound is FALSE because the
Apéry vector can drop sharply. A maximum residue r still has a legal
candidate `g_r<=max(w)/2+q`, so its update lowers a forward cone around r.
This explains the constant-factor early drops seen in exact traces. The
missing part is a reachable-shape theorem: a generic subadditive vector
may have a broad near-flat plateau, for which one update can touch too few
residues. The q,q+1 orbit appears to retain a sparse peak/jump structure,
but that assertion is not yet proved and must not be used as an upper bound.

Finite evidence is consistent with a logarithmic-times-loglog scale: the
genus-greedy exact paths to conductor ceil(q^1.3) used approximately
10,16,22,28,36,41,52,56,67 passes for q=32,64,128,256,512,1024,2048,4096,
8192. (The q=32 value is from the completed genus run; the q=8192 run
completed before later beam/BFS interruptions.) This is diagnostic evidence
only. It is not a proof, and no finite path is used as an asymptotic upper.

The residue sequence selected by the greedy path is visibly adaptive to the
current min-plus vector; fixed Gray/bit-reversal orders were substantially
worse in the same tests. Thus a future all-N schedule may be defined by an
exact deterministic greedy Apéry compiler, but the descent proof must be
history-aware. A claimed static residue order would be a different theorem.

Additional completed genus-greedy calibrations to conductor q^a used,
for a=1.4, respectively12,16,20,26,30,34,41 passes at
q=64,128,256,512,1024,2048,4096. At a=1.5 the same list used
8,12,15,19,23,24,30. These support the phase picture (easy descent above
roughly q^(3/2), slower residual cleanup) but are finite diagnostics only.
