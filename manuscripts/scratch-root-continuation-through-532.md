# Root continuation through §532

2026-10-16。本 goal turn PROGRESS：任意 fixed word 的非负 nested
local-rank energy reserves、同一普通逆序输入的 sharp weighted 初值、
激活前不再生、实际 triangular foreign-rank occupation 与 g_s/g_j
退款已注册。不是只做反例/勘误；完整主 ALL-schedule 最优 matching
仍 ACTIVE。独立，不用子代理，不读具体 Lean/高中生导读。
用户条件：只有实质正向成果可阶段结束，负结果/复核本身不够；
局部 positive 不等于整个 goal 完成。

## 权威状态与冻结

通过532，总账383。主文/README/roadmap/ledger同步。
safe aggregate174–532：1655 paired unique formula tags、1273 matching
file hashes，0controls/mismatches。最终新 verifier terminalexit0，
registration532 terminalexit0，aggregate terminalexit0。
最后 verifier session20808 已terminalexit0，无live研究process。
无533草稿/registration。

新 frozen：
- scratch-root-nested-atom-rank-transport.md
- scratch_root_nested_atom_rank_transport.py
- verify_root_nested_atom_rank_transport.py
- scratch-root-nested-atom-rank-transport-audit.json

scratch-root-register-532.py已成功，永不重跑。全部registered notes/
modules/verifiers/audits冻结；standalone verifier常覆盖audit，勿例行重跑。
Safe pure imports、python verify_registered_sections_root.py 可。
through531/530/529 checkpoints保留那些定理和更多上文。

## 新532：局部numeric ranks与真正的nonnegative merge reserve

物理d-residue chains各自rank-compress，I_d为localinversions总数，
L_d=sum Q_local/2，E_d=d L_d。E1=Q_global/2。
d>1时localrankspan不能替换成globalrankspan。
对sameatom inversepair，localrankspan=1+#同atom numeric中间keys，
不要求第三key在物理interval内。

定义正histogram H_a=物理lag a的inversionpairs数+
extreme ranks inverted、gcd(两端位置差,第三key与左端位置差)=a的
ranktriples数。则L_d=sum_(d|a)H_a，Möbius逆H_d>=0；
L_gcd+L_lcm-L_d-L_e>=0，全部divisor overlaps来自同一输入。
zeta针对L_d=E_d/d，不可把d因子漏掉声称E也同样Möbius正。
H本身不声明对任意完整passmonotone。

对e|d，RI=I_e-I_d>=0，RE=E_e-E_d>=0。后者非平凡：
RE(x)=E_e(F_d x)+d*sum_(entry dchaininversions)(ell_e-ell_d)。
F_d为分析projection，若真执行费全付；atomkeysets不变，foreign
rankspan差非负，给具体positive分解，不是future-costoracle。

## sharp共同初值（新的定量positive）

N=d a+b：P_d=b choose(a+1,2)+(d-b)choose(a,2)，
C_d=d[b choose(a+2,3)+(d-b)choose(a+1,3)]。
maxI_d=P_d，maxE_d=C_d；globalreverse普通input同时饱和所有d。
更强：maxRE_(e,d)=C_e-C_d，maxRI=P_e-P_d。
证明固定fineatomkeysets，用positive分解，倒置finechains使所有
foreignweightedpairs同时inverted而不减RE。此时Ed=C_d，Ee<=C_e。
globalreverse达到difference，故任意有限collection nestededges、
任何nonnegativeweights的reserve sum maximum恰等于weightedcapdifferences，
同一个普通input达到全部。不是独立max拼接。
这是initialreserve optimum，不是wholeword费用optimum。

## 未来层不再生与真正外部注入

e|d|g时，每actualswap的localell_e>=ell_d，middleM_e>=M_d：
REdrop=g sum(ell_e-ell_d)>=0；RIdrop=2sum(M_e-M_d)>=0。
若g不被d整除，不能推广monotone：N6 x(2,0,4,3,5,1)，e1/d5/g2使RE8->9。

一个inverted交换i<j、A>B跨fine residues u!=v：
DeltaEd=sum_(stripkeys k,residueu)(i-k)+sum_(stripkeys k,residuev)(k-j)。
同fineatom时DeltaEd=-(j-i)ell_d。
取e=gcd(d,j-i)，总有DeltaEd+(j-i)ell_e=REbefore-REafter。
来源N2t+2,x=(2,0,3,...,N-1,1)的第一个标准gap1成功交换：
DeltaE2=2t，globalexcess1，globalE1drop2，RE_(1,2)drop2t+2精确支付。
所以finebirth不能仅由本次globalexcess给常数bound，merge reserve可精确补偿。

## 任意合法固定word的共同账本与triangularoccupation

选择分析d0（默认N，初始单点，没有执行非法gapN），
d_t=gcd(d_(t-1),g_t)，x_t是真completepass输出。
J_t=I_dt(x_t)，A_t=E_dt(x_t)，
muI_t=RI_(dt,dprev)(xpre)>=0，muE类似。重复gcd时mu0。
X_t=sum_actual(localrankspan_in_dt-1)>=0；B_t=activeatom的实middlecounts。
精确recurrences：
J_t=Jprev+muI-W_t-2B_t；A_t=Aprev+muE-g_t(W_t+X_t)。
未来j>t fine=d_(j-1)整除g_t，所以future reserve在activation前monotone。
mu_j=R_j(initial)-sum_pre_real_foreignloss，所有futureloss非负。
sum initialR_j telescopes到coarsestE(initial)-E_d0(initial)，I类似。

真实word任意顺序/重复/趟数，无sort假设：
W=sum muE/g +A0/g1-AT/gT
  +sum_(t<T)(1/g_(t+1)-1/g_t) A_t -sumX_t。
repricing signed，terminal不能无理由删。

定义F_(s,j)=第s趟actualswaps对future j层的sum(ell_coarse-ell_fine)>=0。
energy_purchase=sum muE/g =sum R_j(initial)/g_j
                        -sum_(s<j)(g_s/g_j)F_(s,j)。
coarsestexcess at s =X_active_s+sum_(j>s)F_(s,j)。
因此退款因子为真正g_s/g_j，不是1；不能用globalexcess后再把futureloss重复扣。
这把sameinput oldatom regeneration/initialfund/actualranktraffic接进
Abel–Carleson式非负triangular occupation，没有换rank/background/word。

## 有限word全输入upper与530–531接入

用sharpinitialfund和激活前loss>=0，positive repricing用C_dt：
W<=sum(C_dt-C_dprev)/g_t +C_d0/g1
   +sum positivepart(1/g_next-1/g) C_dt。
pure scalar function还取逐passchaincap与globalInvcap的min。
这是allN arbitraryword的valid upper，不声称newnearlinearasymptotic。

530实际CRTprefix class gives A_j<=d_j N[V_j-(q_j²-1)/12]/2、J_j<=N U_j，
可代入相应positive repricing项。若从首q后开始d0q、A0=J0=0；首q
取得费用仍由531实际付。没有证明weightedfund/repricing/refund最终小量。

C=W+scans-record，TOTAL=2W+2scans-record，实际legalgaps在1..N-1，
N1空word。allINPUT/WORD randomness未被引入；都是确定同源histories。

## 新核验最终terminalpassed（冻结后勿重跑）

Verifier用savedkey/rightshift标准insertion，production用conceptualswaps，
输出/W/C/scans独立对照。5913ordinaryinputs、46232localrankstates、
114301nestedreservechecks、5913weightedcommonextrema；873positivehistograms，
4166Möbius、40318supermodular；1981positiveprojection、3999micros。
280arbitrarywordledgers/triangularoccupation，595activationstages、801futurelayers；
12paidCRTprefixinterfaces/16actualclassbounds；7unboundedbirth exactpayments，
1scopemonotonicitycalibration；3scalarN到2^10000；3UNKNOWN无partial，5非法拒绝。

## 主目标未完成与下一工作

532是跨scope到任意fixedword的positive储备/付款定理，尚未给
matching unrestricted asymptotics。特别runninggcd可能很早变1，此后
ledger退回globalenergy，不能假装persistent旧q的全部residuegeometry
已被这个gcd链捕获。下一步要把保留下来的530具体class预算嵌入
多epoch/多条divisor链，证明triangularoccupation/返价总量的小预算，
不能只丢nonnegative退款再用粗C_dt。
主Poonen/Pratt窗口及move-only最终最优未闭；518–519项目内uniform
原始INPUT平均TOTALTheta(NlogN)状态不变，未Lean/外部审阅，不混WORD。
