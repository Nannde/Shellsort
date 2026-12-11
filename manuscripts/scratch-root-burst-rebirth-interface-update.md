# §333 后的候选轨道：尺度激活与实际合并必须区分

2026-10-11。这里记录未编号的 actual-orbit diagnostics，不修改 frozen
§333 proof/verifier/audit。候选仍是原集中 burst 固定词，无 all-input upper。

`scratch-root-burst-slope-rebirth-probe.py/json` 继续同一个所选 distance
source，保持每趟真实 output，不把新 checkpoint 换成 fresh shortest-distance
source。它为 12 条 complete orbits 的 1,760 个 negative-residue stages
记录 fixed-q steep-run pairs、stop-loss 及三项分解。

设上一 negative stage 已完成，其 output 为 v_old，gap q_old。当前
negative stage 前 actual input 为 v_pre，gap q<q_old。记录

    R_q(v_pre)=R_q(v_old)+[R_q(v_pre)−R_q(v_old)]。

R_(q_old)(v_old)=0，所以第一项是**只降低尺度阈值**的激活。第二项是
实际 intervening passes 对同一个 fixed q 的 signed 改变，保持 original
source labels；不能将这两项都称为实际 swap-birth。

这些 12 条已测试轨道中，第二项没有 positive 值，仅有0或negative。
这只是这些来源的实际数据：§333 已给 dyadic-anchored infinite family
证明 positive run merge 完全可以发生，不能把本表当 monotonicity theorem。

例如 H128,d2048 轨道：gross negative-stage steep-pair activation241971，
其中旧 output 只 rescale 给319021，intervening passes 净消除77050；
negative stages 的 periodic actual moves568817。
H256,d2048：上述三项为604552、790056、185504，negative actual moves1690499。

同时按已证明 §333 的 fixed-q stop-loss contraction，逐段 exact 核

    J_q(v_pre)≤J_q(v_old)，
    J_q(v_pre)≤d(q_old−q)。

第二条来自保留 q_old-sortedness 对每个 negative-oriented gradient 的
pointwise cap。这两项是已经证明接口在真实 candidate-source orbits 上的
应用，不是 rawrankspan 的 unit-move upper；一个长陡段有 quadratic
inversion 对数，J 只记录 slope excess，二者不能混同。

`scratch-root-steep-run-monotonicity-search.py/json` 的 exploratory
418 complete retained-prefix probes 找到 d4/8/16/32 的 actual run-count
birth。d4 反例已经成为 §333 的 independently proved/tested infinite
dyadic-anchored family；其余 finite examples 仍只作未编号诊断。

`scratch-root-sawtooth-negative-anchor-collapse.md` 已随 §333 登记：单根
很长 saturated ramp 可以被一趟 exact reflection 压至 O(d²) raw cap。
原 common-residue initial class 也不闭合，后续状态须保原 key residue
permutation。不能只用初始 run长度或初始 energy 推导跨尺度 persistent
traffic 下界，也不能将 finite boundary cap 免费设为周期 output cap。

下一证明应围绕**signed unit-offset strip 的实际激活**：固定 lag×offset
的 stop-loss 已有完整输入统一耗散，但实际移动由相邻 offset 层的差给出，
并仅在 q-divisible lags 被激活。必须保正负损失的共同来源，再尝试
跨尺度小预算；分别对各 eta/lag/cut 取最大值会再次丢失相容性。
最终复杂度仍开放，goal active。
