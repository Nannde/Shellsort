# 相邻秩首次同链合流、全word费用的精确curl，以及三秩交通的路径不变量

2026-10-11。Root 独立续推 §306。本文给可解析的 common-rank 混合项：相邻两个数值秩互换时，全部word费用差只来自它们首次进入同一条当前gap-chain的那一趟。该有限恒等式同时覆盖moves、比较和非根minimum records，并将rank-path的翻向计数与实际swap三秩交通精确相等。新增未Lean验证，不作首创声明；没有得到最终匹配渐近界。

## 1. 位置交换的两条实际轨道只在首次同链时合流

固定任意有限gap word Q，所有gaps为正，顺序/重复任意，允许gap>=N。
普通排列x与y只交换相邻数值ranks t,t+1。轨道中始终用rank命名tokens。
令j*为两ranks在x轨道上首次位于同一条q_j-chain的pass；若没有则记不存在。

在j*前，两条实际完整pass边界数组只相差这两个ranks的标签交换；它们的物理位置集合相同。
因为t与t+1和任何第三rank的大小关系都一致，只要它们不在同一链内，交换标签
不改变任何链内comparison结果、insertion移动或排序路由。每条链的最终各位置也只相差标签。
这个结论适用于完整pass，无需声称不同pass的概念性swaps有同一时间编号。

在j*处，两ranks同属一链，两输入在该链上的rank多重集合相同，其他链也相同，
完整排序后输出数组完全一致。因此后续所有pass数组和费用一致；第一次共同链之后
不再需要追踪两个不同轨道。若j*不存在，全word费用始终相同。

对所有合法最终排序word，j*必存在：否则最终数组仍相差两标签，无法都为identity。
特别所有含最终gap1的word均满足。

## 2. Moves和comparisons的精确差值

在x轨道进入j*时，记t的位置为a、t+1的位置为b。设

    s=+1 if a<b, s=-1 if a>b,
    chi=1{该同一q-chain在max(a,b)之前有rank<t的token}.

对不存在j*的情形直接定义s=chi=0。则

    W_Q(y)-W_Q(x)=s,
    C_Q(y)-C_Q(x)=s chi.                               (FC1)

两个差值都只发生于pass j*，各个其他pass的moves/comparisons差为0。
Moves的证明：同链排序费用是初始链逆序数。交换相邻数值ranks只改变这两者
自身的逆序indicator，所有第三rank与二者的两项总贡献不变，故差s。

比较差需要严查链minimum records。对一个q-chain上的插入token，令record表示
它比原链此前所有tokens都小，且它不是链root。每个这样的record插入到chain头，
没有失败比较；每个其他非根插入贡献一次失败比较。因此对完整pass

    C_q=W_q+(N-q)_+-R_q,                              (FC2)

其中R_q为所有链的nonroot strict prefix-minimum records总数。

交换相邻ranks不会改变任何第三token的record状态。二者中物理位置较早者的record
状态也不变，因为任何此前第三rank对二者均是一起较小或一起较大。较晚者的状态
只在chi=0时改变：此前没有rank<t，那么较晚token在较大rank先出现时是record，
在较小rank先出现时不是record。故

    R_Q(y)-R_Q(x)=s(1-chi).                            (FC3)

FC1的comparison部分由FC2推出。链root边界无例外：变化的是较晚token，它必为nonroot。
不同chain阶段record状态没有差，因为二者对各自链里的所有第三ranks关系一致。

如果有固定per-pass weights，weighted差同样只取j*处的权重，
对sum_j(alpha_j W_j+beta_j C_j)差为s(alpha_(j*)+beta_(j*) chi)。
这不允许rank-dependent weights直接代入，因为交换两个ranks会改变其它收费归属。

## 3. §306 rank-edge费用的离散curl

令omega_W(I,v)、omega_C(I,v)为§306沿整条word的marked edge费用。
考虑一个rank square：I不含u,v，第一条path先加入u再v，第二条先v再u。
其余ranks以相同顺序补全。I中tokens均小于这两个相邻ranks，其余均大。
两complete paths对应上述x,y，其他rank edges相同，所以

    omega_W(I,u)+omega_W(I+u,v)
      -omega_W(I,v)-omega_W(I+v,u)=-s,
    omega_C(I,u)+omega_C(I+u,v)
      -omega_C(I,v)-omega_C(I+v,u)=-s chi.             (FC4)

符号约定x为先u后v，y为先v后u；s取x在首次同链时两ranks的方向。
该s、chi由I、u、v及word完全决定。无需选择I内部或外部的精细rank次序：
将I作为low-color、二者作为两个有序markers、其余作为high-color，
颜色序列的完整chain sorting与实际rank threshold投影交换。

FC4说明这是一个有非零curl的rank-edge收费场。若企图以无松弛的单一node差值
omega(I,v)=V(I)-V(I+v)精确表示全部edge，将与这些非零s的rank squares矛盾。
但supersolution V(I)-V(I+v)>=omega仍可能成立；本文不排除该§306势函数目标。

## 4. 首次同链的方向可以与原始方向相反

N3，Q=(2,1)，x=(1,2,0)，y=(2,1,0)，交换ranks1,2。
初始x中1在2前，但gap2后x=(0,2,1)，两ranks尚未比较却已改变物理方向；
首次同链在gap1，此时s=-1、chi=1。故

    (W_Q(x),C_Q(x))=(2,4),
    (W_Q(y),C_Q(y))=(1,3).

因此“初始逆序更少则总moves/comparisons更少”的相邻rank单调性不成立。
该例不能被当成swap创造普通总逆序：改变方向的是特定rank pair，总逆序仍下降。
任何依赖初始pair orientation的加法势必须计入首次同链前的第三rank transport。

## 5. 最短rank修正路径的翻向计数等于实际三秩交通

现在假设Q对所有输入最终排序。取任一x，通过反复交换两个初始位置中倒置的
相邻数值ranks，将x改成identity。这里每一步是对新的原始输入进行rank标签交换，
并对这个新输入重跑同一Q；不是把该修正路径当作原Shellsort执行路径。

每步仅使ordinary Inv下降1，存在且恰需L=Inv(x)步。令F为其中满足以下条件的步数：
该对rank在本步原始输入中倒置，但在其首次共同gap-chain之前已变为正序。
这恰是FC1中s=+1的步；其余步s=-1。由于W_Q(identity)=0，沿修正路径相加得到

    0-W_Q(x)=F-(L-F),
    W_Q(x)=Inv(x)-2F.                                 (FC5)

因此F=(Inv(x)-W_Q(x))/2，与最短相邻rank修正路径的选择无关。
这并不说每个被选rank pair的贡献或首次pass与路径无关，只有总F是不变量。

另一方面，沿x自己的实际Shellsort概念性相邻q-chain成功交换，
交换物理u<v处a>b时，ordinary Inv下降

    1+2 #{k:u<k<v, b<x_k<a}.

这是此前§111/289已用的标准finite swap identity。令T_Q(x)为其实际全部成功交换上
这些中间rank数量之和，则从Inv(x)到最终0得

    Inv(x)=W_Q(x)+2T_Q(x),
    F=T_Q(x).                                        (FC6)

FC6把两个不同辅助视角精确接上：共同rank路径中的first-collision方向翻转次数，
恰等于原始实际orbit的三秩跨越交通。右侧保留每次真正交换的位置和中间rank，
左侧保留同一完整word的相邻rank费用差；无独立worst states、无threshold倍数。

对于comparisons，FC2沿word给C_Q=B_Q+W_Q-R_Q，B_Q=sum_j(N-q_j)_+。
identity的R_Q为0，逐步FC3给精确record correction。它仍需真实record结构，
不能把moves的正负curl差简单按常数倍转为comparison下界。

## 6. 证明边界与独立审计

FC5/FC6本身也可从ordinary inversion telescope读出总F，尚未控制其规模或分布。
最终高效upper等价于保证每个高逆序输入产生足够大的T；全word lower则需要
构造同一个输入使T不足。本文未证明任何有用的uniform T packing/deficit。
first-collision公式提供了精确rank混合项，而非一个small-entry势已经完成的声明。

`verify_root_first_collision_rank_curl.py` 不导入旧 verifier：
N2至5枚举所有length<=3的word、N6枚举length<=2，gaps均取1至N+1，
所有排列和相邻rank pairs共341852例。逐pass核合流、moves、key comparisons、
records全部差值；161318次有共同chain、180534次从不相遇，全部符合FC1–3。
另独立binary marked实现核12332个rank squares及1000个长随机pair/squares。
3446个最终含gap1的实际输入/word上取两种不同的最短rank修正路径，
F均等于直接执行原Shellsort累积的T，全部通过。

没有宣称相邻rank首次同链结论是新的文献首创；这里登记其具体finite公式、
comparison record correction、§306 curl接口与实际三秩交通桥接。
