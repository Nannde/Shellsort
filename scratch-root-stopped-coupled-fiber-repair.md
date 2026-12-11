# §511 在真实插入事件中停止的共同前像修复：只付选择过的excess/records，退还无关背景库存

2026-10-16。Root独立续510。新增constructivepolynomial修复算法：
source与canonicalreference沿同一ordinaryg-insertion成功交换同步，
reference第一次满足全部oldorders时停止。共同constraintcorrection
只由此前实际耗散的excess和records付款，不必收取整趟初始库存。
同一actualclock的未用reserve明确退回；无限族上新修正证书常数，
510旧证书可立方增长且canonical确实不可行。未Lean；这是feasible
upper而非exactconstrainedoptimum。主、次最终matching目标仍OPEN。

### 1. 一个source、一条真实pass、一条共同reference轨道

x为普通rankpermutation，g>=1，S为全部旧gapgenerators，targetz
同时持S与g。主应用x来自已付prefix、持S。令u=F_gx、w=W_g(x)、
c=C_g(x)、b=(n-g)+、H=H_(g,1)(x)、R=w+b-c。alpha/beta>=0，
其和s>0，距离价lambda>=s；baseline与510同
L=alpha w+beta c+lambda d_K(u,z)。本节固定target，finitepricep(z)
可同加，不改变correction。所有target库优化另需真实实现/证明。

初始Y_0=L_g(x,z)为509canonicalpreimage，X_0=x。按实际standard
g-insertion的成功移动顺序，用full-permutation的conceptualadjacent
g-swaps表达每次shift；两数组同步swap同样sites。它们在每条chain
上的initialrelativepattern相同，故所有比较方向和成功事件相同。
记第k次成功事件之后为X_k,Y_k，事件e交换sourcekeysA_e>B_e。

定义selectedexcess与recordcount

\[
 E_k=\sum_{e\le k}(A_e-B_e-1),\qquad
 \rho_k=\#\{e\le k:\text{该成功交换到达真实g-chainroot}\}.
 \tag{511.1}
\]

这些是同一actualcompletepass内的真实成功移动，不把别的stage/
别的输入的最大值加进来。conceptualfullpermutation只是表达
standardshift的常规方式；X_k不是一次新的completepasscheckpoint，
其上旧orders可以临时失效，不能调用completepass保序去忽略背景。

### 2. 整条耦合的精确剩余费用与不变距离

每次adjacentg-invertedexchange恰删一个originalchaininversion，
其weightedspan为A_e-B_e，故H1恰删A_e-B_e-1。两数组chainpattern
仍相同，因此actualremainingcompletepasses的费用严格满足

\[
 \begin{split}
 F_gX_k&=u,\quad F_gY_k=z,\quad
 d_K(X_k,Y_k)=d_K(u,z),\\
 W_g(X_k)&=W_g(Y_k)=w-k,\quad
 C_g(X_k)=C_g(Y_k)=c-k+\rho_k,\\
 H_{g,1}(X_k)&=H-E_k,\quad
 R_g(X_k)=R-\rho_k.
 \end{split}
 \tag{511.2}
\]

距离不变来自两边同一个sitepermutation与509初始等距。
comparison式需保真实records：adjacentinvertedexchange使chainInv
减1；strictprefix-record数只有在较大左key原来是prefixmin时才
减1，否则不变。standardinsertion当前newkey左边的已处理prefix
升序，故该较大key是prefixmin iff当前交换到chainroot。用
C=W+n-R_chain便得c-k+rho。到pass末k=w，E_w=H、rho_w=R。

### 3. 第一次共同可行时停止，只付已耗散库存

令k*=min{k:Y_k∈Fix(S)}；若canonical本已可行则k*=0。因为Y_w=z
持S，这个时刻一定存在。停止所得Y_*是一个ordinaryreference，
它真实持全部旧orders且F_gY_*=z。定义candidateprice

\[
 U_*:=\alpha W_g(Y_*)+\beta C_g(Y_*)
                     +\lambda d_K(x,Y_*).
 \tag{511.3}
\]

若K_{S,g}(x;{z},0)是510精确old-compatibleminimum，则

\[
 \boxed{\quad
 0\le K_{S,g}-L\le U_*-L
   \le\sigma_*:=2\lambda E_{k^*}
                     +(\lambda-\alpha-\beta)k^*+\beta\rho_{k^*}.
 \quad}
 \tag{511.4}
\]

lower由509unconstrainedtransport；K<=U_*因显式feasiblewitness。
upper：511.2给referencefees=J_g(x)-s k+beta rho。三角不等式与
ranktransposition长度给
d(x,Y_k)<=d(x,X_k)+d(X_k,Y_k)
<=sum_(e<=k)(2(A_e-B_e)-1)+d(u,z)
=k+2E_k+d(u,z)。代入即得511.4。目标p价格若存在则两边同加；
一般finiteA使用达到baseline min的真实target z再作该构造，不能
为不同terms选择不相容的targets。

sigma_k沿successfulevents非减，所以第一个feasibleprefix给这些
prefix证书中最小的upper；这**不**说明它最小化所有fiber前像，
也不说明candidateprice本身沿k单调。算法明确标PROVED_UPPER，
不会把可行reference误报为510exactDP的optimizer。

### 4. 510粗库存的未用部分精确退款

511.4保留同一actualsourceclock在停止时的reserve，精确有

\[
 \begin{split}
 &[2\lambda H+(\lambda-s)w+\beta R]-\sigma_*\\
 &\qquad=2\lambda H_{g,1}(X_{k^*})
       +(\lambda-s)W_g(X_{k^*})+\beta R_g(X_{k^*})\ge0.
 \end{split}
 \tag{511.5}
\]

因此不是把另一input上的“更便宜库存”换入，而是同一次pass、
同一initialclock的耗散与剩余量。所有oldorders联合判断，付款
不乘其数量；inactivebackground的excess不用因其他局部冲突
而全数收取。lambda=s时：moves只收2E_*、comparison收2E_*+rho_*、
W+C/2d收4E_*+rho_*。scan数仍按实际完整pass b独立计入。

### 5. 明确构造与复杂度，不枚举exponentialoldideals

初始建立oldedges(i,i+s)及每个site的incidentedges，记录canonical
Y_0上违反的全部oldedges。source/reference同步进行ordinary
g-insertion，每次成功swap只更新两个端点的incidentedges；集合
第一次为空就输出Y_*。所有oldgenerators共同出现；其closure由
transitivity自动满足，未丢非participantbackground。

同一algorithm用source实际A/B记录E，用leftsite<g判断rootreach
记录rho，511.2重放可独立检查。输出完整feasiblereference、actual
remainingfees、candidateprice、selectedupper、510coarseupper与
unusedrefund。求canonicallift、sourcewholepassfees、末尾distance
均可O(nlogn)；incidentpreprocessO(n|S|)，每success更新O(|S|)。
故普通算术复杂度与显式trace空间分别为

\[
 O(n\log(n+1)+n|S|+(|S|+1)w),\qquad
 O(n|S|+n+k^*).
 \tag{511.6}
\]

这是所有q下的polynomialfeasibleupper，不是510fixedqexactsolver
的替代minimum。worklimit针对处理的insertioncomparisons，未修复
完超限返回UNKNOWN,candidate/referenceNone；无伪造可行witness。
target若不持所有S/g则拒绝。g>=n canonical=z本已可行，k*=0。

### 6. 非平凡无限改善：canonical冲突真实存在，背景H1立方大却不必付

取任意m>=1。令payload a长度3m、3-sorted，
a_(3u+r)=rm+u，u0..m-1、r0..2，且v=F_2a。取同一个ordinary
source与target（加4是disjointrankintervaldirectsum）

\[
 x=(0,3,2,1)\oplus a,\qquad
 z=(1,0,2,3)\oplus v,\qquad S=\{3\},\quad g=2.
 \tag{511.7}
\]

x持3，z持3/2，crossblockoldedges因rankinterval有序真实成立。
canonicallift正好为(1,3,2,0)⊕a：baseblock长度4是g倍数，且各
gchain的basekeys都小于payloadkeys，509按sourcechainrank匹配
不会把这两个rankinterval混用。canonical只有oldedge0->3违反，
payload本已oldsorted。

source标准2-insertion第一次成功事件就在sites1/3：3>1。同步
reference变成(1,0,2,3)⊕a，立即持全部old3。于是k*=E_*=rho_*=1，
在同一actualsourcepass上得到

\[
 U_*-L=\sigma_*=3\lambda-\alpha,
 \qquad\sigma_{\rm moves}=2,\quad
 \sigma_{\rm C}=3,\quad\sigma_{W+C,2d}=5
                 \quad\text{对所有 }m.
 \tag{511.8}
\]

等号也可直接核：reference比source少1个g-chaininversion、actual
C相同，d(x,Y_*)=4、d(F_gx,z)=1。它不是把canonical本就可行的
零修复例子夸大成改善。

若m为8倍数，在payload中选r2 highkey的even u∈[0,m/4)及r0
lowkey的even v∈[3m/4,m)。每组m/8个，physicalhigh在low之前、
二者同parity即同g2-chain，numericrankspan-1至少m。因此

\[
 H_{2,1}(x)=1+H_{2,1}(a)\ge1+m^3/64,\qquad
 \text{510粗moves修正界}\ge2+m^3/32,
 \qquad\text{511新构造修正界}=2.
 \tag{511.9}
\]

这是对同一infiniteactualsource/target族的repaircertificate的
无界改善：背景库存真实存在，但无需为base冲突买下它。payload
本身actualg-passmoves可能二次大，仍全部实付；**没有**把修复费
常数偷换成整个inputsorting廉价，也没有声称全排序复杂度改阶。

### 7. 实际跨pass预算接口与核验

对同一个actualhistory，每趟选择一个真实target并运行pairedrepair；
Delta_t先指该固定target的受约束价格差。若采用多目标510kernel，
所选target必须达到同一时刻的baseline minimum。可将510的粗joint
修正和替换为

\[
 \sum_t\Delta_t\le\sum_t\sigma_{*,t}
    \le\sum_t[2\lambda H_{g_t,1}(x_t)
          +(\lambda-s)W_{g_t}(x_t)+\beta R_{g_t}(x_t)].
 \tag{511.10}
\]

右边与中间都保持sameinput，且middle只收每趟实际被选择的事件
prefix。还没有证明这些selectedevents跨lags/scales的Carleson
occupation小，这仍是主方向下一缺口；单pass库存退款不自动是
wholeword小界。prices/time上调、prefixacquisition与scans仍须
真实付款，reference选择不改变input-independentschedule量词。

新verifier独立重放1529个stoppedcheckpoints的exactW/C、distance、
H1loss及recorddrop；28420个exact510kernel处于baseline和candidate
之间，其中133个candidate确非optimizer。28570个feasiblereferences
重放，27384个zero-movestops、4948个严格unusedrefund、1186个
真实canonicalconflicts。65条ONEactualinput、真实oldconstraintsgrowth
history及其累积界；36个weightedpayloadcertificates、n7..772。
worklimitUNKNOWN/invalidtarget拒绝都实际触发，全部通过。
无限量词来自511.1–10的同步pattern/record/triangle/incident构造
与明确payload计数，非有限sample外推。旧冻结源/旧verifier未改。

主ALL-schedulematching与次uniform ORIGINAL INPUT TOTAL NlogN
仍OPEN/ACTIVE；496平均TOTAL Nlog^(3/2)N保持；新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_stopped_coupled_fiber_repair.py | 4f68c28b77470f3aebede5bd7ba9d246551c24317f56301ee7ca98dd01351923 |
| verify_root_stopped_coupled_fiber_repair.py | 083acd52c42e6b1acc522031cd91769094af21b2a2484aaf70c85533f8c14739 |
| scratch-root-stopped-coupled-fiber-repair-audit.json | be0c5b8b8103607137574fa3930eaabc0392768db5d963716ce094f77e3a711d |
