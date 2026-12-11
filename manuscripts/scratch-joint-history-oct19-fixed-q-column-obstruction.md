# Fixed-q small-anchor columns still contain whole hard cores

2026-10-19. The proposed positive word starts with q=3^r-1 and
q+1=3^r held, visits columns b=r-1,...,s0, and within a column
visits gaps 2^a3^b in decreasing a until g=3^b is acquired. A top
coefficient at least2q is already in the coefficient semigroup
<q,3>, so the column can be initialized with genuine held parents.
Every pass is matching, with its 3-parent coming from the preceding
column and its 2-parent from the preceding pass. The hoped-for
linear-logarithmic shared price for this particular word is false.
This does not rule out the original LONG-gap tail word, which need
not acquire these much smaller anchors.

Use the ONE actual R_k input and AW7--AW9 of
`scratch-joint-history-oct19-apery-wholeword-obstruction.md`.
Set k=r-5, M=100*3^k, and let r grow. Then M<q. On a physical
block of length M restrict R_k and globally rank-normalize its keys.
Make B consecutive physical copies, assigning copy j the consecutive
numeric rank block [jM,(j+1)M). Set N=BM, with B>=3 if a
nonvacuous q comparison is desired.

Every actual q or q+1 comparison crosses forward into a later copy,
since both gaps exceed M. It is ordered, so the required initial
q,q+1 held conditions are TRUE on the full ordinary array. More
generally every comparison between distinct copies stays ordered
throughout every complete gap pass: no key can leave its rank block.
Thus the actual whole word acts independently on each physical
copy. This is not a family of independent worst states substituted
at different times; the whole initial input is fixed once.

Inside each copy every gap of degree>k is initially held and remains
inert. The actually relevant passes in the proposed truncated column
word are precisely

    2^a3^b,  a+b<=k,  b>=s0.

Their number is

    J=(k-s0+1)(k-s0+2)/2,

provided s0<=k. They occur in a legal parent-respecting order:
the 2-parent is earlier in its column or initially held by higher
degree; the 3-parent is in an earlier column or initially held.
The explicit actual-key orbit AW7--AW9 therefore applies to this
truncated history too. In the infinite lift every one of these
passes is a perfect matching with one success per two sites.

The sum of ALL degree<=k gaps is less than4.5*3^k, while each finite
copy has length100*3^k. Hence the same common-bulk argument as AW6
leaves at least M/4 genuine finite successes at EACH relevant pass.
No omitted or later pass is used to reset a copy. Summing the
copies gives the actual prefix lower bound

    W >= N J/4.

In particular if s0=floor(gamma*r), for any fixed0<=gamma<1, then
J=Theta(r^2) and W=Omega(N log^2 q). This includes nonvacuous
global q,q+1 entry and keeps the entire proposed column history.
The final anchor 3^s0 is of order q^gamma. Its acquisition itself
is too costly for an O(N log q) goal on this word.

The tempting coarsened service entropy has a true monotonicity but
cannot fix this fee. If h=3g divides q+1, write q=Lh-1 and let z_r
be the low-key prefix counts in the h-chains at a numeric threshold.
Then d_r=z_r+L-z_(r-1), with wrap offset L-1, is nonnegative and
sums to q. Complete g-sorting gives Z_r=sum_(j=0)^2 z_(r+jg), so
its new chip counts are D_r=sum_j d_(r+jg). Along the actual global
numeric rank path, the departure chip multiplicity only increases
under this coarsening. Therefore H_g>=H_h and total increase is at
most N log q. The lower bound above shows that a universal column
fee W_column<=C N+C(H_g-H_h), even restricted to entries generated
by all preceding columns, cannot hold with absolute C. The missing
ordinary side-order information cannot be discarded.

The independent fresh tool
`scratch_joint_history_oct19_helix_column.py` computes this entropy
on true finite q,h-held inputs and executes every matching column
pass. It is an exploratory actual-fee calibration, not a proof of
the proposed domination. The all-size obstruction here relies on
the explicit R_k orbit, not sampled cost ratios.

This obstruction concerns buying SMALL anchors below q. On these
rank-block copies every gap larger than q is inert. Accordingly it
does not obstruct a direct long-gap construction that only spends
work at g>=q^a, a>1, without first acquiring the small anchor.
The positive task continues on such direct whole-word fees and on
the new directed-expander/Sidon-support architecture.
