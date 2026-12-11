# 有符号整数球计数关闭 two-sorted 固定合并的比较数窗口

2026-10-11。Root 独立续推 §274。本文保留已证明的实际 scalar fold、商向量
注入和同源最坏输入，只修正计数容量：canonical coordinate 字符串并非任意字符串。
用真实有符号整数球容量消去旧 lower 的 loglog 损失。
未 Lean 验证，无文献首创声明。最终 unrestricted Shellsort 匹配界仍未解决。

## 1. 已有实际接口与量词

对长度 N 的全部 Fix(2) 输入，选同一个固定合法 gap word w，要求完成排序。
顺序与重复任意。§273 已证明保留 2-sortedness；可删去 even gaps、vacuous gaps、
非新 minimum 的 odd gaps 与 gap1 后的 noops。moves 保持，comparisons 只减。
所以 lower 可在严格降序 odd word ending1 上证明，再传回原始 word。

记 m=floor(N/2)、M=floor(m/2)，以下取 M>=2。p 是 normalized word 中 q<=m
的 pass 数。对 starting edge e=1,...,M，沿同一个 word 真正更新

    d_i=floor((e_(i-1)+(q_i-1)/2)/q_i),
    e_i=(-1)^(d_i)(e_(i-1)-q_i d_i),
    A_w(e)=sum_i |d_i|.

Centered remainder 保证 |e_i|<=|e_(i-1)|。q>m 时 (q-1)/2>=M，故 d_i=0，
这些 passes 对测试 edges 全程 inert。令 K=max_{1<=e<=M} A_w(e)。
所有 edges 在最后 gap1 后归 0。给定 p 个 paid coordinates 的 signed digits，
从末端 0 逆推 e_(i-1)=q_i d_i+(-1)^d_i e_i，唯一恢复原始 e。
所以 M 个 starting edges 给 M 个不同的整数向量 d in Z^p，且 ||d||_1<=K。

§273 的同源模板 B^j(AB)^(m-j)A^(j+epsilon)，其中 j<=M 满足 A_w(j)=K，
实际 moves 至少 (m-M)K。每个 paid pass 在这个相同输入上也有实际
C_q>=N-q>=m。因此若该模板的总 comparisons 为 C，有

    C>=mp, C>=(m-M)K>=mK/2.                           (SB1)

没有相加不同趟或不同输入的 maximum。

## 2. 真实整数球容量：旧字符串界丢失了 coordinate order

定义 D_p(K)=#{d in Z^p: ||d||_1<=K}。精确计数是

    D_p(K)=sum_{j=0}^{min(p,K)} 2^j binom(p,j)binom(K,j). (SB2)

证明：选 j 个非零 coordinates，各选符号；j 个正整数 magnitude 的总和至多 K
共有 binom(K,j) 种（stars and bars，包括 slack），j=0 给零向量。
对任意 0<z<1，正 coefficient 的 generating function 给

    D_p(K) <= z^(-K) [(1+z)/(1-z)]^p.                  (SB3)

因为 sum_{d in Z^p} z^||d||_1=[(1+z)/(1-z)]^p，球内每项至少 z^K。
特别取 z=1/2，即 D_p(K)<=2^K 3^p。结合注入与 (SB1)，得到

    M<=D_p(K)<=2^K 3^p<=12^(C/m),
    C>=m ln(M)/ln(12).                                (SB4)

这对该明确同源模板已经成立，因此当然是 max_{x in Fix(2)} C_w(x) 的 lower。
N 大时 m=Theta(N)、ln M=Theta(ln N)，所有 fixed legal words 统一得到

    beta_(2,C)(N)=Omega(N log N).                      (SB5)

§274 的 M<=(2p+1)^K 是合法但较松的 injection bound；canonical strings
严格按 coordinate 排序，不能把它们的全部自由字符串容量用作 sharp tradeoff。
此处不是否定旧结论，而是增强它。

## 3. 比较数最优值闭合，move-only 不自动闭合

既有 descending powers-of-three word 用 O(log N) passes，balanced ternary
digit fee A_w(e)=O(log N)。§273 exact gross-action formula 给全部 Fix(2) 输入
W_w<=m max_{e<=m} A_w(e)=O(N log N)，加每趟至多 N 次失败比较，仍 O(N log N)。
故所有整数 N 上

    beta_(2,C)(N)=Theta(N log N).                      (SB6)

此 upper 来自旧 actual pure-three 机制，不是本文新构造。
lower 中 p 项支付的是 comparisons。大量 passes 对 moves 没有统一线性 scan 代价，
不能据 (SB4) 宣称 beta_(2,W)=Omega(N log N)；受限 move-only 最优仍另有义务。
本文也没有把实际 uniform-input 平均成本求出来。

## 4. 已完成偶数 barrier 递归：同源相加，新的必要 arity 尺度

取 n=2^h，arity k=2^{d(h)}，1<=d(h)<=h。先用全部 k 倍 gap 在 k 个等长
residue children 内真正完成排序，随后执行共同固定 merger M_h。
其 b_h=max_{y in Fix(k)} C_(M_h)(y)。由于 2 divides k，Fix(2) subset Fix(k)，
所以由 (SB6) 的 lower，b_h>=c 2^h h，常数统一、h 充分大。

§271 completed-gcd barrier 的成本/output 独立性确保每个 y in Fix(k) 都有
prefix-maximizing 原始 preimage。因而这是实际 max 的 exact recurrence：

    B(h)=2^{d(h)} B(h-d(h))+b_h,
    B(H)/2^H=sum_{visited levels h} b_h/2^h
                         >=c sum_{large visited h} h.  (SB7)

不是证明证书上独立 maxima 的相加；每次 barrier 用实际 fiber lift 建立同源相容。
若不同 children 使用不同合法 subwords，它们的 maxima 也因 disjoint scaled
classes 同时可达；相应平均 recurrence 仍保同源，但本文只用 equal-child family。

令 Delta_H=max d(h) over visited h in [H/2,H]。下降穿过该区间需总 drop>H/2，
故至少 H/(2 Delta_H) 个这样的 visited levels，每层 h>=H/2。因此

    B(H)=Omega(2^H H^2/Delta_H).                       (SB8)

只要求 sufficiently large H；rounding 不影响常数。这严格增强 §274–276：

* binary 或 uniformly bounded even arity：lower Omega(N(log N)^2)，配合已有
  pure-three binary recursion upper，这个递归家族的最优 comparisons 为 Theta(N log^2 N)。
* polylog even arity k(n)<=(log n)^a（a 固定）：Delta_H=O(log H)，lower
  Omega(N(log N)^2/loglog N)。§276 的 nlog n/loglog n merger target 对任何 even k
  已由 (SB5) 与 Fix(2) inclusion 排除，因此原 conditional sufficiency 无法在该窗口实现。
* 更一般 uniform log k(n)=o((loglog n)^2)：Delta_H=o((log H)^2)，lower
  omega(N(log N/loglog N)^2)，仍严格高于 Poonen matching scale。

若该 completed-even-barrier family 要达到 O(N(log N/loglog N)^2)，top-half
levels 的平均 drop 必须达到 Omega((log H)^2)；至少存在相应 large drop。
这意味着一些 arities 至少 exp(Omega((loglog n)^2))。不声称每层都必须这么大，
不证明这么大 arity 足够，也不排 odd arity、未完成barrier的实际交织、或一般words。

## 5. 验证范围与对长期方向的影响

verify_root_two_sorted_signed_ball_scan.py 不导入冻结verifier，独立实现 scalar
quotient/inverse、实际普通 arrays 的 insertion、signed ball 与 rational generating bound。
180个球公式/界、841个小球向量、7304个words、51232个实际edge codes、
7304个明确same-source runs、16898个scanchecks、198个arbitrary order/repetition/even
增补word核全部通过。另对18种dyadic arity/drop accounting核exact level sum。
无限 lower 由 signed-ball 容量和 actual scan 建立，不靠 finite minimax 外推。

§276 conditional upper implication 作为逻辑蕴涵仍正确，但其 even-polylog antecedent
现已被排除；后续不能继续把它当尚可实现的正向候选。更合理的正向 gate 是无完整
barrier的多gap历史交织，或明确支付更大arity的共同rank预算。当前任意固定word的
worst comparisons 仍处于 Poonen与Pratt窗口，最终匹配界未知，goal active。
