# 全输入的 shifted-lag stop-loss 耗散，以及保全部旧 dyadic anchors 的陡段再生

2026-10-11。Root 延续 actual temporal occupation。旧 §249 的固定 lag
rank-span 耗散是下面 eta=0 的特例；本节明确复用其有序 padding、阈值
commutation 和 Hamming contraction 原理，扩展到两个不同秩阈值的同源
耦合及全部 eta≥0。Stop-loss/weak majorization、Monge 排序匹配都是经典
工具，不作首创声明。未 Lean 验证；最终 Shellsort matching 尚未解决。

## 1. 任意有限数值输入、任意完整 gap 趟

有限数组 x，长度 N，允许 ties。L≥1、eta≥0，定义

    H_(L,eta)(x)=Σ_(0≤i<i+L<N)(x_i−x_(i+L)−eta)_+。

令 y=Q_g x 为任意 g≥1 的完整升序 gap sort。则

    H_(L,eta)(y)≤H_(L,eta)(x)，    对所有 L,eta。     (SL1)

这是逐个固定物理 lag、逐个数值 offset 的 universal checkpoint
Lyapunov family，不要求旧 sortedness、periodic source、gcd、descending word。
g≥N、L≥N 等空情形自动包含。eta=0 正是旧固定 lag rank-span potential。
不能由某一个数值 rank-span 补充测试就推导 SL1；一般性来自下述证明。

## 2. 两个 actual 阈值的精确损失，边界必须保留

对 theta∈R，定义全整数线上的有序 padded bits

    u_i(theta)=1{x_i>theta+eta}，
    w_i(theta)=1{x_i>theta}，
    v_i(theta)=w_(i+L)(theta)。

数组外 i<0 的 u,w 都定义为0，i≥N 都定义为1。这是 auxiliary binary
ordered padding，不把原数值数组外的 ±∞ 当作新的 key 运算。
阈值严格/非严格选择只影响 measure-zero 边界。

对每个 g-chain residue r，记

    P_r=#{i≡r mod g:u_i1,v_i0}，
    M_r=#{i≡r mod g:u_i0,v_i1}。

P、M 都 finite，枚举 i∈[−L,N) 即够。这里 u、v 来自**同一个 x 的两个
不同阈值**，不能分别选输入或分别取阈值最坏状态。

完整 binary g-sort 与 translation commute；thresholding 与数值 complete
sort commute。因此在 y 中对应的 u',v' 都是各 g-chain 的 ascending
step functions。g-chain 两个 step 的 positive disagreement 恰为
(P_r−M_r)_+，因为每个 field 的 finite net count 各自守恒。故 exact

    D_positive(theta;x)−D_positive(theta;y)
       =Σ_r min(P_r,M_r)。                           (SL2)

有限 positive mismatch 只可能发生在 0≤i<i+L<N。Integrate theta，
左端成为 H_(L,eta)(x)−H_(L,eta)(y)，所以

    ΔH_(L,eta)=∫_R Σ_r min(P_r(theta),M_r(theta)) dtheta≥0。  (SL3)

这给 SL1，并提供真正耗散来自哪里：同一 g-residue、同一 L、同一对
thresholds 的相反 mismatches。需要包括跨 finite endpoints 的 M；
只保 original finite positive inversion pairs 不会得到正确 equality。

## 3. 整个固定 lag 的 positive rank-difference 分布收缩

将 z_i=(x_i−x_(i+L))_+ 降序排为 z_(1)≥...≥z_(N−L)，对 y 同样排。
对所有 k=1,...,(N−L)_+，SL1 imply

    Σ_(j≤k) z'_j ≤ Σ_(j≤k) z_j。                     (SL4)

因为 largest-k sum 精确是 inf_(eta≥0)[k eta+Σ_i(z_i−eta)_+]，
逐 eta 的 SL1 可以在同一 eta 下比较再取 inf。这是 weak submajorization。
因此 fixed lag 的 maximum positive rank span、任意 increasing convex
Phi with Phi(0)=0 的 ΣPhi(z_i)，都在完整趟后不增。

可用 representation Phi(t)=a t+∫(t−eta)_+ μ(deta)，a≥0、μ≥0，
证明后一个结论；有限分布也可用经典 weak-majorization characterization。
Phi 不能换成 concave log 或无权 inversion indicator。SL4 的 largest-k
对象在 x/y 分别是实际同一个分布的 order statistics，未合并不同输入。

## 4. 无权 moves 是相邻 offset 层的有符号差，不能扔掉第二项

对互异 integer ranks，fixed L inversion count 精确为

    I_L(x)=H_(L,0)(x)−H_(L,1)(x)。                  (SL5)

两 coordinate 单独 monotone，不 imply 它们的差 monotone。最小清楚例子：
x=(1,2,3,0)，完整 gap2 输出 y=(1,0,3,2)，真实 moves1。
L1 上 I 从1变2，但 H0 从3变2，H1 从2变0。
weighted stop-loss 消耗不是 unit-move 消耗。

在一个 actual complete q-pass 中，每个 L=kq 的 input inversion 都
被完全消除，post H_(L,0)=H_(L,1)=0。所以 arbitrary fixed word 的同源
成本有 exact activated two-offset dissipation formula

    W_Q(x)=Σ_j Σ_(1≤L<N, q_j|L)
              [Δ_jH_(L,0)−Δ_jH_(L,1)]。             (SL6)

各 Δ 都使用同一个实际完整 history，保持其 q/time，不能先 independently
取 lag/offset maxima。Comparison 另用 exact C_Q=B_Q+W_Q−record_Q。
SL6 不给 small initial capacity：Σ_L H_(L,0) 可有 cubic rank budget。
它定位了正确的 unit strip，但跨 L、offset 和 activation 的 signed
Carleson occupation 仍未支付。把 ΔH1 扔掉会回到 rank-span 的过大库存。

## 5. Periodic slopes 的正向接口与 run count 反例

对 affine X_i=i+v_(i mod d)，可对越来越长的 finite raw interval 应用
SL1，再除以 period count。Fixed complete pass 只有有界 boundary layer，
旧 locality/cap 给 density limit，因此任意 L、eta 的 per-period stop-loss
也满足 SL1。不需要假定整个有限数组在下一趟都有 periodic boundary upper。

特别是 q≥d−1，取 L=d−1、eta=q−(d−1)。Per-period potential 正是

    J_q(v)=Σ_a(v_a−v_(a−1)−q)_+。

固定 q 时 J_q 在任意完整 pass 后不增。但是陡段 inventory
R_q(v)=Σ_runs l(l+1)/2 不必不增：run 是 v_a−v_(a−1)>q 的 consecutive
edges。Complete negative q-pass 后所有这些 edges 不陡，R_q0；在此前
其它 g-pass 中两个短 run 可以合并成一个更长的 run。

这是一个保所有更早 dyadic anchors 的显式无限族。取 k≥1，

    m=2^(6k)， T=(m−1)/63， p=m−1， q=m/2−1， g=39T，
    v=T(9,63,−55,−17)。                              (SL7)

T≡1 mod8，p>g>q，p,q,g 均−1 mod4；v 归一化且 raw residue map bijective。
它对 p sorted，对 m (residue0) sorted；所有更大 dyadic/−1 anchors 至少
2m−1>range(v)=118T，均 inert。完整 finite prefix 包含全部这些旧 anchors
时也真实 no-op，不能说它们被省略了。

在完整 g-pass 中 periodic inversions 恰为 (a,k)=(1,1),(1,2),(1,3)，
roots a 是 original residue。三个 key spans 分别为15T、2T、1T，所以
cost L_g3，t=(−1,3,−1,−1)。Actual output is

    v'=T(22,48,−54,−16)。                            (SL8)

Old p-sortedness 保持，raw labels 沿 original token route 转移。
Before negative oriented gradients are T(26,54,−118,38)；after are
T(38,26,−102,38)。Threshold q=(63T−1)/2 将两个 isolated steep edges
合成 circular run 两条 edges。因此

    R_q(v)=2， R_q(v')=3，
    J_q(v)=29T+1， J_q(v')=13T+1。                   (SL9)

即便 next target 是精确 dyadic negative anchor，retained gap p=2q+1，
并且全部 older anchors 已执行，run inventory 仍可在 actual intervening
gap g 下出生，而 convex stop-loss 大幅下降。不是 scale renormalization
导致的伪出生：这里 before/after 使用同一个固定 q。

对 finite N 足够大，在共同 protected interior 复制该 periodic 本地现象；
raw rank-compress 保留 actual sorting orbit。上面定义的 slope inventory
是原始 raw periodic labels 的几何量，不冒充 finite ordinal rankspan。
本族本身 cost density 常数，不构成 super-budget complexity lower。
它排除了 run-count universal monotonicity，不能排除有 separately paid
birth 的历史势函数。对特定 candidate 的其它 burst gaps 是否兼容，仍须核。

## 6. 独立验证与当前继续方向

`verify_root_shifted_lag_stoploss.py` 实际 literal insertion：6,312 complete
passes，426,076 stop-loss coordinates，130,743 largest-k sums；50,569
coupled offset-threshold integrals 与 exact padded mismatch loss 一致。
包含 ties、negative keys、unequal chains、空 gaps/lags。

`verify_root_steep_run_anchored_birth.py`：23 个参数 k (含 m=2^768)，138
old anchor/residue checks；两 finite full older dyadic-prefix literal orbits
核 no-op、retained sortedness 和 protected actual output。所有计算 exact
integers，未用浮点 phases 或有限 min ratio 作为一般 proof。

一般 contraction/counterfamily 均由以上解析证明，不依赖未编号 candidate
search scripts，也不改 frozen old proofs/verifiers。

这轮推进的是把 real run-birth 连接到一个更强且 all-input 的 monotone
rank-difference family。还缺少把 unit-offset strip 与实际跨尺度 lag
activation 配对成小预算的证明。候选仍开放，最终 matching 仍未解决。
