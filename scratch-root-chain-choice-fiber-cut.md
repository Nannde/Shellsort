# §512 任意链子集的联合旧序修复：精确Boolean约束与双份最小割二倍证书

2026-10-16。Root独立续511。把整趟插入事件前缀改为可选择的完整
g-chain子集，所有oldorders仍联合检查。feasibility精确化成强制
选择、cover与implication三类Boolean约束；双份最小割给polynomial
可行repair及其chain-weight最优值的二倍证书。无限late-conflict族
上新证书常数、511前缀证书立方增长。不是exactfiberoptimizer，
不是主worst/原始INPUT平均复杂度改阶。新增未Lean；一般最小割/
Booleanrounding为经典工具，不作首创声明。主次目标仍OPEN/ACTIVE。

### 1. 同一个source/target的完整链选择

设x,z是同长ordinaryrankpermutations，g>=1，oldgeneratorsS任意，
targetz真实持S及g。主应用x也持已付prefix取得的S。canonical
reference记v=L_g(x,z)，q=min(g,n)条非空g-chains。给每chain r定义
actualsource库存W_r、H_r=sum_(chaininvertedpair)(rankspan-1)，
R_r=该chain的非根strictprefix-min记录数。取alpha,beta>=0，
s=alpha+beta>0，lambda>=s，jointrepair权重

\[
 a_r=2\lambda H_r+(\lambda-s)W_r+\beta R_r\ge0,\qquad
 X^T=\text{将x中chains }r\in T\text{完全升序排序},\qquad
 Y^T_i=\begin{cases}z_i,&i\bmod g\in T,\\v_i,&i\bmod g\notin T.\end{cases}
 \tag{512.1}
\]

每条v-chain与z有同一keyset，故任意T都给普通permutation，F_gY^T=z。
source/reference对选中chains施加同一sitepermutation，未选链原样。
不同chains的这些操作互相独立，可以重排为先处理所选完整chains；
这是修复证据的概念交换次序，不改变实际Shellsort word。

### 2. 全部oldedges的精确联合Boolean模型

设bit t_r=1表示选r。对每个真实oldedge i<j=i+h,h∈S，令r=i modg、
u=j modg。targetz_i<z_j，所以状态11始终合法。若r≠u，另外三个
状态的违法恰给以下约束；每条符合条件的约束都必须加入：

\[
 \begin{array}{c|c|c}
 \text{违法状态}&\text{数值检查}&\text{必须满足的约束}\\\hline
 00&v_i>v_j&t_r\lor t_u\\
 10&z_i>v_j&t_r\Rightarrow t_u\\
 01&v_i>z_j&t_u\Rightarrow t_r
 \end{array}
 \qquad
 r=u:\ v_i>v_j\ \Longrightarrow\ t_r=1.
 \tag{512.2}
\]

否则相应状态无禁令。相同residue只有00/11实际可能，不把01/10
当独立选择。对全部oldgeneratoredges合取所得F(t)，精确等价于
Y^T∈Fix(S)；generator保住则其全部positiveclosure由transitivity
保住。不同oldorders/participants/background不分别选T。
allones总可行，故没有伪造的不可行最小值。若source真持S，则
samechainoldedge在canonical中已由relativepattern保序，通常不
产生unaryforce；算法仍允许一般source，故保留该完整分支。

implication不能删：排序一条chain可能破坏它与另一未排序chain
之间原来有序的oldedge。模型显式包含这种新冲突，不只覆盖初始
违法edges。选中chain可含任意长insertionchain，不假matching。

### 3. 每个feasiblemask的同轨道费用与未用库存

写u=F_gx,w=W_g(x),c=C_g(x),b=(n-g)+，baseline
L=alpha w+beta c+lambda d_K(u,z)。对任意满足F的T，实际remaining
fees为W_g(Y^T)=w-sum_T W_r、C_g(Y^T)=c-sum_T W_r+sum_T R_r。
共同sitepermutation给d_K(X^T,Y^T)=d_K(u,z)，再按每条选中chain
的实际invertedpairtransposition分解给d_K(x,X^T)<=sum_T(W_r+2H_r)。
因此与510精确retainedfiberoptimum K比较，严格有

\[
 0\le K-L
   \le [\alpha W_g(Y^T)+\beta C_g(Y^T)+\lambda d_K(x,Y^T)]-L
   \le\Theta(T):=\sum_{r\in T}a_r,
 \qquad
 \Theta(\text{allchains})-\Theta(T)=\sum_{r\notin T}a_r\ge0.
 \tag{512.3}
\]

这支付一个真实可行reference的价格，没把它误报为最优fiber值。
未选择chains的全部actualexcess与records留在原stock，不因一个
远处冲突被收走。扫描数仍是完整实际pass的b，不能因修复只选择
若干chains而减免。若某chainweight0，它可以无价格选择，但仍
必须满足其带来的全部jointimplications。

### 4. 精确小q优化与polynomial双份最小割

令Theta*=min_{F(T)}Theta(T)。全部mask可在2^q中精确枚举，module
超过显式maxchains时返回UNKNOWN/None；不以heuristic替代exact。
对任意q，下面network给可验证的lower/upper与feasibleT_hat：

\[
 \boxed{\qquad
 \frac{D}{2}\le\Theta^*\le\Theta(\widehat T)\le D\le2\Theta^*.
 \qquad}
 \tag{512.4}
\]

这里D是整数mincutvalue。该lower只针对chain-weightoptimum，
**不是**K-L的lower；后者可以比Theta*小得多。因此也不声称
candidate修复是exactfiberoptimum的二倍近似。

### 5. network构造、cut方向与rounding证明

每chain两copies L_r/R_r，加source s0、sink t0。cut的leftcopy
选择位a_r^L=1 iff L_r在sink侧，rightcopy选择位a_r^R=1 iff R_r
在source侧。令M=2sum_r a_r+1，所有hardarcs capacityM。
软arcs s0->L_r、R_r->t0容量都a_r，故copyselection各收一次链重。
其余arcs如下，hardedge不能割：

\[
 \begin{array}{c|c}
 \text{原约束}&\text{加入的hardarcs}\\\hline
 t_r=1&L_r\to t0,\quad s0\to R_r\\
 t_r\lor t_u&L_r\to R_u,\quad L_u\to R_r\\
 t_r\Rightarrow t_u&L_u\to L_r,\quad R_r\to R_u
 \end{array}
 \tag{512.5}
\]

allones赋值给cut容量2sumweights<M，所以minimum不割hardarc。
因此left/rightcopies各保所有implications/unaryforces；cover
分别要求a_r^L∨a_u^R与a_u^L∨a_r^R。将两copy按ORrounding：

\[
 \widehat t_r=a_r^L\lor a_r^R,\qquad
 F(\widehat t)=\text{true},\qquad
 \sum_r a_r\widehat t_r
       \le\sum_r a_r(a_r^L+a_r^R)=D.
 \tag{512.6}
\]

implication同copy传递，故任何copy选择r就同copy选择u；每个cover
至少有一个相关copy选中，故OR后全可行。对任意originalfeasibleT，
给两copy同取T得到capacity2Theta(T)的合法cut，故D<=2Theta*；
结合rounding及originalopt定义就得512.4。lower用D/2精确有理数
表示，不向上取整虚报。若两copy完全相同，还得到exact证书

\[
 a^L=a^R\quad\Longrightarrow\quad
 \Theta(\widehat T)=D/2=\Theta^*.
 \tag{512.7}
\]

不相同时不擅称exact。abstracttwo-vertex one-cover、同weight1
例可使本rounding选择两者而opt只需一者，比例恰2；这个一般
Booleanexample不宣称全部abstractgraphs都可由Shellsort来源实现。

### 6. 可复现算法复杂度与比较模型边界

构造canonical、各chainW/H/R、全部oldedges四状态检查是显式有限
计算。当前modulechainpair库存用O(n²)上界算法，oldedge检查
O(n|S|)，copygraph有

\[
 V=2q+2,\qquad E=O(q+n|S|),\qquad
 \text{Edmonds--Karp工作量}=O(VE^2).
 \tag{512.8}
\]

整数容量位长另按输入数值计；augmentedflow次数的这个界不依赖
capacity大小。由residualreachability输出cut，代码检查capacity
等于flow、hardconstraints真可行、copysoftcost等于D、rounded
reference持S且actualF_g映到z。最终candidate费用可用ordinary
insertion独立重放。当前denseoldedge构造并不声称百万N实用。

整个procedure对growingq仍是polynomialfeasibleupper，和510
fixedqexactidealDP不同。smallq可另用精确maskminimum交叉验证，
或用两copy一致时的512.7exactchainweightcertificate。不把该
proofrepair计算作为标准Shellsort新增允许的adaptive操作；它
只构造分析reference，实际gapword仍input-independent。

### 7. 无限delayed-conflict族：严格胜过511的事件前缀证书

令m>=2为偶数、ell=3m+4。定义三列payload p_(3u+r)=rm+u，
u0..m-1,r0..2。建立两个lengthell的localcomponents
a=p⊕id_4（附加高序4keys），b=id_(3m)⊕(0,3,2,1)。
a'=F_2a，b'=id_(3m)⊕(1,0,2,3)，按physicalparity交错到同一
lengthN=2ellordinaryinput与target：

\[
 x_{2i}=a_i,\quad x_{2i+1}=\ell+b_i,\qquad
 z_{2i}=a'_i,\quad z_{2i+1}=\ell+b'_i,
 \quad S=\{6\},\quad g=4.
 \tag{512.9}
\]

source持6，target持6/4；两个paritycomponents用disjointrankinterval，
oldedges步6与newchains步4都留在同parity，费用/背景保持真实。
canonicalevencomponent原样为a，oddcomponent为已序prefix加
(1,3,2,0)，唯一oldconflict在末尾base的0->3edge。要修这个
冲突，仅排序globalresidue3chain即可：该chain的base3>1是唯一
inversion，其precedinglowprefix已序，W_3=H_3=1、R_3=0。
canonical的该oldedge在00与10均违法，形成cover(1,3)及
implication1->3，所以所有feasiblechainchoices都必须选chain3。
其余payloadchains在canonical中已持old6，可保持不选。

因此moves的exactchainweightoptimum、mincutroundedcertificate
与这个singlechainreference的actualcandidatecorrection均为2。
而511按实际globalinsertion顺序，末尾conflict只有在最后base
成功事件才消失：它此前已完整处理所有payload成功交换。
故511selectedexcess等于1+H_(2,1)(p)。对m为8倍数，511.9的同一
payload计数给H_(2,1)(p)>=m³/64，严格有

\[
 \boxed{\quad
 \Theta^*=\Theta(\widehat T)=2,\qquad
 \text{511 stopped-prefix证书}
       =2[1+H_{2,1}(p)]\ge2+m^3/32.
 \quad}
 \tag{512.10}
\]

所以这不是只比510的全passcoarse界改进：它能消除511中由实际
事件次序导致的无关前缀费用。N776/m128时，511证书3,088,514，
新chainchoice证书2。payload本身actualsortingmoves仍可能二次大，
没有被免单；下降的是jointcompatibility的附加修复预算。

### 8. 单个pass联合优化与全词尚未闭合的预算

同一actualhistory每趟可构造真实target与jointBooleaninstance，
取512mincut给出的feasiblechainmask。若Delta_t为固定target
correction（多目标kernel需target达到同一baseline min），则

\[
 \sum_t\Delta_t
    \le\sum_t\Theta_t(\widehat T_t)
    \le2\sum_t\Theta_t^*,\qquad
 \sum_t\Theta_t(\widehat T_t)\le\sum_t\sum_r a_{t,r}.
 \tag{512.11}
\]

这把全部oldconstraints收敛到共享chainoccupation选择，不乘oldgap
数。还没有证明这些最优chainweights跨scales的累计值小；也未
证明rank/residueenergy自动给这样的bound。可与511prefixrepair
分别产生feasiblereferences后取较小actualcandidateprice，得到
两种真实构造的共同upper，不能把各自不同source的terms混加。
509targetpostpartitionprice、prefixacquisition、actualcomparison/
scans和input-independentword选择仍须全部支付。

### 9. 复现、边界与目标状态

148602项所有chainmask与完整oldedgefeasibility等价，147660个
feasiblemask的actual费用上界；3761个exactchainoptimum/mincut
证书，2360个双份minimum对独立全部copyassignments穷举一致，
529个copyagreementexactcertificate。2860个与510exactfiber
minimum的区间核，16个candidate确非fiberoptimizer，未误报。
32条同一actualinput随oldconstraints增长的jointchain修复账。
7个delayed-conflict参数、zerochainweights、unary/cover/implication
全部分支、exactenumerationUNKNOWN及一般Booleanroundingfactor2
均核过。所有检查通过；无限量词由512.1–11构造/Booleanbijection/
mincut与明确payload计数证明，而非sampleextrapolation。

§511/旧冻结源与verifier未改/未重跑。本节扩张的是可付费repair
选择，不是证明最优Shellsort复杂度。所有合法schedules主目标、
全部divisoratoms与rank×residue多层occupation仍保留；496平均
TOTAL Nlog^(3/2)N不变，次原始uniformINPUT NlogN仍OPEN，goal ACTIVE。
新增未Lean。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_chain_choice_fiber_cut.py | 00cc704a8156e1b709f79524bb568db970f52a04e776ca82d2d167b8e7f97889 |
| verify_root_chain_choice_fiber_cut.py | 4a4b3823082e26144011d43f59dccc8780cab0983f08191374486034280e2ed4 |
| scratch-root-chain-choice-fiber-cut-audit.json | 3d2758aa241ff996d426cee92c511f1e76eb97fe8d891bac6a410dbba240ae42 |
