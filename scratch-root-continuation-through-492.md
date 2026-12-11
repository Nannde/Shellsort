# Root continuation through §492

2026-10-16。上一goal turn为PROGRESS，本轮亦PROGRESS：§491的完整
all-N固定奇基数mean构造及§492的同源worst匹配已经证明、实现、验证
并登记。原ALL-schedule objective未缩小，goal ACTIVE；没有完成、
暂停或blocked。Root单独，不读Lean源码或高中生导读，新增未Lean。

## 权威登记与安全续接

- Main `scratch-chebyshev-prime-weighted-critical-refresh.md` through492。
- Ledger `40-proved-results-and-prior-art-ledger.md` through343。
- README/roadmap同步到492。
- `scratch-root-sections-174-492-audit.json`：1273paired unique tags，
  1149matching hashes，zero controls/mismatches。
- 所有注册脚本through492已成功，禁止重跑注册。
- 登记verifiers/audits/algorithms冻结，standalone可能重写audit，不常规
  重跑。安全aggregate：python verify_registered_sections_root.py。
- 新verifiers均terminal exit0，没有运行的研究进程。无493草稿。

## 原目标与已知baseline不可改写

ALL合法、输入无关fixed gaps，任意order/repeats/passcount，worst
moves/comparisons matching。Poonen §164 comparison lower排除worst
NlogN，但到Pratt O(Nlog²N)的gap未闭。Moves lower187为NlogN，不能
从comparison减掉不受控scans得到moves lower。

次方向为uniform ORIGINAL INPUT expected TOTAL NlogN是否可达，
包括moves、key comparisons、deterministic scans；不等于random WORD。
用户要求反向/反例/模型勘误不能结束任务；partial positive不等于goal
完成。文件goal addendum保留硬continuation rule。

## §490之前的关键信息

完整细节见through490。§486/487两处文字错误已由§488纠正：boundary
indicator用A_b+(i modg)>=g；global输出补rank offset；R>=0需真q-held
与interval-upset kernel；原487audit未直接测V/R/flux，488补核并保存
before-488快照。不能复用错误陈述。

§488相邻numeric ranks首次合流时间原子差：
  deltaW=s delta_j, deltaC=s chi delta_j, deltaJointE=2s eta delta_j。
整word全time l1差由initial rank edit distance一次支付；对physical
block compression该距离=initial Cross，不给每band重复收费。
§489uniform Fix(k) exact cut mean与geometric共享预算O(kN)有效，
local block law不许uniform reset。§490给任意slice的真实binary
run-fiber law及clipped-global-bridge W/C/E均值，O(nN|word|)整数运算。
它补计算缺口，不提供asymptotic small occupation bound。

## §491：完整fixed odd-radix构造及真平均leading优化

b>=3为固定奇数，P_(b,N)=全部b^j<N递减。
G_(b,N)包含全部2^a b^j<N，按a递减、同a内j递减；所有g合法，
N1空word。各a-column前2d-order已真实建立，故每个d-residue node
的two children已完成，该column为pure-b binary merger。完整allN
排序，node sizes不齐只多vacuous gaps，不实际padding。

纯b的actual action H_b(e)=balanced base-b digits的absolute sum。
每digit均值D_b=(b²-1)/(4b)，period discrepancy<=s*b^(j+1)，s=(b-1)/2。
483桥系数moments+weighted Abel+高位tail预算给
  E_(uniform Fix2(N)) W_P = (b²-1)NlnN/(16b lnb)+O_b(N)。
actual chain MIN records R_g<=2g，C=W+Nt-sumR，不用C=W+scan。
true original uniform node pushforward与same-history sum给full means：
  EW = (b²-1)Nln²N/(32b ln2 lnb)+O_b(NlnN)，
  EC = (b²+16b-1)Nln²N/(32b ln2 lnb)+O_b(NlnN)，
  scan = Nln²N/(2ln2 lnb)+O_b(NlnN)。
原始children取得费用全包含，任意N。

固定奇基数family的leading最优：mean C选11，mean W+C选7，mean W选3。
对于非负fixed weights alpha/beta/gamma的W/C/scan，leading coefficient
为[(alpha+beta)(b²-1)+16b(beta+gamma)]/(32b ln2 lnb)。
优化有exact rational log intervals及导数尾部单调性证明，不是finite
search猜想。固定b的O_b不能给growing b(N)免费调用。

b11 meanC coefficient37/(44 ln2 ln11)=0.505933428，483 b3为
0.766031944（相对此baseline降约33.95%）。b7 meanW+C coefficient
13/(14ln2ln7)=0.688441548；不声称文献最佳常数/新global复杂度阶。

Frozen files:
- scratch-root-odd-radix-grouped-schedule.md
- scratch_root_odd_radix_grouped_schedule.py
- verify_root_odd_radix_grouped_schedule.py
- scratch-root-odd-radix-grouped-schedule-audit.json

Audit491：135888digit/fold identities，21762uniform binary histories，
277398alloriginal fullwords，48exact W means/48actual C means，576
larger all-N sorting histories，6432record/worst bounds，24period means，
120Abel checks，3有理leading optimality证书。

## §492：同一fullword的exact worst moves与锐两项渐近

merger exact V_b(m)=max_j[T_b(j)+(m-j)H_b(j)]，T=sum_(e<=j)H_b(e)。
T=D_b jlog_bj+O_bj，H<=s log_bj+O_b1，delta=s-D_b=s²/b>0。
选j=(b^k-1)/2~m/logm给lower；upper分j<=m/logm与u=jlogm/m>1，
后者用sup_u(s lnu-delta*u/2)<infinity。于是
  V_b(m)=s*m*(log_bm-log_blogm)+O_b(m)。

完整word worst moves exact=sum_actual nodes V_b(floor(node_size/2))。
ONE original attainer：每parent选binary maximizing target
B^j(AB)^(m-j)A^(j+epsilon)，以其真实even/odd rank sets嵌入两个
child hard patterns，递归到底。所有child maxima与parent target在
同一个输入上实现，任意N与unequal children有效。

令L=lnN：
  maxW=(b-1)NL²/(8ln2lnb) -(b-1)NLlnL/(4ln2lnb)+O_b(NL)。
actual records give maxW+Np-2sumg <= maxC <= maxW+Np；lower用上述
同一个moves attainer，无独立C/W maximizer相加。因此
  maxC=(b+3)NL²/(8ln2lnb) -(b-1)NLlnL/(4ln2lnb)+O_b(NL)。

在固定odd-radix这个family内，worst C leading选b5（约0.896396829），
b3约0.984898214（相对改进8.99%）。worst moves与W+C leading选3。
mean C的b11与worst C的b5不同。没有声称finite N精确最优b恒为5。

Frozen files:
- scratch-root-odd-radix-worst-stitching.md
- scratch_root_odd_radix_worst_stitching.py
- verify_root_odd_radix_worst_stitching.py
- scratch-root-odd-radix-worst-stitching-audit.json

API full_worst_source输出ONE original与exact value；source cap超限
UNKNOWN，无伪造optimal source。Audit492：28236allbinary histories，
56exact merger maxima，184932alloriginal histories，32exact fullmove
maxima，742较大same-original recursive sources/records sandwiches，
63balanced extreme sources，3leading optimality证书，1UNKNOWN。

## 下一主线，不允许用常数优化取代最终渐近任务

491/492给了实际full sorting algorithms的正向常数改进与指定family
的matching upper/lower；其complexity order仍Nlog²N。固定binary
completed barriers无法完成次方向NlogN，且这些结果不排其它任意
interleaving/growing arity words。

若要推进upper阶，需真正跨层混合或growing arity，并用同一history
的Green/atom/rank-residue occupation控制，而不是继续只换固定b。
固定b证明的O_b误差不能在b(N)处当uniform；下一变参数研究必须实付
weighted digit error/high tails/records/all nodes取得费。主ALL-schedule
matching与次uniform-original TOTAL仍未解，不是blocker，继续ACTIVE。
