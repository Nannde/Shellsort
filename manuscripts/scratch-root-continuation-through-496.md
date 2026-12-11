# Root continuation through §496

2026-10-16。上一回合495是 PROGRESS，本回合496也是 PROGRESS：完成并
登记了真实 uniform-original INPUT、固定 all-N word 的 expected TOTAL
O(N(logN)^(3/2)) 正向上界。主 ALL-schedule worst matching 与次平均
NlogN 都未解决，goal ACTIVE；不要改 complete/paused/blocked。

Root 独立，无 agents，不读具体 Lean 或高中生导读，新推导未 Lean。
用户硬规则：反向结果/反例/模型勘误/候选排除均不能结束对话，即使
覆盖全部 schedules 也不例外；只有实质正向结果才可结束当前研究回合。
partial positive 不自动完成 goal。持久规则在 goal addendum 与 indexes。

## 权威状态与安全操作

- Main through496：scratch-chebyshev-prime-weighted-critical-refresh.md。
- Ledger through347：40-proved-results-and-prior-art-ledger.md。
- README/roadmap 同步496。
- aggregate scratch-root-sections-174-496-audit.json：1316 paired unique
  formula tags，1161 matching hashes，zero controls/mismatches。
- ALL registration through496 成功，永不重跑。
- 登记 notes/modules/verifiers/audits 冻结。Standalone 往往重写 audit，
  不例行重跑；安全 aggregate python verify_registered_sections_root.py。
- verifier496 终态 exit0，登记与aggregate终态 exit0。无运行进程。
- 无497草稿。through495 checkpoint 对493–495仍有详细记录。

## 原始目标与基线

ALL input-independent legal fixed gap words，任意顺序/重复/趟数，确定
worst moves/comparisons 的匹配界。Poonen worst comparisons lower
Omega(N(logN/loglogN)^2) 已排 worst NlogN；Pratt O(Nlog²N) 上界。
arbitrary-word move lower187为Omega(NlogN)，不能用比较减无界scans
冒充moves更强lower。次方向是原始uniform INPUT mean TOTAL NlogN，
不是随机WORD本身，亦不是改变sorting primitive的randomized Shellsort。

## §493–495 前提接口

493：真实 uniform Fix(k,m) rank-edge 超几何 law 与所有颜色排列辅助
cycles流比较。cycle whole-word moves 等于 zero-charge k-periodic
affine input 的每period K，max displacement<=2m。不是稀有颜色块。
S<=24k G；strong interior实际费<=8S/k。

494：B=bit_length(m)，M=73728k³B，H=M+k，m>=8H 时，整word
  G_m(w)=E_INPUT W <=8S_w^M/k+T_H+R_m，
  T_H<=(k-1)H²，R_m=k m²(m-1)/(m+1)^12<=m^-8。
rank tails 用 initial binary moment 一次支付；bad states 用hypergeo
Chernoff +全word Inv cap 支付。uniform k<=m1/8，error=o(m)。
真实 C<=W+scans，不假设C=W+scans。coherent cap n/n-1 组合已给。

495：k为2幂，sumv=0，affine bijection。actual complete g-pass满足
  Q-Qnext=2g sum_i,a>=1(v_i-v_(i+ag)-ag)_+，
  K<=inverseFootrule/g<=2K，K<=2sqrt(kQ)/g。
g均匀在[h,2h)奇数，h>=2k：全odd lag覆盖+crossparity coercivity给
  E Qnext<=15Q/16+kh²/4。
任何真实prefix state可条件化，无iid reset。
h0=floor((n-1)/2)，stop=max128,4k；hnext=ceil63h/64，每高温pass
E K<=16k，L=Ologn。末odd q<256k，与k互素；held k,q conductor
<256k²。降序全部2^a3^j<256k²,<n cleanup，2g/3g-held使每pass
actual inversions匹配，K<=k/2。P=Olog²k，gap1完全排序。
统一每个initial周期maxD<=2n：E_WORD K<=A=k(16L+P/2)。

## §496 本回合正向定理（已登记，不是仅候选）

Proof：scratch-root-fixed-annealed-input-schedule.md。
Module/verifier/audit stem：fixed_annealed_input_schedule。

固定 n0=2^256；n<=n0 base word gap1（n1空）。n>n0：
  b=floorlog2(n-1)，s=floorsqrtb，k=2^s，c=ceil(n/k)。
b>=256统一：k<=m1/8，m>=8H，T+R<=m，对 m=n,n-1 都成立。
证明 H<2^17k³B，sqrtb,log2(b+2)<=b/16。

Omega_n 是495完整有限随机word支持（INPUT前所有g独立选好），
每个word均固定、同长p=L+P、全入口排序。Fubini：
  E_WORD S_m<=mA，E_WORD G_m<=mD，D=128L+4P+1。
离线选唯一 canonical w_n：完整Omega_n上lex first minimizer
  G_n(w)/n+G_(n-1)(w)/(n-1)。
每个G为真实uniform Fix(k,m) exact rational mean。有限平均给同一个
w_n的两size均有G_m<=2mD。此后随机性只来自INPUT。
actual TOTAL mean<=m(514L+18P+4)<=66400m(b+1)，p<=133(b+1)。
L<=129(b+1)，P<=(8+2s)(9+2s)/2<=4b。

完整 Q_n=kQ_c ||w_n；同一Q_n为actual n,n-1工作。children sizes c/
c-1，kg< n，任意N合法，无dummy padding。每node完成children后真实
uniform Fix(k)由original uniform排列constant factorial fibers给出。
所有prefix/scans实付，每depth实际sizes总N。

由于 c-1=floor((n-1)/k)，exact bnext=b-floorsqrtb。每square bin
最多3次；sum_largelevels(b+1)<=(floorsqrt(b0)+2)^3。
得到明确全N正向界
  E_UNIF_ORIGINAL(W+C+scans)
     <=N[n0+1+66400(floorsqrt(b0)+2)^3]
     =O(N(log(N+1))^(3/2))；
  |Q_N|<=1+133(floorsqrt(b0)+2)^3。
N1的b0置0。finite巨大basecase只为统一误差，不称实用crossover。

**合成边界必须一起陈述**：canonical word是有限exact minimization，
故可计算，但可能极慢。复杂度是在用户指定fixed-schedule模型的
sorting W/C/scans；不包括一次性离线合成。未证明含合成时间的高效
uniform algorithm。bounded canonical API超预算返回UNKNOWN/word=None，
不能用sampled seed冒充certified word。实际efficient随机生成器可有
WORD×INPUT mean预算，但它与固定word证明的量词须分别表述。

496 verifier passed：10 huge integer certificates、10000 exact logcap
stairs、120 arbitraryN cap paths、15 original factorial pushforwards、
14 finite joint selectors与第二套original枚举mean、1960 complete
actual two-size histories、2000 paidTOTAL coefficient identities、1预算
UNKNOWN诚实性。finite checks不替代解析allsize proof。

不称文献首创/最佳；检索到Goodrich regioncompare algorithm不是
本模型。数学正向结论基于493–495证明，不基于搜索摘要。

## 下一实质研究方向

1. 次方向：消除cleanup O(log²k)引起的全树3/2 exponent。高温moves
   O(klogn)已证明；如对k=n^epsilon仍能以Ologn passes支付全部真实
   remaining periodic ensemble，则494/递归cap可达平均TOTAL NlogN。
   当前495仅给Olog²k Pratt清理，不可删除/把scans当免费。
2. 可尝试低温随机odd routing或多period decomposition，但h<2k
   时495全odd-residue覆盖不再成立，不能直接外推drift。
3. 主方向须actual ALL-input风险/occupation，而496 lex INPUT-mean
   selector不提供worst控制。不要将WORD平均对每周期state的界
   无证同一word化为全部ordinary INPUT的worst bound。
4. 保留main所有divisor atoms/rank×residue拥塞/block stitching与
   comparisons义务。不要把本次次方向O(Nlog3/2N)冒充最终matching。

可进而研究：退火末端E Q=O(k³)，可否用该真实分布（不是uniform
重置）构造更短cleanup；或保留能量tail并做adaptive analysis但word
仍INPUT-independent。所有新的正向量词须先证明再登记。无blocker。
