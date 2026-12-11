# 增长基数网格加全奇数路由梯级的实际前缀反例

2026-10-11。Root独立续推§327，直接检验新fixedwordcandidate。
结果为否定：oldFix2/Fixb源类确实cheaply消解，但一个不同的完整前缀固定输入在
binarytarget趟付Omega(Nsqrtb)，排除拟议matching-budget参数。
Affineblock与additivesortedness机制复用已有consecutive-gap/source思想，新增为
该完整candidate所有grid/routerinterleavings的同源前缀证明和uniformradix下界。
未Lean验证，无首创声明，非unrestricted所有words的最终lower。

## 1. Word、旧入口类和本轮结论

对odd b>=3，descendingdistinctword

    Q_(N,b)=sortdescending({2^a b^j<N} union {2^a-1<N:a>=1})。

它含1，排序全部ordinaryinputs。§327fullgrid预算继续成立，addedrouters最多
O(logN)，mandatoryB满足

    B_Q=NH²/(2ln2lnb)+O(NH)，H=lnN，erroruniformodd b。

对任意初始Fix2输入，evenpasses全inert，只可能active odd powers b^j及routers。
Routermesh保证consecutiveoddoldp<=3q；prior2sorted和psorted强迫localq-chain
2/3sorted，所以每oddpassmatching、W<=floorN/2。Oddpasses最多
floor(log_bN)+ceil(log2N)+1=O(logN)。因此整个Fix2 class有uniformW=O(NlogN)，
这只是旧mixed-router-sorted-source-upper的直接推广，非新all-inputupper。
Fix2∩Fixb更有只有log2(b-1)级smallroutersactive的较小upper。

我们以下source不在Fix2class。对全部 sufficiently largeN、odd b，证明

    max_x W_(Q_(N,b))(x)>=c N sqrt(min(b,N))，         (RC1)

absolutec>0uniform。这个actualsingleinputlower不能从oldFix2 witness得到。

## 2. 长度M=2q²的明确ordinarysource

取binarypowerq>=2、k=2q、L=q。Raw distinctkeys

    X_(k a+r)=k a+(k-1)r，0<=a<L、0<=r<k。

若两个rawkeys相等，k(a-a')=(k-1)(r'-r)，coprimality迫使r-r'为k倍，有限r range
只能相同，因此keysdistinct。一次standardize成rank0,...,M-1，不改变所有比较。
这里M=kL=2q²。

Gap k保持r、a加1，keydifferencek>0。Gapk-1在r>=1时a加1、r减1，difference
k-(k-1)=1；在r0时a不变、r到k-1，difference(k-1)²>0。
所以该同一个普通array同时Fix(2q)与Fix(2q-1)。

每q-chain从physicalresidue r=0,...,q-1出发，原keys交织两递增subsequences：

    A_a=k a+(k-1)r，B_a=k a+(k-1)(r+q)，a=0,...,q-1。

唯一q-chaininversions是earlierB_a与laterA_(a+d)，d>=1，difference
q(k-1-2d)>0 iff1<=d<=q-1。每lagd有q-d对，故actualcompleteqpassmovesexact为

    W_q(X)=q sum_(d=1)^(q-1)(q-d)
           =q²(q-1)/2=M(q-1)/4。                     (RC2)

这按entryq-chain inversions计actualinsertion，不按shadow/thresholdrankspan收费。
q-chain每个originalparitysubsequence递增，还给target nonrootminimumrecords<=1/chain。

## 3. orderedblocks拼成同一个N输入

取M<N/2，K=floor(N/M)。在K个连续physicalblocks中各放X的copy，其numerical
rankrange依block递增；剩余positions放更大的递增tail。
所有跨blockpairs都ordered。执行任意globalgap的localrestriction，在每qchain中
按blockrankrange递增，故不发生interblockmoves，内部分段执行相同gap。
特别任何gap>=M全部inert；在每block内有Fixk/Fix(k-1)则整个input也有它们，
因为跨block保order。No gaporder/fillerrouting遗漏。

在candidate Q_(N,b)中取q满足

    2q²<min(b,N/2)。

所有earliergapsg>q分三类：

* grid中的j>=1，g>=b>M，所以它们actualinert；
* grid中j0的binaryg，g是2q的倍数，sourceFix2q，所以actualinert；
* routerg=2^a-1>q，necessarily2^a>=2q，因此
  g=(2q-1)+(2^a/(2q)-1)2q，属于已知sortedgap半群，actualinert。

这列出的是整个candidate在目标q之前的全部grid/routerpasses，每个都在同一个
originalsource上noop；不是只保护局部附近几趟。目标q实际费用exact为K乘RC2，
之后任意suffix费用非负，不能撤销这笔已付cost。

因为M<N/2，K>=N/(2M)，q>=2，所以

    W_Q(x)>=W_target=K M(q-1)/4>=Nq/16。             (RC3)

取满足2q²<min(b,N/2)的最大binarypower，maximality给8q²>=min(b,N/2)，从而
q>=sqrt(min(b,N))/4，完成RC1（可用c=1/64；smallb可由常数调整另付linear1源）。
同时targetq时source仍2qsorted，每targetchain nonrootrecord<=1，因此实际C_Q
还满足B_Q+W_target-q的sameinputlower：其它passes的C−mandatoryscan=W−R>=0，
targetW−R>=W_target-q。未将prefixmax与suffixmax无证据相加。

## 4. 拟议Poonen-budget参数被明确排除

原candidate采用H2=ceil(log2N)、

    d_N=max(1,min(floor((log2(max(2,H2)))²),floor(H2/2)))，
    b_N=2^d_N+1。

Nlarge时cap不介入，d_N=(lnlnN)²/(ln2)²+O(lnlnN)，所以

    B_(Q_N)=(1/2+o(1)) N(lnN/lnlnN)²，
    W_(Q_N)(x_N)>=c N exp[(lnlnN)²/(2ln2)+O(lnlnN)]。 (RC4)

这里O(lnlnN)只是精确d/radixleading的有界误差，lower更严谨可直接写
cN sqrt(b_N)并保explicitdefinition；不把O记号里的负值当额外positiveboost。
因为(lnlnN)²的指数主项压过任何fixedpowerlnN，W/B->infinity。
这个concretefixedword的matching upper gate因此失败，不只是numericalsamplebad。

## 5. 即使重新优化odd b，整个augmentedfullgridfamily仍不匹配

令H=lnN、ell=lnH。RC1与mandatorygridbudget联合：

* b<=H^4 ell^4，lnb<=4ell+4lnell，B_Q>=
  [1/(8ln2)-o(1)] NH²/ell。
* b>H^4 ell^4，RC1给W>=cN sqrt(min(b,N))，远大于NH²/ell。

因此所有odd b(N)均有uniform

    max_x C_(Q_(N,b))(x)>=[1/(8ln2)-o(1)]
                           N(lnN)^2/lnlnN。           (RC5)

Compared327，router确实消解原惰性源但留下一个新的prefixfixedsmaller-scale源；
常数lower变小，仍多一个loglog因子，Poonenmatching不可能在这个fullgrid+完整
binary/Mersennebackbonefamily内实现。
不覆盖删grid、改变backbone、在目标q上方加入其它gap<M且不在<2q,2q-1>的
connectors；这些会破坏source，需要新actualcompatibility分析。
Word必须descending，不能把以上prefix证明说成arbitraryorder；任意earlier插入的
smallergap可改变source。重复已有descendingentries可加入而不救prefix。

RC5只是lower。未声称family的trueoptimum为Nlog²/loglog，也未证明所示coefficient
对actualminimaxsharp。Globalarbitraryword最优仍未知。

## 6. 独立核验及后续构造要求

verify_root_radix_router_prefix_counter.py rawaffinekeys一次rankcompress，另actual
standardinsertion核每qchainRC2、完整candidate所有earlierpass真正noop、targetexact
cost与finallysortedoutput；不导入frozenverifiers。
6个localq2..64、actualcandidateN2^5..2^14与16个generalodd-radix/unalignedtail
cases核RC2/3，7058全部smallFix2inputs与100个largerFix2轨道独立核oldclassupper。
Generalasymptoticlower来自sourceformula/prefixclassification，不finite外推。

候选现已排除。这个source揭示：高基数grid把第一个非binarycolumn推到b以上，
于是blocksize小于b的真实lower-scale系统只剩binarypowers和Mersenneanchors；
它们共同保留Fix2q/2q-1源直至q趟，临时准入占用不能靠大尺度globalrouter消掉。
下一构造要在这些localquadraticscales也加入真正有效且prefix费用可付的mixing，
并核同一个input是否把费用移到更高层。§132/133已有connector向parent转费例，
不能简单给每个scale补一个常数connector就宣称整体matching。
Finalgoal保持active，后续寻找覆盖全部actualscales的共同occupation预算或更强
universal lower，而不是复活已被RC4否定的candidate。
