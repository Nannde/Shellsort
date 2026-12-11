# A quantitative cover-inflation mechanism for the variational field

2026-10-19. This is an initial-field construction and a quantitative
constraint on its optimization, not a Shellsort move bound. It uses the
same field conventions as the root's current Ferrers calculation. The
root is independently pursuing the all-color drift/KKT proof.

Let q=3k, k>=2. For s=0,...,k-1, the three consecutive columns have

    L=(4k+2s, 4s,   4s+2),
    R=(4k+2s+1,4s+1,4s+3).

These are exactly the ranks 0,...,6k-1, each once, and L_i<R_i in
every column. Available physical-bank edges have source i<=sink j.
Use any nondecreasing numerical threshold field tau_i. Let M be the
number of high-left errors L_i>tau_i plus low-right errors R_i<tau_i.
For each high-left error define

    a_i=#{j>=i: tau_i<R_j<L_i},
    m_i=#{j>=i: R_j<tau_i},

and use the root's logarithmic term log(1+a_i/(m_i+1)); use its reflected
definition for low-right errors. Denote the sum by Phi.

## CI1. The unique minimum cover, and why its log charge is large

Every actual inversion is from one of the k high L sites, located at
the first column of a triple, to a low R in its own or a later triple.
The high L sites cover every inversion. If a cover omits r>=1 of these
sites and the earliest omitted triple is s, it must include all 2(k-s)
low R sites in triples s,...,k-1. Since k-s>=r, its size is at least

    (k-r)+2(k-s)>=k+r.

Thus the unique minimum vertex cover consists of the k high L sites.
For a threshold field, its error sites form a vertex cover: if both
endpoints of an inversion i<=j were correct, then

    L_i<=tau_i<=tau_j<=R_j,

which is impossible. Therefore M>=k. If M=k, precisely those k high L
sites are errors, every R is correct, m_i=0, and the s-th high L has
a_i=2(k-s). Consequently

    Phi=sum_(r=1)^k log(1+2r)=Theta(k log(k+1)).

The minimum cover itself is compatible with a threshold field: use
tau=4s+1/2 at the first two columns of triple s, and tau=4s+5/2 at
its third column. A restriction to minimum Hall covers therefore
cannot prove the desired linear initial charge.

## CI2. Near-minimum covers still have a quantified entropy price

Write M=k+e. Let r be the number of high L sites which are not errors.
The previous cover argument gives r<=e. Hence the high L error count
is at least k-e, and the total number of all other errors, in particular
low-right errors, is at most 2e.

Among the first floor(k/2) high L sites, at least floor(k/2)-e are
errors. Each has at least k correct low R sites in its eligible suffix,
apart from at most 2e low-right errors. A correct R_j at j>=i obeys
R_j>=tau_j>=tau_i. Since all these low R keys are below the high L,
they are counted by a_i. Also every R_j<tau_i is a low-right error,
so m_i<=2e. Therefore, when e<k/2,

    Phi >= (floor(k/2)-e)
             log(1+(k-2e)/(2e+1)).                 (CI2)

For e=o(k), Phi/k is unbounded. A linear-cost field on this family
must spend a positive fraction of k extra error sites; an unspecified
single added error or local tie-break is insufficient.

## CI3. One common scalar field has a linear initial charge

Set every tau_i=4k-1/2. All k high L sites and all 2k low R sites
are errors, so M=3k=q. Every high L has numerator zero: all low R
keys are below tau, while eligible high R keys are above that high L.
Every low R also has numerator zero: eligible low L keys are below it,
while high L keys are above tau. Thus Phi=0 and

    C M+Phi=Cq.                                    (CI3)

This common field exports the entire local minimum-cover pattern into
one shared numerical partition. It does not assign each source a
private denominator account. A tempting interpolation is INVALID:
changing thresholds only on the last r triples does not give earlier
sources denominator 2r, because their m_i counts R_j<tau_i, not
R_j<tau_j. Future low-right error sites can still lie ABOVE the earlier
source's threshold. That compatibility condition is precisely why
cover inflation alone is not a proof for arbitrary ordinary entries.

The example supports a variational proof which permits controlled
cover inflation; it does not establish a general initial bound or an
actual-color drift theorem. The latter is the root's unresolved step.

No registered file, old verifier, or Lean source was run or changed.
