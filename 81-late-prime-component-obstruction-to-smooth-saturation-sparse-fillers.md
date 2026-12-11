# 81. Late-prime component obstruction to smooth-saturation sparse fillers

状态：解析 no-go theorem。本文关闭 Chebyshev--lcm dense burst加 greedy geometric
divisor filler，并同时关闭任意 denominator至少逐次翻倍的 redundant divisor filler。
证明给出同一个 top-anchor-fixed、dense-burst-fixed、earlier-filler-fixed input，在一个真实
late-prime filler pass支付 super-$$D_L\log D_L$$ normalized moves。本文不关闭后半段本身也
scale-dense的 prime-cover fillers。

## 1. Schedule class and theorem statement

令

$$D=D_L=\mathrm{lcm}(1,\ldots,L), \qquad M=D^2, \qquad m=D. \qquad\text{(1.1)}$$

Dense saturation burst使用 denominators

$$2,3,\ldots,L, \qquad\text{(1.2)}$$

即 normalized gaps

$$P_L = \left\{ \frac D2,\frac D3,\ldots,\frac DL \right\}. \qquad\text{(1.3)}$$

其后取 divisor filler

$$L=f_0<f_1<\cdots<f_s=D, \qquad f_j\mid D, \qquad\text{(1.4)}$$

并假设 multiplicative sparsity

$$\boxed{ f_{j+1}\ge2f_j \qquad(0\le j<s). } \qquad\text{(1.5)}$$

对应 filler gaps为

$$g_j=\frac D{f_j}. \qquad\text{(1.6)}$$

经典 Chebyshev identity给出

$$\log D=\psi(L)=\Theta(L). \qquad\text{(1.7)}$$

本文主定理如下。

### Theorem 1.1（late-prime actual-pass obstruction）

存在绝对常数

$$\eta = \sqrt{\frac{\log2}{32}} >0 \qquad\text{(1.8)}$$

与 $$L_0$$，使对每个 $$L\ge L_0$$ 及每条满足 (1.4)--(1.5) 的 filler，存在

$$p\text{ prime}, \qquad \frac L2<p\le L, \qquad\text{(1.9)}$$

和第一个满足 $$p\mid f_i$$ 的 filler denominator $$f_i$$，使

$$f_i>\exp(\eta\sqrt L). \qquad\text{(1.10)}$$

存在同一个 normalized permutation

$$y_L\in \mathrm{Fix} \left( P_L,\frac D{f_1},\ldots,\frac D{f_{i-1}} \right) \qquad\text{(1.11)}$$

并在真实 gap $$g_i=D/f_i$$ pass满足

$$\boxed{ \kappa_{g_i}(y_L) \ge \frac{Df_i}{32p^2} > \frac{D}{32L^2} \exp(\eta\sqrt L). } \qquad\text{(1.12)}$$

所以 normalized full schedule worst-case cost满足

$$\frac{ C_{\mathrm move}(y_L;\omega_L) }{DL} \ge \frac{\exp(\eta\sqrt L)}{32L^3} \longrightarrow\infty. \qquad\text{(1.13)}$$

对任意 aligned $$N=KD^2$$，block-order lift进一步给出

$$\boxed{ \mathscr B_N(D^2,D) \ge \frac{Nf_i}{32p^2} > \frac{N}{32L^2} \exp(\eta\sqrt L) = \omega(N\log M). } \qquad\text{(1.14)}$$

## 2. A large prime missed by all early filler denominators

定义 late-prime interval

$$\mathcal P_L = \left\{ p\text{ prime}:\frac L2<p\le L \right\}. \qquad\text{(2.1)}$$

这里只使用 prime number theorem的标准区间推论

$$\pi(L)-\pi(L/2) = \left(\frac12+o(1)\right) \frac L{\log L}. \qquad\text{(2.2)}$$

因此存在 $$L_{\mathrm PNT}$$，使对全部 $$L\ge L_{\mathrm PNT}$$，

$$\boxed{ |\mathcal P_L| \ge \frac{L}{4\log L}. } \qquad\text{(2.3)}$$

令

$$T_L=\exp(\eta\sqrt L), \qquad \eta=\sqrt{\frac{\log2}{32}}. \qquad\text{(2.4)}$$

### Lemma 2.1（prime-coverage bound）

充分大 $$L$$ 时，全部满足 $$f_j\le T_L$$ 的 filler denominators合起来，不能被
$$\mathcal P_L$$ 的每个 prime整除。

### Proof

由 (1.5)，

$$f_j\ge2^jL. \qquad\text{(2.5)}$$

所以 $$f_j\le T_L$$ 的 indices数至多

$$1+\frac{\log(T_L/L)}{\log2} \le \frac{2\eta}{\log2}\sqrt L \qquad\text{(2.6)}$$

对充分大 $$L$$ 成立。

每个 $$f_j\le T_L$$ 所含的 $$\mathcal P_L$$-primes数至多

$$\frac{\log T_L}{\log(L/2)} \le \frac{2\eta\sqrt L}{\log L}. \qquad\text{(2.7)}$$

因此全部 early denominators可覆盖的大素数总数至多

$$\frac{4\eta^2}{\log2} \frac L{\log L} = \frac18\frac L{\log L}, \qquad\text{(2.8)}$$

严格小于 (2.3)。故存在

$$p\in\mathcal P_L \qquad\text{(2.9)}$$

不整除任何 $$f_j\le T_L$$。$$\square$$

因为 terminal denominator $$f_s=D$$ 含有每个 $$p\le L$$，令 $$i$$ 是第一个满足

$$p\mid f_i \qquad\text{(2.10)}$$

的 filler index。Lemma 2.1立刻给出

$$\boxed{ f_i>T_L. } \qquad\text{(2.11)}$$

注意 $$f_0=L$$ 已包含在 coverage count中；若 $$L=p$$ 本身是 prime，则该 $$p$$ 已被
early denominator覆盖，不会被 Lemma 2.1选择。

## 3. Exact late-prime local-fiber geometry

因为

$$\frac L2<p\le L,$$

有

$$v_p(D)=1. \qquad\text{(3.1)}$$

令

$$g=\frac D{f_i}, \qquad B=\frac Dp, \qquad R=\frac{f_i}{p}. \qquad\text{(3.2)}$$

由于 $$p\mid f_i$$，$$R$$ 是整数，并且

$$\boxed{ \gcd(g,p)=1, \qquad B=Rg. } \qquad\text{(3.3)}$$

对任意 earlier filler denominator $$f_j$$、$$j<i$$，first-occurrence定义给
$$p\nmid f_j$$。由 $$v_p(D)=1$$，

$$p\mid\frac D{f_j}. \qquad\text{(3.4)}$$

对 dense generator $$D/d$$、$$2\le d\le L$$，若 $$d\ne p$$，则
$$p>L/2$$ 保证 $$p\nmid d$$，所以

$$p\mid\frac Dd. \qquad\text{(3.5)}$$

唯一不被 $$p$$ 整除的 dense generator是

$$\frac Dp=B. \qquad\text{(3.6)}$$

所以全部 earlier generators中，严格小于 $$B$$ 的 generators都被 $$p$$ 整除；唯一
可能破坏 $$p$$-components的 dense generator恰位于长度 $$B$$。

## 4. Protected-suffix ideal

取顶端 suffix

$$J=[D-B,D). \qquad\text{(4.1)}$$

对任意 component assignment

$$W=(W_0,\ldots,W_{p-1})\in\{0,1\}^p, \qquad\text{(4.2)}$$

定义 bit profile

$$\boxed{ z_x = \begin{cases} 1,&0\le x<D-B,\\ W_{x\bmod p},&D-B\le x<D. \end{cases} } \qquad\text{(4.3)}$$

### Lemma 4.1（protected-suffix legality）

对每个 $$W$$，profile (4.3) 都是 earlier directed poset的 order ideal indicator。

### Proof

考虑任意 earlier semigroup edge

$$u\longrightarrow v=u+t<D. \qquad\text{(4.4)}$$

需要证明 $$z_v\le z_u$$。

1. 若 $$u,v<D-B$$，两端都是 $$1$$。
2. 若 $$u<D-B\le v$$，source为 $$1$$，所以 $$z_v\le z_u$$。
3. 若 $$u,v\in J$$，则 $$t<B$$。任何表示 $$t$$ 的旧 semigroup generators也必须
   严格小于 $$B$$，故由 (3.4)--(3.6) 全部被 $$p$$ 整除。因此 $$p\mid t$$，两端
   residue modulo $$p$$ 相同，bits相等。
4. 长度至少为 $$B$$ 的 edge不能完全位于长度恰为 $$B$$ 的 half-open suffix $$J$$。

所以所有 old edges都满足 order-ideal inequality。$$\square$$

按 key

$$x\longmapsto(-z_x,x) \qquad\text{(4.5)}$$

排序 positions并赋 ranks，得到 normalized height-key permutation $$y_z$$。Lemma 4.1
与第 77、80 篇 height-key interface给出

$$\boxed{ y_z\in \mathrm{Fix} \left( P_L,\frac D{f_1},\ldots,\frac D{f_{i-1}} \right). } \qquad\text{(4.6)}$$

因此可以把 $$y_z$$ 直接作为 normalized schedule的原始输入：dense burst与全部 earlier
fillers均 no-op，同一个 input原封不动到达 gap $$g$$。

## 5. Exact suffix alignment and expected actual area

每条 gap-$$g$$ chain在 $$[0,D)$$ 中含 $$f_i$$ 个 positions。由 (3.3)，

$$D-B=(f_i-R)g, \qquad\text{(5.1)}$$

所以每条 chain与 suffix $$J$$ 的 intersection精确是最后 $$R$$ 个 chain slots；没有
floor、ceiling或 boundary loss。

沿 chain前进一步会把 residue modulo $$p$$ 加 $$g$$。由 $$\gcd(g,p)=1$$，这是
$$\mathbb Z/p\mathbb Z$$ 上的 full cycle。因此一个 suffix segment内各 residue的出现
次数 $$n_c$$ 两两相差至多 $$1$$，并满足

$$\sum_{c=0}^{p-1}n_c=R. \qquad\text{(5.2)}$$

独立均匀选择 $$W_0,\ldots,W_{p-1}$$。一条 chain suffix内，来自不同 residues的每个
earlier--later pair以概率 $$1/4$$ 成为 `0-before-1`。所以

$$\mathbb E I_{\mathrm chain} = \frac14 \left[ \binom R2 - \sum_{c=0}^{p-1}\binom{n_c}{2} \right]. \qquad\text{(5.3)}$$

由 (2.11)，对充分大 $$L$$，

$$R=\frac{f_i}{p} > \frac{\exp(\eta\sqrt L)}L \ge2p. \qquad\text{(5.4)}$$

Balanced counts给

$$\max_cn_c \le \frac Rp+1 \le \frac{3R}{2p}, \qquad\text{(5.5)}$$

从而因 $$p\ge3$$，

$$\sum_cn_c^2 \le R\max_cn_c \le \frac{3R^2}{2p} \le \frac{R^2}{2}. \qquad\text{(5.6)}$$

故 distinct-residue unordered pairs至少为

$$\frac12\left(R^2-\sum_cn_c^2\right) \ge \frac{R^2}{4}. \qquad\text{(5.7)}$$

代回 (5.3) 甚至得到 $$\mathbb E I_{\mathrm chain}\ge R^2/16$$。为保留统一余量，以下只用

$$\boxed{ \mathbb E I_{\mathrm chain} \ge \frac{R^2}{32}. } \qquad\text{(5.8)}$$

共有 $$g=D/f_i$$ 条 chains。Prefix bits全部为 $$1$$，所以 prefix内部及
prefix--suffix pairs都不产生 `0-before-1`；总期望 actual area满足

$$\begin{aligned} \mathbb E I_g(z) &\ge \frac D{f_i}\cdot\frac{R^2}{32}\\ &= \frac{Df_i}{32p^2}. \end{aligned} \qquad\text{(5.9)}$$

## 6. Deterministic component selector

对 distinct residues $$a\ne b$$，令 $$C_{ab}$$ 是全部 gap-$$g$$ suffix segments中，
residue $$a$$ 的 slot严格早于 residue $$b$$ 的 position-pair数。Exact area为

$$I_g(W) = \sum_{a\ne b}C_{ab}(1-W_a)W_b. \qquad\text{(6.1)}$$

从全部 undecided bits fair independent开始，依次处理 $$a=0,1,\ldots,p-1$$。分别计算
$$W_a=0$$ 与 $$W_a=1$$ 时的条件期望，选择较大者；相等时选 $$0$$。Total expectation
保证每步不降低条件期望，最后得到唯一 lexicographically first assignment $$W^*$$，且

$$\boxed{ I_g(W^*) \ge \mathbb E I_g(W) \ge \frac{Df_i}{32p^2}. } \qquad\text{(6.2)}$$

所以 witness完全确定；随机性不进入 schedule、input或实际执行。

## 7. Actual moves and physical lift

令 $$z=z(W^*)$$，并取 Section 4 的 $$y_z$$。Amplitude-one height-key identity给

$$\boxed{ \kappa_g(y_z) = I_g(z) \ge \frac{Df_i}{32p^2}. } \qquad\text{(7.1)}$$

结合 $$p\le L$$ 与 (2.11)，得到 (1.12)--(1.13)。这是一个真实 single-pass
successful-move lower bound：此前全部 passes对同一个 input均 no-op。

现在取 $$N=KD^2$$。Chebyshev--lcm scratch的 block-order lift把每个 normalized
permutation复制到 $$KD=N/D$$ 个互不互动的 residue-block copies，并被全部 top-anchor
gaps固定。因此

$$C_{\mathrm move}(x;\mathcal B_L) = \frac ND C_{\mathrm move}(y_z;\omega_L) \ge \frac ND\kappa_g(y_z). \qquad\text{(7.2)}$$

代入 (7.1) 即得

$$\mathscr B_N(D^2,D) \ge \frac{Nf_i}{32p^2} > \frac{N}{32L^2}\exp(\eta\sqrt L). \qquad\text{(7.3)}$$

又由 $$\log M=2\log D=\Theta(L)$$，这就是 (1.14)。Theorem 1.1证毕。

## 8. Exact regression

工具
[shell_sort_chebyshev_lcm_bridge.py](../../tools/shell_sort_chebyshev_lcm_bridge.py)
加入 `--protected-prime` 与 `--verify-protected-permutation`。它：

1. 找到第一个含指定 late prime的 filler denominator；
2. 检查全部 old generators below $$B=D/p$$ 被 $$p$$ 整除；
3. 构造全部 suffix component-pair weights $$C_{ab}$$；
4. 用 exact quarter-unit conditional expectations决定 $$W^*$$；
5. 可选构造完整 height-key permutation；
6. 验证全部 earlier passes no-op；
7. 验证真实 gap moves精确等于 suffix area。

最小回归取

$$L=8, \qquad D=840, \qquad p=7. \qquad\text{(8.1)}$$

第一个含 $$7$$ 的 filler denominator为 $$f_i=84$$，所以

$$g=10, \qquad B=120, \qquad R=12. \qquad\text{(8.2)}$$

Deterministic selector为

$$W^*=(0,1,0,1,1,0,0), \qquad\text{(8.3)}$$

真实 permutation regression验证全部 earlier gaps固定，并在 gap $$10$$ 支付

$$\boxed{ \kappa_{10}=174 } \qquad\text{(8.4)}$$

moves。有限回归只检查公式与 reachability；Theorem 1.1 的渐近结论不依赖扫描。

当前工具 SHA-256 为

```text
80B9466BEA62B66D19651AEB4FF7D5AC5ADD39E0F0B2266021728BF7E1B54985
```

## 9. Scope and the remaining CRT survivor

证明只使用 filler的以下性质：

1. $$f_j\mid D_L$$；
2. $$f_0=L$$（更一般地，起点至少为 $$L$$ 也可）；
3. $$f_{j+1}\ge2f_j$$；
4. $$f_s=D_L$$。

它不使用 greedy rule的 upper ratio $$f_{j+1}/f_j<4$$。因此关闭的是

$$\boxed{ \text{dense smooth saturation }2,\ldots,L + \text{ multiplicatively sparse redundant divisor filler}. } \qquad\text{(9.1)}$$

它特别关闭 Chebyshev--lcm greedy filler laboratory。

本文没有关闭允许

$$\Omega\left(\frac L{\log L}\right) \qquad\text{(9.2)}$$

个 prime-cover denominators继续密集出现在后半段的 fillers。Prime-avoidance counting在
这种 scale-dense suffix中不再保证 late uncovered prime。新的唯一 CRT survivor因此是

$$\boxed{ \text{dense smooth saturation} + \text{同样 scale-dense 的 prime-cover filler}. } \qquad\text{(9.3)}$$

本文也没有证明一般 non-divisor、non-CRT或 random-band bridges失败，更没有证明一般
Shellsort不可能达到 worst-case $$O(N\log N)$$。

后续未编号 `scratch-chebyshev-prime-power-cover-bridge.md` 已实例化一次性 top-window
prime-power cover。该 family满足 cover lcm与 pass budget，但 exact ledger显示 carrier
gap只把 protected suffix缩短，并不永久消灭 prime fiber；$$L=8,16$$ 有 finite
same-input relapse witnesses。这个后续结果不改变 Theorem 1.1 的 sparse-filler结论，也
尚未达到 Report 82 的参数化门槛。

再后续的未编号 quadratic prime-refresh scratch按
$$F_{p,k+1}\asymp LF_{p,k}^2$$ 更新每个完整 prime-power layer，并与 geometric
backbone取 union。它在 $$O(L)$$ passes内保证
$$v/F_p(v)^2<3L$$，从而把本文类型的 pure local-component protected-suffix
single-pass capacity统一压到 $$<3D_LL/2$$。这只封住本文 witness的 scale-relative
复发，不是 full bridge upper theorem，也不改变本文对 multiplicatively sparse fillers的
负向结论。
