# Randomized input-independent minimax is Theta(N log N)

This note records the all-N randomized relaxation of the main objective. A
word is sampled before the original input and every sampled word individually
sorts every input. The deterministic fixed-word problem is not relaxed by
allowing input-dependent choices; only a pre-input distribution is allowed.

## R1. Upper

The audited strictly decreasing dyadic/narrow-band distribution gives, for
every fixed original permutation x,

    E_WORD TOTAL(w,x)=O(N log N).

Therefore its worst-input WORD expectation is O(N log N). The same bound
applies to W and C separately because C<=TOTAL. Restricting to strictly
decreasing words does not change this randomized upper order.

## R2. Common-source lower

Let H=floor(N/2) and use the closed atom source A_H from section 187. The
atom fragmentation proof is one actual whole-history input and holds for
EVERY legal fixed sorting word:

    W(w,A_H)>=H log(2H)/(2 log 5).

The source is chosen independently of w. Hence for every distribution mu on
input-independent sorting words,

    sup_x E_mu W(w,x) >= E_mu W(w,A_H)
                     >= H log(2H)/(2 log 5).

Since C>=W and TOTAL>=W, all three randomized minimax objectives have the
same lower order. Thus, for J in {W,C,TOTAL},

    inf_mu sup_x E_mu J(w,x)=Theta(N log N),

including the infimum restricted to strictly decreasing word distributions.

## R3. What remains deterministic

This theorem does not select one word that is simultaneously good on every
input. The finite N=4 game already has deterministic move value4 versus
randomized value3; the exact verifier checks all five reduced words, 24
inputs, the half-half optimal mixture, 1600 block cases and 640 atom-history
cases. Large-N derandomization is the unresolved integrality gap. The
comparison/TOTAL deterministic lower remains the Poonen bound, while the
randomized relaxation is already linear-logarithmic.

Reproduction:
  python verify_root_oct28_randomized_minimax_bridge.py

The command returned PASS on 2026-10-29.
