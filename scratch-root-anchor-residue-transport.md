# §536 非整除 anchor 的 rank×residue transport：精确误差与全输入能量包络

2026-10-16，Root 独立续535。本节处理一个此前 frame 证明中的真实
缺口：已持有 anchor (a) 与当前分析 frame (d) 不必互相整除。
令 (h=(a,d))，写 (a=hq, d=hm)。本节给出同一输入上的
rank×residue 误差、全输入 energy cap 及可直接接入 §534 frame DP 的
接口。它是正向的非整除传递定理；没有宣称每个具体 word 的证书必然
严格下降，也没有把分析 frame 变化当作实际 gap。

### 1. q-shuffle 到 m-residue 的逐点误差

若输入已经 a-sorted，则在每个 h-chain 中，numeric sequence 是 q 个
按物理位置等距 q 的递增子序列的 shuffle。记该 h-chain 中一个 key 的
h-local row displacement 为 (U)，其 d-local displacement 为 (u)。
把 h-chain 的 rows 写成 (j)，把 d-chain residue 写成 (s=j\bmod m)。
将 q 个 anchor subsequences 与 m 个 d residues 的两个稳定 rank cuts
交叉，得到

\[
 U=m u+\epsilon,qquad
 |\epsilon|\le(q-1)(m-1).
 \tag{536.1}
\]

证明只用两次 counting：一个 h-prefix 在每个 q-subsequence 中至多
少一个 boundary discrepancy；把它投影到 m 个 residue 时，至多有
((q-1)(m-1)) 个 boundary crossings。相同结论也可由 q-shuffle
的 inversion word 逐次交换相邻颜色得到：每次交换至多改变 m-1 个
d-rank，而 q-1 个颜色边界各至多出现一次。它适用于不等长末端
chains，空颜色和 singleton 不贡献误差。

令 (A=E_h(x)=hsum U^2/2)，(e=(q-1)(m-1))，
(V=hn e^2/2)。由 Cauchy–Schwarz，

\[
 E_d(x)=\frac{hm}{2}\sum u^2
 \le \frac1m\big(\sqrt A+\sqrt V\big)^2
 =\frac{A+V+2\sqrt{AV}}m.
 \tag{536.2}
\]

这是对所有 a-sorted ordinary inputs 的上界；(A) 可以由 §533 的
held-anchor exact cap、§530 的 CRT cap 或 §534 的 global propagated
cap 替换。右端取整数 floor 仍安全，因为 (E_d) 是整数。若
(h=d)，则 (m=1)、误差为零，公式退化为原 exact anchor cap。

### 2. 可实现的有限来源与 leading coefficient

令每个 h-chain 使用 §533 的 centroid block extremizer，q 个 anchor
subchains 按物理 centroid 降序分配连续 numeric rank blocks；各 h-chain
之间用 disjoint rank intervals 拼接。这给出真正 ordinary input，保留
a-order，并在每个 h-chain 达到 held-anchor 的 coarse cap。其 d-energy
提供可复现的下界校准；当 (n\to\infty) 且 (a,d) 固定，transport
误差项是 (O(n))，而主能量是 (O(n^3))，所以 leading coefficient
为

\[
 \frac{a-h}{12ad}\,n^3+O_{a,d}(n^2).
 \tag{536.3}
\]

该来源只用于证明包络的尺度和检查共同历史，不声称它达到 (536.2)
的每个有限 (n) 上界；实现超预算时纯接口返回 UNKNOWN。

### 3. 接入实际 fixed word 的边界

`transport_frame_word_bound` 把 (536.2) 作为当前 frame 的一个额外
cap，再进入 §534 的 lcm switch DP。actual word、gap 顺序、重复和
scans 完全不变；只有证明用的 energy cap 改变。返回的
(C) 与 TOTAL 仍按原 word 的全部 scans 计费。若 transport cap 没有
严格改善，则接口退回 §534 上界，不丢失正确性。

因此本节完成的是非整除 rank×residue 的正向闭合，而非最终
(O(n\log n)) schedule。主问题仍需要把这种跨 frame transport 与
paid prefix、共同 future occupation 结合，证明一个随尺度增长仍为
对数的总 budget；次方向的 uniform INPUT 期望不能由本节 worst-case
包络替代。

### 4. 可复现验证边界

独立 verifier 检查：所有小 (n) anchor-sorted permutations 的
(536.1)/(536.2)、不等长 chain centroid 来源、严格插入排序的
W/C/scans、以及 UNKNOWN/非法输入分支。解析不等式负责 all-N，有限
枚举只核对实现；本节未 Lean 验证。

| implementation / verifier / audit | SHA256 |
| --- | --- |
| scratch_root_anchor_residue_transport.py | f6c9818b48335e9fdcffda70d4766b48706381476311609af65fc65ea0a5b655 |
| verify_root_anchor_residue_transport.py | ada16ee2b724959b7eeded899d4b03cb05f81e4c4983801e000502fff87955e5 |
| scratch-root-anchor-residue-transport-audit.json | c43b136532fe4a35320453e42813ef14e89371552bfbf8f996e793c795699d44 |
