# Keeping the helix under a physical parity split

2026-10-17, unregistered structural research. This note identifies the
entry object that a Gray recursion must retain. It is not a move bound.

An actual array holding gaps d and R=bd+1 has binary d-chain LOW counts
a_0,...,a_(d-1). Write

    z_0=b+1+a_(d-1)-a_0,
    z_r=b+a_(r-1)-a_r (r>0).

The held R inequalities say exactly z_r>=0; sum_r z_r=bd+1. Therefore
the cyclic walk consisting, for each runner r, of one +b step followed
by z_r steps -1 has total -1. The cycle lemma roots it as a full ordered
(b+1)-ary tree with d internal vertices and bd+1 leaves. Equivalently it
is a rational Dyck object of slope b with a distinguished cyclic phase.
For b=1 this is the ordinary Catalan class, under the standard binary
tree/plane-tree correspondence. No novelty is claimed for this
classical encoding.

Now suppose d is even, and execute only physical even gaps. This really
splits the array into its two parity chains. In each chain the retained
gap d becomes d'=d/2. The retained odd gap R does not become R/2;
instead its even multiple 2R, genuinely held by additive closure,
becomes R=2b*d'+1. Thus the child entry is (d',b')=(d/2,2b).

Its leaf count b'd'+1=bd+1 is unchanged. Its internal count halves.
After j exact physical parity splits, d_j=d/2^j and b_j=2^j b, while
the same leaf scale bd+1 remains. This prevents a false recurrence
which would replace every child by an adjacent-anchor (d',d'+1) class.

There is an EXACT leaf-preserving coarse view at the binary-word level.
Let d=2e. The true even physical child has e-runner counts A_s=a_(2s);
the true odd child has counts O_s=a_(2s+1). Their helix parameter is 2b.
Writing cyclic subscripts for the parent chips, direct substitution gives

    z^E_s=z_(2s-1)+z_(2s),
    z^O_s=z_(2s)+z_(2s+1).

The wrap terms agree because the exceptional parent +1 occurs in exactly
one pair of each partition. Thus the TWO true child ideals are the two
offset adjacent-pair coarsenings of ONE parent chip cycle. Each retains
the same bd+1 leaf mass. They generally have different cyclic phases
and cannot be identified with the same rooted tree.

## A common entropy budget for the two true children

Put M=bd+1 and define the normalized chip energy

    E_d(z)=(d/M) sum_r z_r ln(d z_r/M),

with 0ln0=0. It lies in [0,d ln d]. Log-sum/Jensen on each adjacent
pair gives

    E_(d/2)(z^E)<=E_d(z)/2,
    E_(d/2)(z^O)<=E_d(z)/2,

and hence their SUM is at most E_d(z). This combines BOTH actual child
restrictions rather than purchasing a separate parent budget for each.
The exact nonnegative difference is

    E_d(z)-E_(d/2)(z^E)-E_(d/2)(z^O)
      =(d/(2M)) sum_r [z_r ln(2z_r/(z_r+z_(r+1)))
                    +z_(r+1) ln(2z_(r+1)/(z_r+z_(r+1)))].

At multiple pure physical coarsenings these inequalities telescope on
one binary partition tree. This is a strict cross-scale bookkeeping
lemma. It does not yet pay a successful insertion action: actual Gray
phases change the parent ideal between levels, and their nonnegative
production/refund must be accounted for on that same history.

More explicitly, after j complete static physical restrictions put L=2^j.
The 2^j child chip vectors collectively list EVERY cyclic length-L
window sum of the original z exactly once. This follows inductively
because the two child restrictions use the two adjacent-pair offsets.
Writing W^L_r=sum_(i=0)^(L-1)z_(r+i), their TOTAL energy is exactly

    F_L(z)=(d/(LM)) sum_r W^L_r ln(d W^L_r/(LM)).

Thus the actual physical-subchain hierarchy has the all-sliding-window
bank as its exact common energy. Its conditional level atoms are
F_L-F_(2L), with capacity at most d ln2. These are the same conditional
entropy atoms already treated by the transport agent's one-lifetime
signed repricing theorem, now with an explicit actual-subchain meaning.
This identification is not a new independent entropy monotonicity
claim and must retain the existing temporal refund rule when applied
to changing actual checkpoints.

For compressed-hole Gray the exact physical map has one jump, as proved
in the companion basis-geometry note. Its even-index restriction can
cross a physical parity change at that jump. A valid recursion must
therefore carry both the helix parameter b and the segment phase; the
index Gray bit alone does not supply an actual parity-chain split.

The attractive remaining possibility is to control the real marked-key
search by one leaf-preserving hierarchy, paying repeated branch visits
with an initial rank-edge hook ratio or a common leaf budget. This is
still an obligation, not an established amortized search lemma.
