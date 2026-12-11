# §513 各链独立真实进度的联合修复：包含两类旧证书，森林与单旧gap的精确多项式求解

2026-10-16。Root独立续512。将每条g-chain的两态选择扩为真实
insertion轨道上全部successprefix进度。所有oldorders通过同链
一元条件与跨链两元compatibility共同检查，保留全部背景与新生
冲突。新weightoptimum同时不大于511的globalprefix证书和512的
整chain最优证书。约束图为forest时精确treeDP；仅一个oldgap时
图必为path/cycle，growinggap也能精确polynomial求解。无限族上
新证书常数，而两类旧证书同时至少立方大。未Lean，不作一般
tree/CSPdynamicprogramming首创声明。最终主次目标保持OPEN/ACTIVE。

### 1. 每条链沿同一真实pass前进，独立选择停止位置

普通rankpermutationsx,z同长n，g>=1，targetz同时持全部旧generators
S及g。主应用x持已付prefix取得的S。令v=L_g(x,z)为509canonical
reference，u=F_gx，q=min(g,n)为非空g-chains数。每chain r独立
重放source与canonical相同的ordinaryinsertion成功交换序列，
states记X_r(k),Y_r(k)，k=0,...,W_r；每state都保留实际numeric
keys。令E_r(k)为前k次source成功交换rankspan-1之和，rho_r(k)
为其中到达该chain真实root的成功交换数，正是records耗散。

取alpha,beta>=0、s=alpha+beta>0、lambda>=s。对进度vector kappa，
将各chain的当前states放回其真实physicalsites得到X^kappa/Y^kappa，
并定义非减的certificatecost

\[
 c_r(k)=2\lambda E_r(k)+(\lambda-s)k+\beta\rho_r(k),\qquad
 \Omega(\kappa)=\sum_{r<q}c_r(\kappa_r),\qquad
 0\le\kappa_r\le W_r.
 \tag{513.1}
\]

不同chains操作互不干涉，所以任意vector都可由保持各chain事件
内部次序的共同source/reference交换过程实现。它未必是global
ordinaryinsertion事件序列的prefix，但每个chain用的都是真实
localinsertionprefix，不引入不曾出现的chain内部交换。

每个partialstate是完整permutation，不是标准插入临时重复keys
的内存状态。其oldorders可以暂时坏，必须显式检测Y^kappa；不能
因source原先持oldorders就对partialstates免费用complete保序。

### 2. 每个feasible进度vector的同轨道付款与未用库存

写w=W_g(x),c=C_g(x),b=(n-g)+，D=d_K(u,z)。509canonicalpattern与
共同sitepermutation给F_gX^kappa=u、F_gY^kappa=z、distance=D。
511的逐链精确fee/record关系给

\[
 \begin{split}
 W_g(Y^\kappa)&=w-\sum_r\kappa_r,\\
 C_g(Y^\kappa)&=c-\sum_r\kappa_r+\sum_r\rho_r(\kappa_r),\\
 H_{g,1}(X^\kappa)&=H_{g,1}(x)-\sum_rE_r(\kappa_r),\qquad
 R_g(X^\kappa)=R_g(x)-\sum_r\rho_r(\kappa_r).
 \end{split}
 \tag{513.2}
\]

对Y^kappa∈Fix(S)的vector，令K为510固定target的exactkernel，
L=alpha w+beta c+lambda D。逐actualinvertedtransposition的
rankdistance<=2span-1再用三角，严格得

\[
 \boxed{\quad
 0\le K-L\le
   \alpha W_g(Y^\kappa)+\beta C_g(Y^\kappa)
                +\lambda d_K(x,Y^\kappa)-L
   \le\Omega(\kappa),\qquad
 \Omega(\mathrm{full})-\Omega(\kappa)
      =\sum_r[c_r(W_r)-c_r(\kappa_r)]\ge0.
 \quad}
 \tag{513.3}
\]

这优化的是可行reference的付款证书，不是将fullfiberobjective
变成additive。actualdistance包含跨chain/rank关系，它一般不
按chains可加；本节只是共同source交换的triangleupper可加。
算法输出完整Y并独立核actualcandidateprice，明确不标exactK。
scans仍是完整实际pass的b，不因进度较少而减免。

### 3. 全部旧orders精确成为一元/两元兼容问题

对oldedge i->j=i+h,h∈S，令r=i modg、t=j modg。若r=t，其约束
只依一个chain进度，记允许domainD_r为所有同链oldedges同时满足
的states。中间prefix可能破坏同链旧order，所以不能默认整个
0..W_r domain皆可行。若r≠t，在chainpair(r,t)的全部真实oldedges
上同时检查referencevalues，得到compatibilitytable B_rt(k,l)。

\[
 Y^\kappa\in\operatorname{Fix}(S)
 \quad\Longleftrightarrow\quad
 \kappa_r\in D_r\ (r<q),\quad
 B_{rt}(\kappa_r,\kappa_t)=1\ \text{对每个相互作用chainpair}.
 \tag{513.4}
\]

每个generator-edge恰落入同链或跨链检查，故两方向都成立；其
additiveclosure由transitivity自动满足。所有完整进度W_r总可行，
所以不存在虚假空minimum。并非分别给每oldgap挑最佳进度；同一
chainvariable在全部constraints共用，actualbackground完整保留。
定义联合最优证书

\[
 \Omega^*:=\min_{\kappa\text{满足513.4}}\Omega(\kappa).
 \tag{513.5}
\]

这个有限minimum总可达；返回一组levels即可构造真old-compatible
ordinarypreimage。它不依赖oldinputlaw或postprefix均匀重置。

### 4. 同时包含511和512，不混相互独立的费用

511globalordinaryinsertionprefix在每条chain上的限制正是一段
localprefix，形成一组kappa，certificate恰为sumc_r。其first
feasiblecheckpoint满足513.4，故对应511证书是513minimum的候选。
512选T则令kappa_r=W_r(r∈T)、其余0，candidateweight恰为
sum_(r∈T)a_r，全部physicaloldedgefeasibility也相同。因此

\[
 \boxed{\qquad
 \Omega^*\le\sigma_{511},\qquad
 \Omega^*\le\Theta_{512}^*\le\Theta_{512}(\widehat T).
 \qquad}
 \tag{513.6}
\]

这是certificate数值的包含关系，不保证513所选reference的
actualcandidateprice总小于两个旧reference的actualprice。
certificate可能有triangle松弛；如需最尖candidateupper，可以
实际重放三个可行witness后取最小price，不拼接不同witness的
terms。512二倍保证本来只针对其chainweights，本节亦不把它
提升为exactK的近似比。

### 5. residue相互作用图的真实分解

图G的vertices是q个chains，edge存在iff某个真实oldedge跨该
pair。其labels是g-residues，不是独立极值来源。令
d=gcd(g,S)，S空时d=g。每个oldedge两端residues同模d，因此
每个connectedcomponent都包含在一个moddclass中；有限boundary
可能使一个moddclass再分裂，不把二者无证视为相等。

费用513.1按chain加和，所有constraints只在同component内出现；
固定同一个source/target后，完整进度可同时拼接，所以精确有

\[
 \Omega^*=\sum_{C\in\operatorname{Comp}(G)}\Omega_C^*.
 \tag{513.7}
\]

所有chains仍使用原source/target的disjointkeysets，拼接不会
重复领rank库存或重选输入。这是真conditionalproductminimum，
不是各component独立maxcost的相容性假设。

### 6. 森林的exact消息DP；单旧gap的路径/环求解

若G是forest，在每个tree选root，message与backpointer定义为

\[
 M_r(k)=c_r(k)+\sum_{t\text{为r的child}}
              \min_{l\in D_t:\,B_{rt}(k,l)=1}M_t(l),
 \qquad
 \Omega_C^*=\min_{k\in D_{\rm root}}M_{\rm root}(k).
 \tag{513.8}
\]

不可行conditionalstate价格infinity，不误当0。对子树归纳得
等式；恢复所有levels后重放Y核其oldorders/F_goutput/actualfee。
令m_r=|D_r|，b_rt为该pair的真实oldedges数，直接逐edge检测
compatibility的forest工作量有上界
O(sum_r m_r+sum_(rt) m_r m_t(1+b_rt))，backpointers有限。
fulltrace存储O(sum_r ell_r(W_r+1))，最粗O(n³)；非显式compat
全部提前存储，受workbudget控制。m_r<=binom(ell_r,2)+1，故
forest时对growingg仍是polynomialexactweight求解，不要求fixedq。

若只保留一个oldgap h，跨链edges都属于r->r+h(modg)这个固定
cyclicresidueshift的无向子图，任vertexdegree<=2。所以G的每
component必为path、cycle或isolatedvertex，包括不齐chain和
finiteboundary；h为g倍数时只剩unaryconditions。
path按513.8，cycle选domain最小的一个vertex，逐个固定其level
把cycle切为path，最后检查closingedge。每cycle工作量至多多乘
该anchor的m_r，components仍分别求和，不枚举不同cycles的
levels乘积。因m_r=O(n²)，**任意一个oldgap、任意g/n**均有
polynomialexactprogress-weightalgorithm。该结论只针对上述
prefixlibrary，不是全部oldfiberexactK的通用polynomial定理。

一般多个oldgaps可形成更复杂cyclegraph。当前安全API只对其
显式受限Cartesianlevels空间作exactenumeration；超过界返回
UNKNOWN/value/referenceNone。trace存储预算与forest/cycle工作
预算也分别检查。未写高treewidth图的虚假polyoracle，也不在
超限时输出未证明的sampleminimum。

### 7. 同时严格改进两种旧证书的无限共同源

令m>=2为偶数，ell=6m+4，payload p_(3u+r)=rm+u，u0..m-1,r0..2。
构造同一ordinaryinput的两个physicalparitycomponents：
a=p后接高序tail至lengthell；
b=id_(3m)⊕(0,3,2,1)⊕p（rankinterval按directsum次序递增）。
targetevencomponent为a'=F_2a；targetoddcomponent为
b'=id_(3m)⊕(1,0,2,3)⊕F_2p。全局长度N=2ell、oldgap6/newgap4：

\[
 x_{2i}=a_i,\quad x_{2i+1}=\ell+b_i,\qquad
 z_{2i}=a'_i,\quad z_{2i+1}=\ell+b'_i,
 \quad S=\{6\},\quad g=4.
 \tag{513.9}
\]

source真持6，target持6/4；parityrankinterval分离，oldedges
步6不跨parity。canonical唯一冲突在oddcomponent中间base的
oldedge0->3（相对该base坐标）。globalresidue3chain的第一个
success就是base3>1，前导小序prefix确保它不是rootrecord事件，
而后置payload在该chain上还有大量excess未处理。

取levels(0,0,0,1)，reference仅完成这一个success，base变为
(1,0,2,3)，其余payload仍原3-sorted，所有old6orders恢复。
因此selectedk=E=1、rho0，movescertificate=2；actualcandidate
correction也等于2（base变换只改相应parityrankinterval中的四keys，
d(x,Y)=4、d(u,z)=1，referenceW/C皆减1）。

在任何feasiblelevels中，base左端reference值在其chain轨道上
不变，右端只有chain3第一个event才上升到合法值，所以必须
kappa_3>=1。cost非减且首eventcost2，故新optimum恰2。

511globalprefix要等到该baseevent才停止，前置evenpayload的
全部成功交换已发生，所以其selectedexcess>=1+H_(2,1)(p)。
512两态choices必须全选chain3，而其后置oddpayload中有Omega(m³)
excess。具体m为8倍数，分别用511.9的even-u或odd-u同chain对
计数得到每份payload至少m³/64excess，因此

\[
 \boxed{\quad
 \Omega^*=2,\qquad
 \sigma_{511}\ge2+m^3/32,\qquad
 \Theta^*_{512}\ge2+m^3/32
       \quad(m\in8\mathbb N).
 \quad}
 \tag{513.10}
\]

这不只取两个旧算法的较小值：同一infiniteinput/target族上两个
旧证书同时大，新进度证书仍常数。interactiongraph恰为两条
disjointedges(0,2),(1,3)，所以此族新minimum可由forestDP精确
求证，非只给手工feasibleupper。N392/m32，两个旧证书均45602，
显式levels证书2；当前audit的全forestoptimization到m16，m32
只重放显式witness，未把它误记为第二次globalminimum核。
payload本身actualsorting费用仍付，未声称整个排序廉价。

### 8. 接回samehistory的预算义务与复现

对任意oneactualwordhistory，每趟在同一source/target/oldset构造
该问题；exact求出时，510fixedtargetcorrection满足

\[
 \sum_t\Delta_t\le\sum_t\Omega_t^*,\qquad
 \sum_t\Omega_t^*\le
       \min\{\sum_t\sigma_{511,t},\ \sum_t\Theta^*_{512,t}\}.
 \tag{513.11}
\]

多目标kernel需要所选target达到同一baseline minimum，不免费
搜索指数target库。selectedprefixcosts的跨scale共同occupation
仍未证明小；forest/singleoldgap求解polynomial不等于其optimum
数值小。需要继续与503–505actualclocks/Abeloccupation或便宜
targetprice相接，并付全部prefix、comparisons和scans。

独立核验14528个chaincheckpoint的actualstate/费用/库存；6812个
所有levels与完整oldedgefeasibility等价，6384个ordinaryreference
重放。3008个exactprogressminimum与Cartesian穷举一致，其中
2576forest、336path/cycle、96一般图受限enumeration；3008项与
510exactkernel的区间核，5个candidate确非fiberoptimizer。
3008个511prefix包含、117936个512binarychoice包含；1664个
disconnectedcomponent同源minimum分解；70个较大singleoldgap
polynomialcases，33条actualpaidprefixhistory预算。trace/forest/
cyclic预算UNKNOWN均真触发。5个sandwichpayload参数m2..32，
其中4项严格胜过两个旧证书。全部通过。

旧冻结源与verifier未改/未重跑；allsize量词由513.1–11实际chain
轨道、edgeconstraintbijection、component/tree/cycleDP与明确
payload计数证明，不由samples外推。新库是prefix修复库，不等价
全部oldfiber或全部divisoratom可行轨道。主ALL-scheduleworst
matching与次原始uniformINPUT TOTALNlogN继续OPEN/ACTIVE，496平均
TOTAL Nlog^(3/2)N保持。新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_multilevel_chain_fiber_repair.py | 2f24b0928a0780eb33ff6b737209bd792a92b601d0d03c39f522e8599597965f |
| verify_root_multilevel_chain_fiber_repair.py | 7dcaa731004f366e2c26a9a091e271e1cbf38ea7caff8c6c03ba5bd5fee13102 |
| scratch-root-multilevel-chain-fiber-repair-audit.json | 5c71060ffd45512acfdb8dddc0f96a57e12ab1fe94023e7c099ac3e5ee9eeea1 |
