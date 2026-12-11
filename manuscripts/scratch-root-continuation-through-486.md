# Continuation checkpoint through §486

2026-10-16。Goal 保持 ACTIVE；本 checkpoint 只记录已经登记的真实
进展，不把局部正向接口当作 unrestricted matching 终局。

## §484–§485：固定 arity 与真 uniform INPUT

§484 给出了任意固定 arity `k` 的周期 first-active branching 下界，
允许 arbitrary order、repetition、pass count，并用有限 periodic bridge
避免把趟数当作额外假设。§485 进一步以多元超几何 prefix law 将原始
uniform INPUT 的 rank windows 接到同一周期 LOW+marker 费用；固定 `k`
的平均 moves 为 `Omega_k(N log N/loglog N)`。完整的 disjoint k-child
sorting prefix 对 uniform original permutations 有精确 pushforward，
所以固定 bounded-arity completed barriers 的均值下界升到
`Omega_K(N(log N)^2/loglog N)`。这些结果没有扩大到 growing arity 或
跨层 interleaving。

## §486：不等长 rank-separated block stitching

对任意不等长 block partition、连续且互相分离的 rank intervals，以及
任意合法 gap word，逐趟 actual state 保持 direct-sum。于是 moves 在同一
输入、同一 chronological word 上精确加和；这不是不同 stage 的独立取极值。

标准 insertion 的 key comparisons 不能写成固定 scan 数。对 block-local
position `i`，只有当它是局部 q-chain 的 prefix minimum，且局部 chain
根之前仍有全局 predecessor 时，才额外付一个跨 block failed comparison。
公式 (486.4)–(486.7) 精确记录这个 actual-history correction；固定物理
scan 统计另由 (486.6) 给出。因而 comparisons transfer 保留了真实
prefix records，而不是把 scan overhead 冒充 key comparisons。

`verify_root_unequal_rank_block_stitching.py` 已通过 15,628 个 exhaustive
and random finite cases，覆盖不等长 blocks、所有小局部排列、重复/乱序/
vacuous gaps、逐趟状态、moves、comparisons 和 final block sorting。
全库 `verify_registered_sections_root.py` 通过：§174–§486 连续，1223
displayed formula pairs，1130 registered hashes，zero mismatches。

## 下一接口

把 §486 的 local prefix-record correction 接到 §479–§480 的 divisor-atom
occupation：先在每个 rank-separated block 记录真实 residue endpoint flux，
再研究 block intervals 发生有限交错时 correction 是否可由共同
rank×residue Green energy 支付。不能把 §486 的 separated-block 条件
直接推广到 unrestricted inputs；跨层 interleaving、全部 schedules 的
matching upper/lower、以及 uniform-original expected TOTAL `O(N log N)`
仍未解决。

反向结果、反例和模型勘误继续只能作为边界信息；只有可推广的正向构造
或覆盖全部 schedules 的完整匹配界才允许结束任务。
