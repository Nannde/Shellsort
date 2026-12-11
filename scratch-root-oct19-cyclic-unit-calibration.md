# A complete cyclic factorization alone does not supply the shared fee

2026-10-19. Live calibration for the continuing construction, not a stopping
result, not a new unrestricted lower bound. No registered file is changed.

On K_(m,m), run complete cyclic matchings in the numerical shift order
c=0,1,...,m-1, with gates L_i,R_(i+c mod m). Set

    L=(1,2m-1,2m-3,...,3),
    R=(0,2m-2,2m-4,...,2).

The first round has m unit-rank successes. After it, R_0=1 and
L_i=2(m-i) for i>=1, while R_i=2(m-i)+1 for i>=1 and L_0=0.
For round c>=1 the successful indices are exactly1<=i<=m-c.
Here are explicit after-round states (0<=c<m), which also prove the
claim by induction:

    L_0=0,
    L_i=2(m-i)-min(c,m-i),                    1<=i<m,
    R_0=c+1,
    R_j=2m-2j+min(c,j-1)+1,                 1<=j<m.

Indeed, at the next round c>=1, if1<=i<m-c then j=i+c>c;
the two values before that round are2(m-i)-c+1 and2(m-i)-c.
For i=m-c they are c+1 and c at sink0. All these exchanges are unit.
For i>m-c, put r=m-i<c: the source is frozen at r and its sink j=c-r
is already larger. Source0 stays0. This establishes both the displayed
states and exactly m-c successes. Thus the total is m(m+1)/2.

The stated count was checked literally at m=4,8,16,32, giving
10,36,136,528, with every success of span1. The state induction above,
rather than finite extrapolation, supplies the all-size count. The
actual crossing graph is the triangular Ferrers graph with degrees
1,m,m-1,...,2 (the first degree is for source0).

Thus completing every perfect-matching color, by itself, cannot replace
the prescribed Gray priority. The Gray unit theorem relies on its
equal-valuation rectangle obstruction; the numerical shift word here
does not have that property. The main open task remains a mixed-span
Gray price, or a different paid complete Shellsort construction.
