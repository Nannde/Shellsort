# Root continuation through §510

2026-10-16。当前goal turn PROGRESS：510全部retainedorders共同
相容的fiber价格修正、sharp actualexcess/record付款界、zero-excess
与divisiblegate及exact colored-ideal DP已登记。上一509亦PROGRESS。
主ALL-scheduleworst matching、次uniform ORIGINAL INPUT TOTAL NlogN
仍OPEN，goal ACTIVE。不能以checkpointcomplete/paused/blocked。
root独立，无agents，不读Lean源码/高中生导读，新增未Lean。
无blocker/liveprocess，所有最终exec终态exit0。
用户硬规则：反向结果/反例/纠错不单独结束对话；只有实质positive
可结束当前回合，partialpositive不完成goal。本轮positive是joint
retainedcompatibility的可计算sharp付款，不是只发现counterexample。

## 权威登记与冻结

- Main through510，ledger361，README/roadmap同步510。
- scratch-root-sections-174-510-audit.json：1443pairedunique tags，
  1206matchinghashes，zero controls/mismatches。
- registration through510全部成功，永不重跑。
- registerednotes/modules/verifiers/audits冻结；standaloneverifier会
  重写audit，不常规重跑。safeaggregate python verify_registered_sections_root.py。
- 510文件stem retained_fiber_excess_transport；hyphen版note/audit。
- through509继承fullchainlift/grammar，through508继承整词matching
  grammar/sparseforest，through505继承503–505共享clocks/rankexcess。
- 新506–510与旧未登记optimal_rank_cap_budget实验分开；后者继续
  未登记，不重报其“胜过harmonic”为complexity突破。
- 最终目标不缩为当前fiber、语法库或fixedqDP。

## 已知complexity boundaries不变

Poonen worstC lower Omega(N(logN/loglogN)^2)，Pratt upperNlog²N，
matching仍open；187 unrestricted moves lowerNlogN。
496 allN fixedword原始uniform INPUT TOTAL O(Nlog^(3/2)N)，W/C/B/
children/prefix已付；exactsynthesis可极慢，非高效uniform合成定理。
510未改全排序mean阶。WORD随机/reference随机不等于原始INPUT随机。

## §510(1)：所有旧约束的jointfibercorrection

旧positivegeneratorsS任意，FixS含其positiveclosure，不要求cofinite/
gcd1/divisorcomparable。当前source x（主应用为已付prefixactualentry，
持S），g>=1；A非empty subset FixS∩Fixg，finitepricep(z)。
J_g=alphaW+betaC，alpha,beta>=0,sum>0；lambda>=alpha+beta。
K=min_(y∈FixS,F_gy∈A)[J_g(y)+p(F_gy)+lambda d(x,y)]。
509无约束baseline L=J_g(x)+min_(z∈A)[p(z)+lambda d(F_gx,z)]。
Delta=K−L>=0。所有oldorders一起施加，不分别取各order最好y。

actualu=F_gx，w=W_g(x),c=C_g(x),b=(n−g)+。
H1=sum_gchaininversions(rankspan−1)=503/504的actualexcess；
R=w+b−c=nonroot strictprefix-min records>=0。
每conceptualchainadjacentinvertedtransposition(A,B)的rank-Cayley
距离2(A−B)−1；各initialchaininvertedpair恰swaponce，三角给
 d(x,F_gx)<=w+2H1。
选baseline达到min的z作可行y=z（其W0/C=b），pricep抵消，得到
 0<=Delta<=2lambda H1+(lambda−alpha−beta)w+betaR。
界不乘oldorders/divisor个数，来自同一actualpass的共同费用库存。
lambda=sum时：moves修正<=2H1；C修正<=2H1+R；W+C/2d修正<=4H1+R。

**正向exactgates**：moves且H1=0时Delta0，任意oldS一起成立，即使
canonical509lift不可行也有别的最优reference；若所有oldgenerators
都是g倍数且x持S，canonicallift逐chainrelativepattern保证持S，
所有weights的Delta0。后者不应推广任意nondivisorconstraints。

actualhistory下sum Deltat_moves<=2sum H_(g_t,1)(x_t)，一次付全部
oldconstraints，但activatedH1总量仍未证小。不能把它当initial
monotoneclock，也不能删除504 gross-minus-refund符号后报净改善。

## §510(2)：exact colored-old-ideal DP

固定targetz，S/g皆真实有序。按numericrank t递增选择其sitei。
已放sitesI必须是oldpositionposet ideal（edgesi->i+s，s∈S）。
nexti未用且所有oldpredecessors(i−s)已在I，并满足
i modg=pos_z(t) modg。此fixedrankcolorword保证最终每gchainkeyset
等于z，故F_gy=z。所有可行oldfiberpermutation与路径bijection。

U为剩余sites除i；stepfees
 w_i=#j∈U,j<i,j modg=i modg；
 c_i=w_i+1{I含某j<i同gchain}；
 d_i=#j∈U,x_j<x_i。
sumw为较小endpointchaininversions；sumc用initialprefixrecords
精确还原actualC（包含roots）；sumd逐pairrelationdisagreement计一次。
V(I)=minlegal_i[alpha w_i+beta c_i+lambda d_i+V(I∪i)]，terminal0。
deadstate=infinity，不能视0。返普通reference全持S并映到z，费用
可用独立literalinsertion重放；所有rank/background同一x/z，不重置。

q=min非vacuousoldgenerator；若无则q=n。oldideal在每qchain是
initialsegment，statebound M<=prod_(r<q)(ell_r+1)<=(ceiln/q+1)^q，
每state<=q个nextsite；其他oldorders/targetcolor只删states/edges。
bitsetprecomputation + O(qM)个transitionqueries，另计n-bit整数
运算成本；fixedq polynomial，不claimgrowingq高效。
state/recursion超限UNKNOWN/valueNone/refNone，target不持S/g则拒绝。
DP固定z；finiteA可分目标加price取min，不给exponentialtarget库免费oracle。

## Sharp共同源与comparison边界

n4,S3,g2：x=(0,3,2,1),z=(1,0,2,3)。actualw1/c2/b2/H1=1/R1，
u=id，d(u,z)=1。target全部fiber中持old3的只有z与(2,0,1,3)，
distance4/5，W0/1，C皆2。故K=2beta+4lambda、baselinealpha+2beta+
lambda，Delta=3lambda−alpha，恰等于jointbound。
movesDelta2、CDelta3、W+C/2dDelta5，所有项常数sharp。

任意q复制到physicalresidueclassmodq，sitekq+r放4r+x_k/z_k。
old3q/new2q，fiberkeysets不能跨modq；各residue用disjointrankinterval，
cross-residuerelations一致，所以sameoriginalarray上的W/C/d真实
可加。H1=R=q，Delta=q(3lambda−alpha)；moves2q/C3q/joint5q。
这是相容infinitefamily；exactDP访问5q+1states，n4..128七参数核过。

Hg1=0不免C：x=(0,2,3,1),同z,S3/g2，movesDelta0但CDelta1=R。
不能将moveszero-correctiongate套到actualcomparisons。

## 已通过核验

33136fullfeasiblefiber minima/independentliteralreference replays/
idealstatebounds；24852含C，1071positivecorrections；7121zeroexcess
movesexact、11476emptyconstraintsexact、15720divisibleconstraintsexact。
93带signedfiniteprice的allsubsetmultitargetminima；40条ONEactualinput
随oldconstraintsgrowth的累计纠正账；15largerfixedqcases、30actual
paidoldprefixentries；620record-onlycorrections。7sharpinterlaced
params；UNKNOWN、invalidtargetrejection、canonicalconstraintfailure均真触发。
finalverifier/register/aggregateexit0；frozen旧源未改/旧verifier未重跑。
Infiniteproof由note510.1–10的metric、candidate、idealbijection承担，
finitechecks不是asymptoticproof。新增未Lean。

## 下一实际研究方向

- 已解决的是oldconstraints共同修正的准确semantic/price接口，未证明
  fullschedule总activatedH1/R小。所有divisorconstraints在单pass
  联合处理仍不等于完成allatoms跨rank/residueoccupation。
- 下一步应把exactDelta（常远小于2H1）与503–505的exactlagshared
  clocks、lcmcredits、actualranktraffic结合，寻找time/schedule
  依赖的共同负载；不要简单把upper逐pass相加后叫matching。
- 可用fixedq solver观察哪些oldgenerators/canonicalconflicts确实
  产生Delta、是否可由同一jointlag/rankintervalclock一次付款。
- 如果改参考库或prices随time上调，仍须付actualreprice；不因单
  passkernelsharp而假设多passcanonical逐次lift合法。
- 原始INPUTmean只沿实际prefixlaw推送，不能把fixedtarget或code
  均匀当成uniformS_n。主次ACTIVE，独立root，无agents。
