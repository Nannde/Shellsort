# Root continuation through §513

2026-10-16。当前goal turn PROGRESS：513各chain独立真实insertion
进度的联合repair证书、exactforest/path/cycleDP、singleoldgap
polynomial求解与同时严格改进511/512的无限族已登记。
上一511–512也是PROGRESS。主ALL-scheduleworst matching、次原始
uniformINPUT TOTALNlogN仍OPEN，goalACTIVE；不得以checkpoint
complete/paused/blocked。独立root，无agents，不读具体Lean源码/
高中生导读。新增未Lean。无blocker/liveprocess，最终exec全exit0。
用户硬规则保留：negative/反例/纠错不能单独结束对话；只有实质
positive可结束当前回合，partialpositive不完成最终goal。

## 权威状态/冻结

- Main through513，ledger364，README/roadmap同步513。
- scratch-root-sections-174-513-audit.json：1475pairedunique tags，
  1215matching hashes，zero controls/mismatches。
- registration through513全部成功，永不重跑。
- registerednotes/modules/verifiers/audits冻结，standaloneverifier常
  重写audit，不常规重跑。safeaggregate python verify_registered_sections_root.py。
- 513文件stem multilevel_chain_fiber_repair；note/audit用hyphens。
- through512详细继承511–512的prefixrepair/binarychainchoice/mincut。
  through510继承509canonical/fullchaingrammar与508整词势；更早
  503–505sharedclocks和496平均upper继续有效。
- 旧未登记optimal_rank_cap_budget实验继续未注册，与新506–513分开。
- 原ALL-schedule/全部divisor/rank×residue义务不缩为当前repair库。

## complexity boundaries保持

Poonen worstC lower Omega(N(logN/loglogN)^2)，Pratt upperNlog²N，
matchingopen；187 unrestrictedmoveslowerNlogN。
496 allN固定word的原始uniformINPUT TOTAL O(Nlog^(3/2)N)，全部
W/C/scans/children/prefix付过；离线exact synthesis可极慢，不是
高效uniform合成定理。513未改全排序mean阶。WORD随机、reference
随机与原始INPUTlaw三个概念分开，不能偷换。

## 必要继承接口

509canonicalv=L_g(x,z)，targetz真g序：F_gv=z，Wg(v)=Wg(x)，
Cg(v)=Cg(x)，d(x,v)=d(F_gx,z)；不自动持oldorders。
510exactold-compatiblefiberkernelK与unconstrainedbaseline
L=alphaWg(x)+betaCg(x)+lambda d(F_gx,z)，lambda>=s=alpha+beta：
0<=Delta=K−L<=2lambdaH1+(lambda−s)W+betaR。
H1为actualrankexcess，R=W+(n−g)+−C是真非根prefixminrecords。
510fixedqcoloredidealDP是exactK，其他repair算法不是exactK。

511同步source/reference的globalstandardinsertioneventprefix，首次
reference持全部oldorders时停止，upper sigma=2lambdaE+(lambda−s)k+
beta rho；terminalunusedstock精确退款。512允许fullgchain任意
subset，全oldedges精确成force/cover/implication；双份mincut给
chainweightoptimum二倍证书，不是fiberDelta的二倍近似。两者各返
ordinaryfeasiblereference，不能混各自不同witness的terms。

## §513：所有localchainprefixprogress共同选择

q=min(g,n)条非emptychains，每r独立跑sourcex/canonicalv相同的
真实ordinaryinsertion成功事件，记录k=0..W_r全部checkpoint：
X_r(k)/Y_r(k)保实际numericlabels，E_r(k)=selectedrankspan−1之和，
rho_r(k)=所选root-reaching交换数，正是recordloss。
独立progressvector kappa给完整X^k/Y^k。不同chains事件可交换次序，
每个localprogress仍是真实localinsertionprefix；它不一定是global
insertionprefix，不把partialstate冒充completepasscheckpoint。

Wg(Y)=Wg(x)−sumk，Cg(Y)=Cg(x)−sumk+sumrho，F_gY=z。
d(X^k,Y^k)=d(F_gx,z)，H1(X^k)=H1(x)−sumE，R(X^k)=R(x)−sumrho。
进度cost c_r(k)=2lambdaE_r(k)+(lambda−s)k+beta rho_r(k)，非减。
所有oldorders真可行时Omega(kappa)=sumc_r给
 0<=Delta<=candidateactualprice−L<=Omega(kappa)。
剩余coarseOmega(full)−Omega(kappa)真同source库存退款。
**加和的是certificateweight，不是actualrankdistance分解**；
actualdistance含crossrank/chainjointterms，不擅自说它也按chain可加。

### Joint oldconstraints与residueinteractiongraph

oldedgei->j：samegchain时对其localprogress给一元domainD_r；
differentchains时给paircompatibilitytableB_rt(k,l)，同一pair上
全部oldedges一起检查，含新生conflicts。中间chainprefix可能破坏
samechainoldorder，即便initial/final满足，故unary不能略。
feasible iff每k∈D且全部B真，allfull总可行。定义Omega*=min Omega。
511firstglobalstop限制到每chain正是localprefixvector，weight恰sigma；
512binarysubset对应k0/W_r，weight恰Theta。故
 Omega*<=sigma511，Omega*<=Theta512*<=Theta512cut。
这不保证新选reference的actualcandidateprice一定更小（triangle
松弛不同），若需更尖upper，实际重放三个witness后取最小price。

interactiongraph顶点g-residues，oldedge跨pair则连边。每connected
component包含在moddclass，d=gcd(g,S)，S空d=g；finiteboundary
可进一步拆分，不claim恰等moddclasses。Omega按componentsexact
求和，因为所有constraints在组件内，samex/z的各chainkeysdisjoint，
可同时拼回ONEordinaryreference；不为组件独立重选source。

### Exact求解的正向范围

forest：tree message M_r(k)=c_r(k)+sumchild mincompatible M_t(l)。
不可行conditionstate∞，backpointer返回fullprogressvector。
令m_r=|D_r|，b_rt为pair上的oldedges数，直接按oldedge核compat，
工作O(sum m_r+sum_edge m_r*m_t*(1+b_rt))，所有m<=W_r+1=O(n²)。
存fullchaintraceO(sumell_r(W_r+1))<=O(n³)，显式budget。
因此forestinteraction对growingg仍polynomialexactweight求解。

**只有一个oldgap h时**，edge是r↔r+h(modg)cyclicshift的子图，
degree<=2，每component path/cycle/isolatedvertex。path同treeDP；
cycle在最小domainanchor上逐levelcondition，把cycle切path并核
closingedge，最多多乘anchor domainsize。components分别求解，
不取cycleanchors的指数Cartesianproduct。任意singleoldgap/n/g
由此有polynomialexactprogressweightalgorithm。

一般multipleoldgaps可有高treewidth，currentAPI仅对显式受限
Cartesianstates完全enumerate，超限UNKNOWN/value/refNone；trace
storage、forest/paircompatwork也各自受limit。没有一般graph
polynomialclaim，不把此局部求值结论当sortingruntime。

## Infinitefamily同时严格胜过511和512

偶m>=2，ell=6m+4，payloadp_(3u+r)=rm+u，u0..m−1/r0..2。
evenlocalcomponenta=payload+升序tail至ell；oddcomponentb=
id_(3m)⊕(0,3,2,1)⊕payload。a'=F2a，b'=id_(3m)⊕(1,0,2,3)⊕F2payload。
全array x_even=a、x_odd=ell+b，z_even=a'、z_odd=ell+b'；old6/new4。
source持6/target持6&4，parity用disjointrankinterval。
canonical唯一oldconflict在odd中间base，globalresidue3第一个
success是base3>1，前面lowprefix使rho0。levels(0,0,0,1)即修好
全部oldorders，selectedW=E=1/rho0，movesweight2且actualgap2。
任何feasiblevector必须k3>=1（另一base端点在其chain轨道始终不动），
首eventcost2，故Omega*exact2。

511globalprefix必须等中间baseevent，之前even前置payload的所有
events已发生，sigma511>=2(1+H1(payload))>=2+m³/32（m8倍数）。
512binarychoices必须整选chain3，后置oddpayload在该chain上有
H1>=m³/64，所以Theta512*>=2+m³/32。两旧证书同时立方，新exact2。
interaction恰两条disjointedges(0,2),(1,3)，是forest。
auditm2/4/8/16真实forestoptimizeexact；m32只重放explicitlevels
并由解析证明opt，不伪造第二次globalmin。N392/m32旧两证书45602，
新2。sourcepayload本身actualsortingmoves仍付，非全sortingcheapclaim。

## 已通过核验与登记

14528independentchaincheckpoints；6812alllevelsfeasibility等价，
6384ordinaryfeasiblereference重放。3008exactprogressminimum对
Cartesian穷举一致：2576forest、336pathcycle、96generalbounded。
3008与510exactkernel区间，5candidate真非fiberoptimizer；3008
511prefix包含、117936个512binarychoice包含、1664sameinputcomponent
minimumdecompositions；70largersingleoldgappolynomialcases，33
ONEactualold-growthhistory累计账。trace/forest/cyclicUNKNOWN真触发。
5sandwich参数、4strictsimultaneousimprovements，finalverifier/
register/aggregateexit0。frozen旧源未改/旧verifiers未重跑。allsize
由note513.1–11证明，不把这些samples当渐近依据。新增未Lean。

## 下一研究义务

- Omega*数值或全word累计量尚无matching阶bound；polynomial求值
  不等于smallcost。所有gaps固定inputindependent要求保持。
- 目前进度reference库仍是每chain同一个sourceinsertion轨道的
  prefixes，非所有oldfiber；exactK、minimumprogressweight、actual
  candidateprice三个量继续区分。
- 下一可把paircompat图上的message/dual或所选prefixevents，与
  503–505exactlag共享clock、rankspanrefund和actualAbel/Carleson
  occupation相接，研究哪些actualoldconstraints使cost可跨time共享。
- 若需要multipleoldgaps更丰富图，可用treewidth/elimination或
  明确relaxation，但不得免费声称所有retainedorders的图都低width。
- 多targetkernel须选同一baseline-min目标；新算法不提供免费
  exponentialtargetoracle。prefixW/C/B和全部scan费真实支付。
- 原始INPUT law必须沿真实prefixpushforward，不resetuniform。
  496平均TOTAL界保持，主次goalACTIVE，无agents。
