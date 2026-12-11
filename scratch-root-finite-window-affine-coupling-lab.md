# 边界完全相容的特殊 affine window：任意有限排列的 ordered-block 平铺

2026-10-11。未编号 laboratory。用途是明确 period=N 的 affine 类包含所有
有限 N-key 输入，但不能把旧 small-period/source-specific 上界免费推广到这里。
这是 ordered rank-block concatenation 的直接推论，不作新理论首创或最优声明。

取任意 N-key permutation pi，定义 X_(a+kN)=pi_a+kN，a∈[0,N)、k∈Z。
其 normalized displacement v_a=pi_a−a 满足 Σv0，故是一个真实 affine
bijection，period N。每个长度 N block 的 raw keys 是该 block 的连续
rank interval。任意跨 block 的 physically earlier key 都比 later key 小。

所以任意 positive gap q 的 original chain inversion 都在同一个 block
内。Complete q-insertion 无交换跨 block，没有 key 迁出自己 block。
在每条 global q-chain 上，每 block 的子段是有限输入中一个 residue
chain，前后 blocks 的 rank intervals 已排序，故完整输出恰为

    Q_q X = ordered-block tile of Q_q pi。

这对 arbitrary order/repetitions 的 whole word 逐趟成立；每 period 的
exact inversion shift 数与有限 pi 的 W_q 完全一致，**没有边界误差**。
若 q≥N，两边都 no-op。完整 actual comparisons 在有限输入中按每条有限
chain root 计；不能把无 root 的 infinite chain 比较定义当成相同对象。
从 finite current block 用 exact W+N−q−records 可恢复 literal comparisons。

因此 §332 fast periodic inversion/output formula 可以当成另一个 finite
all-input oracle：v=pi−a 的输入输出和有限完整 pass 精确相同。它并不比
直接 finite chain merge inversion 的 O(NlogN) 算法更快，作用是复核 algebra
与 finite endpoint identity，而不是实现更快 Shellsort。

对 period d<<N、keys X_a=a+v_a 可能跨出 [0,d) 的 distance/tent 来源，
上面 block separation premise通常不成立。那些来源仍只能依旧 locality
margin给 finite coupling/lower；不能引用本 note 消除它们的 boundary budget。
同时“all affine sources已经测试过”的说法依旧错误：full period=N 的
pi 有 N! 个选择，small d fixed/growing 检验远未覆盖它们。

后续若能证明适用于所有这类 fundamental windows、与 period N 无额外
常数损失的 same-word upper，才是 candidate 的真正 all-input theorem。
目前没有该 upper。固定 source 相容性以及计算 exact costs不等于优化
max over所有pi；原长期最坏情况目标保持。
