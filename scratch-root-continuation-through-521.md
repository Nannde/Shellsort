# Root continuation through §521

2026-10-16。主代理独立；不使用子代理，不读具体Lean源码/高中导读。

## 目标与终止规则

完整goal保持ACTIVE：所有合法输入无关fixed gap words的standard
insertion Shellsort worst moves/comparisons matching。任意顺序、
重复和趟数，不用局部band替代最终目标。次uniform原始INPUT
平均TOTAL方向的项目内正向证明在518–519，未外部审阅/未Lean。

用户明确：反向结果、反例、模型纠正或复核，均不能单独结束研究
回合；只有真正的实质正向结果才允许结束当前回合。该要求已写入
scratch-root-goal-average-case-addendum.md、README和roadmap。
goal工具不能修改objective正文，不得完成旧goal再创建以规避。
局部正向定理不等于完整goal完成。

## 注册状态

已注册521，总账372。主文、README、roadmap、ledger一致。
安全aggregate通过：1551 paired unique tags，1240文件hash全部
匹配，0 control chars、0 mismatch，审计文件
scratch-root-sections-174-521-audit.json。当前无已知后台进程。
旧through520 checkpoint仍解释518–520，不重做旧检查。
所有521及之前注册notes/modules/verifiers/audits均冻结。
勿重跑旧standalone verifier或registration；安全aggregate可运行。

521文件：
- scratch-root-deterministic-rank-state-cooling.md
- scratch_root_deterministic_rank_state_cooling.py
- verify_root_deterministic_rank_state_cooling.py
- scratch-root-deterministic-rank-state-cooling-audit.json

## 新正向结果521

cofinite retained semigroup S，固定旧q=min gens，全normalized
rank–residue状态V_S(q)。M(a)=sum[r*a_r+q*a_r(a_r-1)/2]
-tau(tau-1)/2。433真实complete-pass retraction保M不增，image
恰为induced stronger全状态；common LOW offset与tail HIGH不改M。

每温度h>=3，全入口M<=4A h²，A2^64。p=ceil log2(2v)，
带合流multiplicity，逐步选全odd band中使sum M^p最小的首gap。
518 binary drift给Pnext<=(1-1/2048)P+v*2^50*(2^61)^(p-1)*h^(2p)。
8192p rounds后P/(A h²)^p<=3/8，故全部状态共同max M<=A h²。
可早停；阶段内M不增。结束后真实image去重，下一h=max(3,ceil(h/2))，
重新取p；不放大A，不删除任何可达background状态。

初始conductor c给M<=floor(c²/4)，h0=max(3,ceil(c/2))。
h3结束接真实gap1。删除g>=实际N的vacuous passes保持轨道/费用。
共同固定后缀U_S对全部N/全部S-held入口：
TOTAL<=2^50 N(1+E(S))，E仅加实际用pass的温度阶段ceil log2(2v)。
真实moves、failed comparisons、scans、最终1都付款。
任意已付prefix P取得S，则同一actual路径上
T_(P U)(x)<=T_P(x)+2^50 N(1+E(S))。

这是一条真正deterministic ALL-entry上界/构造接口；尚未给
growing-S的matching entropy预算或便宜取得prefix。432条件难度
和经典主worst lower/Pratt upper之间gap不变。

## 实现与新核验

q-prefix→g-prefix→q-count算术映射O(qg/gcd)，不枚举高度。
预算耗尽UNKNOWN无partial word。production A2^64有统一收敛证明；
小A只标CALIBRATION，有限已返回stagebounds仍可认证，不能代替
production的全参数round定理。离线合成时间不计固定词执行费。

5760独立literal maps、5760common-prefix平移、240个100bit CRT，
1002stage参数/96阈值split、24fullclass构造、25候选势/11真pass，
18cycle dual、198exact finite ALL-entry TOTAL maxima、60516
ordinary输入、90paidprefix、4UNKNOWN全部通过。S=<4,5>, A1:
word(3,1)，56→16states，Mmax15→2，rho3/2，Cleading7/2。
有限校准不推出渐近matching。verifier exit0，注册521 exit0。

## 下一步

核心仍是选择真正便宜可取得的growing S，并控制同一history的
active entropy；目前521给充分接口，不给这个预算。可研究
greedy强制哪些新orders、Apéry/ideal state数如何随实付温度缩减，
或者以更小但覆盖全部actual rankpaths的共同势替代均匀全states。
不得免除prefix或把随机WORD均值变成确定worst。
