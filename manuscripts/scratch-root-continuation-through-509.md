# Root continuation through §509

2026-10-16。当前goal turn PROGRESS：509任意完整长链pass的
等W/等C/等Kendalldistance前像、weighted min-plus exacttransport、
多子块整词语法势及infinitefamily渐近严格改善已登记。上一508
也是PROGRESS。主ALL-scheduleworst matching与次原始uniform INPUT
TOTALNlogN仍OPEN，goal ACTIVE。不得checkpointcomplete/paused/blocked。
Root独立，无agents，不读具体Lean源码/高中生导读，新增未Lean。
无blocker/liveprocess；所有最终exec已终态exit0。

用户硬规则继续：反向结果/反例/模型修正/候选排除不能单独结束
对话；只有实质正向结果可结束当前回合，partialpositive不完成goal。
本轮是全链等距transport+expandedpaidgrammar的正向结果。

## 权威状态和冻结

- Main through509，ledger360，README/roadmap同步509。
- scratch-root-sections-174-509-audit.json：1433paired unique tags，
  1203matchinghashes，zero controls/mismatches。
- registration through509全部成功，永不重跑。
- registerednotes/modules/verifiers/audits冻结，standaloneverifier常
  重写audit，不常规重跑。safeaggregate python verify_registered_sections_root.py。
- 509文件stem chain_fiber_grammar_envelope；note/audit为hyphen版。
- through508继承allwordmatchinggrammar/sparseforest；through507
  继承506/507macroreference，through505继承503–505sharedclocks。
- 旧unregistered optimal_rank_cap_budget实验保留未注册，不能把
  “胜过harmonic”当新突破。新506–509是已登记的不同source结构。
- 主目标完整，未缩为本语法/个别fixedwords/sourceclasses。

## 已知complexity boundaries保持

Poonen worst C lower Omega(N(logN/loglogN)^2)，Pratt upperNlog²N，
matching仍open；187 unrestrictedmoveslowerNlogN。
496 allN固定word原始uniform INPUT TOTAL O(Nlog^(3/2)N)，W/C/scans/
children/prefix全付；离线exact synthesis可极慢，非高效合成定理。
509没有改该全排序mean阶。WORD随机、reference随机、原始INPUT
随机三个概念严格分开。

## §509(1)：任意完整g-pass的canonicalfiberlift

普通rankpermutationsx/z同长n，z真正g-sorted，g>=1。每gchain
sites升序i_j，按x数值排序这些sites为a_j；令y_(a_j)=z_(i_j)。
于是每条chain的x/y relativepattern完全相同：
  F_gy=z，W_g(y)=W_g(x)，C_g(y)=C_g(x)，
  d_K(x,y)=d_K(F_gx,z)。
最后等式因为同一chain-sorting sitepermutation pi同时使pi x=F_gx、
pi y=z，commonphysicalrelabel不改unorderedpairrelationdistance。
所有unequal/longchains和vacuousg>=n包含，非periodicpadding。

对J_g=alpha W_g+beta C_g，alpha,beta>=0，lambda>=alpha+beta，
任意nonempty A⊆Fix(g)、finitepricep(z)，有exact
 min_(y:F_gy∈A)[J_g(y)+p(F_gy)+lambda d(x,y)]
 =J_g(x)+min_(z∈A)[p(z)+lambda d(F_gx,z)]。
lower用506分别W/C的chargedmetric+nonexpansive，upper用同一个
canonicaly同时保fees/distance，不合并独立极值。
lambda阈值sharp：x=(0,2,1),g1,zid；xW1/C3，idW0/C2，distance1。
lambda<alpha+beta则选id左侧<=2beta+lambda<alpha+3beta右侧。

**canonical lift不保任意额外retainedorders**：x=(2,0,3,1)、
z=(1,0,2,3)均2sorted，z还3sorted；L3(x,z)=(3,0,2,1)不2sorted。
leftdomain不能无证限制Fix(S)，也不能对多pass prefix随便逐次lift。

## §509(2)：全链多子块库Rplus与整词付款势

保持508terminal/skip/free rankseparatedsplit。新root对所有g<n：
任意composition n=suml_b、每l_b<=g，选suffixQ'的childreferences，
取rank-separateddirectsumpostz。每g-edge跨child，故z真实g序。
允许z的ALLchainpermutationpreimages，rootfee实际Wg(y)+childactualfees。
Q真正排序每reference，outputactualclosure保持。508二子块matching
root均含于此（两childsize<=g，swapmask属于wholechainfiber）。
  R508(n,Q)⊆Rplus(n,Q)，F_gRplus(n,gQ')⊆Rplus(n,Q')。
非初始held图像假设，从全部ordinaryinput中构造合法参考。

Gplus_Q=min_ref[actualreferenceW_Q+d(x,ref)]。
  W_g(x)+Gplus_Q'(F_gx)<=Gplus_gQ'(x)，
  W_Q+Inv(F_Qx)<=Gplus_Q<=G508_Q<=Inv(x)。
跨所有scales只买一次distance，actualoutputclosure让reopt只省钱。
TOTAL<=2(Gplus−Invterminal)+2B，B=sum(n−g)+。
任意paidprefixP先付真actualW/C/B，再在entryF_Px引用Gplus。
选reference依x只是analysis，不改变input-independentgapword。

## §509(3)：factorial前像min化成exactsegmentationDP

u=F_gx，w=W_g(x)，c(s,t)=#i<s,j∈[s,t):u_i>u_j。
postrankseparatedpartition的distance精确为crossinversions+childdistance。
  D0=0，D[t]=min_(max(0,t−g)<=s<t)
   [D[s]+c(s,t)+Gplus_Q'(std(u[s:t]))]；rootvalue=w+D[n]。
这是exactequality，用全fibertransport消去prodchainlength!min，
不是把longchains当independentmatchings。free-splitbranch仍保当前t，
rootbranch消费pass变t+1。backpointer恢复postz后canonicalLift返普通y。
c表O(n²)，rootedgesO(ng)；整体reachablestates未证polynomial，
不能把局部rootDP阶当general求势阶。state/recursion超限UNKNOWN，
value/refNone。onepassfee用chainInv/recordcount等价计算O(nlogn)，
independentverifier用literalordinaryinsertion重放。

## 原始INPUT一次prefix的mean接口

X~Unif(S_n)，ell实际gchainlength，P_g=sum binomell2。
F_gX uniformFix(g)（constantfibers prodell!）。exact
 E_X min_(y:F_gy∈A)[W_g(y)+p(F_gy)+d(X,y)]
 =P_g/2+E_(U~unifFixg)min_(z∈A)[p(z)+d(U,z)]。
prefixW真付，不将后续任意prefix output重置成uniform。
E C_g=P_g/2+n−sum H_ell，scans(n−g)+。只onepasslaw，非终局meanupper。

## 无限族严格改善旧508势的渐近阶

n=4g，Q=(g,1)，四行rankinterval反序、各行内部递增：
x_(ug+r)=(3−u)g+r。Inv=6g²，第一g-pass各chainreverse4，真输出id。
actualwholeW=6g，C=10g−1，B=7g−1，TOTAL=23g−2。
新库root选四个lengthg identitychildren，整个x属于fiber，Gplus=6g
（自身upper与实际Wlower夹逼）。
旧508所有firstgmatchingroots局部blocksize<=2g，free-splits真rank
separated；identity大block也能细分。任何oldref因此可按有序rank
blocks length<=2g分割。x跨blocks的inversions都贡献distance，内部
最多sum binoml2<=n(2g−1)/2，所以
  G508(x)>=6g²−n(2g−1)/2=2g²+2g=n²/8+n/2。
故同一个Q和同一个无限x族上oldOmegaN²→newexact3N/2，actualTOTAL
也linear全付；不是仅sample常数改善。n64：old1056/new96，W96/C159/B111。
该word对ALLx排序，但全inputworst/原始mean未获linear上界。

## Audit与修正记录

5912independentordinarypasschecks、5571canonicalW/C/distanceisometries、
22284fullfiberweightedexactminima（16713含C）、14originaluniform
pushforwardmean、27exactoriginalCmean、3sharpdistancepricechecks。
70smallgrammarwords，4695allreferencesliteralwholeword回放/closure，
636allcompositions/allfactorialfibers exactminima、772actualBellman、
816oldlibrarydomination、180paidarbitraryprefix、299positive terminalrefund；
8infinitefamilyparams，UNKNOWN和retained-orderboundary实际核。
新增sharp例初稿误以n2能检验C阈值，检查失败后已改n3leadinglow
例并完整重跑；主要transport/grammar推导未变。frozen旧源未改。
finalverifier/register/aggregate全部exit0。allsize由note509.1–11证明，
非finite extrapolation。新推导未Lean。

## 下一研究仍保主次完整目标

- 新root已覆盖所有chainlengths，不等于覆盖全部divisoratoms或
  postroot任意rankinterleavings；rankseparatedsegmentationprice仍可大。
- 下一核心：已付prefixactualentry下，证明rootD[n]或某种更广
  gsortedtarget库的共同occupation预算小；与503–505共享clock/Abel
  atomoccupation相接，而不是分别给每stage最好source。
- 若加入retained-orderconstraints，必须检查canonicalpreimage仍属
  原image，或实际付可行preimage距离修正；不能直接用509.3无约束式。
- 有限exactDP可用于小N定位需要哪类postpartition/targetprice，
  但最终schedule量词、allN/stitching和comparison/scans付款不能缩。
- 496平均阶保持，reference/WORD随机不同于原始INPUT。goalACTIVE。
