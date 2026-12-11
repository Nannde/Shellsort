# Exact lower-degree corridors for the weighted smooth word

2026-10-17, unregistered active proof research. This arithmetic is used to
localize dynamic marked-key reset debt, not asserted as a cost bound.

Let degree(2^a3^b)=a+2b. Within degree d, decreasing numerical order is

    G_j=2^(a-2j)3^(b+j),  j=0,...,k,

where all exponents are nonnegative. Adjacent gaps satisfy

    G_j-G_(j+1)=2^(a-2j-2)3^(b+j)=h_j,
    degree(h_j)=d-2,
    G_j=4h_j, G_(j+1)=3h_j.                         (DC1)

Consequently any same-layer interval has an exact future corridor

    G_0-G_k=sum_(j=0)^(k-1)h_j.                     (DC2)

The h_j occur in the SAME decreasing order in degree d-2. Thus a marker
right move by G_0 followed by a left move by G_k has signed net right
physical displacement equal to an actual consecutive lower-layer gap
sum. Omitting h_j below the prefix cutoff q does not make them free;
those are residual corridor obligations. Likewise if a gap is already
held at entry it is a genuinely retained segment of the corridor, rather
than a missing paid pass. The general word has repeats only if explicitly
added; this construction uses each included smooth gap once.

The degree order is genuinely legal for matching whenever q,q+1 entry
and all originally missing smooth holes q<=g<q(q-1) are executed:
2g and 3g have degrees d+1 and d+2 and hence were executed earlier if
missing initially, or already held. Their orders persist. Each actual
pass therefore has the real retained 2g,3g parents. Same-layer differences
in DC2 have smaller degree and may still be unheld at the time of the
reset; declaring them held would erase the debt this route must pay.

Pure-phase subset-sum dissociation alone cannot exploit DC2. The numbers
G_j have all subset sums distinct: if a signed relation has coefficients
in {-1,0,1}, factor its smallest powers of2 and3. Reducing modulo3 forces
the first remaining coefficient to be divisible by3, impossible. (Or use
the rational-root theorem for a polynomial evaluated at3/4.) Hence long
same-layer geometric subsequences are not eliminated by the static
collision contradiction. Actual background motion and parent constraints
remain necessary.

The forward task is a dynamically valid corridor flow: a collision's
washed-out LOW parent must leave a concrete rank/position interval via
one or more future actual gaps; DC2 then gives a lower-degree location
for the resulting debt. Such a witness must retain one true source and
its marker, not choose the largest independently at each layer. No
bounded multiplicity or wholeword fee theorem is yet proved here.
