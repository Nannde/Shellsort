# Adaptive periodic masks from a connector sumset

2026-10-11. Independent audit note; the shared manuscript and registered
sources remain unchanged. This constructs periodic binary masks adapted
to a finite connector residue set. It is a source-specific retained-stock
lemma, not a universal matching or ordering theorem.

## 1. Finite-group construction

Work in Z_d. Let C contain 0 and let E=-E be the symmetric background
phase-drift set (for example E=[-D,D] modulo d). Choose a desired forced-
high set U subset Z_d and define

    A=U+C+E,
    S=C+C+E-E,
    V=Z_d \ (U+S).                              (AM1)

Use the periodic binary source with high residues A and low residues
A^c. The sets U and V are disjoint because 0 in C,E implies 0 in S and
U subset U+S.

**Adaptive-mask lemma.** After any actual prefix whose background residue
motion lies in E and whose connector residues lie in C, every position
with residue in U is forced high, and every position with residue in V is
forced low.

Proof. A low token can finish at u only if its initial low residue a in
A^c, a connector displacement -c, and background displacement e satisfy
u=a-c+e. Then a=u+c-e belongs to U+C-E, which is contained in
U+C+E=A because E=-E, contradiction. Thus U is forced high. A high token
can finish at v only if v=a+c+e with a in A=U+C+E, so v belongs to
U+C+C+E+E=U+S (because E-E=E+E for symmetric interval/set); hence
v in V cannot be high and is forced low. This uses auxiliary threshold
tags, not numerical token identities.

## 2. Stock size

Let s=|S| and choose any U of size

    t=floor(d/(2s)).                          (AM2)

Then |U+S|<=ts<=d/2 and |V|>=d/2. If d>=4s, t>=d/(4s), so

    |U||V|>=d^2/(8s).                          (AM3)

On N positions, the first physical half and last physical half each
contain at least floor(N/(2d)) full periods. The forced U residues in the
first half and forced V residues in the second half form a binary inversion
rectangle. Thus the actual root threshold inventory at prefix exit obeys

    Inv_binary >= floor(N/(2d))^2 |U||V|
                 >= N^2/(128s)                 (AM4)

whenever N>=4d and d>=4s (using floor(N/(2d))>=N/(4d)). The source is
d-sorted initially: every d-chain has constant binary color, so every
background multiple-of-d pass is inert on this source. Connectors may be
arbitrary large gaps; their actual tag motion is represented only by C.

## 3. Tail payment and scope

If every subsequent gap is below beta and gap 1 completes the sort, each
actual high-to-low swap at gap q removes exactly q binary inversions, so

    W_tail >= Inv_binary/beta >= N^2/(128s beta).  (AM5)

For r connector residues, C may have at most r+1 elements including 0,
and for E an interval the elementary sumset bound gives

    |S|=|C+C+E-E|
       <=(r+1)(r+2)(|E-E|),                       (AM6)

with the obvious truncation at d. More sharply, when C and E are integer
intervals, |C+C+E-E|<=2 max(C)+2D+1. The (s) in AM4 is the actual
modular sumset size, not merely the number of connectors.

The construction preserves the important source property that all
multiples of d are inert. It does not prove that arbitrary prefixes have
small E or that connector residues have small sumset. If S fills Z_d,
the stock guarantee disappears. No universal lower is claimed.

## 4. Audit

The verifier enumerates d, symmetric E, connector sets C containing 0,
and small U; checks all modular reachability inclusions, forced colors,
disjointness, sumset cardinality, the stock product and actual periodic
binary d-sortedness. It separately checks the exact binary tail payment
identity on representative distinct-rank refinements. It does not infer
an asymptotic universal bound from finite masks.
