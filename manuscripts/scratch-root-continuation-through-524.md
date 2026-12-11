# Root continuation through §524

2026-10-16。本goal turn PROGRESS：524已注册真实block副本/
无端点cycle upper/modulus-independent intrinsic预算与actual Abel账。
Root独立，不使用子代理，不读具体Lean源码或高中导读。
完整ALL legal fixed schedule的worst moves/comparisons matching
未解，goal保持ACTIVE。用户要求只在有实质正向结果后结束当前
回合；反例/否定/修正/复核本身不能作为结束依据。部分正向结果
不等于最终goal完成。次518–519项目内uniform原始INPUT TOTAL
Theta(NlogN)证明保持，未Lean/未外部独立审阅，不主张优先权。

## 权威注册与冻结

通过524，总账375；主文、README、roadmap、ledger同步。
安全aggregate174–524：1580 paired unique tags、1249 matching
hashes，0控制字符、0 mismatch。最后verifier/register/aggregate
均exit0。当前无研究后台进程。中途主动中断后的恢复已检查
进程表，没有重启已结束任务。

524及之前registered notes/modules/verifiers/audits冻结，不重跑
registration或旧mutating verifier。安全算法imports和aggregate
python verify_registered_sections_root.py可用。

新文件：
- scratch-root-rank-block-cycle-envelope.md
- scratch_root_rank_block_cycle_envelope.py
- verify_root_rank_block_cycle_envelope.py
- scratch-root-rank-block-cycle-envelope-audit.json

through523 checkpoint继续解释518–523，不重做旧测试。

## 524核心正向定理（强化430/523部分upper边界）

rank-separated普通块directsum真持每块共同held S。任何完整
gap pass在全局g-chain上无跨块成功移动，局部输出精确相加，
整段任意order/repeated word的W精确相加。Q也精确相加。
比较/scans不相加，实际会有额外跨块失败C，必须继续付。

S cofinite，任意q in S，完整normalized rank图。给任意实际
S-held长度N输入x做q个rank-separated实际副本，总长qN。
揭秩path从0到0，因为每个q-residue最终恰Nsites。
wholeword move edge费恰qW(x)，energy edge M(v)费恰qQ(x)/2。
任何all-edge exact dual价格lambda在该closed walk上端点势
完全抵消。因此全部N严格有：
W_w(x)<=lambda_W*N，Q(x)<=2lambda_E*N，
C<=lambda_W*N+B_w(N)，TOTAL<=2lambda_W*N+2B_w(N)。
没有q-1/dual振幅/bridge常数，growing参数的上界也直接成立；
构造完整graph/dual的资源费仍需承担。

tightcycle重复+有限physical-prefix/尾填充给反向sup证明：
rho_W(S,w)=sup_(alln/allheldx)W_w(x)/n，
K(S):=2rho_E(S)=sup_(alln/allheldx)Q(x)/n。
这两者是实际问题的intrinsic scalar，故与任意q in S表示无关。
可用某个price upper不必先求optimal cycle，all-edge dual足够。
但要称exact intrinsic最优需要tightcycle lower。

真实entry类包含使K(S')<=K(S)、rho_W(S',w)<=rho_W(S,w)。
整个prefix实际输出仍需真实付费：
W_(Pw)<=W_P+N rho_W(S,w)，
TOTAL_(Pw)<=TOTAL_P+2N rho_W+2B_suffix。
rho_W(S,uv)<=rho_W(S,u)+rho_W(<S,suppu>,v)，只是upper非equality。

目标N可取完全vacuous S_N={0}union[N,infty)，空prefix直接用
N rho_W(S_N,w_N)界任意原始input。它是sup_alllength class
的上包络，不一定等于此目标N的worst/N。另长度tightcycle
lower仍不能免费搬到目标N；sup/limiting lower的bridge范围保持。

## 跨modulus内在能量/Abel

K_t=K(S_t)非增，只依真实class，每阶段可换q_t in S_t计算同一
price，不发生representation repricing。R_t=N K_t-Q_t>=0。
Qdrop=N(K_t-Knext)+Rnext-Rt；代入523同源Abel式，保initial、
price-release、reorder、rank-excess与terminal项，comparisons/scans
完整另付。522/523 G/E的非精确upper不自动modulus-invariant。

S=<4,5>, word(3,2,1)，用moduli(8,5,3,2)或全用4，都得K
(20,8/3,1,0)。实际x=(2,3,0,1,4)，W4：结构685/36，初始
退款14、release37/36，其余0。same-input exact账已核。

## 强化旧限制，不能继续引用过时upper障碍

430旧W<=rho(N+q-1)、523旧Q<=2rho(N-1)+2osc(H)仍正确较松，
现由真实block argument加强为rho N与2rho N。之前“growingS
upper必须付endpoint振幅”的警告对这两种block-additive费用
不再是障碍；新524明确取代此部分说明，旧冻结文件未改。
finite-N lower/attainment桥、比较rootrecords、图构造资源等
边界仍保持，不可随此一并删除。

同S/word换q会改变state数/criticalcycle长度但price同一。
<4,5>,w(3,2,1) rhoW7/5；q4cycle20步，q5cycle5步，q8cycle40。
其K20。多生成元仍可能长cycle：<5,7,18>energycycle35、rho165/7，
<4,7,13,15>energycycle28、rho83/7。不能仅查q-step cycle。

## 新验证

500异长blockhistories、1963完整actualpasses，crossmoves0，
11099真实新增crossblock failed C。16exactcycledual、348实际
q副本closedrankwalk、10810ordinary界、56独立finiteenergymax，
48个重复tightcycle的真实input来源。32不同q图price一致，
112齐次upper含N10^100，12跨q历史stages与12actual整word账，
5UNKNOWN无partialprices、2伪dual/nonheldq拒绝均通过。
最终verifierexit0，registered524exit0。新增未Lean。

## 下一步，保持最终目标

main comparison Poonen/Pratt gap和任意word的move-only最优仍未闭。
现在upper可以直接使用intrinsic cycle price，不再消耗工作在
已消除的endpoint振幅；应研究如何给同一预选w_N证明小price，
并使passes/scans与actual rank×residue occupation共同匹配。

可沿524.7把内在能量R与504 excess/505 shared clocks共同量化；
或用完整wholeword graph dual直接承担crossscale，不拆独立worst。
不把price oracle的定义当渐近估计，不免除prefix取得、图计算
或comparison/scans，不将局部closure模型替代ALL-schedule最优。
