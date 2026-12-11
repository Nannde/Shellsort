# Tokuda low-crossing edge congestion：参数化反例与 family no-go

第 71 篇之后，residue-gcd obstruction 已经停止。本篇固定唯一一个 surviving
schedule family：Tokuda increments

$$h_k = \left\lceil \frac{9(9/4)^k-4}{5} \right\rceil, \qquad k=0,1,2,\ldots,$$

并对每个 $$N$$ 执行全部 $$h_k<N$$ 的 gaps，按严格递减顺序排列。

本篇达到成篇门槛的原因不是 finite edge-congestion table，而是一个
Tokuda-specific 参数化负结论。Zang 2026 预印本 Theorem 3 已证明该类有理几何
increments 的实际 Shellsort swaps 满足

$$\max_\sigma C_{{\mathrm move},w_N^{\mathrm Tok}}(\sigma) = \Omega(N^\beta),$$

其中

$$\boxed{ \beta = 1+ \frac{\log_4 9-1}{2\log_4 9-1} = 1.2695772896908149\ldots>1. }$$

将该 actual-swap theorem 与第 70 篇 high-crossing threshold bound 合并，立即得到

$$\boxed{ \sup_xN_{<\,N/(K_0\log N)}(w_N^{\mathrm Tok},x) = \Omega(N^\beta). }$$

因此 Tokuda 不可能具有 worst-case $$O(N\log N)$$ moves 或 comparisons。更具体
地，某一 pass 必须包含 $$\Omega(N^\beta/\log N)$$ 个 low-crossing swaps，某一
物理 edge 的 low-crossing congestion 必须至少为

$$\Omega\!\left(\frac{N^{\beta-1}}{\log N}\right),$$

从而解析否定逐 pass $$O(N)$$ guard packing 和 bounded-use edge token 两种正向
猜想。

Zang 的 move lower bound 属于外部先行结果；本篇新增的是它到动态 crossing
occupancy、Tokuda edge congestion 和第 70 篇主目标的严格转移。该预印本截至
2026-07-31 为 arXiv v1，尚不能按同行评审定理表述。

## 1. 精确 Tokuda family

令

$$A_k = \frac95\left(\frac94\right)^k.$$

则用户指定的 ceiling version 是

$$h_k=\left\lceil A_k-\frac45\right\rceil.$$

写

$$\delta_k = \left\lceil A_k-\frac45\right\rceil - \left(A_k-\frac45\right), \qquad 0\le\delta_k<1.$$

于是

$$h_k-A_k = \delta_k-\frac45 \in \left[-\frac45,\frac15\right),$$

从而

$$\boxed{ \left|h_k-\frac95(9/4)^k\right|<1. }$$

因此本 family 与 rational geometric progression

$$q(a/b)^k, \qquad (q,a,b)=\left(\frac95,9,4\right),$$

保持统一常数误差。

工具不再使用浮点数生成 gaps，而是精确计算

$$\boxed{ h_k = \left\lceil \frac{9^{k+1}-4\cdot4^k}{5\cdot4^k} \right\rceil. }$$

前几项为

$$1,4,9,20,46,103,233,525,1182,2660,\ldots.$$

## 2. Exact bounded remainder states

虽然本篇的负证明不需要 rounding-state search，但可以精确核对用户建议的 bounded
remainders。定义

$$r_k=4h_{k+1}-9h_k.$$

由于

$$4\left(A_{k+1}-\frac45\right) - 9\left(A_k-\frac45\right) =4,$$

所以

$$r_k = 4+4\delta_{k+1}-9\delta_k.$$

右端严格位于 $$(-5,8)$$，而 $$r_k$$ 是整数。因此

$$\boxed{-4\le r_k\le7.}$$

工具逐项精确验证该状态范围。这个有限 rounding alphabet 并没有产生 bounded
guard packing；下面的全轨道 lower bound 证明某些 edges 的 congestion 必须无界。

## 3. Zang 的 rational-geometric move lower bound

Zang 2026 定义

$$T(N,\sigma,L)$$

为对 permutation $$\sigma$$ 使用 gap sequence $$L$$ 执行标准 Shellsort 所需的
实际 swaps 数。其 Theorem 3 证明：若 $$a>b>1$$ 互质，且每个 gap 都与

$$q(a/b)^k$$

中的某一项相差小于固定常数 $$d$$，则

$$\boxed{ \max_\sigma T(N,\sigma,L_N) = \Omega\!\left( N^{1+\frac{\log_b a-1}{2\log_b a-1}} \right). }$$

该 theorem 的成本对象不是 comparison surrogate、closure hole 或 average cost。
论文 Definition 1 明确把 $$T$$ 定义为 Shellsort swaps；Theorem 1 又把实际执行的
nonincreasing-distance swap sequence与一个最短允许序列比较，所以 lower bound
直接适用于标准 gapped insertion 的 successful chain-adjacent swaps。

## 4. 应用于 ceiling-Tokuda

第 1 节已经证明 ceiling-Tokuda 满足 Zang Theorem 3 的假设，可取

$$a=9, \qquad b=4, \qquad q=\frac95, \qquad d=1.$$

令

$$\gamma=\log_4 9.$$

则 exponent 为

$$\beta = 1+\frac{\gamma-1}{2\gamma-1} = \frac{3\gamma-2}{2\gamma-1} = 1.2695772896908149\ldots.$$

所以存在常数 $$c>0$$ 及一族 permutations $$x_N$$，使所有充分大 $$N$$ 满足

$$\boxed{ C_{{\mathrm move},w_N^{\mathrm Tok}}(x_N) \ge cN^\beta. }$$

这已经解析淘汰 Tokuda 的 worst-case $$O(N\log N)$$ moves 候选资格。

## 5. 参数化 adversary 的确定性定义

该 move theorem 不只是随机输入期望。Zang 的 proof 为每个 $$N$$ 选择参数

$$n_0,\qquad m,\qquad r_N=\frac{4^{n_0}5}{9^m},\qquad z_N=e^{2\pi i r_N},$$

并使用 potential

$$p(N,\sigma,z_N) = \sum_{i=1}^N\sigma(i)z_N^i.$$

其中 $$n_0$$ 是满足

$$\frac95(9/4)^{n_0}-1<N$$

的最大整数，而

$$m = \left\lfloor \frac{\log_4N+n_0}{2\log_4 9-1} \right\rfloor.$$

为了消除 proof 中 permutation choice 的歧义，可把 $$x_N$$ 规范定义为使

$$\left| p(N,\sigma,z_N)-p(N,{\mathrm id},z_N) \right|$$

最大的 lexicographically first permutation。Zang 的 Lemma 1 与 Corollary 1 保证
该 maximum 至少为 $$C_0N^2$$，随后 Theorem 1 给出上述 $$cN^\beta$$ actual-swap
lower bound。

这个定义是确定性的 finite optimization，不依赖 Shellsort 轨道的未来成本；论文
proof 还给出按 complex projections 排列 weights 与 cyclic shifts 的构造性候选。
这里 $$x_N$$ 本身就是直接送入算法的合法 input permutation，并非一个假定可达的
中间状态，因此没有额外的 reachability 假设。
工具实现了该 proof-inspired candidate，供有限轨道诊断，但一般下界引用的是原文
Theorem 3，而不是有限工具输出。

## 6. Crossing-threshold transfer

固定 $$K_0>0$$。对充分大的 $$N$$（从而下式至少为 $$1$$），令

$$T_N = \left\lfloor\frac{N}{K_0\log N}\right\rfloor.$$

沿输入 $$x_N$$ 的真实 Tokuda 轨道，把 moves 分成 $$q<T_N$$ 与 $$q\ge T_N$$。
第 70 篇定理 70.1 给出

$$N_{\ge T_N} \le \frac{N(N-1)}{2(1+2T_N)} = O_{K_0}(N\log N).$$

因此

$$\begin{aligned} N_{<T_N}(w_N^{\mathrm Tok},x_N) &= C_{{\mathrm move},w_N^{\mathrm Tok}}(x_N)-N_{\ge T_N}\\ &\ge cN^\beta-O_{K_0}(N\log N). \end{aligned}$$

因为 $$\beta>1$$，第二项为低阶项。故存在 $$c'>0$$，使全部充分大 $$N$$ 满足

$$\boxed{ N_{<T_N}(w_N^{\mathrm Tok},x_N) \ge c'N^\beta. }$$

所以用户提出的 Tokuda packing 目标不仅尚未证明，而且被参数化输入 family 解析
否定：

$$\boxed{ \sup_xN_{<T_N}(w_N^{\mathrm Tok},x) = \Omega(N^{1.269577\ldots}) = \omega(N\log N). }$$

## 7. Physical edge-congestion consequence

对 Tokuda gap $$h$$ 和物理 edge $$(i,i+h)$$，定义

$$\nu_{h,i}^{<T_N}(x) = \mathrm{card}\{\text{该 edge 上的实际 swaps with }q<T_N\}.$$

严格恒等式为

$$N_{<T_N}(w_N^{\mathrm Tok},x) = \sum_{h\in w_N^{\mathrm Tok}} \sum_{i=0}^{N-h-1} \nu_{h,i}^{<T_N}(x).$$

Tokuda gaps 几何增长，所以 pass 数

$$p_N=\Theta(\log N).$$

### 逐 pass congestion

由 pigeonhole principle，某个 Tokuda pass $$h=h(N)$$ 满足

$$\boxed{ \sum_i\nu_{h,i}^{<T_N}(x_N) \ge \frac{c'N^\beta}{p_N} = \Omega\!\left(\frac{N^\beta}{\log N}\right) = \omega(N). }$$

所以不存在用户建议的统一逐 pass bound

$$\sum_i\nu_{h,i}^{<T_N}(x)\le CN.$$

### 单 edge congestion

全部 pass-edge tokens 的总数至多

$$E_N = \sum_{h\in w_N^{\mathrm Tok}}(N-h) \le p_NN = O(N\log N).$$

因此至少有一个真实 Tokuda edge 满足

$$\boxed{ \nu_{h,i}^{<T_N}(x_N) \ge \frac{c'N^\beta}{E_N} = \Omega\!\left( \frac{N^{\beta-1}}{\log N} \right). }$$

由于 $$\beta-1=0.269577\ldots>0$$，该 congestion 无界。这解析否定任何给每个
physical edge 一个常数容量、或要求每个 guard token 只被统一常数次使用的 packing
方案。一个可行的 upper-bound proof 若存在，必须允许 growing congestion 并寻找更
强的跨 edge cancellation；但 move lower bound 已经说明这种 proof 不可能把 Tokuda
降到 $$O(N\log N)$$。

## 8. Comparisons no-go

标准 insertion comparisons 至少等于 successful moves，所以

$$C_{{\mathrm cmp},w_N^{\mathrm Tok}}(x_N) \ge C_{{\mathrm move},w_N^{\mathrm Tok}}(x_N) \ge cN^\beta.$$

另一方面 Tokuda pass count 确实为 $$O(\log N)$$，故

$$0 \le C_{\mathrm cmp}-C_{\mathrm move} \le p_NN = O(N\log N).$$

这不会改变主阶 lower bound。因此

$$\boxed{ \max_xC_{{\mathrm cmp},w_N^{\mathrm Tok}}(x) = \Omega(N^\beta), }$$

Tokuda family 被解析淘汰。

## 9. Tool extension

继续扩展真实轨道工具：

    tools/shell_sort_crossing_bonus_adversary.py

SHA-256：

    24C3EC0946AE03A8EEE44F98DB8A8CF5B9E6DBCB78AA78FB39B055193D092153

没有加入 closure、semigroup 或 gcd search。新增：

- exact-integer Tokuda schedule generation；
- 每个 gap 到 $$(9/5)(9/4)^k$$ 的 exact rational error；
- bounded remainders $$4h_{k+1}-9h_k\in[-4,7]$$；
- Zang Theorem 3 exponent certificate；
- 按 pass、physical edge 的 exact low-crossing congestion；
- active edges、maximum congestion 和全 edge average；
- 高 congestion edge 的完整或 capped swap value sequence；
- consecutive value intervals 的 disjoint/nested/overlap 分类；
- 可选 theorem-inspired Tokuda potential adversary；
- 原有完整 inversion-energy、comparison 和 threshold identities。

工具中的 potential candidate 只用于检查 actual-orbit accounting；它不是原文一般
lower bound 的替代证明。

## 10. Finite orbit diagnostics

使用 deterministic structured inputs 加 theorem-inspired potential candidate，不做
hill climbing，得到：

| $$N$$ | finite best source | best $$N_{<T}$$ | potential candidate $$N_{<T}$$ | potential moves | finite max edge congestion |
| ---: | --- | ---: | ---: | ---: | ---: |
| 128 | residue-layered 9 | 486 | 444 | 444 | 3 |
| 256 | residue-layered 20 | 1,187 | 993 | 1,040 | 3 |
| 512 | bit reversal | 2,562 | 2,314 | 2,428 | 4 |
| 1,024 | residue-layered 20 | 6,466 | 5,364 | 5,618 | 6 |
| 2,048 | residue-layered 20 | 15,306 | 13,672 | 14,256 | 6 |

这些数值只验证 edge accounting、exact schedules 和 adversary interface。它们不用于
证明 $$N^\beta$$；在这些小尺度上

$$N^{\beta-1}/\log N$$

本来仍接近常数。渐近结论完全来自 Zang Theorem 3 与第 70 篇 threshold theorem。

## 11. Prior-art 与声明边界

必须严格区分：

- **外部已有：**Zang 2026 Theorem 3 的 rational-geometric Shellsort actual-swap
  lower bound，以及其对 Tokuda-type sequence 的 $$\Omega(N^{1.2695\ldots})$$
  推论；
- **本篇推论：**把该 move lower bound 与动态 crossing occupancy threshold 合并，
  得到 Tokuda 的 $$N_{<T}=\Omega(N^\beta)$$、逐 pass superlinear congestion 和
  unbounded physical-edge congestion；
- **有限工具：**edge sequences、interval relations 和 theorem-inspired candidate
  只是交叉诊断，不扩大解析 theorem。

本篇不能声称：

- 本项目首次证明 Tokuda 有 superlinear worst-case moves；
- Zang 预印本已经同行评审；
- finite table 自身证明 $$N^\beta$$；
- 所有 top-band gcd-one sparse schedules 都失败；
- Hibbard、Knuth、Ciura 或任意 bounded-ratio schedule 被本篇统一排除；
- crossing-bonus 方法对其他 schedules 无用；
- Shellsort 一般不可能达到 worst-case $$O(N\log N)$$。

## 12. Source audit

核对来源：

- Zhenghan Zang, “Improved lower bounds of the time complexity of shellsort,”
  arXiv `2607.08997v1`, submitted 2026-07-10；
- Definition 1：$$T(N,\sigma,L)$$ 是 Shellsort swaps 数；
- Theorem 1：potential difference 到 actual-swap lower bound；
- Lemma 1 / Corollary 1：存在 $$\Omega(N^2)$$ potential separation 的 permutation；
- Theorem 3：bounded-error rational geometric gaps 的 exponent；
- PDF SHA-256：

      BBADF59EF89912BB82BD9D22E35F00892D135FBD5BEB168842B4F9E26B7D7BF0

原文 introductory Tokuda formula 使用 floor notation；本篇不依赖 floor/ceiling
相等，而是直接验证用户指定 ceiling sequence 与 $$(9/5)(9/4)^k$$ 的距离严格小于
`1`，所以仍落入 Theorem 3 的统一 bounded-error 假设。

独立于本篇正文的红队 proof-chain audit 见
[zang-2026-theorem-3-independent-audit.md](references/zang-2026-theorem-3-independent-audit.md)。
该审计重新建立 Definition 1 到 Theorem 3、标准 successful-move 接口、全部充分大
$$N$$ 的 uniform 量词和 same-input crossing subtraction；没有发现需要撤回 Tokuda
specialization 的实质问题。审计修正了初稿由 binary `float` 导致的 exponent 最后
一位展示误差：高精度值开头为 `1.269577289690814900871...`。

## 13. 复现

语法检查：

    python -m py_compile tools\shell_sort_crossing_bonus_adversary.py

Tokuda exact arithmetic、edge congestion 与 theorem-inspired candidate：

    python -B tools\shell_sort_crossing_bonus_adversary.py --sizes 128,256,512,1024,2048 --families tokuda --threshold-constant 1 --exact-n 0 --hill-steps 0 --hill-starts 0 --emit-swaps 0 --emit-congested-edges 2 --edge-swap-cap 12 --tokuda-potential-adversary --late-gcd-regression-max 4 --first-coprime-regression-max 0

输出必须满足：

    status = crossing_bonus_adversary_diagnostics_generated
    diagnostics.length = 5
    unknown_instances = 0

每个 Tokuda row 还必须满足：

    tokuda_arithmetic.remainder_range = [-4,7]
    tokuda_arithmetic.zang_theorem_3_exponent = 1.26957728969081...
    sum(pass.low_crossing_moves) = best_adversary.low_crossing_moves
    maximum pass-edge congestion = best_adversary.maximum_low_crossing_edge_congestion

第 70、71 篇的 late-gcd、first-coprime、exact `N=8` 与 structured regressions 也必须
继续通过。

## 14. Tokuda stop point

Tokuda 是此前承诺的第一且唯一一次 surviving-family attack。结果是明确的
Tokuda-specific no-go，不需要继续尝试 guard inventory：

$$\boxed{ \sup_xN_{<T_N}(w_N^{\mathrm Tok},x) = \Omega(N^{1.269577\ldots}). }$$

因此不换成 Ciura 重跑同一套 edge experiments，也不把 theorem 扩张成所有
bounded-ratio schedules。若继续寻找 worst-case $$O(N\log N)$$ Shellsort，必须换用
一个未被既有 polynomial lower bound 排除的明确 schedule family，或重新评估当前
目标与算法模型；这已经超出本轮 Tokuda attack。

## 15. 结论

第 72 篇给出了用户规定的合格负结果：一个参数化 Tokuda actual-orbit adversary
family 满足

$$\boxed{ N_{<\,N/(K_0\log N)} = \Omega(N^{1.269577\ldots}) = \omega(N\log N). }$$

其 moves lower bound 来自 Zang 2026；low-crossing 与 physical edge-congestion
consequences 来自第 70 篇 threshold identity 和本篇的确定性摊销。由此 Tokuda 的
逐 pass $$O(N)$$ packing、bounded-use guard tokens 和 worst-case $$O(N\log N)$$
comparisons 三者同时被排除。
