# Scratch: Chebyshev quadratic prime-refresh bridge

状态：未编号 survivor laboratory，不是第 82 篇。本文把一次性 prime-power cover修正为
scale-relative quadratic refresh，证明 deleted-prime-layer divisor density、显式
\(O(L)\)-pass schedule与 Report 81 型 protected-component single-pass capacity bound。
这尚未控制 gcd-one directed ideals、跨 stages的 same-orbit accumulation或 full
permutation bridge cost。

## 1. Setup and the exact capacity question

固定

\[
D=D_L=\operatorname{lcm}(1,\ldots,L),
\qquad
M=D^2,
\qquad
m=D.
\tag{1.1}
\]

对每个 prime \(p\le L\)，记

\[
P_p=p^{\lfloor\log_pL\rfloor}
\tag{1.2}
\]

为 \(D\) 的完整 \(p\)-primary factor。考虑当前 denominator \(v\mid D\) 以前已经执行的
denominators，并定义

\[
F_p(v)
=
\max\{f<v:P_p\mid f\}.
\tag{1.3}
\]

对应的最短旧 transverse gap为

\[
B_p(v)=\frac D{F_p(v)}.
\tag{1.4}
\]

所有 denominator严格位于 \(F_p(v)\) 与 \(v\) 之间的 old gaps都被 \(p\) 整除；
gap \(B_p(v)\) 本身不被 \(p\) 整除。因此 Report 81型自由 \(p\)-component profile至多能在
长度 \(B_p(v)\) 的 top suffix中不受 transverse edge约束。

当前 gap为

\[
g=\frac Dv.
\tag{1.5}
\]

当 \(F_p(v)\nmid v\) 时，不能把每条 \(g\)-chain的 suffix长度直接写成整数
\(v/F_p(v)\)。需要先消除这个 rounding漏洞。

### Lemma 1.1（arbitrary-alignment suffix pair capacity）

长度为 \(B\) 的任意 consecutive suffix在全部 gap-\(g\) chains中包含的 position-pair
总数至多

\[
\boxed{
\frac{B^2}{2g}.
}
\tag{1.6}
\]

### Proof

设第 \(a\) 条 chain在 suffix中含 \(n_a\) 个 positions。共有 \(g\) 条 chains，且

\[
\sum_{a=0}^{g-1}n_a=B,
\qquad
|n_a-n_b|\le1.
\tag{1.7}
\]

写 \(B=qg+r\)、\(0\le r<g\)。于是 \(r\) 个 counts为 \(q+1\)，其余为 \(q\)，并有

\[
\sum_an_a^2
=
gq^2+r(2q+1)
\le
\frac{B^2}{g}+B.
\tag{1.8}
\]

所以

\[
\sum_a\binom{n_a}{2}
=
\frac12\left(\sum_an_a^2-B\right)
\le
\frac{B^2}{2g}.
\tag{1.9}
\]

这不要求 \(B/g\) 为整数。\(\square\)

取 \(B=D/F_p(v)\) 与 \(g=D/v\)，任意 localized component assignment的全部可能
same-chain inversion slots遂至多为

\[
\boxed{
\frac{Dv}{2F_p(v)^2}.
}
\tag{1.10}
\]

因此需要维护的准确 scale-relative门槛是

\[
\boxed{
\frac{v}{F_p(v)^2}<3L.
}
\tag{1.11}
\]

在 (1.11) 下，每个 Report 81型 \(p\)-protected single-pass witness的 actual moves都严格
小于

\[
\boxed{
\frac32DL.
}
\tag{1.12}
\]

这里没有声称 (1.12) 控制 arbitrary permutations或一般 directed ideals；它只精确封住
依赖“suffix内部没有 transverse \(p\)-edge”的 component construction。

## 2. Deleted-prime-layer divisor density

Quadratic refresh需要在包含完整 \(P_p\) 的 divisors中找受控 first successor。这等价于
研究

\[
E_p:=\frac D{P_p}.
\tag{2.1}
\]

### Lemma 2.1（\(c\)-dense layer extension）

若 \(n\) 的 ordered divisors为 \(c\)-dense，\(q\nmid n\) 是 prime，且

\[
q\le cn,
\tag{2.2}
\]

则 \(nq^a\) 的 ordered divisors对任意 \(a\ge1\) 仍为 \(c\)-dense。

### Proof

Divisors是 \(q^k\operatorname{Div}(n)\)、\(0\le k\le a\) 的 union。每层内部
\(c\)-dense，而 successive layers的最小值与前层最大值满足

\[
q^{k+1}\le c q^k n.
\tag{2.3}
\]

把多个内部 \(c\)-dense、边界也 \(c\)-connected的 ordered sets取 union不会放大
consecutive ratio。\(\square\)

### Theorem 2.2（deleted-layer 3-density）

对每个 \(L\ge2\) 与 prime \(p\le L\)，\(E_p=D/P_p\) 的 ordered divisors为
3-dense。

### Proof

若 \(E_p=1\) 则平凡。把不超过 \(L\)、但不等于 \(p\) 的 primes递增写成

\[
r_1<r_2<\cdots<r_t.
\tag{2.4}
\]

若 \(p\ne2\)，则 \(r_1=2\)；若 \(p=2\)，则 \(r_1=3\)。所以第一完整 prime-power
layer的 divisor ratios至多为 \(3\)。

设已经加入到 retained prime \(q\)，当前乘积为 \(n\)，下一 retained prime为 \(r\)。若
\(q,r\) 之间没有被删除的 \(p\)，Bertrand postulate给

\[
r<2q\le2n<3n.
\tag{2.5}
\]

若 \(q<p<r\)，连续两次 Bertrand只先给 \(r<4q\)。但此时 \(n\ge2q\)：特殊开头
\(q=2,p=3,r=5\) 中，因 \(L\ge5\)，完整 2-layer已含 \(4\)；其余情形中 \(n\) 还含一个
更早的 retained prime factor。因此

\[
r<4q\le2n<3n.
\tag{2.6}
\]

逐层应用 Lemma 2.1即得结论。\(\square\)

这个 proof显式处理了“新 prime跨过被删除层”的唯一危险点；不能只把原 2-density证明
逐字套用。

### Corollary 2.3（restricted first successor）

若 \(P_p<X<D\)，令 \(F^+\) 是第一个满足

\[
F^+\mid D,
\qquad
P_p\mid F^+,
\qquad
F^+\ge X
\tag{2.7}
\]

的 divisor，则

\[
\boxed{
X\le F^+<3X.
}
\tag{2.8}
\]

确实，把 target除以 \(P_p\) 后在 \(E_p\) 的 ordered divisors中取 first successor，并对
前驱应用 3-density即可。条件 \(X>P_p\) 保证 cofactor target严格大于 \(1\)，所以该
first successor确实有 ordered predecessor；本文的 \(X=LF_{p,k}^2\) 自动满足此条件。

## 3. The explicit quadratic refresh chains

初始 carrier沿用 one-time-cover scratch。对 odd \(p\) 取

\[
u_p
=
P_p2^{\lceil\log_2(L/P_p)\rceil},
\tag{3.1}
\]

对 \(p=2\) 改用 3-power carrier。于是

\[
L\le u_p<3L,
\qquad
u_p\mid D,
\qquad
P_p\mid u_p.
\tag{3.2}
\]

令

\[
F_{p,0}=u_p.
\tag{3.3}
\]

若

\[
LF_{p,k}^2<D,
\tag{3.4}
\]

则令 \(F_{p,k+1}\) 是不小于 \(LF_{p,k}^2\) 的第一个含完整 \(P_p\) 的 \(D\)-divisor。
Corollary 2.3给

\[
\boxed{
LF_{p,k}^2
\le
F_{p,k+1}
<
3LF_{p,k}^2.
}
\tag{3.5}
\]

若 (3.4) 失败，就停止该 prime chain；terminal \(D\) 已满足

\[
D\le LF_{p,k}^2.
\tag{3.6}
\]

若 first successor本身等于 \(D\)，则把它保留为 terminal denominator，(3.5) 仍成立。

## 4. Coverage before the current pass

式 (1.3) 特意排除当前 denominator，所以 carrier stage本身需要单独审计。Dense burst
\(2,3,\ldots,L\) 已经执行了

\[
\widehat F_{p,-1}
=
P_p\left\lfloor\frac L{P_p}\right\rfloor,
\tag{4.1}
\]

且 \(\widehat F_{p,-1}\mid D\)。最大 prime power总满足

\[
P_p>\sqrt L.
\tag{4.2}
\]

确实，若 \(p>\sqrt L\) 则 \(P_p=p\)；否则 maximality给 \(pP_p>L\)，从而
\(P_p>L/p\ge\sqrt L\)。因此在全部 initial carriers仍位于 \(v<3L\) 时，

\[
\frac{v}{F_p(v)^2}
\le
\frac{v}{P_p^2}
<3
<3L.
\tag{4.3}
\]

此后固定 \(p\)。若当前 stage \(v\) 位于 successive prescribed refreshes
\(F_{p,k}\) 与 \(F_{p,k+1}\) 之间，包括 \(v=F_{p,k+1}\) 执行前，则

\[
F_p(v)\ge F_{p,k},
\qquad
v\le F_{p,k+1}<3LF_{p,k}^2.
\tag{4.4}
\]

若该 chain已因 (3.6) 停止，则任意 \(v\le D\) 有

\[
v\le D\le LF_{p,k}^2.
\tag{4.5}
\]

偶然出现的额外 \(P_p\)-multiple只会增大实际 \(F_p(v)\)。所以 sorted union中的每个
filler stage、每个 prime都严格满足 (1.11)。

## 5. Pass budget and geometric backbone

令 \(x_{p,k}=\log F_{p,k}\)。由 (3.5) 的下界，

\[
x_{p,k+1}
\ge
2x_{p,k}+\log L.
\tag{5.1}
\]

从 \(x_{p,0}\ge\log L\) 出发，

\[
x_{p,k}
\ge
(2^{k+1}-1)\log L.
\tag{5.2}
\]

又由 Chebyshev estimate

\[
\log D=\Theta(L),
\tag{5.3}
\]

每个 prime只有

\[
O\left(\log\frac L{\log L}\right)=O(\log L)
\tag{5.4}
\]

个 refreshes。结合 \(\pi(L)=O(L/\log L)\)，全部 prime chains的项数为

\[
\boxed{O(L).}
\tag{5.5}
\]

同时从 \(V_0=L\) 开始保留 unrestricted ordered-divisor backbone：\(V_{j+1}\) 是第一个
满足 \(V_{j+1}\ge2V_j\) 的 \(D\)-divisor。\(D\) 的 2-dense divisor theorem给

\[
2\le\frac{V_{j+1}}{V_j}<4,
\qquad
\#\{V_j\}=O(\log D)=O(L).
\tag{5.6}
\]

最终 denominator set定义为

\[
\boxed{
\mathcal F_L^{\rm refresh}
=
\{V_j\}
\cup
\{F_{p,k}:p\le L\},
}
\tag{5.7}
\]

去重、删除不超过 \(L\) 的项、递增排序，并保留 terminal \(D\)。Backbone保证 sorted
union的相邻 ratio小于 \(4\)，而加入 refreshes只会缩小 gaps。完整 normalized schedule为

\[
\boxed{
\omega_L^{\rm refresh}
=
\left(
\frac D2,\ldots,\frac DL;
\left\{\frac Df:f\in\mathcal F_L^{\rm refresh}\right\}_{f\uparrow}
\right),
}
\tag{5.8}
\]

总 pass数为 \(O(L)=O(\log M)\)，且不存在 unbounded adjacent denominator jump。

## 6. Prime and composite protected-component gate

### Theorem 6.1（quadratic-refresh local-component capacity）

对 schedule (5.8) 的任意 filler stage \(v\) 与任意 prime \(p\mid D\)，所有完全位于
最近 \(p\)-transverse depth \(B_p(v)=D/F_p(v)\) 内的 gap-\(D/v\) position pairs总数
严格小于

\[
\boxed{\frac32DL.}
\tag{6.1}
\]

因此任意 Report 81型 pure \(p\)-component protected-suffix height-key witness在该真实
single pass上的 actual moves也严格小于 (6.1)。

### Proof

把 Lemma 1.1 与 (1.11) 代入 (1.10)。Height-key moves只是这些允许 slots中实际成为
`0-before-1` 的 subset。\(\square\)

若一个 pure protected suffix依赖 composite local gcd \(\delta>1\)，任选
\(p\mid\delta\)。最近 \(p\)-transverse gap不被 \(\delta\) 整除，所以该 construction的
unconstrained depth至多为 \(B_p(v)\)。Theorem 6.1同样给 \(3DL/2\) 的 single-stage
capacity gate。

这里必须保留三条边界：

1. transverse edge进入 suffix后，某些特殊 directed threshold仍可能合法；本文只排除自由
   component selector，不证明 arbitrary directed ideal upper bound；
2. 每 stage的 \(O(DL)\) 不能跨 \(O(L)\) stages直接求和；
3. gcd-one Apéry holes完全不受 Theorem 6.1控制。

## 7. Exact prescribed-family audit

工具
[shell_sort_chebyshev_lcm_bridge.py](../../tools/shell_sort_chebyshev_lcm_bridge.py)
新增三个不搜索 schedule的 modes：

```powershell
python -B tools/shell_sort_chebyshev_lcm_bridge.py `
  --limit 16 `
  --quadratic-refresh

python -B tools/shell_sort_chebyshev_lcm_bridge.py `
  --limit 32 `
  --refresh-local-gcd-ledger

python -B tools/shell_sort_chebyshev_lcm_bridge.py `
  --limit 16 `
  --refresh-ray-ledger
```

当前工具 SHA-256 为
`80B9466BEA62B66D19651AEB4FF7D5AC5ADD39E0F0B2266021728BF7E1B54985`。

Checker按公式构造 maximal prime powers、initial carriers、deleted-layer restricted first
successors、每个 prime refresh chain、geometric backbone与 sorted union。Coverage ledger在
每个 stage使用**执行前**的实际最大 \(P_p\)-multiple，并 exact检查

\[
v<3LF_p(v)^2.
\tag{7.1}
\]

代表性 arithmetic与 local-gcd结果为

\[
\begin{array}{c|r|r|r|c}
L&D&\#\text{passes}&\#\text{unique refresh}&
\max\text{ local capacity}/(DL)\\
\hline
4&12&5&1&1/12\\
8&840&16&4&3/112\\
12&27720&27&9&35/108\\
16&720720&40&11&77/144\\
24&5354228880&67&18&273/544\\
32&144403552893600&104&32&3213/6400
\end{array}
\tag{7.2}
\]

这些是 finite formula regressions，不是 asymptotic bridge-cost evidence。\(L=16\) 时旧
one-time-cover的 \(p=13\)、gap \(45\) relapse已不再出现为 super-\(DL\) component
capacity；最强 detected local-gcd window出现在 denominator \(5544\)、gap \(130\)，其
capacity upper bound为

\[
\frac{77}{144}DL.
\tag{7.3}
\]

对 \(D\le10^6\)，local-gcd mode还在最强 window上用 conditional expectation构造确定
component assignment，并直接计算 height-key actual area。\(L=16\) 的上述 stage得到

\[
\boxed{
\kappa_{130}=1370209
<
6166160
=
\frac{77}{144}DL.
}
\tag{7.4}
\]

左侧是同一个 prefix-fixed component input在真实 pass上的 move count；右侧是与输入无关的
position-slot capacity。这个 finite actual check验证了 capacity interface，但不是
asymptotic upper theorem。

Exact ray-hole ledger则仍给

\[
\begin{array}{c|c}
L&\sum_j\mathsf W_j^{\rm refresh-ray}/(DL)\\
\hline
4&0.437500\\
8&6.522024\\
12&34.843293\\
16&79.199519
\end{array}
\tag{7.5}
\]

所以 quadratic refresh确实压住了 checker检测到的 pure local-gcd protected-suffix
capacity，却没有证明 cumulative ray certificate为 \(O(DL)\)。Ray mass大不是 actual
lower bound；(7.5) 也不能反驳该 family。

Top dense burst加 initial carrier burst的 binary position-moment bound仍为 \(O(DL)\)。
后续 refreshes一直延伸到小 gaps，不能再用同一个 minimum-gap argument证明完整 binary
tail便宜；binary same-orbit accumulation仍属于开放问题。

## 8. Exact remaining fork

本轮已经完成的只是

\[
\boxed{
\text{explicit }O(L)\text{-pass arithmetic refresh}
+
\text{uniform single-stage local-component capacity gate}.
}
\tag{8.1}
\]

下一步可第一次把 prime/component barrier降为次要诊断，主问题转为：

1. refreshed filtration中的 gcd-one directed Apéry ray mass能否 uniform amortize；
2. individually \(O(DL)\) 的 component/directed opportunities能否由同一个 orbit跨 stages
   累积到 \(\omega(DL)\)；
3. 若不能，怎样为 full permutation ranks建立 schedule-specific block potential。

在进入通用 potential前，仍应先寻找 refreshed schedule本身的 same-input binary或
multilevel staircase；不同 stages的 ray maxima不能相加。

后续未编号 scratch-chebyshev-quadratic-refresh-binary-orbit.md 已冻结本文 schedule，并
证明 binary inversion-drop与 Abel identities。它加入 canonical reflected-principal
single-stage diagnostic、formulaic nested-refresh staircase、exact actual orbit ledger和
full semigroup-hole checkpoint upper certificate。小规模 exhaustion与 \(L\le16\) 的
finite explicit inputs尚未给出渐近正负结论，所以本文与后续均未建立 Report 82。

## 9. Report 82 threshold

本 scratch不建立第 82 篇。正向门槛仍是对准确 prefix-conditioned class证明

\[
C_{\rm move}(y;\omega_L^{\rm refresh})=O(DL)
\tag{9.1}
\]

并完成 physical bridge upper lift。负向门槛必须给出同一个显式 input上的

\[
C_{\rm move}(y_L;\omega_L^{\rm refresh})=\omega(DL),
\tag{9.2}
\]

或证明全部 \(O(L)\)-pass scale-relative refresh families仍保留参数化 protected actual
witness。Arithmetic feasibility、local-gcd ledger消失或 finite ray ratios都不够成篇。
