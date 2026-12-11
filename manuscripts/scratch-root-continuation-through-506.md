# Root continuation through §506

2026-10-16。当前 goal turn PROGRESS：新增正向、all-input成立的
actual Bellman付款势与参数无关固定共振connector，已登记并核验。
主ALL-schedule worst matching、次原始uniform INPUT expected TOTAL
NlogN均仍OPEN，goal ACTIVE。不得complete/paused/blocked作检查点。
独立工作，无agents，不读Lean源码/高中生导读，新增未Lean。
无blocker、无live processes，全部exec已终态exit0。

用户硬规则保留：反向结果/反例/修正/候选排除不能单独结束对话；
只有实质正向结果才可结束当前研究回合；partial positive不能完成goal。
上一回合行政核实goal规则是NO-PROGRESS，本轮已通过新定理与实现推进。

## 权威登记及冻结

- Main through506，ledger357，README/roadmap同步506。
- scratch-root-sections-174-506-audit.json：1400 paired unique tags，
  1194 matching hashes，zero controls/mismatches。
- registration through506全部成功，永不重跑。
- 登记note/modules/verifiers/audits冻结，standalone verifier会重写audit，
  不常规重跑。safe aggregate: python verify_registered_sections_root.py。
- 最新506文件stem parameter_free_resonance_connector；note/audit为
  scratch-root-parameter-free-resonance-connector*.md/json。
- through505继承详细503–505，through502继承更早499–502；更早证明边界
  仍适用。未读具体Lean源码，未声明新增Leanverified。
- 旧unregistered optimal_rank_cap_budget实验此前曾被称“506 experiment”，
  它仍未登记；现在真正注册的§506是本checkpoint的connector/envelope。
  不混淆、不覆盖旧实验、不重新报告其“胜过harmonic”作复杂度进展。

## 继承主次目标和已有上、下界

ALL input-independent合法fixed gap words，任意order/repeats/pass count。
Poonen worst C lower Omega(N(logN/loglogN)^2)，Pratt upper Nlog²N，
matching仍open。§187 unrestricted moves lower NlogN。
§496 allN固定word的原始uniform INPUT TOTAL mean O(Nlog^(3/2)N)，
prefix/children/C/scans全付，离线exact synthesis可极慢；非高效合成定理。
WORD随机与INPUT随机不混，§506没有改进这个全排序mean阶。

## §506三个实质正向结果

### 1. 整词带费Kendall收缩

d(x,y)=相邻NUMERIC rank relabel的Cayley距离，等于physical pair
大小关系相反的对数。复用307首次同链合流：任意fixed完整word Q
  abs(W_Q(x)-W_Q(y))+d(F_Qx,F_Qy)<=d(x,y)，
  abs(C_Q(x)-C_Q(y))+d(F_Qx,F_Qy)<=d(x,y)。
相邻边未合流时费用差0/outputdistance1；合流后outputdistance0、
Wdiff±1/Cdiff0或±1。沿最短rank路径三角即得。不是把两个独立
nonexpansive界拼成错误预算；剩余距离确实退还。覆盖任意n/gapword。

### 2. 参数无关的异质dyadic参考库与固定connector

H>=1,N>=2H。左右physical半区同样划成块n_b=t_b q_b，q_b为2幂，
含q1。各块用disjoint consecutive rank intervals按b升序，local两侧
来自q-major y_(u q+r)=2t(q-1-r)+u,u0..2t-1。额外[2H,N)高序tail。
全部这样的Y_H有限库，包含identity（q1/tH单块）。

p=ceil log2H，U_H=(H+2^(p-1),...,H+1)，H1为空。
同一word不依q/块边界/真实input。对每个参考y：
  W_U(y)=M(y)/2<=H/2，M=sum_(q_b>=2)n_b；
  C_U=B_U=p(N-H)-(2^p-1)。
跨块可用gate仅b<c，ranks ordered；块内先前较大powers是q倍数
真的inert，到q/2由418清空全部block macro，后续全inert。尾保持。
所以任意固定macro suffix Z（g in[H,2H)，任意order/repeats/长度）
W_UZ(y)=M/2、C_UZ=B_UZ，全部macroorders已held，非全array sorted。
参考都H-sorted；allg>=2H也held，可真先执行，scans计入。

### 3. 可重优化、可精确算的整轨道付款势

stage j沿同一个U_H prefix：y_j=actual F_prefix(y)，R_j(y)为未完成
中央pass的参考剩余moves。suffix期间y_p固定、R0。
  Phi_j^(alpha,beta)(x)=min_(y inY_H)[beta R_j(y)+alpha d(x,y_j)]。
记Psi=Phi11、eta=Phi10、T=Phi21。对actual当前g/W=w/C=c/B=b：
  w+Psi_next(F_gx)<=Psi_current(x)，
  c+eta_next(F_gx)<=b+eta_current(x)，
  w+c+b+T_next(F_gx)<=2b+T_current(x)。
先固定current最小参考，下一步reopt只降；付费收缩保证，不靠重置。
terminal residual refund保留：
  W<=Psi0(x)-eta_p(output)，
  C<=B+eta0(x)-eta_p(output)，
  W+C+B<=T0(x)+2B-2eta_p(output)。
actual H-prefix等reference-fixedpasses可在stage0同样实付，未藏prefix。

DP：块[s,t)、dyadic q|(t-s)，由该块stagej的实际reference rank顺序
读当前x，算insideInv；跨block的Cross(s,t)只依s,t/currentx而非以前
怎样切。D[t]=min_(s,q)[D[s]+alpha(Cross+insideInv)+beta remainingfee]。
尾项alpha*(Inv(x)-Inv(x[:2H]))。二维row-pair sums预处理Cross。
候选数<=2H²，每候选mergeInv O(HlogN)，总O(H³logN+NlogN)，空间H²+N。
返backpointer普通参考排列，所有connector checkpoints的minimum均exact，
不枚举exponential library。**计算proof potential不是sortingruntime**。

对全部参考y，Psi0(y)=T0(y)=真实W=M/2，sharp；不是仅一个finitefixture。
单块E_H、H2幂：Psi0=H/2 vs Inv=3H(H-1)/2，改善factor3(H-1)无界。
H43异质(8,3),(2,4),(1,3),(4,2)：U75,59,51,47,45,44；
实际W0,0,0,12,4,4，总20；C=B195。

任意真实prefix P的entry z，必须计W_P/C_P/B_P，然后
W_PUZ<=W_P+Psi0(z)，C_PUZ<=C_P+B_UZ+eta0(z)，
TOTAL_PUZ<=TOTAL_P+T0(z)+2B_UZ，仍可保终点退款。

## 506 audit

516sources/384heterogeneous、25014fullbandorders、2853独立literal/
chaininversion crosschecks、9288suffix passes；46326噪声wholewords、
46106distance crosschecks、94252带费metric contractions、220真paid
arbitrary prefixes、155 nonvacuous older passes。408DP minima对完整
参考库穷举、924actualBellmansteps、101重新选参考、148正terminal
refund；154paid H-prefix Bellman和154整词退款账。6sharp2幂family。
拒绝reference-moving prefix冒充free。最终verifier/register/aggregate
全部exit0。有限sample只核实现；allsize由note506.1–11证明。

## 必须保留的边界与下一步

- 新势适用于任意actual input，但还没有对某个完整fixed全排序word
  证明所有actual entry值的小worst阶或uniform-INPUT mean阶。
- 参考库不是全部q-sorted image；不覆盖全部divisor atoms，419/420
  generic closure必要support仍有效。U_H不是任意input全排序word。
- 自由reopt只在**同一固定参考库的同一actualpushforward**内成立。
  任意跨scale换库/改weights不能免费；须证transfer或付entry增量。
- 不把heterogeneous fixed disjoint rank intervals当任意真实rank混合。
  后续要扩张参考库并保持可算性/低reference费，或控制已付前缀后
  到这个库的actual距离。不能把每band独立最大值当sameinput总费。
- 对smallgap suffix/scans的全部付款仍缺全局quantitative bound。
  496平均TOTAL保持；505 exactlag共享clocks仍是可并用的接口。
- 建议下一研究：用full-rank/residue实际stock证明某种便宜paidprefix
  后的Phi entry预算；或把参考库扩展为可付费的非dyadic/multi-rank
  interleaved库，并在同一wordactualorbit上保Bellman/DP。
- 本轮的正向结果是实际可构造/可计算/逐趟成立的势与无限族sharp，
  不是主ALL-schedule matching解决。goal保持ACTIVE。
