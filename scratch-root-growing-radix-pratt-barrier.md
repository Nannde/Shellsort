# 增长基数的完整 Pratt 网格不能匹配 Poonen 尺度：同源扫描＋惰性逆序费用

2026-10-11。Root 独立从 §325–326 的时间预算转向一个具体全局candidate。
考察把经典第二基数3替换为随N增长的b，以减少mandatorypasscount能否闭合复杂度窗口。
这里给这个完整网格family的uniformactualcomparisonlower，允许任意gaporder/repeats，
并给最优基数下“扫描＋指定惰性源”certificate的精确leading asymptotic。
复用旧two-sorted fold与retainedadditivesemigroup实现性，不作首创声明，未Lean验证。
这不是全部fixedwords的更强lower，最终unrestricted目标仍开放。

## 1. 真正研究的family，包含与排除范围

给N>=2、integerodd b>=3，define fullgapgrid

    G_(N,b)={2^a b^j<N:a,j nonnegativeintegers}。

合法wordQ必须至少包含每个gridgap一次，order任意、repeats任意；可以加入任意
非unitgaps属于additivesemigroup<2,b>，以及vacuousgaps>=N。含1所以sortallinputs。
Increasing/repeatedwords并非被默认规范化，下面literal同源证明直接覆盖。

若b even，全部nonunitgridgaps都是even，本文另外给quadraticlower；重点为coprime
oddcase。不覆盖删除grid元素、加入<2,b>之外有效增量、截断Pratt并加oddrouters等
old§197 families，不把它们偷偷包括到fullgrid证明中。

主结论：所有odd b=b(N)（随N任意变）、所有上述Q，统一有

    max_x C_Q(x)>= (1/(4ln2)-o(1))
                    N(lnN)^2/lnlnN，                 (GR1)

o(1)对所有b/worduniform。尤其该family不能达O(N(lnN/lnlnN)^2)。
Evenb相应actualworst已有OmegaN²，所以也不提供逃逸。

## 2. 一个 ordinaryinput 让全部非unitpasses惰性

令m=floorN/2、epsilon=Nmod2、r=(b-1)/2、j=min(r,m)。
取rankparitycolorword

    B^j(AB)^(m-j)A^(j+epsilon)。

按各parity中ranks递增填入physicalpositions，得到一个具体ordinarypermutationx。
它2-sorted，rankheight在[-j,0]，故由旧§273 b-sortedband[-r,r+1]也b-sorted。
可直接检查physicalx_i<x_(i+b)，不依赖finite命题拟合。
因completepasses保oldsortedness，或直接additiveclosure，x固定所有<2,b>内gaps。
所以任意Q在其首个1前literal不移动，首个1完成排序，其后全部不移动。

Gap1 actualmoves为旧two-chain path cost（或直接cross-inversioncount）

    W_j=j(j+1)/2+(m-j)j=mj-j(j-1)/2。                (GR2)

对b≤N/2，这至少cNb，b>N/2时至少cN²，存在统一absolutec>0、Nlarge。
例如j>=min(b,N)/4（Nlarge并b>=3）与W_j>=mj/2给安全常数。

每非unit惰性pass的actualcomparisons恰(N-q)_+。首个1在2-sorted输入上恰有
一个nonrootstrictminimumrecord：physicalodd首tokenrank0在position1，root的
rank至少j>=1，之后各parity递增，不再有newminimum。
所以recordsR_Q(x)=1，无论首1位置或后续repeats，而

    C_Q(x)=B_N(Q)+W_j-1，B_N(Q)=sum_(q in Q)(N-q)_+。 (GR3)

这里两项在同一actualinput上exact相加，不是max_W与max_scan的未经证明拼接。
它比用max{B,W}lower更精确，rankrecords未丢弃。
若b even，取j=m的同类Fix2source，nonunitgrid全even惰性，W=m(m+1)/2，
GR3同样成立，得到OmegaN²。

## 3. 完整odd-radix网格的uniform扫描预算

记H=lnN、A=ln2、L=lnb。Oddb使不同j的binarytowers互不重合：每gap的oddpart
正好b^j，每tower的a可由2-adicvaluation唯一读出，即使b是oddcomposite也成立。
设P_N(b)=|G_(N,b)|。每个jL<H的tower贡献ceil((H-jL)/A)个gaps。
下降三角函数的sum/integral夹逼给uniform

    H²/(2AL) <=P_N(b)<=H²/(2AL)+H/A+H/L+1。

每towergap值总和<2N，tower数量<=H/L+1。因此B_grid exact为
NP-sumg，满足

    B_grid>=N H²/(2AL)-2N(H/L+1)，
    B_grid=N H²/(2AL)+O(NH)，                       (GR4)

后一O的constant对全部odd b>=3 uniform，含b>=N（仅binarytower，leading差被O(NH)包住）。
Extra/repeatedgaps只增加B_Q，因此用mandatoryfullgrid budget lower合法。
No real-log numerical approximation used to definegrid：verifier由integer b^j与
bitlength准确数a，并几何sum准确计算B。

## 4. 同时优化基数：不是放大b就能免费省一个loglog

令ell=lnH，N充分大。按b阈值 H² ell² 分两种：

* b<=H²ell²，L<=2ell+2lnell，GR4给
  B_grid >=[1/(4A)-o(1)] NH²/ell；errorO(NH)相对NH²/ell为O(ell/H)，uniform趋0。
* b>H²ell²，GR2给W_j>=cN min(b,N)。因为H²ell²=o(N)，这至少
  cNH²ell²，远大于NH²/ell（含b>=N）。

两分支和GR3完成GR1。Mainconclusionuniformoverallb，不是先固定b再外推。
最优familyasymptotic仍未知；证明只排Poonenmatching，不排这个family获得
Nlog²N/loglogN级upper或比经典Pratt某些改进。

可更精确说明这个lowercertificate的sharpness。Define

    L_N(b)=B_grid(N,b)+W_(min((b-1)/2,m))-1。

前面证明inf_(odd b>=3)L_N(b)>= [1/(4ln2)-o(1)] NH²/ell。
取oddnearest b≈H²/ell²，则lnb=2ell-2lnell+o(1)、b=o(N)，GR4给
B_grid=[1/(4ln2)+o(1)] NH²/ell，而W_j=O(Nb)=O(NH²/ell²)是低阶。
所以

    inf_(odd b>=3) L_N(b)
      =(1/(4ln2)+o(1)) N(lnN)^2/lnlnN。              (GR5)

GR5只对“预算＋这个specifiedsource”的lowercertificate sharp；绝不能改写成
inf_b max_xC_grid同样upper，也不是实际optimumword已构造。
其它inputs可能让真正worst大很多；naive逐pass retained2/b估计仍会付b因子。

## 5. 对整体路线的具体限制

FullPratt(2,3)mandatorycount是ThetaNlog²N；增长b会降低gridcount，但同时留下
一个until1完全不可见的2/b-sortedrankoccupation源。GR3的付款不依赖crosspass
temporaryadmission小预算，因此任何对此family的putativejointendpointE_Q upper
都必须通过这同一x：§325 E_Q>=W_j、scanB_Q仍实际必付。

要逃逸GR1，需要删去fullgrid中许多passes或使用半群外真正有效的connector；
连接后的x是否仍惰性、或实际费用转移到其它rankchannels必须重新分析，不能给
每个connector独立挑freshinput。此时§323 signedstars、§325 jointendpoint与§326
admissionclocks仍是正确actual-history接口。
Largearity纯barrier已被§319限制；fulltwo-generatorgrid增长基数也不匹配。
这些是实际candidateclass排除，不是无限所有schedule的最终lower。

## 6. 独立审计

verify_root_growing_radix_pratt_barrier.py independent actualinsertion核全部nonunit
inert、唯一gap1record与costGR3，另integerpower/bitlengthgrid生成核B。
4341实际same-source arbitraryorder/repeat/extra-semigroupwordcases、47852
nonunitinertpasses、1447oddgridbudgetcases、490evenquadraticsources全通过。
另N=2^32至2^4096的8个bigintbudget/witnesscalibrations核uniformGR4error及
GR5的explicitradixchoices；finite ratio并非无限证明，leading来自triangleintegral
和上述uniformsplit。

本轮得到具体全局candidatefamily的更强comparisonlower，未改变unrestricted
Poonen–Pratt基线、未得matchingupper。下一positive应真正突破fullgrid/inertsemigroup
源，或证明新crosspassbudget排所有剩余class。Longtermgoalactive。
