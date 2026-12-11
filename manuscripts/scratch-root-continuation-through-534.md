# Root continuation through §534

2026-10-16。本 goal turn PROGRESS：uniform 定量 coarsening factor、
exact positive vector/foreign-rank remainder、旧负储备部分吸收、
global/joint CRT到全部frames传播、一次共同尾部预算已登记。
主完整 ALL合法 input-independent gap schedules 的最优 matching
仍 ACTIVE。独立，不用子代理，不读具体Lean/高中生导读。
用户条件：只有实质正向成果可阶段结束，反向/复核本身不够；
本轮是新uniform positive theorem，不是完整goal完成。

## 权威状态、冻结、进程

通过534，总账385，主文/README/roadmap/ledger同步。
safe aggregate174–534：1673paired unique tags、1279matching filehashes，
0controls/mismatches。最终新verifier terminalexit0（5.2秒），
registration534 terminalexit0，aggregate terminalexit0。
本轮probe90552(N到8强coarsening穷举)已terminalexit0，所有probe
及verifier均已结束，无liveprocess，无535草稿/registration。

新 frozen：
- scratch-root-quantitative-coarsening.md
- scratch_root_quantitative_coarsening.py
- verify_root_quantitative_coarsening.py
- scratch-root-quantitative-coarsening-audit.json

scratch-root-register-534.py已成功，永不重跑。所有registered notes/
modules/verifiers/audits冻结。standaloneverifiers往往覆盖audit，勿
例行重跑。Safe pure imports、python verify_registered_sections_root.py可。
through533/532/531/530保留更早详细接口。

## 核心uniform正向定理（全N、不要求divisors整除N）

沿532 E_d=d/2*sum Q_local。任意e|d，m=d/e：
**E_e >= kappa_m E_d，kappa_m=(m+1)^2/(4m)=1+(m-1)^2/(4m)**。
m>1严格强于E_e>=E_d。不声称kappa最佳/文献首创。

每个e-atom的局部普通permutation，fine stride m。key a当前
i=r+mj，fine-localrankk，fine-sortpositionp=r+mk；u=j-k，v=p-a。
i-a=m u+v；coarseE1=||m u+v||²/2，fineEm=m||u||²/2。
A_m=sum fine-inversions fine-localrankspan=||u||²/2；
A1=sum相同pairs coarse-localrankspan=-sum a*u；F=A1-Am>=0。
inner<u,v>=F-(m-1)||u||²/2。
U=||u||²>0，b=inner/U，得到exact positive remainder：
E1-kappa Em=||v-bu||²/2+(m+1)F/2+F²/(2U)。
U0时fineE0、remainder||v||²/2。乘e对全部不等长实际coarseatoms求和。
不靠小值外推，不换input/ranks。F可独立由samepairs foreignrank计数。

**强余量不声称以后单调！** x=(1,2,0)、e1/d2/g2使强gap3/4->1。
532旧R=Ee-Ed的内部finepass单调性与本强pointwise不等式严格区分。

## 旧负储备吸收与nondivisorframe传播

oldframee/newf，l=lcm(e,f)，alpha1/gold,beta1/gnew：
betaEf-alphaEe =beta R_f,l+(beta-alpha)El-alphaR_e,l。
R_e,l >=(kappa_(l/e)-1)El，所以switchupper可用
min(beta barEf,
    positive(beta-alpha*kappa_(l/e))*barEl
        +beta min(C_f-C_l,barEf))。
这是保留旧负储备的一部分，比533 coefficient positive(beta-alpha)更强。
例如e1,f3,alpha1/4,beta1/3，kappa3=4/3，switch对ALLinput<=0。
不是免费算法gap3：实际action与scans仍付，只有proofprice被旧负项吸收。

任意d：Ed<=E1/kappa_d。因此globalheldanchor的exactQ envelope或
530globaljointCRT的energycap，可以传到所有frames，不要求d整除anchor。
模板radicesm_i固定静态配置。q=prod m，h_i=q+q/m_i：
若e*q、e*h_i真实held，则Ee<=e*N*K530/2、W_e<=N*U530。
若globalq/hi held，E1<=N*K530/2，再除kappa_d传全frames。
>=N orders vacuous、无额外执行pass；前提只查实际prefix additiveclosure。
gcd1不等于模板已取得，必须完整checkheld generators。

## 一次共同futureInv budget与全word实付证书

任意真实cut j后 W_future<=Inv(x_j)，用531singleanchor F_q(N)、
530globalCRT N*U、universalInvcap取min。若prefixupperP_j valid，
wholeW<=min_j(P_j+Ibar_j)，jT空future取Ibar0。
safeupper相加，不声称prefixmax和residualmax同时attained；同一input
上两项都成立。cut/templates/framepath仅依word/N，不改actualgaps。
所有futurecomparisons/scans仍按原word执行，不因预购movebudget省略。

纯模块joint_crt_frame_word_bound沿533 divisors-of-currentgap proofstates，
用新negativeabsorption、globalprop、scaledCRT和once-tail cut。
statictemplates默认(2),(3),(2,3),(3,4),(2,5)，可配置；不声称覆盖所有
半群/所有certificateoptimum。N/pass/work预算，UNKNOWN无partialbound。

N40word(12,18,16,6,9,8,3,2,1)：旧533movesupper605，
新方法不带CRTtemplates468，联合templates265；rawframe535 vs旧23383/6。
scans285，Cupper550，TOTALupper1100。只是证书改进，不是actualmax265，
也没声称新渐近阶。负吸收、一次tail和jointtemplates作用不混淆归因。

## allN成长word的已知阶校准（不当新record）

descending经典Pratt全部2^a3^b<N，每g之前2g/3g已持或vacuous。
scaled template(2)内<2,3>实际moveprice<=1/2，因此P passes全费
W<=NP/2，C<=NP/2+Bscan，TOTAL<=NP+2Bscan<=3NP=O(Nlog²N)。
O(logN)tower arithmetic：b=3^j，countbitlength((N-1)//b)，
towergapsum=b(2^count-1)，无需展开巨大word。N1 empty。
这是经典upper在同源jointtemplate框架中的解析复现，非渐近改进。
finiteDP/大N实验不能代替这个allN induction proof。

## 新最终verifier terminalpassed（冻结后不重跑）

5913原始inputs、114301强coarseningineq、1981exactvectorremainders/
独立foreigncounts，160variednonmultiple；6984negativeabsorptionchecks，
873uniform4->3zerocharge，1强余量非单调校准；17101allframeanchor
传播/10113nondivisor；240fixedwordcertificates/960savedkey实际histories，
12403实际heldtemplateoccurrences，81paidCRTallframeinterfaces；
strict265<468<605；100Prattsizes三次实际全费重放；3analyticPratt
N到2^10000；4UNKNOWN无partial、4非法拒绝。
初期直接print含unicode²的scope触发过GBK打印error，已在新模块
pre-registration改ASCII并最终verifier通过，非数学失败、无未结束process。

## 下一主目标与未完成边界

534给uniform负项保留工具，不仅有限DP数表。下一步应利用强
coarsening factor设计有解析模式的frame/epoch切换，证明持续refine/
coarsen后的joint购买和退款达最终阶；目前finiteDP仍丢了一些实际
negative/terminal refunds。不能把pointwise强gap当monotoneclock，
不能用经典Pratt复现充当新record或goal完成。
完整ALLschedules比较Poonen/Pratt窗口、move-only最终最优仍未闭。
518–519内部uniform原始INPUT平均TOTALTheta(NlogN)状态不变，未Lean/
外部审阅；本节deterministic worst bounds不混WORD/INPUT随机。
