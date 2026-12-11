# 链内前缀的实际秩准入时钟：一次访问区间与端点抵消的具体缺项

2026-10-11。Root 独立接 §324–325，检查能否把联合端点能量拆到每个physicalcut
分别摊还。得到一个明确失败族，以及actualinsertion过程中缺失项的exactclock。
此处没有新的nearlinearupper：经典chainInv/Footrule界仍复用旧结果。新增用途是定位
单cut预算必须记录的temporaryrankvisits，并明确它们在completepass内的不可重入结构。
未Lean验证，无首创声明；最小若干秩的在线orderstatistic为标准事实。

## 1. 真实完整q-chain上的token方向与一次访问区间

固定一趟standardinsertion q-pass的一条chain，局部长度n，values互异，令初始
relativepermutation为r_0,...,r_(n-1)，finalrelativeorder0,...,n-1。
某token初始chainindexi、finalrankr_i；令

    p_i=#{j<i:r_j<r_i}，A_i=i-p_i，B_i=r_i-p_i。

它在自己的插入step左移A_i次，随后只被后插入的更小keys向右推，累计B_i次。
在它的插入之前，indexi之后还未被处理，故初始token不被较早插入扰动。
因而在整趟中它的position先left、再right，最左位置p_i；不会再第二次向左插入。
所有conceptualq-adjacent交换保这个tokenidentity，不能把implementation中的复制值
当额外token。对任意chainprefixlengthell，它的membership轨迹至多一个连续访问区间：

* initialleft token可以留到final或仅退出一次；
* initialright token可以从不进入、进入后留到final、或进入后再退出；
* 不存在left->right->left的重入。

这是一趟之内的exactconstraint，不能默认下趟或新qchain继续具有相同membership方向。

## 2. 正确cut crossingclock是在线最小ell个keys的准入

取chaincutell（1<=ell<n），它在localsitesell-1/ell之间。完成初始ell个tokens
的insertion后，prefix秩集合还是初始前ell个keys。之后每个插入clockj>=ell，
处理完j之前的prefix在前j个keys中恰保最小ell个，所以incoming原始keyr_j跨cut
当且仅当它小于前j个keys的第ell小值。跨cut时仅一次incoming/outgoingexchange：

    w_ell=#{j>=ell:r_j<OS_ell(r_0,...,r_(j-1))}。      (AC1)

OS是实际已扫描rankset的orderstatistic，并非futureoracle；可以维护选中最小ell
集合及其中maximum。外部未处理tokens、其它chains、随后gap不会被偷偷排序重置。
AC1记录每次actualcrosscut低rank准入，保同一个input的真实insertionclock。

令e_ell为最终prefix中新来的keys数量，tau_ell为originallyright keys曾进入prefix
但最终又退出的temporaryvisitors。一次访问区间给exactledger

    w_ell=e_ell+tau_ell，0<=w_ell<=n-ell。             (AC2)

端点membershipd的TV=2e_ell，只看completepass endpoints会漏tau_ell。
有符号sum对temporarykey的0->1->0恰相消；grossactualcrossings没有相消。
这不否定324endpointTV<=2Wcross，只是否定反向局部upper。

## 3. 全chaincuts共同付款与single-cut付款是不同命题

沿实际chain各cut求和，每个adjacentconceptualswap跨恰一个chaincut，故

    W_q(chain)=sum_ell w_ell。

对tokeni临时进入后又退出的cut区间恰

    p_i<ell<=min(i,r_i)，length=min(A_i,B_i)。

永久新进入prefix的cut区间为r_i<ell<=i（i>r_i），所以sum_ell e_ell=Footrule/2。
于是完整actualpass还有explicitper-tokenturnaround表达

    sum_ell tau_ell=sum_i min(A_i,B_i)，
    W=Footrule/2+sum_i min(A_i,B_i)。                 (AC3)

旧Inv<=Footrule<=2Inv说明所有cut共同的turnaround<=Footrule/2，和325jointenergy
一致。AC3不是把Inv−F/2重新宣称为新bound，新增是每temporaryvisit的actualinterval
和它发生的scanclock/原始ranklocation。单cut可以大tau，而其它cuts的persistent
endpoint运动共同补足footrule预算，不能从globalfactor2推出每cutfactor2。

注意旧actual-birth-traffic-ledger BT3的turningcredit是T_old=Footrule−W，而本节
temporaryturnaround是tau_total=W−Footrule/2。它们是不同量，满足
T_old+tau_total=Footrule/2，不能混同符号或称它们同一traffic事件。
Homewrongwaybeta又是另一种transportlength；AC3没有给跨passbeta smallbudget。

## 4. retainedlargergaps也不能修复single-cut端点付款

取prefixcutell>=1、tailparameterm>=2、n=ell+m。两个ordinaryrelativepermutations为

    x_slow=(0,...,ell-2,n-1,n-2,...,ell-1)，
    x_fast=(0,...,ell-2,n-1,ell-1,ell,...,n-2)。

两者在cutell的initialrankset完全相同，final gap1都identity，故该cut的全rank
membershipd、全thresholdimports、全Haarendpoint字段全部相同：仅移入rankell-1、
移出rankn-1，TV2，persistententrant1。

Slow每个rightkey比前jprefix最大值更小，准入clock逐次触发m次，其中m-1个
temporaryvisitors。Fast第一keyell-1立即进入，随后该prefix已拥有最小ell个keys，
不再准入。因此

    w_ell(slow)=m，w_ell(fast)=1，
    W1(slow)=m(m+1)/2，W1(fast)=m。                   (AC4)

Slow为最后m+1个keysreverse，Footrule=2floor((m+1)^2/4)，globaltemporaryamount
=m(m+1)/2-floor((m+1)^2/4)。Fast是tailcyclicshift，Footrule=2m，globaltemporary0。
不能把selectedcuttemporarym-1与globaltemporary二次量混在一起。

任何physicalinversion的span<=m，前面的orderedlowprefix没有跨tail逆序。
故两inputs固定所有gap>m；可在最后1之前执行任意这些actuallargerpasses，全部inert。
这样AC4是合法retainedlarger-gap prefix后的实际状态，额外oldsortedness没有取消该
localcutfailure。但本节没有声称这些largergaps达到uniform小entrybudget，也未证明
任意candidateword都含该source或用同一个fixedword排序两者的asymptotic下界。

Gap缩放也成立：把该chain放入一个qresidueclass、其它classes按orderedranksets
初始化，localcutell映到链内实际边r+q(ell-1)/r+qell。Passiveinterleavings不改变
AC1 clock；general laternonmultiplepass会重新分链，不能保stalechainlabels。

## 5. 对后续Abel–Carleson实际预算的约束

§324的boundedoscillationranktest对completepassendpointd付款正确，§325把所有
rank/physicalgridcut共同计算能在factor2内upperW。但若试图对一个spatialcut或
一个rank/residueatom分别建立samefactor付款，AC4会漏掉actualtemporaryvisits。
需要显式保准入clock与随后驱逐，或保跨cuts的共同支付；独立取每cut的netendpoint
budget再相加可能把真实activation扔掉。

AC1–3给一个不重置history的eventstate：每个token的owninsertion左段与之后的右段
形成一次visitinterval。若能对candidateword证明跨多个重新分链后的准入/驱逐
occupation仍有统一小预算，才能提升jointendpointenergy到temporalCarlesonupper。
本节尚无这种跨pass估计；单pass“每token一次访问”也不意味着整条word每token
一次访问，更不能把每passn-ell ceiling重复为小initialpotential。

## 6. Independent verification与证明边界

verify_root_chain_prefix_admission_clock.py 实际insertion逐swap记crosscutkeys，
另按originalprefixorderstatistic预测全部admissions；再按插入step记录每rank真实
membership，核contiguousvisitinterval和persistent/temporary分类。
5913个长度1..7全部chainpermutations、200sameinput乱序wordhistories/1175actual
gappedpasses全部通过AC1–3/旧footrule夹逼，20个selectedcutequalendpointfamilies
核AC4和所有fittingoldgapsinert。
Infinityproof依standardinsertion的processed-prefixinvariant，不靠有限拟合。

新增结果是一个具体localtemporalpayment边界及其缺失state，不是新渐近complexity。
Finalmatching仍开放；下一工作应保真实准入clock或jointcrosscutcoupling，再寻
selectedfixedword的跨scale小occupation预算，goalactive。
