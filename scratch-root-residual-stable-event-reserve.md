# §515 同一真实pass的尾部一致储备：固定约束网络、两类单调clock与一次购买/重优化退款

2026-10-16。Root独立续514，把stableevent修复从单个entry证书接到
同一completepass内的真实时间。新增证明：任意各链progress处
重启ordinaryinsertion，其success轨道恰是原轨道的tail；因此
初始stableeventgraph保持不变，只将已发生事件的价格归零。
exact剩余stableoptimum与halfmincut分别把同一actual剩余库存
分成两个非增clock。初始可行cutplan只购买一次，持续使用或加入
更便宜plan时全部pricechanges是退款，无上调。明确保留actual
comparison/scans，不将restartC误认成原执行的remainingC。
新增未Lean；经典min-envelope/capacitysensitivity方法不作首创声明。
主ALL-schedule matching、次原始uniformINPUT TOTAL目标继续OPEN。

### 1. arbitrary chainprefix处重启，success轨道exactly是tail

沿513–514固定ordinarysourcex、targetz∈Fix(S)∩Fix(g)。每r-chain
的真实insertion成功事件列为e_(r,1),...,e_(r,W_r)，progressvector
kappa给source/reference完整checkpoint X^kappa/Y^kappa。
canonicalreference仍使用同一targetz和同一个sourcechainpattern。

对一个chain，在insertion成功交换后暂停时，当前newkey左侧的
旧prefix已序，右侧直到当前outerindex是已右移的有序largerkeys。
从这个完整array重启insertion，会先扫描已序prefix，随后在该
newkey处完成原innerloop剩余successes，再跳过已序的rightshifted
部分，继续下一outerkey。故每个conceptualsuccesscheckpoint都有

\[
 \operatorname{SuccessTrace}_g(X^\kappa)|_r
     =(e_{r,\kappa_r+1},\ldots,e_{r,W_r}),\qquad
 \mathcal L_g(X^\kappa,z)=Y^\kappa.
 \tag{515.1}
\]

不同chains可独立暂停，restartingcompleteg-pass逐chain同证。
source与canonicalreference的相同relativepattern保每个tail
swap的rankspan/root位置和费用对应。重建的state与原state完全
相同，包括numericlabels，不是仅统计分布相等。

514的每个eventprice b_(r,k)>=0由该actualevent的source
rank-excess与recordloss定义。tail重新编译后的价格与原价格
逐项相同，c_r^new(j)=c_r(kappa_r+j)-c_r(kappa_r)。并且新的
stableprogress l对应原始kappa+l；所有futureoldconstraints与
原initialgraph限制到这个tail时完全一致。

### 2. 同一个initial稳定库上的remainingmin，不重购initialstock

令F_st为514的全部stableprogressvectors，Omega(kappa)=sumc_r。
P(kappa)为已发生的eventprefixset，Omega(P)等于实际已耗散库存。
任意初始stableplan l可用join l∨kappa继续：stable集合upperclosed，
该join始终feasible。其仍需支付的事件权重为

\[
 r_l(\kappa)=\Omega(l\vee\kappa)-\Omega(\kappa)
       =\sum_r[c_r(l_r)-c_r(\kappa_r)]_+,
 \qquad
 M(\kappa)=\min_{l\in F_{\rm st}}r_l(\kappa).
 \tag{515.2}
\]

这是当前source X^kappa重新编译得到的**精确剩余stableweight
optimum**：任意l join后成为可行tail终点，反过来任意可行tail
终点都对应某个原stableplan。并非将旧最优数值原封不动搬到
当前时间，已发生的每个event价格都从所有plans中扣除。
exactstateoracle超limit仍UNKNOWN，polynomialcut不依赖它。

设U(kappa)=Omega(W)-Omega(kappa)，即同一actualsource剩余的
fullrepairstock。把一个chain进度增加一个实际event e，其价格
为delta=b_e。每个固定r_l只下降0或delta，故minimum也满足

\[
 0\le M(\kappa)-M(\kappa+e)\le\delta,\qquad
 0\le U(\kappa+e)-M(\kappa+e)
              \le U(\kappa)-M(\kappa),\qquad
 0\le M(\kappa)\le U(\kappa).
 \tag{515.3}
\]

所以M与U-M是同一actual库存的两个非负非增clock。它们不是给
不同rank/oldgap各拿一份initialmax，二者精确相加等于当前U。
这是samepass的真实储备分解，尚无不同gap之间的stock识别定理。

### 3. hardconstraintgraph固定，pastcapacity归零给同一个tailcut

保留514初始Booleanprefix/force/cover约束不变，将每个已发生
event的softweight b_e设0，其他仍b_e；计算双份mincut D(kappa)。
pastsetP在每chain是prefix。任何可行assignment与P取union仍
保所有prefiximplications、forces和positivecovers，且past价格0。
因此可免费将past在两copies都设true，等价于固定past后删除它们。

freshfrontier恰为原maximalbadpair中仍位于remainingorthant的
points减去kappa：若tail里有badcell，其globallydominating
maximalbadpoint也必在tail内。unarythreshold变成max(tau-kappa,0)。
原hardclauses里含pasttrue的cover消失，其他threshold只是平移。
这与515.1在X^kappa处重建网络完全相同，故

\[
 D_{\rm fixed\ graph,\ past=0}(\kappa)
      =D_{\rm recompile}(X^\kappa,z),\qquad
 \frac{D(\kappa)}2\le M(\kappa)
        \le r_{\rm rounded}(\kappa)\le D(\kappa)\le2M(\kappa).
 \tag{515.4}
\]

有限hardcapacity可每次取2U+1，永不被最优cut切开；理论上就是
同一个不变的hardfeasiblecutfamily。事件e发生后，每个fixedcut
价格只下降0/delta/2delta，因而又有两个可poly求值的clocks

\[
 0\le D(\kappa)-D(\kappa+e)\le2\delta,\qquad
 A(\kappa)=D(\kappa)/2,\quad B(\kappa)=U(\kappa)-A(\kappa),
 \qquad A,B\ge0\text{且逐event非增},\quad A+B=U.
 \tag{515.5}
\]

halfcut是stableweightoptimum的lower，不是actualDelta的upper。
constructiveupper来自roundedfeasibleplan，不能只拿D/2作修复费。
mincut值与capacity sensitivity有精确证书，但这里不声称旧flow
在capacity降低后自动feasible；实现重新求cut，不假免费动态flow。

### 4. 初始roundedplan只购买一次，产生真实可行tailreferences

在initialpoint取一个514roundedstableplan l0，价格r_l0(0)<=D(0)
<=2M(0)。任意currentkappa用sameplan joinpast，构造Y^(l0∨kappa)。
在current source X^kappa上，它真实持S且F_g映到z。令current
baseline L_k=alphaW_g(X^k)+betaC_g(X^k)+lambda d_K(u,z)。则

\[
 0\le K_{S,g}(X^\kappa;\{z\},0)-L_\kappa
   \le\alpha W_g(Y^{l0\vee\kappa})+\beta C_g(Y^{l0\vee\kappa})
            +\lambda d_K(X^\kappa,Y^{l0\vee\kappa})-L_\kappa
   \le r_{l0}(\kappa).
 \tag{515.6}
\]

证明直接用tail一致性后应用513的same-event付款。sourcepartial
可能不持S，但510lower和可行referenceupper并不依赖source持S。
每个sourceevent发生时，fixedplanreserve只消耗它被选中时的
b_e，否则不消耗。因此在同一completepass所有成功事件上，
从initialonce-paidreserve到terminal0有exactledger

\[
 r_{l0}(0)=\sum_{e\in\text{actualpass}}b_e1_{e\in l0},\qquad
 r_{l0}(\kappa)\text{非负非增},\qquad
 r_{l0}(\kappa)-r_{l0}(\kappa+e)=b_e1_{e\in l0\setminus P(\kappa)}.
 \tag{515.7}
\]

这不是每个checkpoint重新购买“当前还有多少修复库存”。所有
引用同一plan的futurecertificates已经由同一笔initialreserve担保。

### 5. 新plan只降价：physical耗散与reoptimization退款分账

在checkpoint允许加入一个新的roundedstableplan，保留所有以前
取得的feasibleplans。令R为这些plans的remainingcost minimum。
actualevent发生前后，先只用旧plans推进；其reserve下降量
d_phys介于0和b_e。再加入新plan，minimum只会下降，差额记
d_refund>=0。初始reserve记R0，则每个checkpoint严格有

\[
 R_0=\sum d_{\rm phys}+\sum d_{\rm refund}+R_{\rm current},\qquad
 R_{\rm terminal}=0,\qquad
 \sum d_{\rm phys}+\sum d_{\rm refund}=R_0\le2M(0).
 \tag{515.8}
\]

每次若加入currentcutplan，在加入后的checkpoint还有
M(kappa)<=R_current<=D(kappa)<=2M(kappa)。所以可以持续保持
二倍remainingstableweightupper，同时没有新钱上调持仓。
注意加入新plan的退款可使R下降超过当前b_e，不能把这段price
release伪称actualstock耗散；两者已明确分账。approxplanenvelope
的U-R也不因此自动成为非增clock，515.3/5的非增补量只对exactM
及halfcutA成立。

explicitrefundfixture：oldS={5},g2，x=(2,1,0,6,3,4,5,7)，
z=(0,1,3,2,5,4,6,7)，真实history中reoptimization合计退2单位。
旧plan/新plan均给普通可行reference，不拼它们不同terms来造
超出实际minimum的省款。

### 6. comparisons必须仍按真实pass计，不把restart与remaining混淆

515.1只声称剩余success事件tail相同，**不**声称重新启动的
keycomparison序列就是原执行未完成的comparisons。restart会重新
扫描已处理的有序prefix。由511记录公式有
C_g(X^k)=C_g(x)-sumk+sumrho，这是从当前完整array重新执行pass
的totalC；它不能替代原whileloop的actualremainingC。

例如x=(3,2,1,0),g1，originalC6。第一次success之后restart的
完整C仍6，而原执行仅剩5次keycomparisons。新verifier显式核
这个区别。actualsourcehistory始终用独立literalinsertion记录
每次实际success、failure和scan，最后W/C/B与原pass完全相同。
费用transfer仍用actualC<=W+B；recordstock进入repairprice也
独立保存，不把sourcepass真正执行费从repairrefund中免除。

### 7. 同一pass的无界重复购买损失被消除，全部checkpoint是真事件

取514的guardfamily，n=4q、old3q/new2q。只有base的一个event
被stableplan必选，movesprice2，其余2(q-1)个payloadsuccesses
不影响oldconstraints。在globalordinaryinsertion顺序中，先有
q-1个payloadsuccesses，然后baseevent，再有q-1个payloadsuccesses。
记j为已经完成的实际success数，在j=0,...,2q-1上精确有

\[
 M(j)=R(j)=\begin{cases}2,&0\le j<q,\\0,&q\le j\le2q-1,\end{cases}
 \quad
 D(j)=2M(j),\qquad
 \sum_{j=0}^{2q-1}M(j)=2q,\qquad
 R_0=\sum d_{\rm phys}=2.
 \tag{515.9}
\]

反复在每个checkpoint购买当前证书会有q倍overcount；本节
initialonce-paidreserve为2，全passphysicalrepairdepletion也2。
没有插入重复惰性checkpoint来制造差距，所有相邻checkpoints
之间都有真实source成功移动。n512/q128时sourceactualmoves255，
naivecheckpointpurchases256，正确initialreserve/实际repair付款2。
这证明same-history时间复用的无界因子改善；没有宣称已完成
不同gaps之间的共同occupation预算，更不等于sortingcomplexity改阶。

### 8. 实现、可复现验证与全目标边界

新module保留initialeventgraph，仅将pastsoftweights0；每次cut
都核flow=cutcapacity=softcopyprice，ORpast后prefix/hardconditions
仍真。exact_residual只在显式Cartesianbudget内提供minimum，
超限UNKNOWN/value/refNone。已有plan按sameinitialeventID扣除
已发生weights，加入新plan只降低currentreserve，返回完整
feasiblewitness和physical/refund/remaining三分账。逐event重新
求polynomialcut仍总polynomial；不声称增量flow或实用小常数。

独立核验13031项实际tailstate一致、3722项remainingeventprice
一致；3078个exactremainingminimum与freshsource重编译一致，
3078个residualcut与freshcut一致；1701个exactclock及1701个
halfcutclock变化/补量核验。3078个currentfeasiblereference
literal重放，3384条带/不带reoptimization的actualhistories与
3384个独立ledgersteps，另有明确2单位refundfixture。8个guard
参数n8..512、exactbudgetUNKNOWN及comparisonrestart边界均通过。
old冻结源/旧verifiers未改/未重跑；allsize由515.1–9的tail证明、
固定feasiblefamily价格变化和明确guardtrajectory证明，不由
finitechecks外推。新增未Lean。

剩余核心：本节把514stablecertificate变成同一pass内部不用重购
的reserve，却没有证明从g-pass换到下一个h-pass时，各自initial
eventstocks/targetprices能共用小预算。还需与503–505exactlag/
rank-residue共享clocks及Abel–Carlesonoccupation接合，并完成
input-independentALL-inputword、arbitraryN与全部comparison/scans
付款。主ALL-scheduleworst matching、次原始uniformINPUT TOTAL
NlogN保持OPEN/ACTIVE，496平均TOTAL Nlog^(3/2)N不变。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_residual_stable_event_reserve.py | 81bbe753dea25f28bd6ccc50beca715ea09e6a6797daec9a793ffa9aeaf4329b |
| verify_root_residual_stable_event_reserve.py | bea7c974f65c1710abe98e53c1f6e76e94c2585bc245b41d203605fee61aabf9 |
| scratch-root-residual-stable-event-reserve-audit.json | 9f855a4575f6ebc4398995d7ca92ad345755a28f7675a78ff23de443e266d670 |
