# 全输入的无权秩尾矩形耗散：固定 lag 的两阈值耦合与 LCA 四角付款

2026-10-11。Root 在 §333 后把位差 stop-loss 升级为直接数 pair 的接口。
旧 §111 已有将**全部物理距离相加**的 rank-tail rectangle 逐 swap
nonregeneration；本节明确复用 rank-tail 的意义，新增每个 fixed physical
lag 的 complete-pass contraction、精确两高度公式和 actual activated
LCA 四角付款。Ordered binary matching/Hamming contraction 是经典原理，
不作首创声明，未 Lean 验证；不是已得到小预算或最终复杂度定理。

## 1. 两个真实秩阈值的无权矩形

取互异 ranks 0,...,N−1 的有限 permutation x，L≥1，0≤u≤v≤N。
定义 fixed-lag tail count

    T_L(u,v;x)=#{0≤i<i+L<N:x_i≥v，x_(i+L)<u}。

每对符合条件的实际 keys 贡献恰1，没有 rank-span 或 threshold-area
权重。T_L(0,v)=T_L(u,N)=0。u=v 是普通 binary threshold 的 lag
inversion 数；u<v 还保留两个不同端点 threshold。

对任意完整 g-pass y=Q_gx，任意 L,u,v 有

    T_L(u,v;y)≤T_L(u,v;x)。                          (UT1)

这逐 fixed-lag 结论不是 §111 的逐 swap tail monotonicity：单个 nonadjacent
swap 会重新分配 lag，个别 T_L 可以出生；整个 g-chain sort 将每个 fixed
lag 的 tails 一起压下。T_L(u,v) 的全 lag 之和就是旧 §111 的 T_(u−1,v)
（u≥1,v≥u，empty case 排除），保持区别和已有结果 attribution。

数值数组/ties 的同样 two-level tail 定义也满足 UT1，前提是 low/high
thresholds 顺序 u≤v；下面秩树与 unit strip 使用互异 integer ranks。

## 2. 一次真实趟的 exact opposing mismatch loss

定义 binary fields A_i=1{x_i≥v}、B_i=1{x_i≥u}，数组外都用 ordered
padding：i<0 为0，i≥N 为1。比较 A_i 与 shifted B_(i+L)。
对每个实际 g residue r，数

    P_r=#{i≡r mod g:A_i1,B_(i+L)0}，
    M_r=#{i≡r mod g:A_i0,B_(i+L)1}。

Both finite，i∈[−L,N) 包含全部支持。P 是 real finite T_L 的 residue
split；M 需包含 finite boundary，不能仅数内部 opposite inversions。
Thresholds 与完整数值排序 commute；全线 binary g-sort 与 shift commute。
每条 chain 的 sorted A/Bshift 均为 ascending step function，守恒 net
ones count difference P_r−M_r。因此

    T_L(u,v;x)−T_L(u,v;y)=Σ_r min(P_r,M_r)。          (UT2)

这是**无积分**的 unit pair dissipation。P/M 必须来自同一个 original x、
同一个 lag、同一对 thresholds、同一个 actual g-pass。它避免 §333
stop-loss integration 的 span multiplicity，但 joint temporal budget
仍需证明，不允许把这些 coordinates 的 independent maxima 相加。

## 3. 实际输出的两链高度公式与 rank nesting

对完整 g-pass 前的每条 finite residue chain，记

    z_r(t)=#{i≡r mod g:x_i<t}，     r=0,...,g−1。

排序后 field1{x_i≥t} 的 chain step 位于 row z_r(t)。对 physical source
residue r，L 将它送往 r'=(r+L)mod g，增加 row
k_r=(r+L−r')/g=floor((r+L)/g)。因此 exact actual output

    T_L(u,v;Q_gx)=Σ_r [z_(r')(u)−k_r−z_r(v)]_+。    (UT3)

Finite chain lengths、g>N、L>N 都自动由实际 counts 和 hinge clipping
处理。u≤v 的同一 chain nested heights z_r(u)≤z_r(v) 必须保留；
每阈值 t→t+1 只在包含 rank t 的那一条 chain 增加1。不能独立指定
两阈值输出高度，也不能按每个 rectangle 另选输入。
UT3 给一个直接处理不同 rank endpoints 的 two-height state，避免用
单层平均 profile 或 rank-span 替代 unit pair coupling。

当 L 是 g 的倍数，r'=r、k≥1，nested heights 使每项0。这也精确说明
完整 g-pass 完全清空其 input 的所有 g-chain inversion lags。

## 4. 原始下端点 rank 的相邻层 strip：实际移动的 unit 表示

固定物理 L 的 ordinary distinct-rank inversion 数 I_L(x) 精确为

    I_L(x)=Σ_(b=0)^(N−2)
              [T_L(b+1,b+1;x)−T_L(b,b+1;x)]。        (UT4)

差取出**原始下端点恰为 rank b** 的 pairs，并要求 upper≥b+1。
每 inversion 只计一次，而非按 b...a 的所有 thresholds 重复。
两个 tails 单独 monotone，不意味着它们的有符号差 monotone。
这与 §333 的数值 offset strip 是两个不同精确表达：UT4 在 rank-tail
矩阵的一行相邻 boundary 上取差，不使用 rank difference eta 积分。

对任何 actual fixed word Q=(q_1,...,q_P)，x_j=Q_(q_j)x_(j−1)，定义
Δ_jT=T(x_(j−1))−T(x_j)≥0，则完整 actual moves exact 为

    W_Q=Σ_j Σ_(1≤L<N,q_j|L) Σ_b
             [Δ_jT_L(b+1,b+1)−Δ_jT_L(b,b+1)]。       (UT5)

所有 coordinates 始终同源。每个 physical L 最多第一次 q_j|L 时被激活：
该 pass 建立 L-sortedness，所有更晚完整 passes 保留它；以后 T_L 全0。
该事实不意味着每个 rank pair 最多移动一次，因为它会换 physical lag。
UT5 不能仅靠“每 lag 激活一次”给 nearlinear：共有 N 个 lags，每个 tail
初始 capacity 可有 Theta(N)，仍然 quadratic。最终上界需使用 retained
arithmetic 和实际 joint rank routes，不能只做 coordinatewise telescoping。

## 5. 秩 LCA 的四角：unit cross-child count 和 external baseline

取任意 ordered binary rank interval tree，节点 J=[lo,hi)、split mid。
定义当前 fixed-lag cross-child count

    C_(L,J)(x)=#{i:i+L<N，mid≤x_i<hi，lo≤x_(i+L)<mid}。

同一个 actual x 上有 exact two-endpoint Möbius 四角

    C_(L,J)=T_L(mid,mid)−T_L(lo,mid)
             −T_L(mid,hi)+T_L(lo,hi)。               (UT6)

节点外 low/high ranks 被两个负项准确扣去，corner lowlo/highhi 的交集
被正项加回。它是真正 two-endpoint kernel；旧 rank-clipping theorem
说明单变量 F(a)−F(b) 不能做这个 local endpoint removal，本公式没有
声称用单变量 clipping 获得它。

每 inversion 按 ranks 的 LCA 归属一个 J，故任意完整 q-pass

    W_q=Σ_(L multiple q) Σ_J C_(L,J)(x_pre)
       =Σ_(L multiple q) Σ_J [ΔT_(mid,mid)−ΔT_(lo,mid)
                               −ΔT_(mid,hi)+ΔT_(lo,hi)]。 (UT7)

这里 post 的四个 tails 均0，post channel0，positive full expression
就是 actual input unit count。所有 J/L 一起计算，不按节点独立最大化。
整个 word 按 actual time 相加得到同源 exact channel dissipation。

## 6. Proper channel 仍可出生，external corner 的减少不能丢

UT1 的四个 coordinates monotone，不意味着 proper C_(L,J) monotone。
最小 direct example：x=(1,2,0)，完整 gap2 输出 y=(0,2,1)，真实 moves1。
取 L1、proper node J=[1,3)，split2。C 从0变1；四角 counts：

| tail(u,v) | before | after |
|---|---:|---:|
| (2,2) | 1 | 1 |
| (1,2) | 1 | 0 |
| (2,3) | 0 | 0 |
| (1,3) | 0 | 0 |

原 external lower-rank tail 的消耗在 signed reconstruction 中产生一个
internal pair birth。所有 bigger gaps≥3 可以先执行，均 inert；这个例子
没有证明复杂 prefix 的 worst-case 下界，也未给 large asymptotic birth。
它精确排除了用 proper LCA channel 的 unsigned per-pass monotone budget。

若把节点 normalized capacities 相加（例如 /|J|），初值可小，但 actual
swapped pair 在自身 LCA 的单位支付权重也随 |J| 缩小，外部 corner 的
signed birth 仍存在。不能仅因 four-corner matrix 有小容量就推断 unit
每 move 一次支付；旧 additive pair no-go 与历史 dependent route 仍适用。

## 7. 大量 fragment 的参数族：每一个 tail 都小，unit strip 却线性增长

取 k≥1、m=2k+1、N=2m=4k+2。初始化同一个 permutation

    x=(0,2,4,...,4k， 1,3,5,...,4k+1)。

对任意合法 g≥m，i+g<N 时 i 在前块而 i+g 在后块，有
x_(i+g)−x_i=2(g−m)+1>0。因此所有这些 earlier passes 都真实 no-op；
可以保留任意指定的高 prefix，或者仅执行一次 m-anchor，成本 m comparisons。

初始 L1 恰有一个 inversion pair (4k,1)。完整 gap2 后实际输出是

    y=(0,1,3,2，4,5,7,6，...，4k−4,4k−3,4k−1,4k−2，4k,4k+1)。

证明直接将两个 residue chains 排序：even chain 的前块是 4j (j0..k)、
后块是4j+3 (j0..k−1)，每后项比前面 k−j 个 keys 小，共 k(k+1)/2
inversions；odd chain 前块4j+2 (j0..k−1)、后块4j+1 (j0..k)，同样
k(k+1)/2。Hence W2=k(k+1)，literal C2=k²+5k−1：扫描4k，odd chain
恰有一个 nonroot minimum record，even chain 没有。

输出 L1 的 inversions 恰为 k 个 rank-adjacent disjoint intervals
(4j+3,4j+2)，j0..k−1，故 I1 从1变k。可是在整个 actual before/after
过程中，所有 ordered threshold tail coordinates 满足

    T_1(u,v;x)=1{u≥2，v≤4k}≤1，
    T_1(u,v;y)=1{u=v∈{3,7,...,4k−1}}≤T_1(u,v;x)。

所以即使每一个 fixed-lag tail 都 universal nonincrease、且初值最多1，
unit strip 总和仍可通过把一个长 interval 切成很多 disjoint unit pieces
增长 Theta(N)。这不是 rank-span 积分的幻象：after 的 pairs 数是 k。
不能从 bounded independent tail coordinates 推出 bounded local unit count。

完整 fixed word (m,2,1) 在这一来源上实际 W=k²+2k、C=k²+12k+1，
扫描仅10k+2；它本身不是 burst candidate 的 prefix/suffix，也不证明所有
词的超预算 lower。其作用是明确矩形耗散必须保**跨秩 fragmentation**和
physical gap 的共同历史。与 §111 particle transport 不冲突：那是全部
physical distances 的无复制粒子；本族只观察 lag1，其它 lags 的粒子可以
经过真实路由流入这里。

## 8. 验证和下一步

`verify_root_twolevel_lag_rectangles.py` independent literal insertion 和
ordered padded P/M counts：2,033 complete passes，835,647 无权 twolevel
tail coordinates，110,542 linked four-corner nodes；UT3 每个 output coordinate
从原 chain heights 独立重建。200 same-original-input arbitrary-order/repeated
histories，3,195 activated lag checks 核 exact whole-cost 和首次清空逻辑。
一般 UT1–7 由 binary step commutation/finite counts/Möbius proof 得到，
有限 verifier 不替代 all-input theorem。Old frozen verifiers 未导入/改动。

`verify_root_lag_tail_fragmentation.py` 对34个参数k≤128，实际执行
所有 earlier g≥m 的1,474个完整 passes，265,644个 exact before/after
tail checks；直接核两个 chains 的实际输出、W/C以及completing gap1。
一般 infinite family 由上述 chain arithmetic 证明，有限行不冒充渐近证明。

这实质修正了上一轮的支付对象：从 rank-span integration 转为 exact
unweighted rank-tail endpoint pairs。Missing budget 现在是 retained word
上的 signed four-corner/adjacent-rank-strip activation；它仍必须保原 key
labels、physical lag 和 actual time。Candidate scans 已达 target order，
actual arbitrary-input moves 和最终 Poonen–Pratt matching 尚未证明。
