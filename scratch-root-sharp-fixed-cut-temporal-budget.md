# The sharp all-word fixed-cut temporal endpoint budget

2026-10-14. Root continues after section361, alone. This upgrades the
half-rotation calibration to a sharp finite all-N bound conditioned on
one actual cut's initial misplacement count, with an explicit common-word
attainment family. It reuses324/325 prefix import and169 maximum-span
invariants; no priority or Lean claim. It does not supply a small uniform
multi-cut/gap-grid bound for the balanced candidate or solve the optimum.

## All input arrays and all words at one fixed physical cut

For a permutation x of N distinct ranks, fix1<=h<N and let

    c=#{i<h:x_i>=h}=#{i>=h:x_i<h},
    Psi_h(x)=sum_(i<h) x_i-h(h-1)/2.

For ANY one positive fixed word Q and its genuine completed checkpoints
x_0=x,x_1,...,x_P, define the same-source prefix-import loss profile

    f_j(r)=#{i<h:(x_j)_i<r}-#{i<h:(x_(j-1))_i<r}, 0<=r<=N,
    V_h(Q,x)=sum_j sum_(r=0)^(N-1)|f_j(r+1)-f_j(r)|.

Complete passes commute with threshold and move lower keys left, so f_j
is nonnegative and its rank derivative is the original-key prefix-membership
change. Each actual cross-cut inverted exchange contributes one positive
and one negative key endpoint, so the triangle inequality gives

    V_h(Q,x)<=2W_h(Q,x),

where W_h counts actual successful exchanges crossing h. Each such exchange
also drops Psi_h by its numerical rank span>=1. Thus

    V_h(Q,x)<=2W_h(Q,x)
             <=2(Psi_h(x)-Psi_h(x_P))
             <=2Psi_h(x)<=2c(N-c).

The last inequality is sharp elementary rank arithmetic: the c wrong high
keys can sum to at most the top c ranks N-c,...,N-1; the c missing low
keys sum to at least0,...,c-1. Their sum difference is c(N-c). The other
prefix keys cancel against the ideal prefix. This holds for arbitrary
orders/repetitions/vacuous gaps, including words which do not finish sorting.

Section361's entire initial capacity profile K_(h,r) is ALWAYS unimodal:
for r<h its discrete slope is0 or1, and for r>=h it is0 or-1. Its peak
is c and its total rank variation is exactly2c, on every input. Therefore
small peak/variation alone cannot replace the sharper budget c(N-c).

## One universal fixed word attains the bound for EVERY admissible h,c

For any0<=c<=min(h,N-h), arrange the two physical sides increasingly as

    left: c,...,h-1, followed by N-c,...,N-1,
    right: 0,...,c-1, followed by h,...,N-c-1.

Empty ranges are omitted. This ONE original permutation has exactly c
misplacements, Psi_h=c(N-c), and ordinary inversions c(N-c), all across
the same cut. Use the input-independent full descending word

    Q_N=(N-1,N-2,...,1).

Every actual successful exchange in this trajectory crosses h and has
globally adjacent numerical endpoint ranks. Proof: the two physical sides
are increasing. For a maximum-span inversion A>B at i<j across the cut,
if an intermediate numerical rank C with B<C<A existed, it would lie
on one side. On the left, increasing order forces its position left of i,
making(C,B) a LONGER inversion; on the right its position is right of j,
making(A,C) longer. Both contradict maximality. Hence A=B+1. Swapping
adjacent numerical ranks between the two sides preserves each side's
increasing order. Section169's elementary maximum-span invariant ensures
every exchange of the full descending word is of this maximum-span type;
all successful edges in a complete pass form a disjoint matching.

Every exchange therefore removes exactly one ordinary inversion, with no
third numerical rank between its endpoints. All c(N-c) initial inversions
are sorted, giving W_h=W_total=c(N-c). In each complete pass, disjoint
adjacent numerical endpoint pairs give distinct isolated unit impulses
in the rank-import profile f_j, at least two ranks apart. Thus each
pass TV(f_j)=2W_h(pass), and the final identity has Psi_h=0. We obtain

    V_h(Q_N,x)=2c(N-c).

This is attained on the SAME fixed word for every h,c, not an input-dependent
choice of gaps. Consequently the universal fixed-cut temporal bound above
is sharp, even at c=1, where initial capacity peak1/TV2 permit temporal
variation2(N-1). At c=min(h,N-h), it contains the growing half-rotation
quadratic example of361 and sharpness reaches a full N² scale.

The result is a maximum over words at a single cut, not a lower holding
for every word. Other schedules can sort a particular witness more cheaply.
Likewise the separate sharp sources for different h,c cannot be summed
to infer a common-input many-cut lower.

## What the candidate-wide potential still has to prove

This provides a quantitative bound rather than only a static-state formula:
arbitrary same-source temporal variation at a cut is paid by its real
rank-excess reserve, and the worst reserve at fixed c is known exactly.
It also shows that a uniformly small c_h profile is insufficient by itself
to give a small ALL-cut/gap-weighted budget. A useful global certificate
must bound the actual Psi_h after paid prefixes, or link selected cuts,
gap scales and numerical endpoints so the c(N-c) prices are not charged
independently. The full Shellsort comparison/move optimum remains open.
