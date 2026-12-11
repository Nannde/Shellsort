# Root continuation through §529

2026-10-16。本 goal turn PROGRESS：一般 retained semigroup 的全部
divisor cut 原子共同填充同一高度分布，实际 moves cubic upper，
nonunit-only 多循环、prime-product 无界证书改进和 arbitrary future-word
一次真实 inversion budget 已注册。主完整 ALL 合法 input-independent
fixed gap schedules 的 worst moves/comparisons matching 仍 ACTIVE。
Root 独立，不用子代理，不读 Lean 源码/高中导读。用户终止条件：
只有真正实质正向结果才可阶段结束，反向/勘误/复核不够；本轮是
positive upper/结构证明，不是完整 goal 完成。

## 权威状态与冻结

通过529，总账380，主文/README/roadmap/ledger同步。
safe aggregate174–529：1627 paired unique formula tags、1264 matching
file hashes，0controls/mismatches。新 verifier terminalexit0（5.4秒），
registration529 terminalexit0，最终aggregate terminalexit0。
无 live research processes，无530草稿/registration。

新 frozen：
- scratch-root-divisor-cut-insertion-envelope.md
- scratch_root_divisor_cut_insertion_envelope.py
- verify_root_divisor_cut_insertion_envelope.py
- scratch-root-divisor-cut-insertion-envelope-audit.json

scratch-root-register-529.py 已成功，永不重跑；所有 registered notes、
modules、verifiers、audits 冻结。Standalone verifier 会覆盖audit，勿例行
重跑。Safe pure imports、python verify_registered_sections_root.py 可。
此前 through528 checkpoint 解释528，through527解释518–527。

## 新529：任意 cofinite S 的全部 divisor 共享界

q>=2 retained in S；w_u 是modq Apéry最小元素，w0=0。
对residues1..q-1挑有理概率p_u，正支持与q共同gcd1。
alpha_u=1/w_u+1/w_-u；gamma=p alpha。
kappa=min_(d|q,d>1) [sum_(d不整除u) gamma_u]/d。
H=1/kappa；A1=sum p*w_u*w_-u/(w_u+w_-u)；A2=sum p*w_u*w_-u。
UI=H/6+A1/4+A2/(12H)+3(q-1)/4+(q-1)(q-2)/(12H)。
ALLfinite N、ALL ordinary S-held x：Inv(x)=W1(x)<=N UI。
只要q个Apéry值、全部divisors、概率向量，不枚举巨大rankideal graph。
支持不连通或资源不够返回UNKNOWN，无partial movebound。

### 全 divisor cut 精确定理，全参数证明

对非空真子集B，n_u(B)=#s inB使s+u不在B，F(B)=sum gamma*n_u。
n_u(B)=n_u(Bc)，F对称、平移不变、submodular。
选minimumcut中最小cardinality A，补集使|A|<=q/2。
不同平移若交非空，unionproper，uncrossing使intersection也minimum，
违反最小cardinality。故平移全相同或不交；0inA时A+a=AforallainA，
所以A是subgroup。循环子群dZ/qZ，sizeq/d，stepu若d整除u不跨出，
否则全部q/d条跨出。于是min_B F(B)=q*kappa，全部divisor atoms精确。
这是当前一个 retained q 的共同切割接口，不是主目标跨全部阶段的
divisor交通已解决。

### 共享高度测度与actual-moves cubic

同一真实rankstate counts a，beta_s=s+q a_s，Xuniformvertices。
选uniforms与p_u，插值beta_s到beta_s+u 得Y。每step是permutation，
EY=EX，Delta界[-w_-u,w_u]。任何regularheight对应cutB，密度
>=F(B)/q>=1/H，所有nonunit循环共用一个mean/分布，不独立居中。
VarX-VarY<=A2/6，Eabs(v-X)-Eabs(v-Y)<=A1/2。
528 continuum lemma得共同functional<=H/6+A1/4+A2/(12H)。
同528 Psi=(1/2-(q-2)/(2H))*M+sumcenteredbeta³/(6qH)，
ceilerror<=q-1；所有真rankedges f<=UI+DeltaPsi；ALLN初末Psi精确0。
单一unit循环p=1恢复528（38个exact恢复已核验）。

### 可验证 density-LP（不是actual cost exact optimum）

任意divisor概率y_d给所有residue混合的kappa upper：
max_u alpha_u sum_(d不整除u) y_d/d。
若candidatep达到该值，则最小H/最大density在所有residues混合中最优。
不等于UI优化，更不等于exactactualW/N。
S=<6,10,15>，w=(0,25,20,15,10,35)，
p3=9/25,p4=16/25（两者单独全nonunit），
kappa3/125，H125/3，UI116047/9000。
y2=1/25,y6=24/25在全部residues上给同值，证densityoptimum。
单独unit循环最小H175/2、UI38357/1680。真实actualmax仍不声称精确。

## prime-product 全参数正向族与无界证书收益

distinct primes p_i，k>=2，q=productp，h_i=q+q/p_i，S=<q,h_i>。
每个h_i单独nonunit，全部gcd1。u_i=q/p_i，D_i=1-1/p_i²，D=sumD_i。
p_(u_i)=D_i/D；w_ui=h_i，w_-ui=(p_i-1)h_i（模p_i证明不能更便宜）。
alpha_ui=1/(qD_i)，所有gamma_ui=1/(qD)。
任意d|q对应prime子集J，kappa_d=|J|/(dqD)；
(q/d)|J|>=2^(k-|J|)|J|>=k，d=q取等。
H=q²D/k，A1=q sumD_i²/D，A2=q²sum D_i²(p_i+1)/D。
给定primes后O(k)exact arithmetic，无q数组/2^kdivisor枚举；
素性检验费用单独计预算。

ALLN heldinputs：Inv<=N UI<=N(q²/6+2q+1)，无额外k因子。
任何unitresidue的S表示必须含每个h_i>=1，故w_u,w_-u>=sumh_i>=kq。
单unit循环H_unit>=kq²/2，其528型upper数值>=kq²/12。
新upper相对任意该单unitupper数值改进>=k/(2+24/q+12/q²)，随k无界。
这是**证书付款方式**比较，不是实际复杂度k倍lower，529UI也未匹配lower。
不把这个族的获取prefix O(kN scans)或moves算免费。

## arbitrary future WORD 的一次真实预算

经典普通Inv对实际inverted gap-chain adjacent交换drop>=1，
因此同一个S-held x、任意未来合法word Q（任意顺序/重复/趟数）：
WQ<=Inv(x)-Inv(output)<=N UI-Inv(output)，
CQ<=N UI-Inv(output)+BQ，TOTALQ<=2N UI+2BQ，BQ=sum(N-gap)。
若实际P取得S，则TOTAL_(P,Q)(z)<=TOTALP(z)+2N UI+2BQ。
不是把cubicPsi在不同坐标间免费传递；先共同入口取得globalordinary
inversion reserve，再一次控制整个真实后续历史，不逐阶段独立收费。

scaled dS可控制单dpass；未来整段gap都d倍数时同样用d-chain局部Inv总和。
若未来gap混合d-atoms，局部Inv可能再生，不能免费wholeword套用。
跨atom交通、prefix获取和成长schedule scans仍未解决。
N1空word，>=N空趟删除，真正executed gaps均合法。

## 新核验已过（不要重跑冻结verifier）

55weightedcutmodels/40830ALLsmallsubsets/11nonunitonlycutmodels；
43独立coinDP Apéry值；5完整actualmodels（3全nonunitmixedsupport），
10593全部真rankedges，29915共同密度/插值checks；38恢复528。
1全部residue densityLPoptimum，1nontightdual识别。
46233小permutations中16476heldinputs/真实任意futureword histories。
63随机原始input的paidprefix+fullsuffix histories，9divisor-preservingwords。
5primeproductApéryfamilies/23显式divisors/34unitcertificatebounds；
7解析大参数families，最大q730bits(100primes)，无q数组。
4UNKNOWN无partialmovebound，6非法声明拒绝。

## 后续主目标

本轮不是只做反例/复核：新增joint实际upper、all-divisor精确cut和
不要求一个互素gap的构造式sharedcertificate。下一步把density
capacity/Apéry取得费用放进真正growthschedule，或加强当前cut
bound使initialunrestrictedentry也得到可付budget；不能继续把
conditionalentry当免费，也不能把不同stages sources加成commoninput。
跨scale/fullwordALLinput matching仍open，Poonen/Pratt主比较窗口不变，
move-only最终optimum不变。518–519内部uniform原始INPUT TOTAL
Theta(NlogN)状态不变，未Lean/外部审阅；不混随机WORD。
