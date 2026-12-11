# 单点匹配的精确性，以及各点最大值相加后的全局不相容

2026-10-11。Root 独立续推。本文的主要问题是：一个位置的最大逆序度能否用二分图匹配精确表示，以及将这些精确最大值相加是否仍高估一次实际 pass。答案分别为可以、仍会高估；后一损失甚至可为 Theta(log N)。半孔洞上界只是最后的附带推论。新增结果未 Lean 验证，不作首创声明。

## 1. 前缀共同固定集与有限位置 DAG

长度 N 的标准 insertion Shellsort 已完成前缀 P，P 可任意排序、重复。
令 S=<P> 包含 0。每个 gap-pass 保留先前的 sortedness，故前缀的实际输出集合恰为 Fix(P)：包含关系的反向只需把共同固定排列本身当作初始输入。

在全部 N 个物理位置上建立旧 DAG D_P，加入 i -> i+h (h in P,
i+h<N)，箭头表示数值秩递增。正 gap 保证

    u reaches v in D_P iff v-u in S, for u<v.

充分性中，半群表示的所有中间位置都位于 u 与 v 之间，所以不会越出有限数组。这里使用 §210 的共同固定集和半群可达性接口，不把任意历史比较 DAG 简化成 S；本定理只最大化整个前缀输出集合。

## 2. 单个中心的二分图公式是精确值

固定下一趟 gap q 和一个实际 q-chain，链长 n，中心在链内下标 i。
链内位置依次为 z,z+q,...,z+(n-1)q。令

    A0={a:1<=a<=i, aq notin S},
    B0={b:1<=b<=n-1-i, bq notin S}.

A0 的元素表示中心左侧可能比中心大的点，B0 表示中心右侧可能比中心小的点。
在 A0 与 B0 之间连冲突边 a--b，当且仅当 (a+b)q in S。
设该二分图的最大匹配大小为 nu_i，独立数为 alpha_i。则

    delta_i := max_{x in Fix(P)} deg_{Inv_q(x)}(z+iq)
             = alpha_i = |A0|+|B0|-nu_i.                 (EC1)

这里 deg 是进入当前 pass 时该 token 的左右逆序伙伴总数，不是该 token 在其插入步骤中的单向交换次数。全 pass 的交换总数等于链内初始逆序数。

必要性：给定实际输入，所有左大点和右小点必须是 hole。若所选 a,b 有冲突边，则旧 DAG 强迫

    x_(z+(i-a)q) < x_(z+(i+b)q),

逆序选择却要求左端 > 中心 > 右端，矛盾。因此任何实际逆序伙伴集都是独立集，deg<=alpha_i。

充分性：给任意独立集 A subset A0、B subset B0，在全部物理位置的 D_P 上加入

    center -> center-aq   (a in A),
    center+bq -> center   (b in B).                      (EC2)

若新图有环，取一个简单有向环。所有新边都关联同一个中心，所以该简单环只可能是以下三种：

* center -> left 后通过旧路径回到 center：意味着 aq in S；
* center 通过旧路径到 right，再由新边回到 center：意味着 bq in S；
* center -> left，经旧路径到 right，再经新边回到 center：意味着 (a+b)q in S。

前两种违反候选点是 hole，第三种违反独立性。因此新图无环。对整个 N 点图取拓扑序并赋互异秩，得到一个普通排列，固定每个前缀 gap，且实现全部所选逆序。取最大独立集后它的中心 degree 恰为 alpha_i；若出现更多伙伴，会违反已证明的必要上界。

最后用二分图 Konig 定理 alpha_i=|A0|+|B0|-nu_i，即 EC1。
图和 witness 都是有限的；q 非单位、非互素、不同链长度均无需例外。
这扩展 §210 的单向满 star，实现性证明沿用 §211 的加边/无环思路。

## 3. 各点精确最大值相加仍不是同源最大值

定义单点度数 envelope

    B(P,q,N)=(1/2) sum_{all physical positions v} delta_v,
    K(P,q,N)=max_{x in Fix(P)} W_q(x).

握手公式给 K<=floor(B)。但这只将 max 与 sum 交换得到了上界。
每个 delta_v 的拓扑 witness 可以不同；EC1 不保证所有 witness 共享同一个全序。

最小清楚例子之一：N=5、P=(2)、q=3。
旧 DAG 的非冗余顺序为

    0 -> 2 -> 4,    1 -> 3.

当前两条非平凡链是 (0,3)、(1,4)。它们各自可以反转，但同时反转会给出

    3 -> 0 -> 2 -> 4 -> 1 -> 3,                         (EC3)

这是一个跨链环。因此实际最多一次交换，尽管四个相关端点的单点最大 degree 都为 1：

    (delta_0,...,delta_4)=(1,1,0,1,1), B=2, K=1.

排列 (2,0,3,1,4) 固定 gap2 并反转 (0,3)；排列 (0,3,1,4,2)
固定 gap2 并反转 (1,4)。二者说明两次交换分别都真实可达，却不能合并。

这种问题不限于增加 gap 的字，也不限于跨 q-chains。N=7、P=(2)、q=1 时，
穷举给 delta=(3,3,2,2,2,3,3)，B=9、K=6；下一节给严格渐近证明，
不依赖小规模穷举。

## 4. 即使单点公式完全精确，envelope 仍可损失对数因子

调用已证明的 §116 谱扩张前缀族，不重新假设其前缀很便宜。
对充分大的奇素数 m，取 §116 的 gaps Q_m subset (m,2m)，并设

    R=floor(ln m/64), N=2mR, S=<Q_m>.

§116 已给出

    |S intersect [0,N)| < sqrt(m),
    N(m-1)/2 <= K(Q_m,1,N) <= 6(1+sqrt(2))m(N-1).       (EC4)

左界由依次排列的长度 m 反转块给出；右界是对整个共同固定集的谱/footrule界。
这两个界针对同一个 Fix(Q_m)，故 K=Theta(Nm)。此处 K 是最终 gap1
成本的真实最坏值，不是某个已排序 witness 的成本。

对任何中心 i，单独选择左边的全部 holes 或右边的全部 holes 都是独立集，
也都由第2节构造成真实前缀固定输入。因此

    delta_i >= max(i,N-1-i)-sqrt(m)
            >= (N-1)/2-sqrt(m).

于是

    B >= N(N-1)/4-N sqrt(m)/2,
    B <= N(N-1)/2,
    B/K = Theta(N/m) = Theta(log N).                    (EC5)

EC5 的上、下阶均由 EC4 给出，而非只证一个发散下界。向下取整不影响结论。
Q_m 可按降序执行，q=1 是真正最后一趟；整个共同固定集都由实际前缀输出组成。
所以损失发生在合法完成前缀上，不是把一个任意静态 poset 冒充为 Shellsort 状态。

§116 原先排除的是逐对可反转的 inventory 常数压缩；EC5 进一步表明，
即便已精确处理每个中心的所有左右冲突，仍不能消除同一个全序的全局相容性损失。
这是对同一反例族的新接口结论，不另称发现一个新的 expander 构造。

## 5. 附带推论：普遍半孔洞上界

在链长 n 的同一 q-chain 上，令

    H={k:1<=k<n, kq notin S}, kappa=|H|.

任何实际中心的左右逆序 lag 集 A,B 都满足 A,B subset H，且 A+B subset H。
若 A 非空，取 a*=max A；集合 A 与 a*+B 互不相交，且都在 H 中。
因此 |A|+|B|<=kappa。A 为空时也显然成立。所有 lag 均未越界，因为
a*+b 连接同一有限链的两个实际位置。

对各位置握手、各链相加得到

    W_q <= floor[(1/2) sum_{q-chains C} |C| |H_C|].     (EC6)

若 quotient numerical semigroup T={k>=0:kq in S} cofinite、genus为 G，
则 W_q<=floor(NG/2)。无需对称 Apery 假设；非 cofinite 情形仍使用有限 EC6。
同样 delta_v<=|H_C|，所以 EC1 的 envelope 至少不差于 EC6。
这是上界推论，不是第3、4节全局相容性问题的解决方案。

## 6. 独立验证和证明边界

`verify_root_exact_degree_compatibility.py` 不导入旧 verifier。它对 N=2,...,7
枚举全部126个前缀 gap 集、全部普通排列，并交叉检查4092个位置的精确度数最大值。
它还枚举全部单中心所选 star 子集，核无环 iff 独立，并从 matching 的最小 cover
提取独立集、在完整物理 DAG 构造真实 permutation witness。
额外300组长度8至69的随机参数核11208个位置的完整构造。

对数分离由第4节引用的 size-independent §116 定理加 elementary 推导完成；
随机测试不证明谱扩张族的存在，也不证明渐近结论。

全局最优问题仍开放。此次完成的是最初提出的两个相容性问题：
单点可精确计算，单点精确性不提供同源可加性。后续必须处理多中心产生的有向环，
或找到对这些环/共同全序有效的结构证书，并同时支付真实前缀费用。
把最大无环选边数重新命名为势函数并不会自动得到可用的复杂度界。
