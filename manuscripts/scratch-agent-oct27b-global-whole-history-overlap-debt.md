# Whole-history packet entropy with an explicit imported-origin overlap debt

2026-10-28. Positive extension of FP/MP beyond disjoint-colour origins.
It applies to one actual ordinary complete-insertion history, with every
outside-key interaction retained and no support reset between rows.
It is a proved whole-history accounting theorem, not yet a small global
fee bound: the explicit overlap debt remains to be paid.

## OD1. Actual graph, one fixed original packet and chronological supports

Fix any set I of k original named keys. At the entire history's entrance
give each I-key its own singleton origin label, and each other key the
empty set. At EVERY actual complete g-pass, take its named-key ENTRY
inversion graph. Standard insertion swaps every one of those entry
inverted pairs exactly once and no other named pair; so graph edges
are actual successful shifts, even when the pass has long insertion
chains. Form each graph's connected components and replace every
carrying key's support by the union of the component's entry supports.

This is the same analytical whole-component over-union used in FP/MP.
It keeps every actual outside event and preserves every I-key's own
origin forever. No executed gap, numerical output or paid order is
replaced by this analysis. It is done throughout the whole word, including
passes that are not selected for the entropy charge below.

For a selected pass choose any genuine proper colouring of its ACTUAL
entry inversion graph and an actual maximum-degree upper U>0. True
Bg-order gives the usual B-colouring by entry g-runner position modulo
B; the theorem does not require that the origin sets of those colours
remain disjoint after earlier lower-valuation imports.

## OD2. The exact local overlap term

In one actual graph component C, let n_c be the count of named I-keys
currently carrying colour c, and n=sum_c n_c. Let S_c be the union of
ALL entry supports carried by keys of colour c in C, including actual
outside keys. Put

    a_c=|S_c|,   A=|union_c S_c|,   Z=sum_c a_c.

If n=0, there are no charged I/I edges and the component contributes
zero. Otherwise A>0; also n_c>0 implies a_c>0 because each I-key
retains its own distinct origin. Empty colours cause no division.

Define the nonnegative actual overlap ratio debt

    D_C=n log_2(Z/A).                                (OD1)

It is zero precisely when the nonempty colour unions are disjoint.
It can be positive because earlier real passes carried the same origin
into more than one current colour. This quantity is calculated on this
one chronological state, not from an independently optimized packet.

## OD3. Exact entropy inequality without a disjointness assumption

Let Psi=sum_(named key in I) log_2|support(key)|. At C's real analytical
over-union every named I-key obtains size A and its old size is at most
its colour-union size a_c. Therefore

    DeltaPsi_C>=sum_c n_c log_2(A/a_c)
      = n H(p)+n KL(p||q)-n log_2(Z/A)
      >= n H(p)-D_C,                                (OD2)

where p_c=n_c/n, q_c=a_c/Z. KL>=0 is the elementary log-sum inequality.
All terms use the same entry component; there is no claim that its
old support sizes actually equal a_c or that the coloured unions are
independent. The true potential increment is always nonnegative.

The actual I/I edge count E_C is at most U(n-max_c n_c), since every
edge has an endpoint outside the most populated colour. The elementary
entropy bound H(p)>=2(1-max p_c) gives

    E_C <= (U/2) n H(p)
         <= (U/2)[DeltaPsi_C+D_C].                   (OD3)

For completeness, one self-contained route to that entropy bound is
H(p)>=2(1-sum p_c^2)>=2(1-max p_c). To prove the first inequality,
build the distribution by splitting masses. A split a+b=s<=1 raises
entropy by s h_2(a/s)>=4ab/s>=4ab, using the elementary binary
h_2(t)>=4t(1-t). Its quadratic impurity 2(1-sum p^2) rises by exactly
4ab, so induction proves the bound. Thus no unproved multi-colour
entropy principle is needed.

## OD4. Whole-word theorem and comparisons/scans

At every selected pass t use its true degree cap U_t and sum OD3 over
its actual graph components. All unselected passes also have nonnegative
Psi increment; the supports were never reset. Initially Psi=0 and
finally every support has size at most k, so Psi<=k log_2 k. Consequently

    sum_(selected t) W_II(t)/U_t
       <=(k/2)log_2 k+(1/2)sum_(selected t,C) D_C.     (OD4)

Zero-degree passes have W_II=0 and are omitted, so there is no division
by zero. For one uniform U,

    W_II(selected)<= (U/2)k log_2 k
                           +(U/2)sum_(t,C)D_C.       (OD5)

This includes arbitrary outside-key interactions, lower-valuation
passes, row transitions and imports in the actual history. When all
colour unions are disjoint, the debt is zero and it recovers the
existing FP/MP theorem, which remains its priority source. OD's new
feature is the explicit whole-history debt when they overlap.

Partition original named ranks into fixed packets of at most d keys.
Sum OD5 for those packets, retaining each packet's actual support
history. Averaging a rank-packet offset as in FP/MP gives the legitimate
common-input bound

    W_selected <=(U/2)n log_2 d
          +(U/2) E_offset[D_all_packets(offset)]
          +D_rankspan/d.                             (OD6)

D_rankspan is the sum of the original numeric spans of ALL selected
actual swaps. If their gaps are >=G, it is at most their actual Q-drop
divided by2G; all intervening passes still remain on the true trajectory.
Different choices of offset each have their own honest overlap histories.
The expectation in OD6 is over the SAME uniform analytical offset used
to average the cross-packet count; one cannot replace its debt by the
minimum offset debt while keeping an independently averaged coarse bill.
Alternatively retain the exact debt and coarse count for each offset
and minimize their SUM. No independent per-packet best inputs are used.

Comparisons and scans remain those of the executed word: C<=W+scans
and TOTAL<=2W+2scans. OD6 supplies no saving for those costs by itself.
The new positive target is a uniform small upper on D_all_packets using
the actual cross-row imports, perhaps through the fixed-centre GS banks
or a released-stock argument. It is not assumed free, O(n), or paid by
degree alone. With arbitrary repeated colours it may be large.

## OD7. Scope of the next constructive obligation

This theorem avoids buying k log k entropy anew at every strict row.
It also states exactly what prevents that improvement from automatically
closing the whole-word price: repeated origin copies can occupy several
new colour classes. A proof of the desired smaller SC/OP cost must pay
that explicit debt or choose a real word that keeps it small.

The fixed-colour residue origins in FP/MP, the exact tensor activity
potential in DR/MC, and GS's once-only fixed-centre reserve are different
proved resources. OD permits them to be combined on one real history
without claiming that any one already supplies the missing global bill.

## OD8. Fresh actual verification

Run the new standalone `scratch-agent-oct27b-global-whole-history-overlap-debt.py`.
It constructs every full pass's actual entry inversion graph, chooses a
genuine Bg-held colouring, records exact insertion fees, and keeps the
same original-packet supports through arbitrary selected AND unselected
passes. Local OD2 is checked in exact integers as

    Z^n product_c(n_c^n_c) >= n^n product_(I-key in C)|S_key|.

The charged inequality OD3 is independently checked in exact integers
as

    2^(2E_C) [product |S_key|]^U <= Z^(nU).

Whole-history logarithmic bookkeeping is also checked numerically with
the exact component values; that numerical calculation is an audit of
the analytic telescope, not its proof. No old verifier is imported.

Fresh counts: 968 ordinary histories, 5,608 actual complete passes,
11,762 moves, 39,224 key comparisons and 29,992 scans; 50,821 original
packet histories and 97,586 component-packet checks, including 2,623
components with genuinely overlapping colour unions and 70,412 charged
actual packet swaps. All exact local and whole-history checks passed
with exit0. The output audit is
`scratch-agent-oct27b-global-whole-history-overlap-debt-audit.json`.
