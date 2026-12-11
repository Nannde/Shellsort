# Pair and physical nesting close the five-token histogram gap

Independent follow-up to scratch-agent-full-height-histogram-gap-61.md. No main-text edits. The earlier 35/2 witness satisfies token singleton expected nesting, but violates expected **physical** nesting. It is not a counterexample to the combined strengthening.

## 1. Rational certificate for the same actual D=5 state

Use the completed sorted-input gap-4 state $P=\{0\to4\}$, next $h=q=2$, chains C=(0,2,4), E=(1,3), and the full-histogram-linked transition. Each threshold has exact cardinality $k_C+k_E=t$. Define
\[
 u_t=\Pr(k_E=0)=\Pr(1,3\text{ both high}),
 \qquad v_t=\Pr(k_E=2)=\Pr(1,3\text{ both low}).
\]
Physical Hamming depends only on $k_E$, since cardinality fixes $k_C$. Direct evaluation of the admissible count pairs gives
\[
 \begin{aligned}
 H_1/2&=1-u_1,&H_2/2&=u_2+v_2,\\
 H_3/2&=u_3+v_3,&H_4/2&=1-v_4.
 \end{aligned}
 \tag{P1}
\]
Here $v_1=0$ and $u_4=0$ automatically. Summing and regrouping,
\[
 \frac12\sum_{t=1}^4H_t
 =2+(u_2-u_1)+(u_3+v_3)+(v_2-v_4).
 \tag{P2}
\]
Impose both-high expected nesting on the token pair {1,3}, and both-low expected nesting on the same pair. They give
\[
 u_2\le u_1,\qquad v_2\le v_3\le v_4.
\]
Since $u_3+v_3\le1$, (P2) proves
\[
 \boxed{\sum_tH_t\le6.}
 \tag{P3}
\]
The next-pass reward is at most 2: C has at most one inversion under its forced 0-before-4 relation, and E has at most one. Therefore
\[
 \boxed{R+2\sum_tH_t\le14.}
 \tag{P4}
\]
The compatible input ranks (0,4,2,3,1) attain R=2 and post-footrule 6. Thus this strengthened continuous relaxation has exact value 14, agreeing with the actual joint optimum. The proof uses only one pair's two-sided nesting, not a numerical dual and not any global joint threshold distribution.

Expected physical nesting supplies exactly the same sufficient inequalities: occupancy at E's first position is $1-u_t$, while occupancy at its second is $v_t$. Therefore adding postphysical marginal nesting also yields the exact upper 14. This is true whether or not pair-token nesting is explicitly included.

## 2. One-sided pair nesting is insufficient

Keep the two C orders CA=(0,4,2), CB=(2,0,4), and E orders EA=(1,3), EB=(3,1), each with marginal probability 1/2. Put probability 1/2 on each row at every threshold:

| t | C order | E order | (kC,kE) | token low set | Hamming |
|---:|---|---|---|---|---:|
| 1 | CA | EB | (0,1) | {3} | 2 |
| 1 | CB | EA | (0,1) | {1} | 2 |
| 2 | CA | EB | (2,0) | {0,4} | 2 |
| 2 | CB | EA | (0,2) | {1,3} | 2 |
| 3 | CA | EB | (1,2) | {0,1,3} | 2 |
| 3 | CB | EA | (3,0) | {0,2,4} | 2 |
| 4 | CA | EB | (3,1) | {0,2,3,4} | 2 |
| 4 | CB | EA | (2,2) | {0,1,2,3} | 0 |

These laws satisfy all singleton expected token nesting and all token-pair both-low expected nesting. The full histograms and moment matrices are actual mixtures at each threshold. Their reward is 3/2 and their Hamming values are (2,2,2,1), giving objective 31/2>14. But u1=0 and u2=1/2 violate both-high/physical nesting.

The reversed/complemented construction gives a corresponding both-high-only witness, with Hamming (1,2,2,2), again objective 31/2. Explicitly its low-set rows are
\[
 \begin{array}{c|cc}
 t&\text{first half}&\text{second half}\\\hline
 1&\{0\}&\{1\}\\
 2&\{1,3\}&\{0,2\}\\
 3&\{0,2,4\}&\{1,2,3\}\\
 4&\{0,2,3,4\}&\{0,1,2,4\}.
 \end{array}
\]
The corresponding order pairs are CA/EB and CB/EA at thresholds 1 and 4, and CA/EA and CB/EB at thresholds 2 and 3. Every order marginal remains one half. It satisfies singleton and both-high nesting but violates both-low nesting. These are exact rational feasible lower bounds on the one-sided relaxations, not assertions about their maximum values.

## 3. The previous 35/2 witness and hierarchy scope

The earlier witness had postphysical low set {1} with probability one at threshold 1, but position 1 only with probability 1/2 at threshold 2. Hence it violates expected physical nesting at that position. Its pair {1,3} both-low probability also drops from 1/2 at threshold 3 to zero at threshold 4. It must only be described as a gap after full histograms and **singleton token nesting**, not after physical or two-sided pair nesting.

For D=5, two-sided nesting of one full two-token physical chain reconstructs the needed height tail inequalities directly. This small geometry does not justify a general closure claim: longer chains have more height levels, and routing-order coupling remains separate from transport of height distributions.

Exact-fraction checks verify both rational one-sided witnesses and (P1)--(P4). Diagnostic LPs also find equality of two-sided-pair strengthening and actual joint objectives in five additional sorted-prefix cases: D6/Q=(4), D6/Q=(5,4), D7/Q=(4), D7/Q=(6,5,4), and D8/Q=(4). Their respective values are 26,22,28,22,46. Those finite agreements are not a theorem for general D or histories.
