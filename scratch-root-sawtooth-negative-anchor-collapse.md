# 饱和斜坡不自动持久：一个完整负锚点将长 sawtooth 精确压到 O(d²) 位移

2026-10-11。Root 延续 §332 后同源饱和长段研究。这里给一个参数化的
actual-pass 精确公式，用来划清“当前有很多长段逆序”和“跨尺度保留库存”
的区别。只是指定来源定理，不是 candidate 的任意输入复杂度上界，
不作最早发现声明，未 Lean 验证。

## 1. 一个满足更早负锚点的 actual integer source

取偶数 d≥2、m 为 d 的正倍数，m≥d。令

    A=2m−d， q=m−1，
    v_a=A(a−(d−1)/2)，      X_i=i+v_(i mod d)。       (SC1)

A 偶且为 d 的倍数，所以全部 v_a 是整数且有同一 residue modulo d。
Σv=0，X 数值 residues 为共同 cyclic shift，故 X 是 Z 的 bijection。
其原始 raw error cap V=A(d−1)/2，位移幅度可以随 m 任意大。

在 physical residue circle 上，除 wrap 外全部 d−1 条 backwards edges
都有饱和 drop A。它同时 sorted 于 2m 和 2m−1，以及全部更大的 gap
g≡0 mod d，或 g≡−1 mod d、g≥2m−1。对 residue−1：a≥1 时需 g>A，
而 g≥2m−1>A；wrap drop 为负。对 residue0 增量为 g>0。
若 m 是 dyadic 且 d 是其 dyadic divisor，所有 earlier dyadic anchors
2^j m、2^j m−1 (j≥1) 因而在同一来源上真实 no-op。

不主张候选 earlier burst 增量都满足这些条件。若要把此来源用在一个
具体候选 prefix，必须再逐个检查全部 earlier gaps 的 sortedness；
本定理禁止把它们忽略以制造免费 entry state。

## 2. 原始 q-chain inversion 集合完全明确

q≡−1 mod d。以 original physical residue a 为 root，k≥1 个 q-step 后
residue 是 (a−k) mod d。先看 1≤k<d：

- k≤a 时，没有 residue wrap，数值 inversion span 是
  v_a−v_(a−k)−kq=k(A−q)=k(m−d+1)>0。
- k>a 时，v_a−v_(a−k mod d)=A(k−d)<0，故不逆序。

写一般 k=r+dℓ，0≤r<d。r0 不逆序；对 r>0，增加 ℓ 只将上述 span
降低 dℓq。最大可能 span 在 r=d−1、ℓ=1 为

    (d−1)(m−d+1)−d(m−1)=−m−d²+3d−1
                         ≤−(d−1)²<0。

所以所有 inversions 恰为每个 a 的 offsets k=1,...,a，没有遗漏更长 chain
offsets。由此 periodic complete-pass moves 及总数值 span 精确为

    L_q=d(d−1)/2，
    S_q=(m−d+1)d(d²−1)/6。                          (SC2)

这是 number of actual inversions，未按 rank span 把 moves 放大。

## 3. 一次真实完整趟的输出与 original token map

每个 original residue a 的 outgoing inversions 数是 a，incoming 数
是 d−1−a。其 q-chain 排序位置变动为 t_a=2a−d+1 个 steps，故 destination

    b=(a+qt_a) mod d=d−1−a。

使用 actual chain rank formula，而不是重新指定一个更平滑的来源，得到

    v'_b=v_a−qt_a
        =(A−2q)(a−(d−1)/2)
        =(d−2)(b−(d−1)/2)。                         (SC3)

所以输出的 raw displacement range 精确是

    range(v')=(d−1)(d−2)，
    max|v'|=(d−1)(d−2)/2。                          (SC4)

它完全独立于 m。此前任意巨大的 O(md) 位移和一个长度 d−1 的饱和 run，
在一个 complete negative q-pass 中被压到 O(d²)。后续任意 gap
g>(d−1)(d−2) 都是 no-op，无论 residue，也无论排序顺序。
实际后续 complete passes 保 raw cap，因此这条 no-op 结论在任意
更小 passes 插入之后仍成立，但这并没有证明那些更小 passes 自身便宜。

能量比也完全确定：

    E(v')/E(v)=(d−2)²/(2m−d)²。                    (SC5)

当 m/d 越大，这个特定来源的 remaining reserve 可以任意小。不能以
输入拥有一个长 saturated run 推断下一尺度有常数份额的 energy 或
steep-pair inventory。

## 4. 初始 distance cone 不是 actual-output 的闭合状态类

原始 v_a 全同余。输出相邻坐标差 v'_(a+1)−v'_a=d−2。
对 d≥4，这不是 d 的倍数，所以输出不在 §332 的共同 residue-shift lift
类里。真正 original raw-key residue label 依 destination b 发生 reflection：

    b+v'_b ≡ −b+C' (mod d)，

与 SC3 的 b=d−1−a 一致，原 key residue 沿 token route 保持。
“每个检查点用新 shortest-distance F 初始化”在这一例子中已经不是同一
actual orbit。下一步若研究 generic cone 的时间摊还，至少需要保留 residue
permutation labels，而不只是几何 slopes 或一个 fixed root distance field。

该非闭合结论不妨碍 §332 提供 initial prefix-compatible sources；
它只禁止把那个 initial class 的极值公式当作后续状态的默认同源公式。

## 5. 有限输入、边界与独立复现

取 X restricted to [0,N)，rank-compress once。SC1 中已 ordered 的 earlier
gaps 在有限数组中仍真实 no-op，含全部合法 earlier dyadic anchors。
完整 q-insertion 在 distance≥4V 的 protected interior 与 SC3 周期
输出相同，这是旧 local rank formula 的直接适用。

有限数组边界上的 raw error 只保证仍≤V，**没有**保证全数组 cap 都等于
SC4 的 O(d²)。因此“后续所有 g>range(v') inert”是 periodic whole state
或有限保护内区论断，不能免费提升到整个 finite suffix 上界。若所有
后续 passes 合计 P、N≥64(P+1)V，旧共同 protected transfer 能给由 SC2
导出的实际有限 moves 下界；不替代一个有限全状态上界。

`verify_root_sawtooth_negative_anchor_collapse.py` 不导入 frozen verifiers。
它用 independent O(d²) closed inversion/output formula 核 d2..64 偶数、
每 d 的多个 m (含 m=d,2d 及巨大比)，另外以 actual literal insertion
核 finite raw keys、早先全 prefix no-op 及 protected output。总能量 identity
另核 SC2 的 exact S。Finite moves 还对 original physical q-pairs 独立枚举。
一般 SC1–5 来自 above inversion set/token route proof，不来自有限拟合。

191 个不同 periodic 参数 cases、5 个 finite literal orbits、30 个真实
earlier-prefix checks、1,146 个 retained earlier-gap checks 通过。边界
cap 只按旧 V 保守检查，未将保护内区输出当成全数组输出。

## 6. 当前作用

这排除了把单根 distance source 的很长 saturated run 当作跨尺度持久
实际 adversary 的简单做法。并未排除多根/多段/任意 residue-permutation
来源，也未证明 burst candidate 成功。此前实际 distance 来源中有多个
run 再生的轨道仍然有效；需要追踪其 original labels 和进入/离开交通。

下一真正 gate 仍是同一输入的跨尺度 occupation：证明昂贵长段只能被
少量出生支付，或给出严格持续再生的来源。最终 matching 未解决，goal active。
