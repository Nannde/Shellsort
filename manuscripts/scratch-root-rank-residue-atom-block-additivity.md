# §487 Rank-separated stitching 下全部 atom 与 rank×residue transport 的逐块闭合

2026-10-16。勘误488：487.5只无条件断言R加和；R>=0需实际q-held与区间单调核。原verifier未直接计算V/R/external flux，不能用其10950 cases证明这些额外检查已执行；补核见§488。旧稿保存为before-488快照。

2026-10-16。Root 独立接 §486、§479、§480。这里把 block stitching
从 moves/comparisons 推进到全部真实 divisor atoms 和 rank-interval kernels。
这是同一输入、同一 chronological word 的正向接口，不是分别选择各 block
的 worst stage，也不把 separated source 当成 unrestricted upper。

### 1. 共同 rank-separated actual orbit

沿用 §486 的不等长 blocks `I_b=[A_b,A_b+L_b)` 和连续 rank intervals
`[A_b,A_b+L_b)`。任意 local permutations 拼成 `x`。由 §486，任意 gap
prefix 后仍有同样的 block rank separation；所有 successful swaps 都在单个
block 内，且每个参与 key 的 physical displacement 与 local run 完全相同。

对任意 divisor `d`、任意非负 rank-interval kernel `f`，定义 §480 的真实库存

\[
 I_d^f(x)=\sum_{i<j,\ d\mid(j-i)}[x_i>x_j]f([x_j,x_i]),
 \tag{487.1}
\]

并对入口 gap `g` 的 pair-lag samples 定义

\[
 J_a^f(x)=\sum_{i<N-ag}[x_i>x_{i+ag}]f([x_{i+ag},x_i]),
 \qquad
 T_{q,g}^f=\sum_{a\ge1}w_{Q,G}(a)J_a^f,
 \tag{487.2}
\]

其中 `d=gcd(q,g), Q=q/d, G=g/d`，`w_{Q,G}` 是 (479.2) 的 capped
weight。局部项使用同一 global rank labels；不进行会破坏 endpoint
information 的重新标准化。

### 2. 精确逐块分解

在任意 checkpoint `x_t`，不同 blocks 之间没有 inversion。因此所有
cross-block summands in (487.1) 和 (487.2) 都是零，而 block 内 physical
lag、divisibility、key pair 和 kernel value 与 global run 完全一致。于是

\[
 I_d^f(x_t)=\sum_b I_{d,b}^f(x_{t,b}),\quad
 J_a^f(x_t)=\sum_b J_{a,b}^f(x_{t,b}),\quad
 T_{q,g}^f(x_t)=\sum_b T_{q,g,b}^f(x_{t,b}).
 \tag{487.3}
\]

对每个实际 g-pass，§480 的 weighted successful-move fee 和 internal
endpoint dissipation 也逐块分解：

\[
 W_g^f(x_t)=\sum_bW_{g,b}^f(x_{t,b}),\qquad
 V_d^f(x_t)=\sum_bV_{d,b}^f(x_{t,b}),
 \tag{487.4}
\]

其中 `V` 只枚举真实同-d-atom swap 的内部 endpoint terms。因而
`R_{q,g}^f=I_d^f-W_g^f-T_{q,g}^f` 亦满足

\[
 R_{q,g}^f(x_t)=\sum_bR_{q,g,b}^f(x_{t,b}).
 \tag{487.5}
\]

上述R的加和恒等式不要求q-held。只有入口实际q-sorted且f为区间包含单调非负核时，§480.2才保证每个R>=0；不能在任意raw checkpoint声称非负。

这保持了 §479–§480 的同一 output stock：不能把某个 block 的 `R` 用来
支付另一个 block 的取得费，但可以在同一 history 上把所有 blocks 的
非负余量相加。

### 3. 全 word endpoint/transport 恒等式

对任意固定 legal word `w`，把 §480.7 的 internal passes、external signed
flux 和 initial/final inventory 全部在同一轨道上求和。由于 (487.3)–(487.5)
逐 checkpoint 成立，得到

\[
 \mathcal E_w^f(x)=\sum_b\mathcal E_{w,b}^f(x_b),
 \tag{487.6}
\]

其中 `\mathcal E` 可以是 §480.7 左端、右端，或包含 fixed nonnegative
mixture 的完整 endpoint Green ledger。external flux 也逐块相加；没有
凭空产生跨 block signed injection。对普通 moves，§486.3 与 (487.4)
同时给出 exact coverage；对 comparisons，则仍需附加 §486.7 的 actual
boundary prefix-record correction。

### 4. 意义与边界

这是一个真正的 atom/Green-energy block-stitching positive theorem：它把
不等长、任意 word 的 direct-sum history 送入全部 divisor/rank kernels，
并保留 `R` 的非负同 output 语义。它允许把一个已证明的 local transport
certificate 拼成 arbitrary `N` 的同源 certificate，只要 rank separation
确实由实际历史保持。

它没有解决 rank intervals 发生交错时的 signed endpoint flux；也没有允许
对不同 blocks 独立重置 retained semigroup 或 uniform image。跨层混合仍需
证明有限交错的 flux 能由共同 Green energy 支付，才能接近 unrestricted
ALL-schedule matching。

### 5. 独立核验

`verify_root_rank_residue_atom_block_additivity.py` 直接运行 ordinary
insertion，逐 checkpoint 计算多个 `d`、多个 `f`、无权 `J_a`、weighted `T`与weighted
move fee；这些项目再用local runs求和。原驱动未直接检查R/V/外部通量，其直接补核见§488。
它覆盖不等长 blocks、任意重复/乱序 gaps、所有小 local permutations 和
随机 larger cases，不把该原始驱动的有限通过当作R/V/外部通量已逐项核对。

| verifier/source | SHA-256 |
|---|---|
| verify_root_rank_residue_atom_block_additivity.py | 97a0d3b29d3d24ae522800e87f513b09da2c9ddde39251532cffde341d62666b |
| scratch-root-rank-residue-atom-block-additivity-audit.json | 7d9f495a779c26f8ffa46ab142bf7c9a3469d2cfe504c01fc7fad1b2c4eeb6d7 |
