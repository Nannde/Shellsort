# §510 全部retained orders共同相容的前像修正：sharp excess/record付款与exact ideal DP

2026-10-16。Root独立续509，处理其canonicallift不保旧orders的
明确缺口。新增给全部旧约束一起施加后的nonnegative修正量一个
统一、sharp、同actualpass的付款界；不按olddivisor分别收费。
另给保全部背景的exact colored-ideal算法，固定最小旧gap时state数
polynomial。unitrankspan时moves修正严格为0；comparisons保真实
records。未Lean，复用经典positionposet/linear-extensionDP，不作
一般方法首创声明。主ALL-schedule matching与次平均TOTAL目标仍OPEN。

### 1. 旧image里的共同前像价格

令S为有限positivegapgenerators，Fix(S)为同时持其orders的全部
ordinarypermutations；其positive additiveclosure由01/03自动
包含。不要求gcd1、cofinite或divisorcomparable。x为同一actual
entry；应用时它来自已付prefix且x∈Fix(S)。固定g>=1，非空
A⊆Fix(S)∩Fix(g)，每z∈A有finitepricep(z)。令
J_g=alpha W_g+beta C_g，alpha,beta>=0、alpha+beta>0，距离价格
lambda>=alpha+beta。定义真正满足全部旧约束的kernel

\[
 K_{S,g}(x;A,p)=
  \min_{\substack{y\in\operatorname{Fix}(S)\\F_gy\in A}}
   [J_g(y)+p(F_gy)+\lambda d_K(x,y)].
 \tag{510.1}
\]

目标本身z是可行source，故finite且可达。reference必须同时满足
所有oldgenerators，不能为不同divisor/threshold挑不同前像。
509的unconstrainedexacttransport给基准与非负共同修正

\[
 L_g(x;A,p)=J_g(x)+\min_{z\in A}[p(z)+\lambda d_K(F_gx,z)],
 \qquad \Delta_{S,g}=K_{S,g}-L_g\ge0.
 \tag{510.2}
\]

delta是可行old-image前像的价格缺口，不是actualsortingcost lower。
下面界甚至不需要x旧有序，但主应用保留其真实prefix条件。

### 2. 同一个actualpass的rank-excess与records足以支付

写u=F_gx，w=W_g(x)、c=C_g(x)、b=(n-g)+。沿用503–504
S_g=sum_(g-chain invertedpair)(rankspan)、H_(g,1)=S_g-w。记
R_g=w+b-c>=0，为所有chain的非根strictprefix-min记录总数。
这两项来自同一个实际entry和同一个completepass，不能重置输入。

概念上把completeg-sort写成各chain内adjacent inverted exchanges。
交换两个numericranks A>B的rank-Cayley距离是2(A-B)-1：按numeric
label生成的transposition有该长度，与physical端点间距无关。
每个originalchaininvertedpair恰交换一次，三角不等式给

\[
 d_K(x,F_gx)\le\sum_{\text{actualchaininversions}}(2\,rankspan-1)
          =w+2H_{g,1}(x).
 \tag{510.3}
\]

取达到510.2基准min的z。直接使用可行前像y=z：它持全部S，
W_g(z)=0、C_g(z)=b。将其候选价格减去L，p精确消掉，再用
d(x,z)-d(u,z)<=d(x,u)及510.3，得到

\[
 \boxed{\quad
 0\le\Delta_{S,g}
   \le 2\lambda H_{g,1}(x)
       +(\lambda-\alpha-\beta)w+\beta R_g(x).
 \quad}
 \tag{510.4}
\]

因此lambda=alpha+beta的常用价格下：moves的修正<=2H1，
comparisons的修正<=2H1+R，W+C与2d的修正<=4H1+R。
**界不乘以旧orders数量**；它已经对全部S联合最优化，所有
divisor/rank约束共用同一笔excess/record付款。

### 3. 两个无修正的正向gate，以及历史付款边界

对moves(alpha1,beta0,lambda1)，H1=0立即给Delta=0：所有实际
invertedpairs都跨相邻numericranks时，任意旧S都不会引入前像
价格缺口，不要求509的canonicalreference本身可行。最优可行
reference可以换成别的y，故“canonical失败”不等于“无最优lift”。

另若每个retainedgenerator都是g倍数，且x持S，则509canonical
lift保持每条g-chain的全relativepattern，从而逐个保每条旧order。
它是可行source，509等式直接保留，对任何允许的weights都有Delta0。

在同一个actualhistory x_t、oldS_t和g_t上，对moves联合修正有

\[
 \sum_t\Delta_{S_t,g_t}(x_t;A_t,p_t)
       \le2\sum_t H_{g_t,1}(x_t).
 \tag{510.5}
\]

右边正是504所识别的activatedrank-excess退款总量；此处仅证明
共同付款接口，**未证明它是小阶**。它不是一个initialmonotone
clock可自动支付的quantity，也不能抛掉504 gross-minus-refund
恒等式的符号后声称净省了这些钱。后续仍需Abel–Carleson/实际
occupation控制。每段prefix的W/C/scans也照真实历史单独付款。

### 4. 精确前像DP：目标rankcolors与旧positionideals同时保留

现在固定一个目标z∈Fix(S)∩Fix(g)，pricep先置0。所有可行y的
键集合在每条g-chain中被z唯一指定。按numericrank t=0,...,n-1
揭示y的放置site，已放置sites集合I必须是oldpositionposet的
orderideal。poset含每个generator edge i->i+s，取其传递闭包
等价，但算法只需检查直接predecessors，完整背景不删除。

令pos_z(t)为targetrankt的位置；下一个site i必须满足
 i modg=pos_z(t) modg，i未用，所有i-s>=0的oldpredecessors已在I。
这保证同一组rankkeys落到同一g-chain，故最终F_gy=z；每个可行
ordinaryy也唯一给出这样一条路径，构成真正bijection。

记U为除i之外仍未放的sites。新key t是所有U上keys的较小者。
其本趟moves、comparisons与原始x-relative距离增量分别为

\[
 w(i,I)=\#\{j\in U:j<i,\ j\equiv i\pmod g\},\qquad
 c(i,I)=w(i,I)+1_{\{\exists j\in I:j<i,\ j\equiv i\pmod g\}},
 \qquad d(i,I)=\#\{j\in U:x_j<x_i\}.
 \tag{510.6}
\]

w逐个支付y中较小endpoint的chaininversions。c的第二项是该key
不是initialchainprefix-min的指标，故sum c=W+n-R_chain恰为
actualcomparisoncounts，包含roots。d每对relative-order分歧
恰在较小referencekey被放置时计一次，不独立求各rank的极值。

对合法nextsites最小化stepcost加tail，得exactrecurrence

\[
 V(I)=\min_{i\ \text{合法}}
   [\alpha w(i,I)+\beta c(i,I)+\lambda d(i,I)+V(I\cup\{i\})],
 \quad V(\text{all sites})=0,\qquad
 V(\varnothing)=K_{S,g}(x;\{z\},0).
 \tag{510.7}
\]

死状态无可行continuation时为infinity，不被错误当作0。保存next
site恢复一个普通、同时持全部S且真正映到z的reference；可用
独立literalinsertion重放其W/C和distance。整个优化是同一x、
同一z，不重新选择actualbackground。任意finiteA可分别计算目标
并加p取min，但未给指数目标库免费的高效oracle。

### 5. 固定旧gap的state界与资源语义

取q为最小nonvacuousretainedgenerator；S为空或全vacuous时取q=n。
任何oldideal在每条q-chain上都是initialsegment，因此用其q个
counts唯一确定。若ell_r为实际q-chainlengths，state上界与branch
上界分别为

\[
 M\le\prod_{r<q}(\ell_r+1)
       \le(\lceil n/q\rceil+1)^q,\qquad
 \#\text{nextsites perstate}\le q.
 \tag{510.8}
\]

额外oldgenerators、固定targetcolor只会删除states/transitions。
bitset预处理lowerxrankmasks、各siteg-predecessormasks与oldposet
predecessors，510.6由有限bitqueries计算；状态转移O(qM)次，
需另计n-bit整数运算成本。固定q时这是polynomialexactsolver，
growingq没有统一polynomialclaim。statebudget或recursionbudget
超限返回UNKNOWN,value/refNone；target不持所有S/g时直接拒绝，
不输出一个不可行的cheapwitness。返回值核baseline<=V<=baseline+
510.4的actualbound，并附全部费用/状态上界证据。

### 6. 同时sharp的excess与record项：物理交错的无限共同源

先取n4、oldS={3}、g2，x=(0,3,2,1)、z=(1,0,2,3)。x,z都持3，
z也持2。x本趟w1/c2/b2/H1=1/R1，u=id，d(u,z)=1。
z的四个2-chain前像中，只有z和(2,0,1,3)持old3；它们与x的
距离分别4、5，moves分别0、1，comparisons均2。因此任意allowed
weights的最优可行前像就是z，精确给

\[
 K_{\{3\},2}=2\beta+4\lambda,\quad
 L_2=\alpha+2\beta+\lambda,\quad
 \Delta=3\lambda-\alpha
        =2\lambda H1+(\lambda-\alpha-\beta)w+\beta R.
 \tag{510.9}
\]

不是只靠无约束reference不可行就推测有gap，而是枚举全部feasible
fiber得到exact。movesDelta2、comparisonDelta3、W+C/2d的Delta5
分别同时达到510.4，所以系数不能普遍缩小。

将这个四site模式放到任意q个physicalresidueclass modq，length4q：
site kq+r放4r+x_k或4r+z_k，oldgap3q、newgap2q。每个fiberkey
只能留在同一个modqclass内；各classrankinterval disjoint，故所有
crossclassrelativeorders都一致，distance和W/C真正可加。全部
q个组件在同一个ordinaryx/z上共同取等，因此

\[
 H_{2q,1}(x)=R_{2q}(x)=q,\qquad
 \Delta=q(3\lambda-\alpha),\qquad
 \Delta_{\rm moves}=2q,\quad
 \Delta_{\rm comparisons}=3q,\quad
 \Delta_{W+C,2d}=5q.
 \tag{510.10}
\]

这是所有q的真正相容infinitefamily，不独立拼各threshold最坏输入。
retainedfiberDP只访问5q+1个states，实际feasiblewitness可重放。
它既证明统一付款界sharp，也给带oldorders的明确可执行最优前像。

### 7. 单位rankspan不免除comparisonrecords，以及验证

另取x=(0,2,3,1)、同一z=(1,0,2,3)、old3/new2。H1=0，moves
Delta0，但comparisonsDelta1=R。故第3节的无修正gate明确只针对
moves；keycomparison与scans付款不能随之删除。这不是主方向
反向结论，510的正向内容是全部oldconstraints的sharp共同付款
和exact可行前像算法。

新verifier：33136项对所有oldposetfeasiblefiber的精确minimum，
其中24852项含C；33136个literalreference重放与idealstate界，
1071项positivecorrection、7121项zeroexcessmoves exactgate。
11476项emptyconstraints exacttransport、15720项divisibleoldorders
exacttransport；93项带signedtargetprice的联合多目标minimum、40条
同一输入随oldconstraints真实增长的historycorrection账；15个较大
固定q polynomialcases、30个真实已付oldprefixentries；620个
record-only修正。7个物理交错infinitefamily
参数（n4..128）全部sharp，UNKNOWN与不合target拒绝均真触发。
所有核验通过；allsize由510.1–10的metric/显式候选/idealbijection
证明，非finiteextrapolation。旧冻结文件和verifiers未改/未重跑。

完整goal仍要求某个input-independentfixedword在ALLactualinputs
或原始uniformINPUT law下，对这些joint修正与actualposttarget
价格给出匹配阶。右侧activatedH1/R总量未获小budget，不能把
sharp单pass付款式当全排序upper。所有divisorconstraints虽在本
pass一起处理，跨rank/residue/scaleoccupation仍缺量化；496平均
TOTAL Nlog^(3/2)N保持。主次ACTIVE，新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_retained_fiber_excess_transport.py | 3c38a71fa848068e9e163050512770747ae3638cc29c10523796aaad6b5cd8f2 |
| verify_root_retained_fiber_excess_transport.py | 4ba6b95fdae15c84f4a89474d213e4e43e4d80bdbed452d7925e30b70e87e57d |
| scratch-root-retained-fiber-excess-transport-audit.json | cb618fc59bc8a2b73f7e56479aecd8b7fcb0e8b610f5ad2bf67b05790124918a |
