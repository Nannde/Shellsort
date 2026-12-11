# 全前缀约束的周期 lift 来源与快速完整趟计数

2026-10-11。Root 接 §331 后的 burst 候选。这里的作用是扩大并精确核验
prefix-fixed 来源，避免用一次三角来源的混合效果推断任意输入。
有向 difference constraints 和 affine inversion length 是经典工具；不作
首创声明，不是 Shellsort 渐近复杂度结论，未 Lean 验证。

## 1. 一整个整数周期类的全前缀相容性

取 period d≥1，任意整数向量 F=(F_0,...,F_(d−1))，定义

    v_a=dF_a−Σ_bF_b，    X_i=i+v_(i mod d)。

Σ v=0，所有 v_a 有同一 residue modulo d，故 a+v_a modulo d 是 a
的共同循环平移，X 是 Z 的 bijection。F 共同平移不改变 v。
反过来，每个零均值整数 v、所有 v_a 同余的 affine bijection，都可如此表示：
取 F_a=(v_a−v_0)/d，则 dF_a−ΣF=v_a。该类的共同数值 residue shift
未预先指定；若另强制 v_a≡0 mod d，就还有 ΣF≡0 mod d 的额外条件，
不能忽略这个条件来推广到指定 residue map 的 backward preimage 问题。

给一个实际完整前缀的全部 positive gaps G，令 s_g=g mod d，
edge cost c_g=floor((g−1)/d)≥0。X 为 g-sorted，当且仅当

    F_a−F_(a+s_g)≤c_g，           对所有 residue a。    (DC1)

因此同时 fixed by 全部前缀是一个精确整数 difference-constraint cone。
同 residue 多个旧 gap 可以保留最小 c_g；这是完全等价压缩，不能把某个
更强旧 gap 当无关而删除。s_g=0 只有恒真约束。所有前缀 gap 的实际
scan comparisons 仍计入完整词成本；约束压缩不等于免费省略扫描。

## 2. 有向最短路给精确的逐对位移 ceiling 和同源来源

在 Z/dZ 上放边 a→a+s_g，cost c_g。若 graph 强连通，记有向最短路
dist(a,b)。等价条件是 gcd(d,{s_g:g∈G})=1；有向 cycle 的正向边可绕回
其逆，故生成 subgroup 满 d 即强连通。zero-cost edges 也允许。

对所有满足 DC1 的整数 F，逐 path 相加给

    F_a−F_b≤dist(a,b)。                              (DC2)

这个 ceiling 逐对精确达到：对固定 b，取 F_z=dist(z,b)。Triangle inequality
dist(z,b)≤c_g+dist(z+s_g,b) 给全部 DC1，而 F_b=0，
F_a=dist(a,b)。它定义一个同时 fixed 全部旧 gaps 的真实整数来源，
归一化后仍精确达到 v_a−v_b=d dist(a,b)。

注意不同 b 通常给不同来源，不能把这些逐对 ceiling 相加声称一次实际
q-pass 达到；§304 的多中心相容性问题没有因为最短路而消失。本实验始终
选一个 b=0、只初始化一次 F，然后执行完整原词。

若 graph 不强连通，不同 components 间没有约束，可加各 component 的
常数让跨 component 差任意大；归一化 formula 仍给合法整数 v。
此时那些 pair 的 ceiling 无穷，不可用一个猜测 cap 宣称完整搜索。

如果有 zero-cost strongly connected subgraph，DC1 迫使 F 恒定，进而
v=0。特别是含一个 g<d 且 gcd(g,d)=1 的旧 gap 时，本类只能 identity。
这只消除了共同 residue-shift 的整数 lift 类；不消除全部 affine windows、
全部有限 d-sorted inputs 或任意输入。

将 X restrict 到有限 interval 后 rank-compress 一次，全 prefix 仍 fixed，
每一旧趟的 complete output 都是 identity map on that input。前缀成本
恰为对应 scans。来源的 cap V=max|v| 在 actual inversion swaps 保持，
旧 locality 证明可在 N≥64(P+1)V 的共同保护内区将全部周期 inversions
转移到同一有限输入。计算上同样核这个 margin，不以有限比值外推。

## 3. 每个完整 periodic q-pass 的经典 pair-length 公式

对任意 normalized affine bijection X_i=i+v_(i mod d)，并不限 DC1 类，
令 g=gcd(q,d)、T=d/g。分成 g 个 residue cycles，各 cycle 取
a_j=a_0+jq mod d，0≤j<T，并定义

    y_j=v_(a_j)+qj，    P=Tq。

y_j modulo P 互异；否则相隔一个非零 q-chain 距离的两 numerical keys
相同，违背 bijection。对一对 j<k，考虑所有它们的周期 translates。
从 j 向 k 的 inversions 数为 max(0,ceil((y_j−y_k)/P))；从 k 向后一个
j 的 inversions 数为 max(0,ceil((y_k−y_j)/P)−1)。因为 residue 互异，
两者之和恰为

    |floor((y_k−y_j)/P)|。

所以该 cycle 完整趟的 inversion 数（每原 residue 根计一次）精确为

    L_cycle=Σ_(j<k) |floor((y_k−y_j)/P)|。           (DC3)

对全部 cycles 相加，就是旧 AC2–3 的实际 periodic cost L_q。
非 coprime q、不齐 cycle sums、negative lifts 都处理；不是只算 ±1 gaps。

## 4. O(d log² d) 精确计算，而非 O(d²) 逐对扫描

写 y_j=P k_j+r_j，0≤r_j<P。由于所有 r_j 不同，对 j<k 有

    floor((y_k−y_j)/P)=k_k−k_j−1{r_k<r_j}。

因此 DC3 精确分解为

    L_cycle=Σ_(j<k)|k_k−k_j|+Inv(r)
             −2 #{j<k:k_j<k_k 且 r_j>r_k}。          (DC4)

第一项只需将 lifts 排序后用 Σ_j(2j−T+1)k_(sorted,j) 计算；第二项普通
merge inversion count；第三项是保 physical chain order 的三序 dominance，
用 time divide-and-conquer、cross-half 按 lift 排序、严格小于 lift 的
Fenwick residue 计数。lift 相等时不插入，residue 不等已保证。
每个 recursive node 的 Fenwick 仅压缩本 node 的 residues，不能用全 T
长零数组在所有小 nodes 初始化，否则又会引入 O(T²) 工作。
每层合计 O(T log T)，总 O(T log² T) arithmetic operations。
g 个 cycles 合计 O(d log² d)；整数 bit complexity 另依 keys/gaps 大小。

完整 output 复用旧 canonical fold：将 r 升序排为 R，
(Σ y−Σ R)/P=Tc+h，0≤h<T。令

    z=(R_h,...,R_(T−1),R_0+P,...,R_(h−1)+P)+cP，
    v'_(a_j)=z_j−qj。                               (DC5)

周期 shifted-residue multiset 与 cycle sum 都由真正 adjacent q exchanges
保留，DC5 是唯一 sorted lift，所以就是 actual complete pass output。
Span S 可由旧 exact E(v)−E(v')=2qS 得到；不是独立用它证明 DC3 成本。

`scratch_root_fast_affine_pass.py` 实现 DC3–5，含已 sorted 时的精确 no-op
检查。计数没有 floating phase 或猜测巨大 translation cutoff。

## 5. 独立核验及在当前 candidate 上的使用

`verify_root_fast_affine_pass.py`：990 个 arbitrary signed lift / distinct
residue windows 比对 DC3 的 direct pair sum 和 DC4 fast count；另 990 个
dominance counts 对 direct triples。1,120 个实际 normalized affine passes
对照独立旧闭式 O(d²) 公式，487 个 noncoprime；40 个 finite literal insertion
轨道核共同 protected interior output；16 个 64...512-bit 巨大整数 passes。
一般 DC1–5 来自上面的解析证明，不以 finite audit 代替一般定理。

候选使用 `scratch-root-burst-prefix-distance-source.py`：每个 target 的
**所有 actual earlier gaps** 纳入图，逆图 Dijkstra 从 b=0 计算 F，
构造 v 后直接核所有 old sortedness、residue bijection、mean 与 finite margin。
`scratch-root-burst-distance-source-whole-orbit.py` 再将所选来源执行完整词，
前缀 identity/no-op 用确切 sortedness 核，target 及 suffix 用 DC3–5，
每组只用同一个 source。不能相加不同 target 的最大值。

另 `verify_root_prefix_distance_affine_cone.py` 在 48 个 graphs 上按
dist(0,a)、dist(a,0) 的精确 bounded box 完整枚举 F_0=0 的整数 cone，
共 586 个 feasible states，648 个逐对 ceiling 均与 independent Floyd
最短路相同；168 个 finite literal 来源执行全部 oldpasses 均真正 no-op。
252 个 tent residue phases 直接核 max drop 公式。两个 verifier 都自行
实现独立参照，无需导入 mutable candidate scripts 或旧 frozen verifiers。

还用 twisted tents 作另一来源类：integer v_a=dA(h_(t a mod d)−mean h)，
t odd，h_a=min(a,d−1−a)。Amplitude 受全部 earlier gaps 约束，源与目标
均 exact integer。任一 old residue phase s 的 max tent drop 恰
min(s,d−s,d/2−1)，不是把它替换为单个 source 的 free low phase。

这些来源类仍只是任意输入的一部分。新的 tools 使 actual prefix
相容性与大周期成本计算可同时检查；没有证明 all-input upper，也未产生
all-word matching lower。候选的 scanning theorem 和缺失的 joint
return occupation 预算仍保持原 scope。
