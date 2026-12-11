# A contracting integer clock for variable-base, changed-endpoint words

2026-10-27. Root integrates the global agent's single-far positive parent
identity with variable-base selection and RK. This is an actual family
with an all-size near-H output guarantee, not a proved fee-rate saving.
The earlier VB fixed-delta cap remains valid but is no longer required
for this stronger family. No frozen files or goal status changed.

## CS1. Actual entrance certificate

Let H=2^h, h>=3. A row enters with genuinely held H and, for an odd c,
one representative H q_v+(c2^v mod H) for every v<h, where

    1<=q_v<=M+1.

The initial Fix(H,H+1) supplies q_v=2^v and M=H/2-1, by positive
multiplication only. Every later certificate is supplied by executed
passes. It is enough to hold these representatives as positive
consequences, rather than have executed exactly these larger gaps.

Choose ANY t with 3<=t<=h, put B=2^t, ell=B+3, p=B-3,
c'=c/(-p) modulo H, and U=floor(M/B). The claim is that one row can
really acquire the next table with all quotients at most U+1.

## CS2. Integer feasibility of the uniform cap

Process valuations v downward. Write r=c'2^v mod H and r_old=c2^v mod H.
The two positive identities use the already acquired higher endpoint
at v+1 and a SINGLE farther endpoint at v+t+1:

    2r=r_next+k2 H, k2>=0,
    ell*r=r_old+r_far+kell H, kell>=-1.

Out-of-range endpoints are zero. The latter congruence follows from
ell*c'=c+2B*c'. Choose the smallest witness quotient

    q=max(1,ceil((q_next-k2)/2),
              ceil((q_old+q_far-kell)/ell)).

Suppose all current higher quotients are <=U+1 and old quotients <=M+1.
The doubled-parent branch is <=U+1. For the odd branch with far present,
its numerator is at most M+U+3. Write M=BU+r0, 0<=r0<B. Then

    M+U+3 <= (B+1)U+B+2 <= (B+3)(U+1).

Thus that ceiling also is <=U+1; absent far only reduces the numerator.
This is an exact integer argument, with every rounding constant included.
The witness has actual 2g and ell*g parents, so its ternary kernel has
at most a=ceil(log_3 ell) matching complete passes.

RK may substitute a smaller ready helper in each original helper residue,
without increasing their count and while retaining all original positive
consequences. Consequently an actual replacement candidate of depth a
always exists with final representative x<=H(U+1)+r. Smaller depths can
be tested too. If x<H, use the genuinely held consequence x+H when
expressing the next row's table; this keeps its quotient at least1 and
does not require an additional pass.

## CS3. Exact contraction, output, and complete price

Whatever legal candidates were chosen, the actual next row has the
certificate M_new=floor(M/B). The same proof applies to a DIFFERENT
t in the next row. Thus after cumulative bit budget sum t_j greater
than log2 M_initial, the integer clock reaches0 and the output truly
holds every

    H+(c_final 2^v mod H), 0<=v<h.

Their binary positive cover gives conductor<(2h-1)H+1. The existing
DEC theorem gives ordinary all-theta Gaussian proxy

    sigma^2 <= (h-1)H^2+H.

These statements hold on every ordinary input of every finite length
with the specified acquired entry. They do not depend on sampled costs.
Unlike VB, this output proof permits large t: no polynomial upper bound
on B is needed to control the output conductor.

For K ACTUAL executed helper passes, W<=nK/2, scans<=nK,
C<=W+scans, TOTAL<=3nK. All candidate simulation is input-independent
offline arithmetic, and only the chosen candidate supplies the next
retained state. Every chosen row has at most h ceil(log_3(B+3)) passes.
Before the last row, sum t_j<=h-2; the last t_j<=h. Hence the currently
proved whole-word bound is K=O(h^2). A lower count in finite diagnostics
does not prove the required h^2/(log h)^epsilon family.

## CS4. Implementation and distinct proof boundaries

`scratch_root_oct27_contracting_clock_selector.py` chooses a row by its
actual helper count divided by min(t,bit_length(M)); this prevents credit
for unused clock progress past zero. The score is a heuristic, not a
lookahead guarantee. Real matching updates use the exact synchronous
PD formula w'_r=min(w_r,x+w_(r-x)), justified by <S,x>=S union(x+S).

New words generally change numeric endpoints and cross previous g-runners.
The proof uses true held positive orders and uniform matching costs;
it does NOT invoke SC's unchanged-macro output theorem or any pointwise
domination of later numerical costs. Original H,H+1 acquisition remains
separately paid by the outer sorter. The target is still a uniform proof
of the smaller ACTUAL K, together with the original main goal's remaining
matching upper/lower obligations.
