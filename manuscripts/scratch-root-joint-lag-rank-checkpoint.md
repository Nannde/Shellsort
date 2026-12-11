# 从独立 lag 矩形到一条真实排列轨道：全局位置相容性的精确整数闭合

2026-10-11。Root 接 §334 的 unit rank-tail 矩阵。目的不是再定义一个势，
而是精确补足该矩阵在各物理 lag、rank endpoints 和时间之间的共同来源。
Tournament ordering、difference encoding、unique chain sort、big-M 等都是
经典离散优化工具，不作首创声明。没有证明高效连续 LP closure，也没有
证明 candidate all-input upper 或最终复杂度匹配。新增未 Lean 验证。

## 1. 同一个 checkpoint 的 global rank-pair orientation

N≥2，rank a 的 physical position 记 p_a。对每个 a>b，引入 binary

    E_(a,b)=1{p_a<p_b}。

它表示 inverted rank pair 的物理方向，不按 lag 独立赋予第二份 token。
Any real permutation satisfies

    p_a=a+Σ_(b>a)E_(b,a)−Σ_(b<a)E_(a,b)。             (JC1)

证明：原来 a 个较小 ranks；其中 E_(a,b)=1 的 smaller ranks 在 a 后面，
其余在前；再加物理在前的 larger ranks E_(b,a)=1。

反过来，只用 polynomially many integer constraints 就可强迫一份真实排列：
E binary、0≤p_a≤N−1、JC1，以及对每个 a>b

    1−N(1−E_(a,b))≤p_b−p_a≤−1+N E_(a,b)。          (JC2)

E1 时 p_b−p_a≥1，E0 时≤−1；所以所有 p 不同。JC1 使 p 都是整数，
N 个不同位置在 [0,N) 恰为该区间的全部 slots。方向与 E 完全一致。
这是 necessary/sufficient checkpoint compatibility，不是仅必要的 moments。

可以另外加经典 transitive tournament triples（integer时冗余，relaxation
时有用）：对 a>b>c，

    0≤E_(a,b)+E_(b,c)−E_(a,c)≤1。

N labels 的所有三角无 directed3cycle 恰为 total order。不能只保每个
rank 的平均位置或 pair orientation marginals 就说已重建 actual source。

## 2. 各 lag 的 unit pairs 必须共享同一位置

对 a>b、L1..N−1，引入 binary e_(L,a,b)、f_(L,a,b)。前者表示 actual
inverted pair 在正 physical lag L，后者表示同一 unordered pair correct
且 reverse physical difference 为 L。约束

    Σ_L e_(L,a,b)=E_(a,b)，
    Σ_L f_(L,a,b)=1−E_(a,b)。                        (JC3)

当 e_L1 时强制 p_b−p_a=L，f_L1 时强制 p_a−p_b=L。
可用两侧 exact finite big-M bounds |p_b−p_a−L|≤2N(1−e_L)、
|p_a−p_b−L|≤2N(1−f_L) 实现；unselected bounds自动包含所有 [0,N) slots。

JC1–3 exact imply e/f 是同一个 permutation 的完整 pair/lag assignment。
反方向每个 actual permutation 也唯一给出这一 integer assignment。
特别有可加入的全局 physical-slot identity

    Σ_(a>b)[e_(L,a,b)+f_(L,a,b)]=N−L， 对每个 L。    (JC4)

这是每个 lag 上固定的所有 physically ordered pair capacity；不是只数
inversions，更不是让每个 lag 自由拥有 N−L 个各自标签的 token copies。

还可加入 sparse endpoint incidences：每个固定 rank a、固定 L，其右侧
至多一个 partner、左侧至多一个 partner。因此

    Σ_(b<a)e_(L,a,b)+Σ_(b>a)f_(L,b,a)≤1，
    Σ_(b>a)e_(L,b,a)+Σ_(b<a)f_(L,a,b)≤1。

它们连同 JC4 是 genuine pointwise constraints，并非 independent pair
边际匹配 sufficiency。另对 a>b>c、L+M<N，actual position additivity给
e_(L,a,b)+e_(M,b,c)−e_(L+M,a,c)≤1，禁止两个实际连续逆序 edges 没有
对应的 combined-lag pair。JC1–3 已 imply 它们，选取这些局部 inequalities
用于更稀疏 relaxation 时必须明确仍不自动拥有全部 global position linkage。

§334 的全部 twolevel tails、rankstrip 和 LCA fourcorners 都是 e 的线性
observables。例如

    T_L(u,v)=Σ_(a≥v,b<u)e_(L,a,b)。

所以 JC1–4 可精确判定给定整数 tail family 是否来自共同 checkpoint。
不说 bare tail coordinates 唯一决定 e without discrete difference linkage；
必须定义 T 由同一 e 产生，或以对应2D Möbius difference显式相连。

## 3. 完整 actual gap pass 的 transition 不需展开所有 swaps

给两个共享 rank labels 的兼容 checkpoints j−1,j，fixed gap q>0。
引入 bounded integer route k_(j,a)，约束

    p_(j,a)−p_(j−1,a)=q k_(j,a)，
    e_(j,L,a,b)=0， 当 q|L。                         (JC5)

第一条使每个真实 key 留在原 q-residue chain；第二条是 output q-sorted。
在同一 residue chain 上，key multiset 由第一条固定，position slots 由
两 actual permutations 固定，ascending output 顺序由第二条唯一指定。
因此满足 JC5 的 output 恰为标准完整 q-sort，且对每个 input 恰有一个。

这不是把 output sortedness 当成足够：如果删除 rankwise congruence，
别的 q-sorted permutation 可以占据不同 chain；如果删除 global slot
compatibility，排序后的 fictitious marginals 也未必是一个 permutation。
q≥N 时 route 只能0，两 checkpoints 相同，空 pass 自动处理。

固定整个 word Q，给每个 completed checkpoint JC1–4、每个 actual pass
JC5，便获得与**同一个 original finite input 的完整真实轨道**一一对应的
integer feasible tuples。支持 arbitrary order、重复 gap、empty pass。
若 Q 尚未保证完成排序，不额外强迫 terminal identity；固定合法完成词
含 gap1 时 terminal identity已由 constraints imply。

## 4. 完整 actual moves/comparisons 的 linear objective

input chain inversion 数恰等于完整 standard insertion 的 successful shifts，
因此每趟实际 moves 是 pre-state 的线性 unit functional

    W_j=Σ_(q_j|L)Σ_(a>b)e_(j−1,L,a,b)。             (JC6)

Standard comparisons 的 record correction 也能 exact linearize。
对 input rank a，binary n_(j,a) 表示它非 chain root，即 p_(j−1,a)≥q_j。
q<N 时约束 p≥q n、p≤q−1+(N−q)n；q≥N 时 n0。
Σ_a n=(N−q)_+，可作为 global scan identity 加入。

较小 rank b<a 是 earlier key 且在 a 的同一 input q-chain，当且仅当
f_(j−1,L,a,b)=1 且 q|L。令 binary record r_(j,a) 是 n1 且不存在这种 key。
可用

    r≤n，r≤1−f_(L,a,b) 对全部 b<a/q|L，
    r≥n−Σ_(b<a,q|L) f_(L,a,b)。

因 e/f 为同一 integer pair assignment，这 precisely 是 nonroot strict
prefix-minimum record。于是 literal actual comparisons

    C_j=W_j+(N−q_j)_+−Σ_a r_(j,a)。                (JC7)

不把 scan proxy当 equality，也未省掉 comparisons transfer。对固定 Q
最大化 ΣW_j 或 ΣC_j 得到完整 word 的 exact worst input integer program。
变量/约束 arithmetic description 大小 polynomial，direct e/f 为 O(PN³)；
O(N³) transitivity constraints 可选，boundbitlength O(logN/logq)。
**不意味着整数优化 polynomial time，不意味着放松为 continuous LP 仍精确。**
q_j 必须在优化前固定，不能允许每个 original input 自行选择 gap，否则
得到 adaptive algorithm，改变本 goal 的 min_word max_input quantifiers。

## 5. 为什么 independent-lag 耗散的高价格不是 actual lower

本轮实验将每个 L 的 actual reverse-input tail matrix独立保留到 L 首次
进入 retained gap semigroup，届时把该 lag 全矩阵置0。它单独满足 §334
tail monotonicity、linked rank-node fourcorners nonnegative，以及所有
已 retained gap/sum 的 L-sortedness。对 q-divisible surviving lags，
该 incomplete relaxation 的每趟 unit cost 为 Σ_(L holes,q|L)(N−L)。

可是它从第一 nonunit pass 后就不可能是同一个 actual permutation：
lag1 的 reverse profile仍要求 I1=N−1，即所有 adjacent physical pairs
严格 descending，唯一排列只能是 reverse；而被 actual gap 清空的另一个
lag 要求 q-sorted，这与 reverse冲突。JC1–3可直接拒绝该 fictitious state。

对 N256..1048576 的原 burst word，这个 relaxation price/scans 从2.666
升到16.478。数据明确只是 **certificate/relaxation price**，非 moves lower；
不能据此排除候选，也不能声称 ratio会渐近发散。其意义是下一 upper
不能只将 fixed-L tails分别 telescope，即使每个坐标是已证明 Lyapunov。
上面的全局 checkpoint/route constraints 给了精确 missing consistency。

## 6. 独立 finite 审核

`verify_root_joint_lag_rank_checkpoint.py` 不导入 frozen verifiers。
对 N≤6 的33,867个 binary orientation tables，JC1–2 feasibility 与全三角
transitivity 完全一致，恰873个不同 genuine permutation states；665,864个
triple checks。对全部这些 states 和每个 gap1..N+1，5,912 个 JC5 transitions
逐个枚举所有 compatible output，exactly一个，等于独立 literal insertion。

250条 same-original arbitrary-order/repeat histories，合计7,375个 literal
W/C comparisons，核 JC6–7 和 actual output positions。78个 independent-lag
mask 被 orientation compatibility或 same-pair lag/position linkage拒绝。
JC4 及每趟全局 nonroot scan 数另从 physical positions independent核。

General equivalence来自integerposition/order/chainuniqueness证明，非solver
绿色状态或小 N enumerations 作为 general claim。有限最坏输入搜索另存
actual full permutation与逐趟cost，不把heuristic max当all-input optimum。

## 7. 当前研究作用

此处精确补上 §334 observables 在不同 lags 与时间的共同来源义务。
它没有给小势初值或 joint occupation upper，也没有解决固定 word 的
growing-N minimax优化。未来可从这些 constraints 提取有用的可验证
relaxations/dual inequalities，但必须说明 integrality、actual transition
和 input-sharing 的哪部分被保留。Candidate仍无all-input bound；最终
最坏情况 matching仍开放，goal active。
