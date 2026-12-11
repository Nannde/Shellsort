# Actual physical-lag transport of monotone rank fees

2026-10-19 root ongoing positive interface. This is an exact actual
transport realization, not an improved complexity upper. Its small
initial signed banks do not pay negative-weight mass deletion for free.
No registration, frozen verifier, or Lean source is used.

Let phi(0)=0 be any nonnegative nondecreasing fee on nonnegative integer
rank differences. At every physical inverted pair (i,j), place mass
phi(x_i-x_j). Its physical lag is j-i. Consider one REAL inverted
exchange of a>b at sites i<j, gap g=j-i. There is a mass coupling from
the old physical pairs to the new physical pairs, with only deletion
and movement to SHORTER physical lag. The coupling is explicit:

* Its own pair deletes phi(a-b).
* At an internal site z, with key c between b and a, both old inverted
  child masses are deleted. If c<b, the mass at physical pair (i,z)
  drops from phi(a-c) to phi(b-c), so delete their nonnegative difference.
  If c>a, do the symmetric operation at physical pair (z,j).
* At an external left site z<i with b<c<a, move the full mass
  phi(c-b) from pair(z,j), lag t+g, to pair(z,i), lag t=i-z.
  At an external right site with b<c<a, move phi(a-c) from(i,z) to(j,z).
* At an external left site with c>a, BOTH endpoint pairs are inverted.
  Their masses swap between lags t and t+g. Keep a common mass
  phi(c-a) at each physical pair, and move the extra
  phi(c-b)-phi(c-a)>=0 from the long pair to the short pair.
  For an external right site with c<b, use the symmetric positive
  difference phi(a-c)-phi(b-c). The other two outside cases change no
  masses.

These cases exhaust every affected pair. There is no created mass,
no required upward physical move, and no independent source array.
Splitting divisible mass is just a proof coupling, not a new algorithm.
For phi(delta)=1_(delta>0), it is literal inversion-token transport:
one own token dies; each internal numeric-middle key deletes two;
each external numeric-middle key transfers one; all other tokens stay.

For phi(delta)=delta, the deleted mass at each internal site is
EXACTLY delta=a-b, regardless of its numeric relation to b,a. Together
with the own mass this gives

    total rank-span mass deleted = g*delta.        (MT1)

This agrees with drop(Q/2)=g*delta. External transfers merely move
mass between physical lags. It is not the ordinary inversion death
1+2k and must not be counted as successful moves.

## A true matching batch has bounded mass displacement

Suppose a complete g-pass is matching on its ACTUAL entry, for example
because that entry holds 2g and 3g. Every physical site participates
in at most one successful exchange. Under the preceding coupling,
a mass fragment that changes a physical endpoint moves it to the
other site of an exchange which has already occurred. That site cannot
be exchanged again in this pass. The other endpoint can move at most
once as well. Consequently every surviving mass fragment satisfies

    h_before=h_after+k*g,  k in {0,1,2}.            (MT2)

The mass may be split, but never merged in a way requiring loss of
this ancestry. One may track each infinitesimal piece separately.
This conclusion is limited to matching passes. Ordinary long insertion
chains can move the same physical-site lineage more often.

## Future-support discounts are valid per batch, not per microexchange

Let the current remaining gap support be S, including g, and let T be
the future support after the LAST use of g; assume final1 remains.
Use integer additive lengths l_S,l_T and beta in (0,1). MT2 gives

    l_S(h_before)<=l_T(h_after)+2,
    beta^l_S(h_before)-beta^l_T(h_after)
        >=-(1-beta²)*beta^l_T(h_after).             (MT3)

If k=0, coefficient change is nonnegative because T is a subset of S.
Thus only actually transferred surviving mass contributes the loss;
all unchanged mass receives the true nonnegative last-use discount.
The constant -eta cancels between surviving old/new weights. Deleted
mass has coefficient beta^l_S(h)-eta, which may be NEGATIVE. It must
remain as an actual deletion bill rather than discarded.

MT3 is a batch coupling. It does not delete g after every microexchange
and silently reinsert it before the next. It also does not allow an old
held order to be asserted at an intermediate microstate.

The interface links old physical holes, actual rank fees, and future
additive representations on one mass transport. A useful wholeword
result must still bound the transferred future-discounted mass AND
the negative-coefficient deletions together with their original signed
stock. No such sub-Pratt bound is proved by MT1-MT3 alone. Research
continues toward an actual all-N asymptotic effect.
