# 固定物理前缀的完整影子输运：进口只增，实际可付的是有符号秩差分

2026-10-11。Root 独立续推 §323 protected-tail stars。
本文精确追踪先把物理前缀设成low与先执行binarygapword之间的差，保整个历史，
不给每趟重置shadow。它有一个有限、只增的birthledger，但shadow自己的synthetic
移动不由真实moves控制。真正由实际boundaryswaps支付的是跨秩threshold的有符号
端点差分，这给后续Abel配对一个安全接口。未Lean验证，无首创声明；
prefixmajorization与summationbyparts为标准事实，不把它们当最终complexity证明。

## 1. 单趟前缀forcing的精确交换差

位置[0,N)，P=[0,h)，0<=h<=N，lowmaskB。Completebinaryqsort记T_q。
对每条q-chain r，令c_r为B的low总量、ell_r为P的chainpositions数量、b_r为B∩P数量。
链内P确为最左ell_r个slots。所以

    T_q(B∪P) 的lowcount =c_r+ell_r-b_r，
    T_q(B)∪P 的lowcount =max(c_r,ell_r)。

后一mask是q-sorted的prefix并且包含P，精确birthset为

    K_q(B,P)=T_q(B∪P)\(T_q(B)∪P)
      ={r+qj:max(c_r,ell_r)<=j<c_r+ell_r-b_r}.         (PS1)

其cardinality为

    k_q(B,P)=sum_r[min(c_r,ell_r)-b_r]
             =|T_q(B)∩P|-|B∩P|>=0.                  (PS2)

这是B真正binary排序在该物理边界的lowimports数量；每个low只从右向左换，不能从
前缀净输出。PS2不是二进制成功swaps总数，一次跨cutlowarrival计1，与同链中其他
内部swaps无关。

## 2. 整个word上的两条共源轨道与影子只增谱系

取一个fixedfinitewordQ、原始B0，定义baseB_j=T_qj B_(j-1)，protectedH0=B0∪P、
H_j=T_qj H_(j-1)，并令D_j=B_j∪P。两条轨道都从这同一B0初始化，P始终固定。
由sortedforcing含P及T_q单调，全部j有

    D_j⊆H_j，E_j=H_j\D_j⊆[h,N)。

H_j 的lowcard恒为|B0|+h-|B0∩P|，B_jcard恒为|B0|，所以

    |E_j|=|B_j∩P|-|B0∩P|
          =sum_(a=1)^j k_(q_a)(B_(a-1),P)<=h-|B0∩P|. (PS3)

每条base q-chain在thresholdbinarysort中增加前缀low数，所以这个stock随j只增，
不是genericunsignedvariation。它覆盖arbitraryorder/repeats/超长gap/不含最后1。

它还有明确无死亡labeltransport：旧E在每chain中的physicalsites按递增排序，
若D旧有d_r个low，这些extra tokens依次送到r+q(d_r+j)，即

    transportedE=T_q(H_old)\T_q(D_old)。

PS1的K=T_q(D_old)\D_new 与transportedE不交，两者并起来exactE_new。
给每个birthsite新label、旧label按上述chainorder携带，得到unique永存lineage。
其位置可以左右移动，也可与其他labels改变relativeposition，但labelcount只有PS2births。
这里labels是两binarythreshold轨道之差的proofdevice，不能未经证明当原numerical
input上真实ranktokens或physicalepisodes。

若Q最后完全排序，令m=|B0|，则B_final=[0,m)、H_final=[0,m+h-|B0∩P|)，
|E_final|=min(m,h)-|B0∩P|。这是finite source和forcing轨道的exact终端值。

## 3. 一次真实移动足以造成二次阈值syntheticoccupation

取q>=2、N=q+1、普通distinctpermutation

    x=(q,1,2,...,q-1,0)，fixedwordQ=(q,1)。

第一趟只有(0,q)一对交换，输出identity；最后gap1全部inert，actualwholeW=1，
actualwholeC=q+1。固定P={0}，对每个rankthresholdt=1,...,q，baseB0(t)是
keys<t的位置。Firstqpass后baseB1(t)=[0,t)，而protectedH1(t)=[0,t)∪{q}。
所以一个shadow在q，PS3stock恰1。Subsequentgap1的base已globallysorted，zero moves，
protectedshadow却从q到t，syntheticbinaryswap费用恰q-t。因此

    max_t syntheticW1(H1(t))=q-1，
    sum_(t=1)^q syntheticW1(H1(t))=q(q-1)/2，
    sum_t shadowbirths=q，actualWwhole=1。             (PS4)

同一个originalpermutation、同一个Q，全部thresholds确来自它的nestedranksets，
不是每个t挑不同worstsource。它排除由smallshadowstock<=h推出synthetictransport
或按thresholdoccupation可由actualmoves同阶支付。PS4也不能直接称comparison
下界；actualC本来linear，并且该Q的uniformallinputworst另有费用。

影子的birth无死亡与syntheticmovement大并不矛盾：stockcard不保其位置距离/费用。
PS4一个shadow、一个noopactualpass已足够，不需复杂manypassregeneration。

## 4. 聚合进口量是rank-span flux，不能等同actualmoves

对ordinarydistinctx的某actualq-pass y=F_qx，任意物理前缀P，令

    f_t=|{i<h:y_i<t}|-|{i<h:x_i<t}|，t=0,...,N。

Threshold交换律与PS2给f_t>=0，f0=fN0。对每actualconceptualq-chain swap，
keysA>B在a<b且a<h<=b时，binarythreshold t进口当且仅当B<t<=A。因此

    f_t=sum_(actualcrosscutswaps) 1{B<t<=A}，
    sum_(t=0)^N f_t=sum_(i<h)x_i-sum_(i<h)y_i
                   =sum_(actualcrosscutswaps)(A-B)。   (PS5)

这些相同identities沿全部Q telescope成立，f_t为initial到current的prefixcount改变量，
每stage的f_t>=0且逐stage累加。Rightside实际rankspan weightedcrossing，而非unitmoves。
若再对allphysicalcuts累计，一次swapa->b多乘b-a，得到Σq(A-B)，更不能当W。
PS4上h1时f_t=1（1<=t<=q），Σf=q却actualW1，精确展示spanovercount。

## 5. Positive actualpaid接口：有符号相邻rank差分与Abel配对

设d_t=f_(t+1)-f_t，t=0,...,N-1。它精确等于prefix拥有numericrankt的indicator差：

    d_t=1{pos_y(t)<h}-1{pos_x(t)<h}。

由PS5对rankinterval的端点差分，每个真正crosscut swap给rankB正端点、rankA负端点；
抵消后exactd_t。于是单pass或整个actualhistory均有

    sum_t|d_t|=|rankset_x(P) Δ rankset_y(P)|
              <=min(2 W_cross(Q,x,h),2min(h,N-h))。    (PS6)

W_cross是这同一input轨道实际跨physicalcut的successfulswaps数量，显式<=Wwhole。
它不记录internal swaps，也不默认给全部rank/physicalrectangle共同packing。
PS6给真实unit-payment的rankendpoint量，避免PS5 rankspan乘数；相邻threshold
差分必须有符号，不能对每threshold进口先positive累加再作差。

对任意实ranktestvaluesphi0,...,phi_(N-1)，summationbyparts exact为

    sum_(t=0)^(N-1) phi_t d_t
      =sum_(t=1)^(N-1)(phi_(t-1)-phi_t) f_t。

令osc(phi)=maxphi-minphi，利用sumd0与PS6，有

    |sum phi_t d_t| <=[osc(phi)/2] sum|d_t|
                     <=osc(phi) W_cross。             (PS7)

这给boundedoscillation testfunction与真实crossing交通的positive配对预算。
但在§323中star sign/weights依protectedtail低集合与多个thresholds，并非已证明
等于固定phi的这种配对；必须实际建立桥梁再使用PS7。允许每stepphi适应已知
history时可逐stepPS7累加，但要为osc控制以及跨cuts重用另外支付，不能跳到
全局Carlesonbound。Fullhistory固定phi可直接用terminald，忽略内部回访；这种
cancellation合法但未声称它控制所有实际moves。

## 6. 独立验证与最终剩余

verify_root_protected_prefix_shadow_transport.py 四个独立实现：finite setchaincounts，
ordinarybinaryinsertion，shadowlabeltransport，distinctordinaryrankinsertion/crosscutswaps。
34124全部smallhistory/forcingprefixcases、400larger乱序history通过PS1–PS3。
1008actualnumericalhistories/16200rankmass-threshold-swapflux核PS5，22680actualpaid
rankderivative核PS6，16200signedAbel配对核PS7，8个一次actualswap family核PS4通过。
无限proof来自finitechainprefixcounts/inclusion与actualswapendpointidentity，不靠finite外推。

Protectedprefixshadow有稳定birthledger，但其synthetictransport失真；actualpaid的
正确接口是rankendpointsignedderivative。下一步需要把323activatedtailstars写成
有控制oscillation及reuse的actualendpointtests，或证明不能这样压缩时明确缺少的
multirankactivation。仍无candidatefixedwordsmallR/Psi、matchingupper或新universal
matchinglower，最终目标active。
