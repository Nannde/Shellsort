# A whole-partial-word unit fee without restarting the phases

2026-10-19. Actual-fee continuation toward the paid compression target.
This proves a growing-scale bound for the ENTIRE unit-only partial
compression history, and an explicit mixed acquisition bill. It does
not pay that mixed bill and is not a new general Shellsort upper.
No frozen artifact is changed or executed.

Let S be the 2,3-smooth support. Consider ANY fixed partial word using
only gaps g>=H from S, with repetitions allowed, whose actual terminal
array retains every lag >=H. Assume its passes are truly fundamental
(held2g and3g) on the actual same-input history. Both the minimum-gap
and terminal-tail hypotheses below are required; they do not hold for
a general sparse Pratt compression stopped at minimum gap H.

There is an absolute constant C such that if EVERY actual successful
exchange of this WHOLE partial history has original numeric span1,

    W_partial <= C N log(2H).                         (PU1)

This concerns the one actual partial trajectory, not a selected unit
subhistory of a mixed trajectory. It does NOT supply a uniform sparse
compression with these two endpoint parameters. In particular, it is
not an O(N log q) theorem for Pratt compression of Fix(q,q+1) to q^a.

## Why a long executed unit gap was already held

A span1 inversion exchange changes only its own physical comparison:
comparisons involving other physical sites keep their directions, since
no numerical key lies strictly between the two exchanged ranks. Hence
every NEVER EXECUTED physical lag retains all its comparison directions
from entry to exit. The terminal tail therefore implies that every
missing-support lag t>=H was already held at entry.

Choose an absolute M such that #S intersect[1,t]<=t/8 for all t>=M.
If an executed g>=max(4H,M), there are g-2H+1 possible splits u+v=g
with u,v>=H. At most2#S intersect[1,g] choices have u or v in S. Since
g-2H+1>=g/2+1 and the forbidden count is <=g/4, a split with BOTH
unexecuted parents exists. Both parents were truly held at entry, so
their positive sum g was also held. All ordinary complete passes preserve
it; the g-pass has zero moves throughout this trajectory.

Thus every active pass has H<=g<max(4H,M). Each distinct gap can move
only once, since after its first complete pass its order persists.
Every active pass is fundamental and costs at most N/2. There are
O(log(2H)) smooth gaps in [H,4H), uniformly in H: for each exponent of2,
the exponent of3 lies in an interval of fixed length log_3 4, and only
O(log(2H)) exponents of2 occur. The additional range below fixed M has
an absolute number of gaps. This proves PU1.

The argument does not assume that pure-unit local banks are linear.
It uses all missing-support comparisons at the REAL terminal checkpoint
and therefore shares acquisition through every phase of the same word.

## A precise mixed continuation, with a real unpaid bill

Increase the absolute M if necessary. For every smooth g>=max(4H,M),
assign globally fresh distinct missing-support lags u_g,v_g>=H with
u_g+v_g=g. The usual greedy construction still works: support plus
all previously used summands forbids at most3#S intersect[1,g] sites;
at most6#S intersect[1,g]+1 choices fail for either summand or equality,
whereas the allowed interval has g-2H+1>=g/2+1 sites. Choosing the
uniform sparsity threshold1/16 instead of1/8 gives strict slack.

Let P be the actual used gaps >=max(4H,M), and T the union of their
assigned missing parents. Set the physical kernel

    k(h)=+1 for h in P,  -1 for h in T,  0 otherwise,
    V(x)=sum_(physical inversions) k(lag).

Transitivity and global freshness give V(entry)<=0 on EVERY input.
All nonzero k have lag >=H, so the actual terminal tail gives V(exit)=0.
An actual exchange at a gap in P drops its own term by1; other executed
gaps have own coefficient0. For each of its delta-1 numerical-intermediate
keys, the two other physical comparisons can increase V by at most2.
Keys outside that numerical interval have no effect. Consequently

    W_P <= 2 sum_(ALL actual successes)(delta-1).      (PU2)

The few short smooth passes have total work O(N log(2H)) by their
true fundamental prices, without any unit-span assumption. Thus

    W_partial <= C N log(2H) + 2 E_partial,
    E_partial=sum_(ALL actual successes)(delta-1).    (PU3)

Every term is on the same complete partial trajectory, including the
acquisition of later hard configurations. PU1 is exactly the E=0 case.
PU3 does NOT bound E by O(N log H), and the gross Q price can leave it
very large. In particular it cannot be applied to just the remaining
thin successes after deleting the thick ones: their production has to
stay in E. Closing this actual mixed excess/inside-refund bill is still
the next obligation toward the desired growing-parameter compression.

## Essential minimum-gap versus terminal-conductor distinction

For a general actual partial word let its minimum gap be G and its
terminal retained tail start at C>=G. The same whole-unit argument only
removes executed gaps >=max(4C,M). Its short smooth count is therefore

    O((1+log C)(1+log(C/G))),

and the paid whole-unit/mixed bound has this count in place of log H.
The earlier statement is the special case G=C=H. A sparse input-
independent acquisition word generally needs G much smaller than C:
all target-window holes in [C,2C) must be individually acquired if its
minimum new gap remains >=C. For example, a Pratt prefix may establish
tail C only after it has executed gaps down near sqrt(C); the general
count then still has two logarithms. TG has minimum H and terminal
tail H, but its dense core is precisely why the sparse support argument
does not apply. Thus this endpoint observation does not currently buy
the desired paid compression. The distinction was caught while deriving
the note, before any registration or asymptotic claim.
