# 固定锚点的秩能量在真实递减趟间可大量抵消：必须保留返回交通

2026-10-11。Root 独立延续 §225 的跨趟 rank-drop 问题。
本文将旧 §228 的 affine-coset 单 band 成本下界应用到这个问题；不声称新的
Shellsort 渐近下界。新增是固定同一个锚点、同一个输入、同一个递减 band 的
时间抵消定量结论，以及准确描述丢失历史的秩行返回量。没有 Lean 验证。

依赖的已登记来源：

- `scratch-agent-checkpoint-rank-drop-interface-61.md`，§225。
- `scratch-agent-affine-coset-band-energy-61.md`，§228，尤其式 (8)。

## 1. 同一锚点的真实完整趟与精确的时间分解

取互异秩 0,...,N−1。在一个已完成的 m-anchor 后执行 r 个完整趟
q_j∈[m/2,m)，任意次序及重复也允许。完整趟保持 m-sortedness。
记 rank a 在第 j 个完整检查点的位置 p_j(a)，行号 k_j(a)=floor(p_j(a)/m)。
定义低秩阈值的真实 residue 高度及其平方和

    c_{j,s}(t)=#{a<t:p_j(a)≡s (mod m)},
    E_j(t)=Σ_s c_{j,s}(t)^2,
    D_j(t)=E_{j−1}(t)−E_j(t),       0≤t≤N。

§225 已证明 D_j≥0，以及

    D_j(a+1)−D_j(a)=2[k_{j−1}(a)−k_j(a)],
    TV(D_j)=2Σ_a |k_j(a)−k_{j−1}(a)|,
    W_j≤N+TV(D_j)≤N+4(q_j/m)W_j+2N。              (TO1)

这里 TV 是秩阈值 t 的总变差，W_j 是标准插入趟真实 shift 数。
相加的曲线 H(t)=Σ_j D_j(t)=E_0(t)−E_r(t) 非负，但其变差只记录
各秩的首尾行差：TV(H)=2Σ_a |k_r(a)−k_0(a)|。

对每个秩定义完整检查点间的向下/向上行距离

    U_a=Σ_j (k_j(a)−k_{j−1}(a))_+,
    L_a=Σ_j (k_{j−1}(a)−k_j(a))_+,
    O_m=Σ_a min(U_a,L_a)。

保持原始 rank 标签和固定 m，不在每趟重新初始化 U/L。则精确有

    Σ_j TV(D_j)=TV(H)+4 O_m。                       (TO2)

证明逐秩应用 U+L=|U−L|+2min(U,L)，再乘 2。
因此被“先相加曲线再取 TV”丢失的项正是返回交通，系数为 4。

还有保留物理行边界的 coarea 解释。对每个 rank a、每个整数边界 b≥1，
数完整检查点间 k 从 b 下侧到上侧的次数 u_{a,b}，以及反向次数 l_{a,b}。
一次跨多行对每个经过的 b 各计一次。于是

    O_m=Σ_{a,b} min(u_{a,b},l_{a,b})。

因为 u−l 是首尾行边界 membership 差，所有未抵消的边界同向，
Σ_b |u−l|=|k_r−k_0|。这是完整趟 endpoint 行交通；不将其声称为
逐次微观交换的交通，也不将中间未恢复 m-sortedness 的数组当检查点。

TO1–2 还给完整 band 的可用两侧比较

    [TV(H)+4O_m−2Nr]/4 ≤ W_band
                         ≤ Nr+TV(H)+4O_m。          (TO3)

这只是一个准确的历史接口；O_m 的小预算尚未得到证明。N≥2m 时，
该 band 扫描数 B=Σ_j(N−q_j) 与 Nr 常数因子等价。所以仅在额外证明
TV(H)+O_m=O(Nr) 后，才有该 band 的 O(B) 移动上界。

## 2. 旧困难来源在这个固定锚点接口中的新后果

复用 §228 参数：m 为 2 的幂，d≥16 为 2 的幂且 d|m/4，r≥128，
d≤r/8、m≥r。恰好 r 个递减 gap 全为 1 mod d，位于 (m/2,m)，
相邻间隔及两端孔洞均≤m/r；从虚拟 p_0=m+1 到第一趟的下降≤2m/r。

令 h_a=min(a,d−1−a)，pi_a 是 residue a 在 (-h_a,a) 排序中的秩，

    v_a=m h_a+pi_a−a−(m/d)Σ_b h_b,
    X_i=i+v_{i mod d},       V=max_a|v_a|≤md/4。

在有限 [0,N) 上只初始化一次这些互异 raw keys，然后 rank-compress。
取 N 为 d 的倍数且 N≥64(r+1)V。旧 §228 的有限保护内区定理给

    W_band≥Nrd/3072。                               (TO4)

这是本节明确复用的旧实际轨道下界，不是重新证明或另一个输入的成本。
该来源对任意 g≥m−1、g mod d∈{0,1,−1} 已排序。因此先实际执行
所有符合此条件的 earlier prefix，以及 anchor m、m−1，均是 no-op。
在 band 中执行额外的 3m/4、m/2 anchors 也不改变轨道，因为它们是 d 的倍数。
没有略去这些更大趟来制造自由 entry state。未符合这些条件的其他旧 gap
不自动 inert；本文不主张任意指定的 older prefix 都可套用。

每个实际逆序交换保持 raw home error 的绝对值上界 V：若 A>B 在 i<j，
交换后的 B−i、A−j 都在 [B−j,A−i] 中。因此所有检查点仍满足
|X−position|≤V，同一个 raw key 的首尾位置差≤2V。rank compression
不改变这个物理位移结论。于是

    TV(H)=2Σ_a |k_r(a)−k_0(a)|
          ≤2N(2V/m+1)≤N(d+2)。                     (TO5)

与此同时，TO1 和 TO4 给

    Σ_j TV(D_j)≥W_band−Nr≥Nr(d/3072−1)。             (TO6)

取 d≥8192、r≥8d，右端≥Nrd/6144。由 d+2≤4d/3，得到

    Σ_j TV(D_j) / TV(H) ≥ r/8192,
    Σ_j TV(D_j) / [Nr+TV(H)] ≥ d/8192,
    O_m ≥ Nrd/32768。                               (TO7)

第一条若分母 0 则按扩展非负数理解；非零时按通常比例理解。
第二条利用 Nr+TV(H)≤Nr+(4/3)Nd≤(4/3)Nr。
第三条利用 TO2、TV(H)≤(4/3)Nd，以及 r≥65536，故
[Nrd/6144−(4/3)Nd]/4≥Nrd/32768。

这些不等式排除了任何与 N,m,r,d 无关的常数 C 所给的

    Σ_j TV(D_j)≤C[Nr+TV(Σ_jD_j)]。

即使所有 D_j 非负、同一个锚点始终保留、真实 gap 递减，这个估计仍不成立。
故不能靠“带扫描 allowance 的三角不等式反向界”关闭 §225 的 temporal gate。

## 3. 一组显式无限参数，而非有限比值外推

取 d=2^s≥8192、r=8d、m=32d²，并令

    q_j=m−d+1−2d(j−1),          j=1,...,r。

第一趟 m−d+1、最后一趟 m/2+d+1，均为 1 mod d；相邻差 2d，
两端孔洞 d−1、d+1，都≤m/r=4d。以上所有参数条件满足。
取 N 为不小于 64(r+1)V 的任意 2 的幂，即满足有限 margin 且 d|N。
这给 TO7 比例随 s 发散的实际有限输入族。更大 admissible prefix 仍 inert；
若要一个完成排序的 legal word，可以最后加 gap 1，band 结论不变。

这组显式词的趟数不被声称是目标最优阶词的趟数。一般 TO4–7 对旧
coset lemma 的任何满足参数条件的 mesh 都成立；将其用于其它 target-budget
words 还必须分别核验其完整 prefix 的同余条件及选择存在性。

## 4. 独立可复现验证与证明边界

运行 `python verify_root_temporal_rankdrop_occupation.py`。
Python 用 literal insertion 和独立 chain inversion enumeration 核实际成本，
并从 threshold heights 直接重建每个 E 和 D，不只重算 TO2 两端。
C++ 使用 chain merge inversion count 加完整输出，另按秩位置/高度核
D≥0、TO1、累计 D 的 telescoping、raw cap、O 的返回分解。没有导入或
重跑旧注册 verifier，也没有改动其冻结字节。

11,588 个 literal histories、32,321 个完整 passes 通过，其中 1,094 个
history 有正 O。另四个同余类实际轨道完整执行 older prefix 后核通过：

| N | m | d | r | moves | Σ TV(D_j) | TV(H) | O_m |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 262144 | 512 | 4 | 8 | 523520 | 1569792 | 65408 | 376096 |
| 262144 | 8192 | 16 | 128 | 71725379 | 116670860 | 552440 | 29029605 |
| 524288 | 8192 | 16 | 128 | 150221123 | 244089228 | 1191416 | 60724453 |
| 1048576 | 32768 | 32 | 256 | 1125126459 | 1732971908 | 2493328 | 432619645 |

第一行符合有限 protection margin，但不符合 d≥16、r≥128 的一般成本
下界参数；另三行符合后两条件但不满足保守 protection margin。它们都只作
精确接口与真实抵消的有限验证。TO4–7 的无限族来自上面的解析参数选择和
旧已证明的有限保护内区下界，绝不以这些有限行代替解析 margin。

本节没有证明 all-word 比较或 moves 下界，没有声称 Pratt 最优，也没有
证明所有 target-budget 架构失败。Poonen–Pratt 的最坏情况比较窗口依旧未闭合。
正向任务更清楚了：保留带标签的 O_m 或等价的返回 occupation，利用实际
earlier history 排除它再生，或者改变 word 让同余来源无法通过。只看首尾
曲线、静态谱、平均 profile 或各坐标最大值均不足。
