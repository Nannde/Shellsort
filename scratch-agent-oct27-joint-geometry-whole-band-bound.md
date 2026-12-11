# All nonzero Gray-band traffic has a shared O(N[H+log H log B]) bound

2026-10-27. Positive all-input whole-band move bound on the ORIGINAL real
compiled/pruned Gray word. This is an improvement of the former unpaid
mixed-rank population interface. Every actual nonzero nonexceptional
success is covered. The original zero-residue acquisition and compiled
exceptional helpers remain paid separately, and original comparisons and
scans are retained. This is not a final optimal Shellsort complexity bound.

## WB1. Statement, including low quotients and finite-N truncation

Let H,B be powers of two, B>=2, C=BH. Use the real TG5 matching compiled
band and its exact arithmetically pruned retained requests. Let Wnz be
the moves of ALL original nonzero-residue nonexceptional passes in this
one actual band, on ANY ordinary input of length N that reaches its
actual entry. Put

    L=max(log2(H)-1,0).

Then, with absolute explicit constants,

    Wnz <= (9/4) N H +24 N L (ln B+1/2).             WB1

The true prefix establishing H-order is still executed and charged.
No independent worst-case band entry is chosen. Vacuous gaps >=N are
removed exactly as in the original fixed word. No random WORD or random
INPUT assumption occurs anywhere in the statement.

## WB2. High record prefixes are paid jointly across all residues

Assume B>=8 and truncate each even-popcount nonzero-residue record block
at quotient Q=4. If 4H+r>=N then that block's high prefix is empty; if
it is nonempty, its REAL q4 terminal exists exactly once. Define Wv,high
and Tv,4 as the sums of actual high-prefix and q4-terminal moves in one
nonexceptional valuation v. All BT and SA2 multipliers in these prefixes
are >=4. SA6 and DG4 therefore imply

    Wv,high <=6 Tv,4 +24 sum_(actual dense donors) D/d,
    D=2^(v+1)<=H/2.                                 WB2a

Every selected physical donor pair occurs at most once across ALL
residues in this valuation bank. Its length belongs to[H,BH) and has
valuation v. For each physical source, the possible donor distances
are an arithmetic progression with spacing D. Decreasing-function
integration gives

    sum_(H<=d<BH, v2(d)=v) D/d
       <=D/H+integral_H^(BH) dx/x
       <=1/2+ln B.

Finite array boundaries remove targets. Thus WB2a becomes the actual
same-history bank inequality

    Wv,high <=6 Tv,4 +24N(lnB+1/2).                 WB2b

There are exactly L possible nonexceptional nonzero valuation banks;
the remaining largest nonzero valuation's only original gap is the
TG6 exceptional3H/2. This is why no independent copies of a quadratic
triple or rank-cut stock appear in WB2b.

## WB3. ALL low quotient and terminal populations are included

For H>=2 the nonzero residues consist of at most H/2-1 even-popcount
residues and exactly H/2 odd-popcount residues. Each actual matching
pass has at most N/2 moves. Per even-popcount residue, six times the q4
terminal plus the actual q2 and q1 passes therefore cost at most

    6(N/2)+2(N/2)=4N.

An odd-popcount residue retains only its q1 pass, costing at most N/2.
Consequently the terminal+low population across ALL actual residues is
at most

    4N(H/2-1)+(N/2)(H/2) <=(9/4)NH.

Excluding exceptional3H/2 only reduces the nonexceptional count. Adding
the donor term in WB2b over the L banks proves WB1. H=1 has no nonzero
residue and H=2 has no ordinary nonzero valuation bank; the displayed
bound remains valid. For B<=4 there are at most two actual records per
even-popcount residue and one per odd-popcount residue, so Wnz<=NH
already, without inventing a q4 terminal. These cases cover all powers
of two and arbitrary N.

This proof bounds the ENTIRE mixed-rank move population, not merely
unit events, rank-thick events, noncyclic events, selected samples, or a
sum of independently maximized residue entries.

## WB4. Consequence and the remaining original acquisition cost

Choose B on the order of N/log(2N), rounded to a power of two, and use
the usual smallest dyadic top C>=N. The top band then has H=O(logN),
and only a constant number of subsequent bands remain. WB1 gives

    whole nonzero nonexceptional move bill
          =O(N logN loglog(4N)).                    WB4

All words remain finite and input independent. The original compiled
exceptionals have their existing TG6 price and comparisons/scans remain
the actual original ones. The ZERO-residue prefix may still dominate:
it must establish H-order on its inherited original H-chain multisets,
and no improvement of that actual prefix bill is supplied by WB1.
Taking B close to N is not allowed to erase this cost. Thus WB4 is a
substantive global payment for the formerly unpaid mixed nonzero part,
not a final improvement of the whole ordinary worst-case order.

For general B the whole nonzero bill can be read directly as the sum of
WB1 over the real bands; one should retain those actual H and L values
instead of paying a fresh top-band maximum at every scale.

## Independent actual verification

Fresh scratch-agent-oct27-joint-geometry-whole-band-bound.py uses only the
pure requests constructor and actual microevent occupancy runner. It
independently reconstructs shared ancestry, high-prefix BT/SA2 expanded
pools and physical donor injections, checks each donor's exact rational
charge against24D/d, verifies the EXACT same-history high-bank inequality
before applying the source/distance inventory ceiling, and finally
checks WB1 for every actual band. It never runs an old registration or
audit driver.

141 complete original-input histories pass through N2048, including the
nondegenerate explicit deep-shared family. They contain356 actual bands,
163 nonempty high-valuation checks and129894 selected high-prefix dense
tokens. All original histories retain104120 moves,1351819 comparisons,
1267021 scans. The audit is
scratch-agent-oct27-joint-geometry-whole-band-bound-audit.json.
These finite values are implementation checks of the all-size proof,
not attained maxima or an asymptotic fit.

The dense expanded-token companion audit is also retained, separately:
245 complete histories have135231 expanded actual tokens versus73937
original ones, all with unique physical pairs. Its nondegenerate source
families are documented in scratch-agent-oct27-joint-geometry-dense-donors.md.
No shared handoff/goal/index, Lean source or frozen audit was edited.
The final main complexity goal remains active.
