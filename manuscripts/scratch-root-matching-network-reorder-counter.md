# Matching-word network compilation does not permit descending reordering

This note tests a proposed route to strengthen the universally matching
scan lower. It provides an explicit counterexample to the required
same-support reordering step, not a new asymptotic Shellsort bound.

## Exact compiler and its scope

Suppose each requested g has its 2g and 3g orders already held on every
reachable input, or vacuous at the physical length N. Each g-runner is
ordered at every lag at least two. Its possible adjacent inversions are
disjoint. Thus one left-to-right sweep of the fixed comparators
(i-g,i), i=g,...,N-1, sorts that runner and agrees with complete insertion
at the pass endpoint, with the same successful-move count.

Induction compiles a whole universally matching word into a sorting network
of exactly B=sum_g(N-g) comparators. This count is the original scan bill,
not an assertion that the actual insertion comparison count equals B.
The already-paid held-order premises depend on the chronological prefix.

Cypher's stronger Shellsort-network bound assumes monotonically decreasing
increments. This restriction appears explicitly in the author's publication
abstract: [IBM Research, Cypher 1993](https://research.ibm.com/publications/lower-bound-on-the-size-of-shellsort-sorting-networks).
The corresponding bound for arbitrary increment sequences stated by
[Plaxton and Suel 1997](https://doi.org/10.1006/jagm.1996.0825) has the
log-log denominator squared. Compilation alone therefore does not justify
using the stronger decreasing-order result for the arbitrary-order class.

## An explicit obstruction to the proposed reordering

Take N=24 and the fixed complete-insertion word

    w=(12,14,16,8,4,6,2,9,3,1).

The first three requests have vacuous double/triple parents. Gap8 has
parent16 and vacuous24; gap4 has parents8 and12. At gap6, parent12 is
held and parent18=14+4 is held. Gap2 has parents4 and6; gap9 has
parent18=12+6 and vacuous27; gap3 has parents6 and9; gap1 has parents2
and3. These are actual prefix orders by preservation and additive
transitivity. Therefore w is universally matching, and its one-sweep
network sorts every original input. Its scan/network count is165.

Now reorder exactly the same support to

    d=(16,14,12,9,8,6,4,3,2,1).

The original distinct-key permutation

    x=(0,1,13,2,3,4,5,6,7,8,14,15,16,9,17,10,18,11,19,20,12,21,22,23)

is sorted by w's sweep network, agreeing at EVERY pass boundary with
standard complete insertion. Actual insertion pays24 moves and188 key
comparisons on x. But d's one-sweep network outputs

    (0,1,2,3,4,5,6,7,8,9,10,11,13,12,14,15,16,17,18,19,20,21,22,23).

The positions12 and13 (zero-based) are inverted. The network obtained by
simply sorting the gap labels is not a sorting network.

For clarity, COMPLETE INSERTION with word d still sorts x, as it must
because it ends in gap1. This counterexample does not say otherwise, and
does not establish a lower or upper on its actual comparison cost. It
refutes only the proposed identical-support, one-sweep reordering shortcut.

A smaller diagnostic N9, w=(5,6,3,4,2,1), loses the parent-ready premise
at gap4 when reordered, but its reordered whole sweep network still sorts
all512 binary inputs. That diagnostic alone would not prove the above
claim. The N24 example checks the final output directly. No minimal-N
claim is made.

## Reproducibility and next obligation

Run python verify_root_matching_network_reorder.py. It imports no existing
checker, proves the finite parent certificates by independent additive
closure, and executes insertion and one-sweep networks on both the binary
source and its once-ranked distinct-key source. It checks every original
pass boundary, actual moves/comparisons, the sorted complete-insertion
outputs, and both unsorted reordered-network outputs. The saved JSON is PASS.

Exploratory searches that found the witness are not used as an asymptotic
argument or a minimality certificate. A stronger class lower still needs
an arbitrary-order network theorem or a proved transformation with a paid
size bound; neither is supplied here. The unrestricted fixed-word goal
remains open, and no new registered theorem number is added for this probe.
