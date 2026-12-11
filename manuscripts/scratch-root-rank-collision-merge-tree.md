# 共同秩 curl 的有序合并树：局部完全相容，秩推进的无符号重排却不可摊还

2026-10-11。Root 独立续推 §307 与 §321。本文把同一 low-set 的全部 remaining
rank-square curls 压缩成一个有序 first-coalescence forest，而非逐对分别运行 word。
它明确哪些相容性已经成立，并检验一个自然的 greedy/variation 势是否能推进到多链。
新增未 Lean 验证，无首创声明；有序层次树与 ultrametric 是标准结构，此处证明其
与 arbitrary complete Shellsort word 的 actual curl/payment 精确对应。

## 1. 同一 low-set 的所有 singleton markers

固定 N、任意 finite gap word Q=(q1,...,qp)，order/repeats/vacuous均可。
当前揭示 initial低秩位置集合 I，令 B0=I、B_j=T_(q_j)(B_(j-1)) 是同一真实 binary orbit。
对每个未揭示 u，single-marker trajectory 是

    z0(u)=u,
    z_j(u)=z_(j-1)(u) mod q_j
             +q_j |B_(j-1) intersect chain_(q_j)(z_(j-1)(u))|.

这是 §306 T(I+u)=T(I)+{z(u)} 的实际相邻threshold差分，所有 markers 共用B，不在
不同pair之间重置 input。只存lowmask与全部singleton positions可逐pass一起更新。

若 z_j(u)=z_j(v)，从此所有 later positions相同，因为后续 update 是同一 B 上的
deterministic map。不同markers恰在当前同一 q-chain 时，下次position首次相同。
因此 equality partition 只能 merge，不能 split。

## 2. Ordered forest：first collision pair orientations 自动 transitive

初始每个u是一个leaf cluster，位置u。第j趟对当前distinct cluster positions按
residue moduloq_j分组。一个group内的children位置递增p1<...<pr，把它们依次
concatenate成一个ordered node，输出位置为共同root+q_j lowcount。
若r=1只更新位置，不新增 branchingnode；group不同residues输出不同position。
结果是一个有序mergeforest，最多M-1个branchingnodes，M=N-|I|。
每个真正merge节点记录passindex、child physicalpositions、child order与lowrecordflags。

对两个 leaves u,v，其最早公共ancestor j* 正好是 §307 的 first current common-chain
pass。在此前两条marker轨道仍不同，rank assignments中 u/v作为下两个相邻numerical
ranks时，所有前pass都各自被lower than otherunknowns排序，恰沿这些singleton轨道。
在第一次同chain前，较小u是否先revealed不影响两个不同chain的路由。
所以 j* 时的实际物理先后，就是LCA的两个child positions先后。

令 pi_I 为forest根按最终position排序，再逐tree ordered leaves读出的全序。
有firstcollision的 pair orientation恰是 pi_I 中的先后，无firstcollision的pairs费用差0。
同一I的全部非零move preference因此没有有向三环；全排序word结束时所有markers
必coalesce（最终T_Q(I+u)只依|I|+1），forest只有一个root，得到strict total order。

等价且易实现的canonicalkey：每个u的tuple

    K_I(u)=(z_p(u),z_(p-1)(u),...,z0(u))

按lexicographic升序排序即pi_I。若曾merge，所有后缀positions相同，最后一个
不同coordinate恰firstcollision前position；若从不merge，根position决定forestorder。
z0不同保证keys不同。不要仅按lastmarkerposition排序，那会丢掉已合流children顺序。

## 3. 精确 curls、comparison correction 与层次尺度

以 x 的下两个 numerical ranks分别在u,v为reference，交换为y。若 u先于v于treeorder，
§307 actual costs给

    W_Q(y)-W_Q(x)=1,
    C_Q(y)-C_Q(x)=chi,
    chi=1{B_(j*-1)在较晚childposition之前有同qchain low site}. (CT1)

反向reference则符号全反转。无LCA时差全0。相应 rank-square edgepath curl是
W_Q(x)-W_Q(y)=-1，C=-chi。对每passweightsalpha_j,beta_j>=0，exactweighted
curl magnitude为 alpha_(j*)+beta_(j*) chi，orientation仍由同一orderedtree给出。

在一个merge的children p1<...<pr，任何i<l的跨childpair chi取较晚childpl的flag。
flag随physical childposition单调不降，但不默认所有pairs比较数变化都等于moves变化。
同childpair的firstcollision在旧子树记录，不能把它们重新记在parentpass。

firstcollisionclock j(u,v) 是层次ultrametric：任意triple中三个pair merge时刻的
最大值至少出现两次。未合流的不同根可以设clock+infinity。这个结论来自嵌套
partition，不来自独立pair排序的偶然一致性。

只记录nodes/children/flags即可表示所有O(M²) pair curls，存储 O(M)加passlabels。
每pass显式binarylowcounts O(N)，按residue/position排序currentclusters O(MlogM)，
总构建 O(pNlogN)常规算术。预处理LCA可快速pairquery；不声称这已经压缩了全部
rankideal状态，更不声称generic suffix maximum变成polytime。

## 4. 没有局部三环，不代表动态 greedy 给最坏输入

自然策略：每个I选pi_I的最大leaf作为下一个较小numericalrank，随后重算tree。
对固定I两相邻reveals，它确实选向高moves的局部方向；但globalpaths跨越不同I。

实际最小清楚反例之一：N4、Q=(3,2,1)。策略的 rank位置sequence为

    (1,2,3,0)，对应普通array(3,0,1,2)，actualmoves3。

另一个合法ranksequence(2,3,0,1)，对应array(2,3,0,1)，actualmoves4是真max。
完整16-node rankDP与24个physicalinputs一致。局部transitive orientation没有证明
tree在revealing一个rank后保持restriction，因此不能用一次toposort替代global势。

这个问题与§304单点可反转edges的physicalcycle不同：那里要求所有选中actual
inversions共同实现，这里比较的是同一low-set上相邻numericalrank reveal的费用差。
本节的localtransitivity不取消§304/305 global兼容性壁垒。

## 5. 单个真实 identity rankpath 产生Theta(N³)无符号tree regeneration

取 N2m、Q=(2,1)，原始input是identity，因此每pass全部inert，actual W=0，
actual C=(N-2)_++N-1=2N-3（N>=2）。按其同一真实rankpath，I_t={0,...,t-1}。
在counts(a,b)状态，首gap2后所有remainingeven singletonmarker位置2a，odd为1+2b。
tree最后gap1按这两个positions合并，所以

    a<=b时pi_I：remainingevens increasing，再remainingodds increasing；
    a>=b+1时pi_I：remainingodds increasing，再remainingevens increasing。

定义一个rankupdate的 unsigned regeneration为在共同剩余leaves上的Kendall距离

    D_t=dist_K(pi_(I_t) restrictedto U\{v_t}, pi_(I_(t+1))).

当揭示even2j，a=b=j ->a=j+1，remainingcolors容量m-j-1,m-j，全部crosspairs
flip，D_(2j)=(m-j-1)(m-j)。随后揭示odd2j+1，order翻回，剩余容量都m-j-1，
D_(2j+1)=(m-j-1)^2。因此 exact total为

    sum_t D_t=m(m-1)(4m+1)/6=Theta(N³).               (CT2)

这是同一个zero-move identityinput的treeupdate，非每cut分别取最大。
任意potential若企图把这个 unsignedorder regeneration直接支付为O(actualmoves)
或O(actualcomparisons)，都被CT2排除；连 O(NpolylogN)单位rank预算也不足。
这些crosspairs的movecurl都±1，所以用全部pair absolute curl变化代替Kendall
距离也仅差factor2，不能消除这个失败。

但是这种variation没有造成实际traffic：低秩ideal在交替推进时大量方向反复改写。
必须保留signed cancellation、activation与具体下一rank membership，不能把抽象树
变化都当一次需要额外实际moves支付的birth。这与真实rankepisode birth/death的
定义不同，不假称CT2推翻已经证明的actual traffic ledgers。

## 6. Scaledprefix下的同一失败与实际费用尺度

令N2md、prefixP_d=(2d,d)，每physicalmodd class独立localword(2,1)。identityinput
仍actualW0，每class按其rank到达顺序揭示localposition0,1,...,2m-1；foreignclass arrivals
不改变本class的relativetreeorder。因此仅计withinclassregeneration，已经有

    sum_t D_t^within=d m(m-1)(4m+1)/6=Theta(Nm²).      (CT3)

两趟actualC在identity上为(N-2d)_++N-d=2N-3d。所有原始inputs的这个prefixworstmoves
由首gapmax独立lift与旧two-chainmax（或§321Q1）精确给

    max W_(2d,d)=d[m(m-1)+m(m+1)/2]
                =N(3m-1)/4=Theta(Nm).                (CT4)

取m多对数scale，unsignedregeneration甚至比uniformprefixworstbudget高一个m因子，
并且identity自己的实际moves依然0。此word为实际finiteprefix；d>1没有最终gap1，
本节不声称它排序全部inputs。append1保identityzero-moves，但uniformwholeword
worst可能增大，不能忽略该尾趟。CT3的withinclass计数不依赖这个尾趟选择。

## 7. Independent audit与下一真正预算

verify_root_rank_collision_merge_tree.py 独立做commonbinarylowmask/clusterupdates，
另按singleton reversehistorykeys排序。对每pair再构造普通permutations执行actual
insertion核rank-square W/C与per-passnonnegativeweight变化，不导入旧frozenverifier。
6208forests、25528physicalrank-squares、14895非零weightedpair/treeorders、6921
ultrametrictriples全部通过。identityvariation N2..80 exactform、greedy N4actual
witness/全部24permutations与fullrankDP一致，32个scaledprefix/append1的actualtree
variation核及16个paidworstprefixsources全过。Infinite树/variation证明由共mask单marker合流与显式counts。

新positive压缩把一个rankideal的全部curl从pairwise trajectories变成orderedtree，
localpaircyclicfrustration在该接口已经不存在。下一globalgate必须跨ideal控制tree
regeneration的signed实际参与，而非支付所有unsignedreversals；同時保持§321
forcedreach/occupation与真实prefix费用。还没有统一smallentry、matchingupper或
strongerunrestrictedlower，goal active。
