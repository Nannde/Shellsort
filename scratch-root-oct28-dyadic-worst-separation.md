# Worst-case separation for every word in the audited dyadic support

2026-10-28. This is a corollary of the external Zang lower interface
(scratch-root-oct28-zang-lower-interface.md), combined with the explicit
support geometry in dyadic-shellsort-average/02-preliminaries.md. It is not
an internal proof of the Zang theorem and it is not a lower for arbitrary
Shellsort schedules.

## DS1. Geometric envelope of every supported word

Fix k in {3,4}. In every complete dyadic band with h sufficiently large,
the construction chooses exactly k gaps in [h,2h), and the next band has
scale at most h/2. Let l_1>...>l_p=1 be any realized supported word.
For an index s before the finite low-scale tail, after
r=floor(s/k) complete bands the next gap lies below the corresponding
scale. Since h_0<=N/2 and floors only improve the upper bound,

    l_(s+1) <= 2N exp(-(log 2)s/k).                    (DS1)

The harmless factor 2 absorbs the incomplete top band and the floor in the
successive h updates. For s=O(sqrt(log N)) all relevant bands have
ceil(h/2)>=k once N is large, so the exact-k premise holds in the range used
below.

## DS2. Zang lower applied to the support geometry

Write a=log(2)/k and t=log N. Choose

    s=ceil(sqrt(t/(2a))).

For large N this is within the exact-k range and s>=2. The two terms in the
denominator of Zang's theorem satisfy

    l_(s+1) <= 2N exp(-a s),
    N^(1-1/(2s)) = N exp(-t/(2s)).

Both are at most N exp(-sqrt(a t/2)+O(1)). Therefore the theorem gives,
for every realized word w in the dyadic support,

    max_x W(w,x)
      >= c_k N exp(sqrt((log 2)/(2k) * log N) + O(1)).    (DS2)

Here c_k>0 absorbs the absolute constant in the external theorem and the
factor 2 in (DS1). In particular the worst-case moves are
N exp(O(sqrt(log N))) lower-bounded, hence superlinear by a factor that
outgrows every fixed power of log N.

## DS3. Quantifier separation

DS2 concerns max over the original input after the word is fixed. The
independently audited average theorem instead says that before fixing the
input,

    sup_x E_word TOTAL(w,x)=O(N log N),

and Fubini selects one word with uniform-input average Theta(N log N).
There is no contradiction: the hard input supplied by Zang depends on the
chosen word, whereas the average theorem keeps one original input fixed
before averaging over words. This is a concrete instance where WORD and
INPUT quantifiers cannot be exchanged.

The result also prevents a misleading use of the average construction as a
candidate worst-case solution. It does not imply that every deterministic
word has a large worst-case TOTAL with the same constant, because TOTAL
contains comparisons/scans and Zang's interface directly controls only
successful swaps; it does establish the displayed worst-case move
separation for every supported word.

No frozen registered section was modified by this note.
