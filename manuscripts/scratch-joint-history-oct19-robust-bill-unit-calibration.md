# One genuine unit pass already gives a normalized quadratic-log robust bill

2026-10-19. All-size calibration of the ACTUAL ledger in
scratch-joint-history-oct19-robust-span-variation-bank.md. This rules out
bounding that ledger's nonnegative negative-excess bill by
o(N log^2 N) without additional cancellations. It is not a lower bound
on actual move count and does not end the positive research.

Fix g=2^a, N=2g, and the ordinary rank input

    x=(1,3,5,...,2g-1, 0,2,4,...,2g-2).             (UC1)

All inversions have physical lag at most g. Therefore EVERY gap >g is
initially held, and the numerical-descending Pratt prefix above g is
genuinely inert on this one input. The next g-pass makes precisely g
matching exchanges (2i+1,2i), each of global numeric span1, and gives

    y=(0,2,4,...,2g-2, 1,3,5,...,2g-1).             (UC2)

This is an actual growing-N initialized history, not a freely chosen
late pass state.

For 1<=h<g the h crossing-bank pairs have initial common rank span
2(g-h)+1 and final common rank span 2(g-h)-1. No other distance-h pairs
are inverted. Hence, in the exact-lag notation of RV,

    s_h=S_h(x)-S_h(y)=2h,
    d_h=I_h(x)-I_h(y)=0,
    u_h=v_h=2h.                                    (UC3)

At h=g one has s_g=d_g=g, u_g=2g, v_g=0. All quantities at h>g vanish.

Let K(h)=sum_(smooth d|h)d[beta^ell(h/d)-eta], and n=max(-K,0).
The normalized negative bill of this ONE active pass at price1/g is

    B_g=(2/g)sum_(h<g)h n(h).                      (UC4)

It satisfies

    B_g=Omega(g log^2 g)=Omega(N log^2 N).          (UC5)

## Elementary arithmetic lower, without rational S-unit estimates

Put A(h)=sum_(smooth d|h)d and

    T(g)=sum_(h<g)h A(h)
        =sum_(d smooth<g)d^2 sum_(1<=s<g/d)s.

The number of smooth d below g is Theta(log^2 g). Each term in the
last sum is O(g^2); for d<=g/2 it is at least c g^2. Consequently

    T(g)=Theta(g^2 log^2 g).                       (UC6)

On the other hand define f(t)=sum_(1<=s<t)s beta^ell(s). For fixed L,
the integer short-length layer {ell<=L} has only polylog(t) elements.
For any epsilon>0 choose L with beta^(L+1)<epsilon. Splitting at that
layer gives f(t)<=O_L(t polylog(t))+epsilon*t(t+1)/2. Thus

    f(t)=o(t^2).                                   (UC7)

Expanding K, its positive base contribution to the h-weighted sum is

    P(g)=sum_(d smooth<g)d^2 f(g/d)=o(g^2 log^2 g). (UC8)

To justify uniformity, fix a large constant T0. For d<=g/T0 use
f(g/d)<=epsilon(g/d)^2. Their total is at most
epsilon*g^2 times the smooth count. For g/T0<d<g, there are only
O_T0(log g) smooth numbers: fixing the exponent of2 leaves a bounded
number of possible exponents of3 in this fixed multiplicative strip.
Each term is O(g^2), giving O_T0(g^2 log g). First let g grow, then
epsilon decrease. This proves UC8 including valuation-axis terms.

It follows that

    sum_(h<g)h K(h)=P(g)-eta*T(g)
                  =-Omega(g^2 log^2 g).

Since n(h)>=-K(h), UC4 proves UC5. This proof does NOT assume that the
integer short-length set F is closed under division by smooth numbers;
only its elementary density0 property was used.

## Even net robust potential production has this size

The positive-base upper also gives sum_(h<g)h p(h)<=P(g), since
p(h)<=sum_(smooth d|h)d beta^ell(h/d). Applying UC3 to the EXACT RV9,

    R(x)-R(y)=2 sum_(h<g)h K(h)+2g p(g)
             =-Omega(g^2 log^2 g).                 (UC9)

Here p(g)=O(g), so the own term is only O(g^2). Thus the robust
potential really increases by Omega(g^2 log^2 g), and its price1/g
positive production is Omega(N log^2 N), although the pass itself has
only N/2 successful shifts and all are global-unit.

Therefore merely retaining other positive-lag credits within this
pass does not reduce the nonnegative production bill to
O(N log N log log N). A useful continued argument must retain the
large negative signed initial stock and the later signed Abel stocks,
combine a different field that cancels this unit production, or change
the word/price. The wholeword target remains active beyond this
calibration.
