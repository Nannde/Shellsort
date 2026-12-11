# 有限二进制仿射偏移字典的极端相位障碍：完整高基数网格的补丁仍留真实小尺度费用

2026-10-11。Root独立推广§328，不逐个检验相似routercandidate。
旧§129/133已有特定Hibbard/signed-cone Green反例；本节新增任意有限dyadic-affine
字典的extremal-offset选择、单侧cone与统一rectangle源，允许字典参数有限地依N变。
不作首创声明，未Lean验证。这不是任意incrementword的universal新lower。

## 1. 明确family与字典参数

Odd b>=3、有限字典D={(c,s)}，c为positiveoddinteger、s为integer，加入(1,0)。
若原c含2的因子，吸收到dyadicexponent即可，有限top boundary不影响下面large-scale
实例；本文定理直接按odd c规范化定义。所有legalgaps执行descendingdistinct union：

    Q_(N,b,D)={2^a b^j<N:a,j>=0}
                 union{c2^a+s: (c,s) in D,a>=0,0<c2^a+s<N}。

包含1，所以标准insertion排序所有ordinaryinputs。允许重复某些descendingentries、
gap>=N无效passes；不允许把smallergap提前、删grid或加入字典外有效increment。
令C=maxc、A=max(1,max|s|)。

若D有nonzerooffset，下面给显式参数D0,R0，均polynomialin(A,C)，使只要
sqrt(min(b,N)) sufficientlylargerR0，就有同一个ordinaryinput

    W_Q(x)>=c N sqrt(min(b,N))/D0³，                 (FA1)

绝对c>0。对固定字典，因此wholewordworstmoves至少Omega_D(Nsqrt(min(b,N)))。
Purezero-offset字典另由common-gcd构造得同阶常数依C，见第6节。
这覆盖正负混合、只有正offset、只有负offset、任意固定多个multipliers，无需两个
priorgeneratorscoprime；sourcepoints唯一性由centeredrow/remainder证明。

## 2. 用extremaloffset选择target，并排除所有earlier同row相位

若有negativeoffset，选sigma=-1、S=max(-s:s<0)；没有negative则选sigma=+1、
S=maxs>0。总有sigma*s<=S，对sigma*s=S的字典项取最小multiplierc0。
令L=ceil(log2(2C))、T0=c0 2^L，故T0>=2C、T0<4C²。
选binarypowerR很大，target

    t=T0 R+sigma S。

它是字典(c0,sigma S)在exponent log2R+L的actualscheduledgap。
对任何larger字典gapg=c2^a+s>t，若a<log2R，则c2^a<=CR/2<=T0R/4，
R>=4A时必g<t，矛盾。因此alllarger字典gap皆有

    g=R T+e，T positiveinteger、e=s、|e|<=A。

而g>t也强迫T>=T0；T>T0时sigma e<=S。T=T0时sigma=+1的极端S不允许
更大gap，根本无此项；sigma=-1时更大gap要求e>-S，即sigma e<=S-1。
统一令

    kappa=max(S/(T0+1),(S-1)/T0)，
    delta=S-kappa T0=min(S/(T0+1),1)>0，

则全部earliergaps满足one-sidedrowcone

    sigma e<=kappa T，|e|<=A T，T>=T0。              (FA2)

Grid的j0binaryg>t也为R倍数、e0。非binarygridg>=b，选belowb的block后它们全部
在block外，完全不进入localprefixsemigroup。因此FA2包含整个可见前缀，不忽略
高阶columns或同字典的其它phase/multiplier。

目标t恰outsideFA2，因为sigma(targetremainder)=S>kappa T0；这是extremeoffset
的first-escape，而非假定每个nonzerooffset自动outsidecone。

## 3. 二次cutoff内半群cone保持centered唯一

令localblocklength

    B=floor(R²/(16A))，R>=max(2A,4A+4)。

以alllarger实际gaps<B生成localadditivesemigroupSpre，含0。
每个z<B的representation相加给z=RT+e、|e|<=AT、sigma e<=kappa T。
因为z>=(R-A)T>=RT/2，T<2B/R<=R/(8A)，故|e|<R/8。
所以这是z的唯一centeredquotient/remainder（range(-R/2,R/2)），不是某个representation
的任意坐标。任何z<B whoseowncenteredpair violatesFA2都是实际semigrouphole。

Constantsusedforrectangle：

    J=ceil(8S/delta)+2，D0=64 A T0(J+3)，
    R0=max(2D0,128A T0,4A+4)。

由delta式，J=O(T0+S)，D0=O(A C²(C²+A))，R0亦polynomialinA,C。
SmallN或smallb使R<R0时rectangleclaim不使用；不把parameterdependentconstants
悄悄当uniform。Fixeddictionary最终large min(b,N)满足；smallb用linear邻接逆序源
补固定常数即可得到Omega_D notation。

## 4. 两个actualprefixgenerators的dense Green rectangle

R>=R0，n=floor(R/D0)>=R/(2D0)。Actualprefix包含

    p=2T0 R+sigma S，q=4T0 R+sigma S，

它们是同字典项的nexttwolevels，均>target且<B。
Sourcepoints

    G={up+vq:0<=u,v<=n} subset Spre。

它们centeredrow为T=2T0u+4T0v、e=sigma S(u+v)，|e|<R/8。
若两points相同，centereduniqueness给u+v同、2u+4v同，故u/v同；
不需要gcd(p,q)=1，所以Scomposite/large也覆盖。

对每sourcepoint，取Jn<=j<=2Jn，translatedpoint为

    up+vq+j t=RT'+e'，
    T'=2T0u+4T0v+T0j，e'=sigma S(u+v+j)。

它positive且<B：T'<=(6+2J)T0n，R>=4A使z<=(5R/4)T'<=5R²/(128A)<B，
最后strictmargin吸收floor（R0已足够）。|e'|<R/8，仍唯一centered。
Coneexcess为

    sigma e'-kappa T'
      =(S-2kappa T0)u+(S-4kappa T0)v+delta j
      >=-6Sn+delta Jn>0。

因此每个translatedpoint都是actualhole。每个(source,j)给不同的orderedtarget
inversionpair（sourceposition与translatedposition共同确定j），得到

    Gamma_t(Spre;B)>= (n+1)²(Jn+1)>=R³/(8D0³)。      (FA3)

这证明一般sizeindependentcone escape，不是enumeratingfixedheight后外推。

## 5. Actual普通排列与wholeN同源付款

在local[0,B)把allsemigroupholes按physicalascending分配最低ranks，再把Spre
points按physicalascending分配高ranks。旧gapg的hole集是向下closed、Spre向上
closed，因此source对所有prefixg sorted。两color内部physicalascending，所以
targett-chain全部inversions恰是Spre sourceposition到后面holeposition的pairs，
actualW_t=Gamma_t。若要更一般topologicalextension也成立，但这两颜色已明确足够。

拼floor(N/B)个连续physical/rankblocks同source，余tailhigheridentity；跨block有序。
gap>=B全inert、其它earlierg每blocksorted，所以全actualprefixliteralnoop。
取R最大binarypower使R²<min(b,N/2)，并要求R>=R0；则B<b、B<N/2，copies>=N/(2B)。
由FA3与B<=R²/(16A)得

    W_Q(x)>=N R/D0³，R>=sqrt(min(b,N))/4，

安全弱化常数完成FA1。后续suffix不能撤销target已付cost。
只用了一个selectedtarget/input，不把allscaleGreenmax相加。

## 6. 全zero-offset字典的commondivisor源

所有s0时，oddmultipliers最大C。Targett=CR/2是(C,0)项（Rbinary、R>=2）。
所有earlierc2^a>t必须a>=log2R，否则<=CR/2；所以oldprefix小于localblockB=CR²
的g都为R倍数。格点gridj>=1 g>=b取B<b时也inert。
一个R-sortedlocalarray按modR前半residues分配highrankblock、后半分配low，
各residue内部physicalascending。TargetoddC倍R/2让eachchain两色交替，长度2R，
exactW_t=B R/4+R²/4>=B R/4。copies给Omega(NR)，取R≈sqrt(min(b,N)/C)，
完成固定zero-offsetdictionary也同样的smallquadratic-scale障碍。
这部分不是用nonzeroS的delta公式处理S0，必须另分支。

## 7. 固定字典不能补救完整增长基数网格；缓慢增长字典也排具体候选

固定D时scanfullgrid仍有§327uniformB>=NH²/(2ln2lnb)-O(NH)，H=lnN。
再联合FA1，splitb<=H^4(lnH)^4与b更大，和§328同样得到

    max_xC_(Q_(N,b,D))(x)>= [1/(8ln2)-o_D(1)]
                              N(lnN)^2/lnlnN。       (FA4)

即所有固定有限二进制仿射字典都不能把fullgrid带到Poonenmatching尺度。
Coefficient只是这个safebudget/single-targetlower，未宣称actualfamilyoptsharp。
额外dictionarypasses只增mandatoryB，不要求source同时prefixcomparisonmax，max{B,W}
足够uniformcase split。

若D_N可以增长，不能直接套fixedD的FA4constant。对原具体matching-budget参数
b_N=2^floor((log2ceil(log2N))²)+1，A_N,C_N<=(lnN)^K，K固定时，D0/R0仍
polylogN，而R≈sqrtb_N=exp(Theta((lnlnN)²))压过任何polylogN。
FA1的lossD0³仍仅polylog，故actualW/[N(lnN/lnlnN)²]→∞。
因此在这个b_N候选上，甚至字典项数任意但所有normalizedmultipliers/offsets只
有多对数大小，都不足以修复prefixfixed小尺度源。
这个statement包含dictionarydependsN，但仅上述explicitpolynomialparameterloss,
不能把它升级为所有possiblevariablephase选法已排除；non-dyadic/floatingoffsets
及更大parameters、新smallgapplacement、稀疏grid另论。

## 8. 验证与当前范围

verify_root_finite_dyadic_phase_barrier.py 不导入冻结verifier：用exactFractions检查
kappa/delta、allpriorgeneratorone-sidedcone，largeintegerrectangle抽样核uniquecentered
pair与translatedholes；另exactbitsettruncatedsemigroup构造普通permutation，actual
insertion完整prefixnoop/targetGamma核验。
711allprefixgeneratorchecks、18largeparameterrectanglecertificates、984explicit
source/shiftpairs、9有限actualsemigroup/prefix案例、3个wholeN grid/dictionary含高阶column
与unalignedtail的完整earlierprefix、16zero-offsetgcdactualcases全过。
Large抽样只是接口audit；FA3所有u,v,j来自symbolicbounds，未假称穷举巨大rectangle。

新结果从固定candidate推进到较宽patchclass，但未排除全部fixedwords。
有效下一构造必须打破这些真实localcones且全prefix付款可控，不能只是增加固定
finitephasealphabet。Finalmatching仍开放，longtermgoalactive。
