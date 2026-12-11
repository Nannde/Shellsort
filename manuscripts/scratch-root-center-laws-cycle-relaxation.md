# 精确单中心联合分布与所有标准环约束仍不足以耦合共同全序

2026-10-11。Root 独立续推 §304。目标是检查一个具体补救方案：单点最大值不能相加，那么保留每个中心的完整真实局部状态分布，共享边际，再加入全部有向环不等式，是否足以消除损失？本文证明此方案仍允许统一 half-point，因而在 §116 族上仍有 Theta(log N) 的松弛损失。新增未 Lean 验证；未排除多中心联合分布或共同秩分布约束。

## 1. 明确定义被排除的松弛

长度 N、任意完成前缀 P、半群 S=<P> 含0、当前 gap q。
D 是旧的全位置 DAG，可取 generator arcs，或其整个传递闭包。
E 是所有 reverse-hole 候选边：

    E={j -> i: i<j, q divides j-i, j-i notin S}, U=|E|.

对每个中心 v，令 R_v 为所有真实 x in Fix(P) 在 v 关联的 E-edges
上产生的完整 0/1 inversion patterns 集。所谓完整包括选中的逆序边与未选中的非逆序边。
R_v 是真实全排列的投影，不把 §304 的独立集必要条件当作完整投影；
一个独立集通常只能保证被包含在实际逆序伙伴集中。

引入每个中心的概率分布 mu_v on R_v 和每条边 e 的共享 inversion marginal z_e：

    z_e=E_(mu_v)[r_e] for EACH endpoint v of e,
    0<=z_e<=1, sum_r mu_v(r)=1.                          (LC1)

此外，对 D union E 的每条简单有向环 C，令 k_C=|C intersect E|，加入

    sum_(e in C intersect E) z_e <= k_C-1.              (LC2)

这是全部标准环不等式，不限于长度2或短环。旧边固定为存在，不计入变量数量。
最大化 sum_e z_e 的值记作 L(P,q,N)。任何真实前缀输出给出可行的确定性 laws，
所以 K=max_(Fix(P))Wq <= L <= U。

本文不要求计算 R_v；允许把它作为完整真实有限集合，结论也成立。
因此不是局部枚举不够精细造成的损失。

## 2. 每个中心有两种可精确实现的极端 star

令 L_v 为 v 左侧同 q-chain 的所有 hole partners，R_v^+ 为右侧所有 hole partners。
下面两种完整 inversion patterns 都由真实前缀固定排列实现：

    left-only: 所有 L_v 逆序，所有右侧 partners 非逆序；
    right-only: 所有 R_v^+ 逆序，所有左侧 partners 非逆序。 (LC3)

证明必须比“实现所选的独立集”更强，因为还需排除另一侧的额外逆序。
对于 left-only，在旧 DAG 上加入 center -> 每个左 hole，并加入
center -> 每个右 partner 来明确保证右侧不逆序。左侧 nonholes 的正确顺序
已由旧 DAG 保证。所有新边均从中心出发；简单环只能由一条新边加旧路径闭合。
新边向右时旧路径不能逆向返回；新边指向左 hole 时返回路径意味着该距离属于 S，矛盾。
因此图无环，完整物理位置拓扑赋秩实现精确 left-only pattern。

right-only 对称：加入每个左 partner -> center，并加入每个右 hole -> center；
所有新边均指向中心。环同样不可能。非hole的顺序仍由旧 DAG 强制。
这对有限边界、非单位 q、非互素 gaps 都成立。

取这两种真实局部状态各一半的混合。任意关联候选边恰在其中一种状态为逆序，所以

    E_(mu_v)[r_e]=1/2 for every center v and incident e. (LC4)

同一条边的两个端点使用的 witness 可以不同，但它们共享同一个 marginal 1/2，
严格满足 LC1。这里正是缺失的多中心共同 law。

## 3. 统一 half-point 通过所有有向环约束

旧 DAG 本身无环。一个环若只含一条 reverse hole edge j->i，剩余旧路径
i ->* j 会强迫 j-i in S，违反 hole 定义。因此每个有向环都有 k_C>=2。
对于 z_e=1/2，

    sum_(C intersect E) z_e = k_C/2 <= k_C-1.

故同一个 half-point 同时满足全部 LC1、LC2，得到 size-independent 定理

    U/2 <= L(P,q,N) <= U.                              (LC5)

若有任意固定非负边权 w_e，同样得到 L_w >= (1/2)sum_e w_e。
这不排除带负权、rank-dependent weights、多中心联合 laws 或更强的有效约束。

§214.3 已证明 ordinary cycle packing 的 U/2 壁垒；这里不是重新声称发现
标准环不等式的 half-point。新增内容是：即便同时加入每个中心的完整真实局部
pattern 分布，并强制端点边际一致，这个 half-point 仍然可行。
因此由 §304 精确 matching 升级到完整 unary laws 也不能绕开旧壁垒。

## 4. 合法降序前缀上的对数级损失

用 §116、§304 的 Q_m、R=floor(ln m/64)、N=2mR，取最终 q=1。
半群在 [0,N) 内少于 sqrt(m) 个元素，所以

    U >= binom(N,2)-N sqrt(m) = Theta(N^2).

真实 K=Theta(Nm)，而 LC5 给 L=Theta(N^2)。于是

    L/K=Theta(N/m)=Theta(log N).                       (LC6)

即便每个局部 law 本身来自真正的全排列，只有这些 laws 的边际相容性再加所有
环 cuts 仍无法给出一个真正共同的全排列 law。该 LP 不声称等于精确最大无环选边数。
Q_m 的前缀 worst费用仍未被证明便宜，不据此推出任何 all-word 最优上下界。

一个小型严格数值见证来自 §214：N10、P=(5,3)、q1，U26、真实K12。
本定理给可行点目标13，所以该松弛确实严格高估。这里13只是该 LP 的下界，
不声称已算出 LP 最优恰13。N9/P=(7,6,4)/q1相应为U25、K12、half-point12.5。

## 5. 独立验证和下一步

`verify_root_center_laws_cycle_relaxation.py` 不导入旧 verifier：N2至8的1538组
完整 P/q graphs 上核11260个中心两种 EXACT star witnesses、端点共享边际；
N<=6穷举483个简单有向环，全部至少两条 reverse edges，half-point全通过。
独立 rank-revelation DP 重算四个小例的真实K，重建最大排列并执行实际q-pass。
一般证明不依赖这些测试；§116的谱/半群结论是明确引用的已登记输入。

这一步检验了一个具体、可复现的全局补救方向并划定其边界。接下来若仍走此接口，
必须引入多中心联合分布或共同rank/threshold层面的耦合；仅保留更多单中心信息、
更多标准cycle cuts不能消除这个对数损失。未证明任何固定阶的多中心增强必定失败，
也未把“需要多中心耦合”当作已经构造出最终势函数。
