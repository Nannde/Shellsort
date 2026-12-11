# A soft reference paid by tail footrule, via the inverse permutation

2026-10-19 root continuation. This strengthens CB7's quadratic tail
price for moves. It does not prove an improved final Shellsort order.

For an ordinary permutation x write u=x^{-1}, in array convention
u_a=position_x(a). Set D_a=|u_a-a|. Choose integer H>=1. In u call
an ENTRY bad when its displacement exceeds H. Put each bad entry
at its identity position, and fill the remaining positions with good
entries in their original physical relative order. Call the result v.
Use exactly the monotone good-site/good-rank matching proof of CB7:
v has maximum displacement at most2H. Thus y=v^{-1} also has
maximum displacement at most2H.

The physical relative order of two good entries is unchanged in u,v.
Every changed pair therefore contains a bad entry and is an inversion
in precisely one of u,v. For an old inversion a>b at sites i<j,
a-b<=D_a+D_b. Charge it to an endpoint with maximal displacement
(ties fixed), which is bad whenever the pair has a bad endpoint.
Each charged partner lies within numeric distance2D of this endpoint,
so there are at most4D partners. Here EACH PAIR costs ONE, not its
numeric span. Old changed inversions total at most4 sum_bad D.

For a new inversion in v, two bad entries cannot invert, since both
occupy their correct sites. Its good endpoint has displacement at
most2H and its bad endpoint has displacement zero, so their numeric
distance is less than2H. At most4H partners occur per bad entry.
Their total is at most4H #bad<=4 sum_bad D.

Physical Kendall distance between u,v counts these changed pairs.
Inversion of permutations exchanges physical adjacent transpositions
with adjacent-NUMERIC-label transpositions. Therefore the metric
relevant to the whole-word cost Lipschitz theorem satisfies

    d_numeric(x,y)=d_physical(u,v)
                  <=8 sum_(D_a>H) D_a.                  (IT1)

This does NOT identify physical and numeric Kendall metrics for the
same two permutations. The inverse permutations are essential.
The multiset of displacements is unchanged by inversion, hence the
right side uses the original global keys' actual displacements.

For an arbitrary fixed complete-insertion word w and integer m>4H,
the hard color-block bridge and whole-word numeric Lipschitz now give

    W_w(x)<=N A_m(w)/(m-4H)+8 sum_(D_a>H)D_a.            (IT2)

If x additionally holds every order in S, close the proof reference
y by all S-passes below N. This preserves the hard displacement cap,
fixes x, and does not increase the numeric metric distance, by IK2.
The conditional version is therefore

    W_w(x)<=N A_m(S,w)/(m-4H)+8 sum_(D_a>H)D_a.          (IT3)

All references are used for analysis only. Their entry constraints
are not free actual prefixes. This refines the soft error from
quadratic tail to tail footrule, but a general first-moment cap alone
does not make that error O(N) at H=O(F/N). No free all-input
derandomization or global contraction follows.

Fresh scratch_root_oct19_inverse_tail_check.py completed316,646
references (all permutations through length8 at all nontrivial H)
and240 longer actual partial or complete words. It independently
checks the inverse/label metric equality, hard cap, linear tail bill,
and whole-word cost difference. No frozen verifier was rerun.
