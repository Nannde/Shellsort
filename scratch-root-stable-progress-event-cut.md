# §514 任意旧约束图的后续稳定修复：坏状态反链压缩与事件最小割共同付款

2026-10-16。Root独立续513，处理multipleoldgaps、高interactionwidth
的共同repaircertificate。新增一个强于“当前feasible”的条件：
进度选定后，reference在任意独立后续chainprogress下都持全部旧序。
此future-stable条件由actualbadpairs的maximalfrontier精确压缩，
再化为真实successfulevent的prefix/covers/forces。双份mincut给
任意oldgapset、任意interactiongraph的polynomialfeasibleupper，
对该稳定类的weightoptimum有二倍证书。未Lean，不作一般最小割/
antichain/Booleanrounding首创声明。主、次最终复杂度目标仍OPEN。

### 1. 稳定状态定义，不能假设原compatibility有区间性

沿513，固定ordinarysourcex、targetz∈Fix(S)∩Fix(g)，canonical
v=L_g(x,z)，每r-chain有真实insertionprefixlevels k=0,...,W_r。
Y^kappa为由各chain的referencecheckpoint拼回的完整ordinary数组。
主应用source来自已付prefix、持oldS，但partialsourcecheckpoints
不因此被假定持S。当前进度的cost为
c_r(k)=2lambdaE_r(k)+(lambda-alpha-beta)k+beta rho_r(k)，lambda>=alpha+beta。

原始paircompatibilitytable一般有holes。例如oldS={3,6},g2，
x=(0,5,1,3,6,2,4)、z=(0,2,1,3,4,5,6)，actualchainpair(0,1)
在chain0进度0时，对chain1进度0..3的允许值为true,false,true,true。
所以不能将513普通feasibility无证压成一个threshold/interval。

定义后续稳定为一个真实轨道的upper-orthant条件：

\[
 \kappa\in\mathcal F_{\rm st}
   \quad\Longleftrightarrow\quad
   Y^\ell\in\operatorname{Fix}(S)
        \quad\text{对全部 }\kappa\le\ell\le W
        \text{（逐chain坐标比较）},\qquad
 \Omega^*_{\rm st}=\min_{\kappa\in\mathcal F_{\rm st}}\sum_r c_r(\kappa_r).
 \tag{514.1}
\]

allfull总可行。stable保证reference从所选checkpoint继续任何合法
localchaininsertioninterleaving都保持S；这个保证只在同一pass的
既定chain轨道内成立，不涉及别的gapword，也不自动转给partial
source X^kappa。所有targetkeysets保持，F_gY^kappa=z始终真实。

stable类包含于513的当前feasible类，故Omega513*<=Omega_st*。
此加强可能增价：oldS={2,4},g3，x=(4,0,5,1,6,2,7,3)、
z=(1,0,2,4,3,5,7,6)，moves普通progressoptimum为0，而stable
progressoptimum为12。二倍保证必须针对514稳定最优值，不能改
称513普通progress或510exactfiberoptimum的近似保证。

### 2. 一元阈值与两元坏状态反链，精确描述全部未来

对513的同链domainD_r，稳定的一元条件为kappa_r>=tau_r，
tau_r=1+max{k∉D_r}，空badset取tau0。fullstate必允许，故tau<=W_r。
对pair(r,t)，令B_rt为513所有实际oldedges联合compatibility，
Bad_rt={(a,b):B_rt(a,b)=0}。取其coordinatewise-maximal元素集合
P_rt；它是有限反链，同一个a或b不能出现两次。因此

\[
 |P_{rt}|\le\min(W_r+1,W_t+1),\qquad
 \kappa\in\mathcal F_{\rm st} \Longleftrightarrow\
 \begin{cases}
  \kappa_r\ge\tau_r&\text{对所有r},\\
  (\kappa_r\ge a+1)\ \lor\ (\kappa_t\ge b+1)
        &\text{对所有 }(a,b)\in P_{rt}\text{和所有pairs}.
 \end{cases}
 \tag{514.2}
\]

证明：未来不合法的pair若存在，总能在finitebadset内取一个
coordinatewise更大的maximalbadpair。因此需且只需使每个maximal
badpair不落在futureorthant。反过来若某boundarypoint同时满足
a>=kappa_r、b>=kappa_t，它本身就是合法进度范围内的真实future
counterexample。unary部分同理。即使badstate矩阵有任意holes，
这个stable条件仍是等式，不假设当前feasible表具有Monge或区间性。

构造frontier不枚举globallevels：按a降序扫描，每行只需找最大的
bad b，保留严格大于此前future-row-max的值；其他badpoints均被
已有point支配。行max可直接枚举该pair的chainstates并按全部
oldedges检查；没有使用未证的单调search。

### 3. 每个真实事件一个variable，多个旧约束只共享它一次

给每个实际成功事件(r,k)，k1..W_r，引入binary e_(r,k)=1 iff
kappa_r>=k。只有prefix赋值可表示真实chain进度，施加
e_(r,k+1)=>e_(r,k)。事件权重是513实际certificatecost的增量

\[
 b_{r,k}=c_r(k)-c_r(k-1)
    =2\lambda(A_{r,k}-B_{r,k}-1)
       +(\lambda-\alpha-\beta)+\beta\,1_{\rm rootreach}\ge0,
 \qquad
 \sum_{r,k}b_{r,k}e_{r,k}=\sum_r c_r(\kappa_r).
 \tag{514.3}
\]

每项是source同一actualpass、同一chaininsertion事件的真实库存
耗散；不是不同oldgenerators各买一遍。zeroexcess/zeroeventweights
保留，仍需满足全部prefix与oldconstraintconditions。
将514.2的threshold翻成eventliteral：unary强制e_(r,tau_r)；
badpair给e_(r,a+1)∨e_(t,b+1)。若a=W_r，前一个literal恒false，
改为强制后者；b=W_t同理。full/full不可能bad，因为z持全部S，
所以不存在两个literal都不存在的hardcontradiction。

所有legalBooleanassignments与stableprogressvectors形成bijection，
目标权重由514.3精确相等。旧orders可以引用同一个eventvariable
任意多次；它的softcapacity只建一次，shared付款不会按oldgap
数重复。这是pass内部的共享，不意味着不同pass可重领同一个
initialstock；跨timeoccupation仍须另证。

### 4. 任意interactiongraph的双份event最小割证书

把514.3的全部actualevents当作512双份network的vertices，每
event两copies。force/covers由514.2给出，implications是同一
chain的prefixarcs。softcapacity每copy为b_(r,k)，hardcapacity
取2sum b+1。全events选中是cost2sum b的合法cut，故minimum
不会割hardarc。记mincutvalue为D，左右copyselection分别L/R。
按ORrounding恢复eventprefix及progress kappa_hat。512的同一
cut proof逐event适用，得到

\[
 \boxed{\qquad
 \frac D2\le\Omega^*_{\rm st}
       \le\Omega(\widehat\kappa)\le D\le2\Omega^*_{\rm st}.
 \qquad}
 \tag{514.4}
\]

OR保同chainprefiximplications，所以真能恢复一组chainlevels，
不是一个没有对应ordinaryreference的fractionaleventset。
两copy相同时有Omega(kappa_hat)=D/2=Omega_st*的exact证书；
不相同仅保514.4。D/2用精确rationalpair表示，不向上取整。
这里lower针对stablecertificateweight，不是对actualsortingcost
或Delta作lowerbound。一般dualflow/rounding方法为经典，此处
证明的是actual事件价格、futurestable条件和同轨道repair的相容。

### 5. 与真实fiber修正的关系及可继续运行的保证

cut返回Y^kappa_hat是真正持S且F_g映到z的ordinaryinput，可用
independentliteralinsertion重放W/C。由513同轨道费用账得到

\[
 0\le K_{S,g}-L
  \le\alpha W_g(Y^{\widehat\kappa})+\beta C_g(Y^{\widehat\kappa})
        +\lambda d_K(x,Y^{\widehat\kappa})-L
  \le\Omega(\widehat\kappa)\le2\Omega^*_{\rm st},
 \qquad
 Y^\ell\in\operatorname{Fix}(S)
             \quad(\widehat\kappa\le\ell\le W).
 \tag{514.5}
\]

last保证允许reference继续以任意chainspeed修复而不再破坏old
orders，费用若继续增加仍需从同一剩余stock支付，不能因稳定
可行就让后续price上调免费。actualsourcepartialstate不一定持S。
如果canonical本已普通feasible但不futurestable，算法仍可能
收费；514不是无条件支配513/511/512的certificate。它提供的是
不要求interactionwidth小且具有continuation安全性的构造。

### 6. Polynomial构造和明确资源语义

令T=sum_r W_r为该actualpass的successfulshifts，m_r=W_r+1，
F=sum_pair|P_rt|，b_rt为pair上的真实oldedge数。复用513的显式
chaintrace，只在两chain的levels上计算paircompatibility。
frontier构造ordinarywork不超过

\[
 O\left(\sum_r m_r+\sum_{rt}m_rm_t(1+b_{rt})\right),\qquad
 F\le\sum_{rt}\min(m_r,m_t),\qquad
 V_{\rm cut}=2T+2,\quad E_{\rm cut}=O(T+F+q).
 \tag{514.6}
\]

T<=n(n-1)/2，每个m_r为polynomialsize，trace总存储最粗O(n³)，
oldedges<=n|S|，所以frontier与Edmonds--Karp O(V E²)都是任意
oldconstraintgraph下的polynomialordinaryarithmetic。integer
capacity bitcost另计，没有隐藏低treewidth假设；也不称其规模
适合百万n。frontier可只保rowmax/反链，不存globalstateproduct。

当前API有trace/compatibilityworklimits，超限UNKNOWN,value/refNone；
exact_stable只在显式Cartesianprogresslimit内做全minimum核验，
否则UNKNOWN。实际polynomialcut不需要这个exactoracle。cut输出
检查softcopycost=cutcapacity=maxflow、ORprefix可恢复、真实old
feasibility及actualreferencefees。新verifier另外独立枚举小型
copyassignments、全部futureorthants，避免仅自我比较。

### 7. 一份explicitinfinitefamily的稳定证书常数、背景stock二次

任意q>=2，n=4q，newgap2q、oldgap3q。residue r=0的四sites
kq放base x=(0,3,2,1)、z=(1,0,2,3)。其余r1..q-1用两个分离
的rankinterval：low=[4,2q+2)、high=[2q+2,4q)。设l=4、h=2q+2，
定义source与target

\[
 \begin{array}{ll}
 x_r=l+q-1+r-1,&x_{2q+r}=l+r-1,\\
 x_{q+r}=h+q-1+r-1,&x_{3q+r}=h+r-1,\\
 z_r=x_{2q+r},\quad z_{2q+r}=x_r,&
 z_{q+r}=x_{3q+r},\quad z_{3q+r}=x_{q+r}.
 \end{array}
 \tag{514.7}
\]

全部keys恰0..4q-1。source持old3q，因为r>=1时oldedgeleft始终
low而right始终high，r0为0<1。target持old3q/new2q。canonical
在r0只有一个baseoldconflict，其他oldedges在任何独立chain
progress下都因low/high分离而有序。r0的左端没有success，值1
不变，故其右端chain的base3>1event必须选中；完成后全部future
states都oldordered。该eventrankexcess1、movesweight2。

其他2(q-1)个payloadevents每个rankspan=q-1/excess=q-2，真实
stock存在却与oldconstraints无关。因此moves/lambda1时

\[
 \boxed{\quad
 \Omega^*_{\rm st}=\Omega(\widehat\kappa)=2,\qquad D=4,\qquad
 2H_{2q,1}(x)=2+4(q-1)(q-2).
 \quad}
 \tag{514.8}
\]

actualcandidatecorrection也为2：r0上source到repairedreference
关系与510base相同，其余independentchainpatterns未改；other
keys都高于base0..3，故d(x,Y)=4、d(F_gx,z)=1，W差-1。不是
只降低求解器显示数值而没有普通feasiblewitness。
N512/q128时，全部stock证书64010，新stableeventcut证书2。
这证明同一个infinitefamily上的无界修复预算改善；完整sorting
其他费用仍需支付，本节不声称全inputwordcomplexity线性。

### 8. 全词付款接口及仍未解决的occupation

同一actualhistory每趟用真实oldset/source/target编译并求cut，
则固定target的Delta_t及selectedweights满足

\[
 \sum_t\Delta_t\le\sum_t\Omega_t(\widehat\kappa_t)
        \le2\sum_t\Omega^*_{{\rm st},t},\qquad
 \sum_t\Omega_t(\widehat\kappa_t)
           \le\sum_t\Omega_t(\mathrm{full}).
 \tag{514.9}
\]

对multi-targetkernel必须所选target达到相同baseline min，或另付
targetselectionprice；不提供免费的exponentialtargetoracle。
eventnetwork把多个oldconstraints的event引用合并为一次capacity，
但跨pass这些events的actualexcess/records累计小界仍未证明。
需要与503–505共同clock/负载/退款及Abel–Carlesonoccupation相接。
每个实际prefix、全部scans、input-independentword选择仍付款。

### 9. 独立复现与模型边界

5304项全部futureorthant与stablefrontier条件等价；2256个exact
stableminima与cut二倍证书，12316个eventmask↔progress检查，
2108个双份minimum对独立copyassignment穷举一致，2076个copy
agreementexactcertificate。2256个ordinaryreference重放及510
exactfiberupperinterval；35个较大multipleoldgraphinstances，
1050个随机独立后续progress都保oldorders；30条sameinput实际
oldprefixgrowth账。69项stableprice严格高于ordinaryprogress，
证明边界并未被空样本掩盖。8个guardfamily参数n8..512，
compile/exact预算UNKNOWN均实际触发，全部通过。

allsize结论由514.1–9的futurequantifiers/坏状态反链/事件bijection/
双份cut与明确guard计数证明，非有限样本外推。旧冻结源及verifiers
未改/未重跑。新增未Lean，主ALL-schedule worstmatching与次原始
uniformINPUT TOTALNlogN继续OPEN/ACTIVE，496平均TOTALNlog^(3/2)N
保持。stableclass不能无证等同全部divisor/rank×residue轨道。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_stable_progress_event_cut.py | f54fd24338c155d76f0d898740807297e6af6025b97f0e281d0eca5ce96dcf1b |
| verify_root_stable_progress_event_cut.py | 2e0f456fb7f7909937ad9a0522154e93fe3537d1e52f72eb8f17433ca10910ee |
| scratch-root-stable-progress-event-cut-audit.json | 670dc463fcdde71f64f567a3e7db4dee11bfd8f440ebf6bacf18775a2b9f3cac |
