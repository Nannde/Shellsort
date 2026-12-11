# Whole-history coalescing work and the size of a cyclic mixer component

2026-10-19 root actual-traffic continuation. The following pays a
different explicit part of any matching word, and gives a precise
long-relation restriction on its unpaid cyclic part. It does not
bound the latter part or settle the final asymptotic objective.

Use fixed original numeric key identities. Immediately before a
complete matching pass, partition them into connected components
of the graph of ALL prior actual successful key-pair exchanges.
No failed gate is an edge. Every component's keys occupy EXACTLY
the set of their original physical sites: all its prior swaps
were internal. Equivalently, the connected components of the graph
of successful PHYSICAL edges are the same partition, viewed on
those original sites. This holds after every prefix and follows
inductively when a transposition merges two components or acts
inside one. Keys are not presumed to remain at their original site.

Call a success COALESCING if its two keys belonged to DIFFERENT
components at the ENTRY of its complete matching pass. Charge it
to its endpoint in the smaller old component (break equal sizes
in a fixed way). Each key is charged at most once during this
pass, since the actual pass is matching. If its old component had
size c, the new component after the pass has size at least2c:
the charged edge joined it to a component at least as large.
Other edges in the same pass only enlarge that union. Therefore
each charged key can receive at most floor(log_2 N) charges over
the ENTIRE actual word. Consequently, for arbitrary pass order,
arbitrary number of matching passes, and arbitrary inputs,

    W_coalescing <= N floor(log_2 N).                    (SC1)

This includes parallel connections between the same two old
components; it is not just the N-1 edges of a sequential DSU tree.
Comparisons within an old component remain uncharged. No sorting
completion, binary bound, or physical support sparsity is needed
for SC1.

Now suppose every gap is used in just one complete phase. Let a
success at new gap g have both endpoints inside ONE old component
C of size m. By site-set invariance, its physical endpoints are
two sites of C. The prior successful physical-edge graph on C is
connected. A simple path in this graph between those sites has at
most m-1 edges, all at EARLIER gaps f. Summing its signed physical
increments gives the exact integer relation

    g = sum_(edges of that old path) +/- f.              (SC2)

Its total coefficient length after cancellation is at most m.
The coefficient of g is1, because g never appeared earlier. Thus
it is nontrivial, independently of balanced commuting squares.
If the support selection forbids such relations through length
L(g), then

    any cyclic success at g has |C|>L(g).                (SC3)

SC2 itself uses just component invariance and once-only gaps;
matching is needed for SC1's per-key whole-pass charge. It is not
necessary to reconstruct a potentially huge history of every
individual key on the old path.

For the actual parent-compiled word MC, SC1 immediately pays all
coalescing moves by O(NlogN), including parents and the finishing
tail. Its smooth tubes, however, contain short internal relations,
so SC3 cannot be transferred to all its gaps from DE8. For the
original DE word, DE8 applies to mixers, and SC3 is valid, but
those ordinary insertion passes need not be matching, so SC1
cannot be asserted for their entire phase using this proof. These
two scopes are kept distinct. The remaining task is to retain
enough long-relation control after matching acquisition, or to
pay the nonmatching same-phase traffic, and then control cyclic
work inside large old components on the SAME rank history.

In particular, becoming larger than L is only a necessary condition
for cyclic work; a component can thereafter support many phases.
Resetting its NlogN coalescence budget at every scale is invalid.
The root rank-tree late bill, the repeat-pair restrictions, and
this partition refer to the same original tokens and may be used
together, but do not on their own cover those large-component,
premature, mesoscopic events.
