# Root continuation through §531

2026-10-16。本 goal turn PROGRESS：真实 CRT acquisition 的更强 finite
upper、ONE original input 贯穿全部取得趟的联合 lower，完整 word
worst moves/comparisons/TOTAL 的匹配二次首项已注册。
主完整 ALL 合法 input-independent gap schedules 的最优 matching
仍 ACTIVE。Root 独立，不用子代理，不读 Lean 源码/高中导读。
用户条件：只有实质正向结果才可阶段结束，反例/审计本身不足；
本轮新增正向 upper/共同来源/完整word匹配，不是完整goal完成。

## 权威状态、冻结和进程

通过531，总账382；主文/README/roadmap/ledger同步。
safe aggregate174–531：1644paired unique formula tags、1270matching
file hashes、0controls/mismatches。新verifier terminalexit0（14.2秒），
registration531 terminalexit0，aggregate terminalexit0。
verifier session54006已terminalexit0，无live研究process，无532草稿。

新 frozen：
- scratch-root-crt-paid-acquisition.md
- scratch_root_crt_paid_acquisition.py
- verify_root_crt_paid_acquisition.py
- scratch-root-crt-paid-acquisition-audit.json

scratch-root-register-531.py已成功，永不重跑。registered notes/modules/
verifiers/audits均冻结。旧standaloneverifier常覆盖audit，勿例行重跑。
Safe pure imports与python verify_registered_sections_root.py可。
through530 checkpoint详述530，through529/528/527保留更早上下文。

## 新531：精确m-sorted链极值与实际取得upper

L=m a+b，0<=b<m，m>=1，精确maxInv：
F_m(L)=choose(m,2)choose(a+1,2)+choose(b,2)(a+1)。
证明：两个物理交替的递增 residue chains 长度A=B或B+1。
numericmerge用nondecreasing z_i=#Bkeys beforeA_i，crossInv=sum|z_i-i|。
凸最大值在z=(0^t,B^(A-t))，t二次凸，最大B(B+1)/2。
所有较早physicalresidue chains给较高numeric rankblocks，同一source
使全部pairs同时达到，求和得F。不是逐pair独立换input。

沿530 pairwise-coprime radices m_i，q=prod m，h_i=q+q/m_i。
真实P=(q,h1,...,hk)，任意固定次序各一次。
保留q且m_i h_i=(m_i+1)q，所以进入hi-pass的每条hi-chain真m_i-sorted。
N=hL+t，U_m(N,h)=t F_m(L+1)+(h-t)F_m(L)。
Cq(N)=q-pass的chain binomialcap。
ALLN/ALLinput W_P<=Acal=Cq+sum_iU_mi(N,hi)。
总不差于530每pass unrestrictedchaincap。

## ONE原始输入同时为全部取得趟付费

q-residuer按CRT digits(c_k,...,c1) lexascending排（最后取得的坐标
numericpriority最高），每条qchain赋连续rankblock且链内递增得y。
将每条qchain倒置得ordinary X_N。首qpass精确Cq，output=y。
以前取得hi均被当前旧d=q/prodprocessed radices整除，keys未离开
旧atoms，固定全部未处理CRTdigits。因此同laterdigits下的当前
digit groups仍是完整numeric rankblocks，已处理坐标任意变动不影响。

一条hi-chain digit_i每步+1 modm，其它physicaldigits不变；同digit
每m步间距mhi=(m+1)q，q-order保证递增。因此真实stagefee精确等于
周期labels(c,c+1,...modm)的ordinary inversions。
L=m a+b，u=min(b,m-c)，v=b-u，S_b=u(2c+u-1)/2+v(v-1)/2：
J_m(c,L)=choose(a,2)choose(m,2)+a*c*(m-c)
         +a[b(m-1)-S_b]+u*v。
模块按实际hi roots、phasec_i(root)、实际链长求和，精确预测每stage。
不观察input改word；word先固定后构造adversarial input。

周期word每两residuechain的rankblocks全分离，取凸最大化的一个endpoint。
等长两endpoint差<=chainlength，不等长差0；故
0<=F_m(L)-J_m(c,L)<=(m-1)L/2。
于是同一个实际X_N的 W_P>=Acal-N sum(m_i-1)/2。
全部stage lower来自同一个original、完整chronological word，不拼inputs。

## 完整合法sorter的finite双边界与匹配首项

word=(P,1)，>=N空趟删除，N1用empty。U用530actualtaildensityupper，
tail还可取min(NU,chooseN2)。L_A=max0[Acal-Nsum(m_i-1)/2]。
完整scan B=sum(N-gap)，全部实付：
L_A<=maxW<=Acal+NU；L_A<=maxC<=Acal+NU+B；
2L_A+B<=maxTOTAL<=2Acal+2NU+2B。
lower用同一X_N（final1非负、C>=W），不是独立的prefix/suffix extrema相加。

a_m=1/(2q)+sum(m_i-1)/(4q(m_i+1))。
|Acal-a_m N²|<=N D_m，D_m=1+sum(2m_i+1)。
充分估计|F_m(L)-(m-1)L²/(4m)|<=2mL，不等长chains的平方和误差<=N。
固定radices，N->infty：
**maxW=maxC=a_m N²+O_m(N)，maxTOTAL=2a_m N²+O_m(N)**。
这是这个完整fixedword family的matchingleading，不是ALLschedules optimum。
growingradices必须保留finite参数/530U，不能免费统一O_m常数。
radix顺序不改leading系数，source随顺序变；finite actualfees/真正
max值可能随顺序变。adaptedsource的预测总费与finiteupper对顺序相同。

固定有限重复的已执行gap真0moves，但C=scans继续付，不改二次leading。
repeat数随N增长不能把其scans当低阶。

## 实现与已完成核验（冻结后不重跑）

O(k)scalarfinitebounds，无q数组；witness只遍历min(q,N)非空residues，
O(Nk+NlogN)arithmetic，赋Ndistinctranks。q730bits,N100照样不展开q。
超预算UNKNOWN无partialinput/prediction。

13494twochainmergewords/15exactpairmax；46233原始permutations中
136329m-sortedentries/44完整extrematables；1863共同residueattainers；
3094exactcyclicblockwords，2500uniformfinitequadraticerrorcases。
138699全部付费completewords，128commonoriginalwitnesses(124nonmultiple)，
288逐stage exactfees，33408remainingatom membershipchecks；74paidrepeat
histories；四radix全部24orders对照；4hugescalarALLNcases、q730bits/N到
2^1000，1hugeq finiteNsource；2UNKNOWN无partial，5非法拒绝。

## 本轮探索但未形成独立注册的接口

考虑localrankenergy E_d=d/2*sum_dchains Q_local：e|d时E_e>=E_d。
可用真实d-sort的coarse/fine rankspan差证明，merge slack R=E_e-E_d
非负。若g是d倍数，其drop=g*sum(span_e-span_d)>=0；混合旧d atoms
时R可给fineenergybirth付款，但未形成超越已有479/504的定量小预算。
没有把这个初步接口注册或声称已完成，下一步需先核对再使用。
本轮最终正向实质成果是531的真实acquisition/共同input/fullwordmatching。

## 下一主目标

531解决了这个prefix family的取得费用和跨趟相容性，不将quadratic
family的matching升级成unrestrictedlower。下一步用530tensorbudget与
531真实acquisition bounds研究可变化scale/递归gcd schedules，或由
更一般rank×residue transport代替该一次性primitiveprefix。
始终保留ALL合法固定word目标、全部originalinput兼容性、比较scans。
主Poonen/Pratt窗口及move-only最终最优仍未闭。518–519项目内uniform
原始INPUT平均TOTALTheta(NlogN)状态不变，未Lean/外部审阅，不混WORD。
