# 不规则增量的静态逆谱隙付款：即使优化每尺度趟数，证书仍至少Pratt阶

2026-10-11。Root独立接§329，检查更广的不规则增量正向路线。
旧§219.5已对具体r≈lnm/lnlnm与weightedwindow证明谱隙的exp[-Theta(sqrtlnlnm)]限制。
本节新增对任意r、任意不规则整数residues及comparableoldbandcounts的统一优化，
明确这个“独立按inversegap支付每stage”的完整证书不能改善Pratt阶。
这是proofprice障碍，不是actualShellsort的Omega(Nlog²N) lower。
未Lean验证，无首创声明；toruspigeonhole与Hoeffding是经典工具。

## 1. 模型精确边界

在某actualretainedanchor m>=2上，使用已执行gaps的residues建立cyclicwalk。
按oldbands k=0,...,J列groupG_k，nonempty、integerresiduesmodm任意，可不规则、
允许不同group同residue。Group内可任意非负probabilities和，不需要均匀。
Groupweights w_k>=0、sumw=1，spectralgap定义为

    lambda=2 min_(1<=t<m) sum_k w_k E_k(t)，
    E_k(t)=weightedmean_(g in Gk) sin²(pi t g/m)。

当前待支付的phase有r>=1个actualpasses。Assume所有availableoldgroups
|G_k|<=kappa r，其中kappa>=1为常数；generatorrepeats可保留counts以overcount
support，但不凭重复增大actualnonredundantpass效果。
假设weightedtail受几何控制

    sum_(k>K) w_k<=C0 2^(-K)，每K>=0，C0>=1。        (SP1)

旧w∝2^-k/(k+1)²满足C01；可以truncate任何J，全部bands用完时tail0。
这不是对任意fullhistory的counts假设，后续phasebookkeeping必须核它。
Unweighted把所有oldbands平权且J growing通常不满足uniformC0；其coarea的gaplength
allowances会变大，另有预算，不默认被本节覆盖。

旧spectralcoareaupper和weighted版本把一个q≈m的actualstage费用估成
O(N/lambda)（physicalallowancefirstmoment另显式付）。若一个证书坚持对每个
currentpass分别按至少c_*N/lambda付款，那么该phase证书price至少

    c_*N r/lambda。

这里只研究这种certificate。Actualcost可能小很多；hybridsemigroup界、joint
rankhistory/amortization、commonwordriskdrift都不受这个付款规则限制。

## 2. 不规则residues也有小字符：exactheadcountcapacity

取前K+1个groups的全部R个residues，令Q=floor((m-1)^(1/R))>=1。
把t0,...,m-1映到R-dimensionaltorus，coordinates tg/m mod1。
分成Q^R个等宽boxes，因为Q^R<=m-1<m，两个distinct t落同box。
取theirpositiveintegerdifference u<m，每个headresidue满足

    dist(ug/m,Z)<1/Q。

所以同一个nonzerocharacter u 对全部headcoordinates的sine²同时<=pi²/Q²。
Weights不改变pointwisebound；tail每term<=1。于是

    lambda<=2pi²/Q²+2 sum_(k>K)w_k
           <=8pi² exp[-2 ln(m-1)/R]+2C0 2^-K。        (SP2)

用了floorQ>=exp(ln(m-1)/R)/2，包含Q1。
若只用所有availablegroups，后一tail项为0。这不要求phaseequidistribution、
gcd1或generatorindependence；lambda0则inversepriceinfinite，不是例外逃逸。
不能对每group分别挑不同u；本证明pigeonholehead全部Rcoordinates用同一个u。

## 3. Uniform r优化：r/lambda至少clnm

记L=ln(m-1)，x=sqrt(L/(kappa r))。
若x<1，lambda<=2直接给r/lambda>=L/(2kappa)。
若x>=1，取K=min(J,floorx)，R<=kappa r(K+1)<=2kappa r x。
SP2head指数至少x；若K=Jtail0，否则floorx>=x-1。所以

    lambda<=M exp[-(ln2)x]，M=8pi²+8C0。            (SP3)

head与tailconstants留宽余量，uniformoverm/r/J/weights/groups。
由r=L/(kappa x²)，e^((ln2)x)/x²的globalminimum为e²(ln2)²/4（x=2/ln2），得到

    r/lambda>=c_(kappa,C0) ln(m-1)，
    c=min{1/(2kappa), e²(ln2)²/[4kappa(8pi²+8C0)]}>0。 (SP4)

因此少取passes会降低r，却指数恶化inversegap；多取passes能改善gap，却直接
增加r。两者的最优order就是logm，不能仅重选r让该spectralprice低于logm。
不是从旧r固定profile的极限外推，新SP4同时覆盖全部r，包括r依m非规则变化。
m2时L0boundtrivial；large-scaleapplicationm→∞才产生logcost。

## 4. 证书price的order确可Theta(logm)，但actual最优未由此推得

一个oldgroup就够：选r=ceil(16ln(2m))个uniformindependentresiduesmodm。
每nonzerocharacter sine²populationmean1/2，Hoeffding给empiricalmean<1/4的
failure<=exp(-r/8)，union所有characters<=mexp(-r/8)<=1/(4m)。
Duplicateprobability<=r(r-1)/(2m)→0，因此unconditionedjointgood+distinct有正概率。
取成功distincttuple，lambda>=1/2，r/lambda<=2r=O(logm)。
小m可取全部residues、lambda1；只影响constant。所以该abstractcertificate的
optimizedr/lambdaorder为Theta(logm)。这是谱graph/r计数证书最优，不是actual
wordcomparisonoptimum或constructiontimes polynomial theorem。
将所选residues转成oldgaps m+g在fittingactualinterval需另计realprefix费用；本节
没有把它们作为免费已完成状态。Existenceupper仅校准SP4的priceorder，不构造
比Pratt更小的合法全排序word。

## 5. 完整dyadicword：独立inversegapprice不能突破Nlog²N

如果descendingdyadicanchoredword每个large phase m_j≈2^j都使用上述spectral
certificate并按currentr_jpasses乘N/lambda_j独立付款，且SP1/C0/kappa跨这些
phasesuniform，则SP4给phaseprice>=c N ln(m_j-1)。
至少有Theta(logN)个这些phase（如所有fixedcutoff之上的dyadicbands）时，

    totalcertifiedprice>=cN sum_j ln(m_j-1)
                        =Omega(N(logN)²)。            (SP5)

Phasecounts可以依N/m任意优化，SP4已经把r_j全部优化；不能靠把counts从
lnm/lnlnm降至lnm/(lnlnm)²实现匹配certificate。
若只对top-half尺度sqrtN<=m<=N提供suchcertificate，也已有Theta(logN)phase、
每lnm>=lnN/2，SP5同阶，完全不依赖low-scaleboundary。

明确的参数例子：选r_m≈alpha L/(lnL)²，alpha>0固定、oldcountscomparabilitykappa，
则SP3的x≈lnL/sqrt(kappaalpha)给lambda<=M L^-epsilon，
epsilon=ln2/sqrt(kappaalpha)>0。对应phaseprice至少
Omega(N L^(1+epsilon)/(lnL)²)，top-half完整price至少

    Omega(N(lnN)^(2+epsilon)/(lnlnN)²)。              (SP6)

这个scalarprice甚至最终高于Pratt阶。它不是actualcostlower，不能用来排除该
稀疏不规则word有好actualamortizedupper。它说明只将更稀疏word代入旧static
inversegapstageprice不会给目标上界。

与旧§219.5关系：r≈L/lnL时SP3恢复exp[-c sqrtlnL]的shape，但旧式对该特定
weightedprofile有更细constant；新核心是跨所有r的SP4优化与wholecertificateSP5。
旧actualnearbirth与spectraldepletion已付款；可能改善全程费用的是真temporal
signedoccupation/fartrafficgate，不是把weightedlambda强行设constant。

## 6. Scope exclusions与后续方向

本结果不排以下路线：

* oldbandcounts远不comparable，代价集中在少数scales，有另证paidentry及跨尺度分摊；
* weights有很慢tail，但完整physicalallowance代价仍能另被支付；
* 不按stage分别支付，用§325jointrankendpoint/Farbirth/§326actualadmissions预算；
* §270commonwordriskdrift：允许input分布与费用权重共同处理，不能误换input-specificgap；
* 其它field/transportconstraints给strongerstateupper，完全不同于仅lambda的估计。

假设必须真的核进certificate。比如当前phase只一个pass、oldprefix很多generators，
|G_k|<=kappa r可能失败；不能套SP4说它该pass实际cost大。若countsmonotone慢变，
top-halfscales的lnm/(lnlnm)^p profiles通常有统一kappa，可按实际书面参数检查。
Extraanchors须计入groups或另保真实证书，不能把freegcd-breakinggap遗忘后算λ。

因此下一工作应直接针对actualtemporalbudget或noncomparablephasearchitecture，
不再用independentlambda^-1stageprice探索matchedupper。最终unrestrictedmatching
仍未解决，此证书障碍是researchroute修正，不是终局。

## 7. 独立核验

verify_root_spectral_price_optimization_barrier.py exactinteger torusbins找head的
同一个character，另一kernel直接算全部nonzerocharacters的weightedλ，核SP2；
Fractions核tail，Decimal70digits核SP4的continuouscountprice与finite整数r扫描。
4216headpigeonhole/spectralchecks、56274exactphasecoordinates、4216weightedtails、
120highprecisioncountpricechecks和4distinctconstantgapcalibrations通过。
浮点sine只做谱接口diagnostic，uniformtheorem由pigeonhole/pointwisesine/optimization
解析证明；未把浮点数当精确谱证明。Goalactive。
