# 整条 gap word 的共同秩路径：相邻 binary thresholds 的 marked 差分与精确费用

2026-10-11。Root 独立续推 §§304–305。本文提供一个正向接口：不分别选择每趟的最坏输入，而是用同一条初始 rank-revelation path，精确计算任意完整 gap word 的全部 moves 和 key comparisons。其 edge cost 只需一个实际 binary low-set 轨道与一个 marked token。对固定宽度的入口偏序，该全 word 最坏值可在 polynomial-size ideal graph 上精确计算。

新增未 Lean 验证。该接口尚未给出 unrestricted asymptotic improvement：空入口偏序的 ideal graph 仍指数大，前缀建立小宽度的代价仍需在同一个输入上支付。它扩展 §135 的单趟 reward/terminal rank grid，沿用 §74 的逐秩一次收费原则；不把一个一般 Bellman oracle 当作最终答案。

## 1. 单个 binary mask 的实际作用与相邻阈值差分

位置为 [0,N)，所有 keys 互异，压缩成 ranks 0,...,N-1。
以集合 I 表示 low tokens 的物理位置。完整 q-pass 对 low-set 的作用记为 T_q：
在每个 q-chain 上，保留 low 数量，输出该链相同数量的最左位置。
这正是标准 insertion sort 与任意秩 threshold 的交换律。

T_q 保持包含关系与集合大小。若 v notin I，在 v 所在链上令

    r=v mod q, c=|I intersect {r,r+q,...}|,

则有严格有限恒等式

    T_q(I union {v}) = T_q(I) union {r+qc}.               (MR1)

r+qc 位于原数组内且不在 T_q(I) 中，因为该链至少有 v 这一个非low位置。
因此相邻 threshold sets 的差始终是一个 token，可沿任意 word 精确追踪。

## 2. 一个 rank edge 的整条 word 费用

给定 Q=(q_1,...,q_p)，任意正整数 gaps，顺序与重复任意，允许某些 gaps>=N。
对一条初始 rank edge I -> I union {v}，定义

    B_0=I, z_0=v,
    B_j=T_(q_j)(B_(j-1)),
    z_j=(z_(j-1) mod q_j)
         +q_j |B_(j-1) intersect chain_(q_j)(z_(j-1))|. (MR2)

B_j 是同一个初始 low-set 的真实 binary orbit；z_j 是相邻 threshold orbit
的唯一差分位置。全过程不引入新的低秩集合或单趟最坏状态。

在第 j 趟前，令

    k_j=floor(z_(j-1)/q_j),
    a_j=|{u in B_(j-1):u<z_(j-1),u=z_(j-1) mod q_j}|,
    w_j=k_j-a_j, f_j=1{a_j>0}, c_j=w_j+f_j.             (MR3)

所有量非负。w_j 是该 marked rank 在这一趟作为较小 endpoint 的全部成功交换，
f_j 是它自身插入步骤的失败 key comparison 数，c_j 是该步骤完整 key comparison 数。

证明：较小 ranks 恰占据 B_(j-1)，marked rank 位于 z_(j-1)。它插入之前，
本链较早位置已经内部排好，但其较小/较大 tokens 数不变，后方 token 未被触及。
原来较早的 k_j 个 tokens 中，a_j 个更小，其余全部更大。marked token
跨过恰好 k_j-a_j 个更大 tokens。若 a_j>0，停在一个较小 token 后面，额外
进行一次失败比较；若 a_j=0，成功交换后到达链头，由边界结束，没有失败 key 比较。
链头情形 k_j=a_j=0 自动覆盖。q_j>=N 时所有这些费用均为0。

注意 z_j 是完整 pass 后的位置：后来的更小 tokens 还可能将该 token 推向右侧。
MR3 不把净 endpoint 位移当作成功交换总数。

## 3. 一个共同 rank path 精确给出全部真实费用

对初始普通排列 x，令 v_t 为初始 rank t 的位置，

    I_t={v_0,...,v_(t-1)}, t=0,...,N.

这是一条从 empty 到全部位置、每步加入一个位置的共同路径。
threshold交换律和 MR1 给每一步 marked token 正是实际 rank t，
所以 MR2 的 z_j 等于该 rank 在真实完整 pass j 后的位置。
MR3 又精确计算其插入费用，故

    W_Q(x)=sum_(t=0)^(N-1) sum_(j=1)^p w_j(I_t,v_t),
    C_Q(x)=sum_(t=0)^(N-1) sum_(j=1)^p c_j(I_t,v_t).    (MR4)

每次成功交换只在较小 rank 的 edge 上收费一次；每次失败比较只在当次插入rank
的 edge 上收费一次。这不是对所有 binary inversions 的 threshold sum，
没有 rank-span multiplicity divisor，也没有 §74 全局 variation cancellation。
各趟共享的是同一条 I_t 路径；同一 rank 的全部实际位置由同一对相邻阈值轨道确定。

MR4 对没有最后gap1的有限 prefix 同样精确。限制到完整合法排序word只是其特例。
重复gap1后，已排好输入的各rank除最小者均贡献一次失败比较，正确产生N-1扫描费用。

## 4. 入口偏序、完整 common-source 最坏值与固定宽度

允许入口已知偏序 P（箭头表示初始 ranks 的递增关系）。只允许 I 为 P-ideal，
edge I->I+v 要求 v 的所有旧 predecessors 均已在 I 中。
这些完整路径与所有初始 rank assignments extending P 一一对应。
若 P 是已完成 prefix 的物理半群DAG，则它们恰是整个 prefix 的共同固定输出集。

给任意固定非负 pass weights alpha_j,beta_j，定义可显式计算的 edge weight

    omega(I,v)=sum_j [alpha_j w_j(I,v)+beta_j c_j(I,v)]. (MR5)

最长路径的权重精确等于

    max_(x extends P) sum_j[alpha_j W_(q_j)(x_(j-1))
                           +beta_j C_(q_j)(x_(j-1))],  (MR6)

其中 x_(j-1) 是该同一初始x的真实轨道。每个 maximizing path 能重建实际输入。
这里没有分别最大化各趟，也没有将max moves与max comparisons随意相加。

若 P 包含 w 条覆盖所有位置的互不相交已知递增链，链容量 n_1,...,n_w，
每个 ideal 由各链前缀长度表示，节点数不超过 prod_s(n_s+1)，每点至多w个候选edge。
额外跨链关系只删去不合法节点/edge。显式模拟一条 edge 的 marked binary轨道需
O(pN) 次常规数组操作，因此一个直接算法时间

    O(pNw prod_s(n_s+1))                               (MR7)

且可保留实际最坏输入witness。固定w时对N,p为多项式。r-sorted entrance取w=r，
各链是物理mod-r链，容量相差至多1；不要求N整除r，也不要求Q与r整除相容。
用N位整数实现集合时需要额外按bit操作成本计费，不影响固定w的多项式结论。

P为空时w=N、节点2^N，MR6仍精确但不提供高效全局优化。已经完成的prefix若不包括
在Q中，MR6只计算后续cost；不能凭Fix(P)集合抹掉之前prefix在同一个输入上付过的费用。

## 5. 现在得到的是明确的全word势函数不等式目标

任何显式 node function V，在sink为0，若对每条合法edge满足

    V(I)-V(I union {v}) >= omega(I,v),                 (MR8)

就对所有同源实际输入给出MR6<=V(empty)。这是辅助rank-revelation势，
不声称V沿每个实际compare-exchange下降。

MR8的右侧现已由一个binary实际轨道和一个marker明确给出，覆盖整条word、
全部秩和comparison correction。可以寻找依赖整个轨道surface的混合项，
而不再仅对各中心边际或各趟最坏值作拼接。直接把最长路径值叫V当然总能成立，
但不会构成渐近复杂度推进；有用结果必须给可压缩公式和足够小的统一entry预算。

本节没有给这种small-entry V，没有证明pratt以下的upper，没有加强Poonen lower，
也没有把固定小宽度入口的优势当作任意输入的免费性质。

## 6. 独立全轨道验证

`verify_root_whole_word_marked_rank_path.py` 不导入任何旧 verifier。

* 37886组相邻binary masks/marker/q，逐一验证 MR1。
* 对N2至6、所有长度<=3且gap取1至N+1的940条words、所有普通排列，
  验证323414条真实轨道。逐rank逐pass比较全部成功交换、失败比较和实际位置，
  共1900066次rank-edge使用、5380272个rank/pass credits，全部一致。
* 对所有这些word的r-sorted入口，8322次独立rank-DP maxima与穷举最坏值相等，
  分别核W、C、W+C，非把两种最坏输入混在一起。
* 200条长度更长的随机实际word，含反复、乱序、gap>N、重复最终1，全部逐rank核过。
* 固定宽度例：N40/r2只需441个ideals；N24/r3需729个，N20/r4需1296个；
  都重建最大rank assignment并执行完整实际word确认相同目标值。

一个严格共同源例子：N6、r4-sorted entrance、Q=(3,2)，maxW5、maxC9，
但max(W+C)=13而非14。MR6保留这种真实相容性；具体witness见audit。
这只是演示全word接口的精确性，不将小常数例子包装成最终复杂度结论。
