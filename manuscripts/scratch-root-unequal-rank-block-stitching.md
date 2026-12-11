# §486 任意不等长 rank-separated blocks 的全 word stitching

2026-10-16。勘误488：486.2补全global rank offset；486.4的边界条件为A_b+r>=q，r=i mod q，和已通过的verifier一致。旧稿已保存为before-488快照。

2026-10-16。Root 独立继续 §485。这里给出一个可复用的正向
block-stitching lemma：block 长度可以不同，gap word 可以任意顺序、
重复、包含大于局部 block 的 gap；moves 完全可加，comparisons 有
精确的跨 block correction。它不是把不同输入的 stage maxima 相加，
而是同一个原始输入、同一个完整 actual orbit 上的逐趟分解。

### 1. 构造和定理

取正整数 block lengths `L_0,...,L_{s-1}`，令 `N=sum L_b`。
物理区间为

\[
 I_b=[A_b,A_b+L_b),\qquad A_b=\sum_{c<b}L_c,
 \tag{486.0}
\]

给每个 block 一个 ordinary permutation `z_b` of `0,...,L_b-1`，
构造全局 permutation

\[
 x[A_b+i]=B_b+z_b[i],\qquad B_b=A_b.
 \tag{486.1}
\]

所以 block `b` 的全部 key 小于 block `b+1` 的全部 key。令 `w` 是任意
合法 gap word；允许任意次序、重复、vacuous passes，且不要求 prefix
已经排序。

对 gap `q`，记 `F_q` 为标准 insertion q-pass，`w|_b` 为把 `w` 中每个
gap q 替换为同一个 q、但只保留 `q<L_b` 的局部 word（原顺序和重复
完全保留）。则对每一个 prefix `w_{\le t}`，都有逐 block 的实际恒等式

\[
 F_{w_{\le t}}(x)[A_b+i]=A_b+F_{(w_{\le t})|_b}(z_b)[i],
 \tag{486.2}
\]

并且 block rank intervals 始终保持分离。因而完整 word 的 successful
shifts 精确分解为

\[
 W_w(x)=\sum_b W_{w|_b}(z_b).
 \tag{486.3}
\]

这条式子对同一个 `x` 和同一个 chronological word 成立；不需要各
block 独立，也不需要每一趟重新选择输入。

### 2. comparisons transfer 的精确公式

标准 insertion 的实际 key-comparison 数不是固定的 `(N-q)_+`：若元素
一路移动到本地 chain 的根，最后可能没有失败比较。因此跨 block 的
修正必须保留 actual prefix-record。设在第 q 趟之前，block b 的局部
chain 状态为 `u_b`。对局部位置 `i`，令

\[
 h=\lfloor i/q\rfloor,\quad r=i-hq,
 \qquad
 B_q(u_b;i)=1\{A_b+r\ge q\}\,1\{u_b[i]
       <u_b[i-q],u_b[i-2q],\ldots,u_b[r]\},
 \tag{486.4}
\]

空的局部前驱集合按真值 1 处理。第一个指标说明全局 q-chain 在
局部 block 之前确实还有一个 predecessor；第二个指标说明局部
insertion 已经扫过本 block 的全部前驱。此时且仅此时，局部运行在
到达 root 后还会多比较一次来自更早 block 的较小 key。于是

\[
 C_q^{\rm global}(u)=\sum_b C_q(u_b)
       +\sum_{b,i}B_q(u_b;i).
 \tag{486.5}
\]

这里的 `u_b` 是同一 actual history 的 block 状态，不能换成独立最坏
状态。若把比较定义为固定的物理 scan 数，则才退化为纯 geometry 项

\[
 K_q(L_0,...,L_{s-1})
  =(N-q)_+-\sum_b(L_b-q)_+\ge0.
 \tag{486.6}
\]

因此

\[
 C_w(x)=\sum_b C_{w|_b}(z_b)
       +\sum_{t}\sum_{b,i}B_{q_t}(u_{b,t-1};i).
 \tag{486.7}
\]

其中每次重复 gap 都重新计算 actual record。`K_q` 只适用于固定 scan
统计，不能冒充 key-comparison correction。特别地，
若每个 local word 都完整排序对应 block，则全 word 在这个 rank-separated
输入上完整排序，当且仅当每个 local projection 都完整排序；输出也是
各 block sorted output 的拼接。

### 3. 同一输入上的最大化与均匀局部 law

固定 block lengths 和 global word。由于 (486.3) 是 Cartesian product
上的逐点和，得到 exact minimax factorization

\[
 \max_{z_0,...,z_{s-1}}W_w(x)
   =\sum_b\max_{z_b}W_{w|_b}(z_b),
 \tag{486.8}
\]

而 comparisons 的 transfer 必须使用 (486.7) 的同一 actual records，
不能把各 block 的 maxima 和 boundary records 分别取得。若各 `z_b`
独立均匀，moves 期望逐 block 相加；comparisons 还要对 (486.7) 的
record indicators 取期望。

这给 arbitrary-n 的 block stitching：不需要把 `N` 填充为等长倍数，
也不需要把局部 worst inputs 当成互相独立的随机变量。对任意 N，
任意长度分割都可直接使用 (486.3)--(486.6)。

### 4. 证明

归纳考察一个 pass。假设当前每个 block 的 key set 仍是自己的连续
rank interval。若 q-chain 的两个位置落在不同 blocks，较早 block 的
key 严格更小，所以该 cross-block pair 永远不是 inversion；insertion
q-pass 不会交换它们。所有成功交换因此在单个 block 内发生，而且其
局部 q-chain 顺序正是把全局 chain 限制到该 block 后的 q-chain 顺序。
所以 pass output 是各局部 pass 的 direct sum，并保持 rank separation。
这证明 (486.2) 与 (486.3)。

比较次数方面，局部 insertion 先完成自己的全部 predecessor tests。
当且仅当它是局部 prefix-min 且全局 predecessor 存在时，再多一次
cross-block failed comparison；这正是 (486.4) 的指标。逐趟求和得到
(486.7)。固定 scan 统计才可用 (486.6)。
最后，(486.3) 是独立 Cartesian factors 上的和，最大值和期望的
分解分别给 (486.8) 及其平均 corollary。

### 5. 独立核验和边界

`verify_root_unequal_rank_block_stitching.py` 用普通 finite insertion
逐趟记录完整数组，穷举小的 block permutations、任意不等长分割和大量
随机 words；另用独立的局部运行重建每个 prefix。核验逐 prefix 的数组
相等、moves、comparisons、`K_q` 和 output sorting 条件。

该节是一个真实的正向 stitching/comparison-transfer theorem。它没有
解决跨 block rank intervals 相互交错时的 signed endpoint flux，也没有
把 rank-separated direct sums 误当作 unrestricted ALL-input upper；
下一步仍需把 (486.2) 的局部轨迹与 §479--§480 的 divisor atom traffic
连接起来，才可能处理真正跨层混合 schedules。

| verifier/source | SHA-256 |
|---|---|
| verify_root_unequal_rank_block_stitching.py | 3aa56e711cb716c9d5daa5b99a463e1b21c4c2c745b0d35a5e6da00ec5319119 |
| scratch-root-unequal-rank-block-stitching-audit.json | cbed1dd669b0d07d90c21a6423428776bf07fdfe4f2436e3c26aa631a2fba807 |
