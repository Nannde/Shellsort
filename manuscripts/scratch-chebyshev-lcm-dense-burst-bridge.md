# Scratch: Chebyshev--lcm dense-burst bridge

状态：未编号 theorem-finding note。本文实例化第 80 篇留下的 scale-dense CRT survivor，
证明 arithmetic filler、product/lifting、binary burst与 ray-hole interfaces；其最终
late-prime protected-suffix actual obstruction已提升为第 81 篇。

## 1. The unique explicit laboratory

固定整数 \(L\ge2\)，令

\[
\boxed{
D_L
=
\Lambda_L
:=
\operatorname{lcm}(1,2,\ldots,L),
\qquad
M_L=D_L^2,
\qquad
m_L=D_L.
}
\tag{1.1}
\]

于是

\[
\frac{M_L}{m_L}=D_L=M_L^{1/2}.
\tag{1.2}
\]

经典 Chebyshev function identity为

\[
\log D_L
=
\psi(L)
=
\sum_{p^a\le L}\log p.
\tag{1.3}
\]

Chebyshev bounds给出 \(\psi(L)=\Theta(L)\)，所以

\[
L=\Theta(\log D_L)=\Theta(\log M_L).
\tag{1.4}
\]

Dense effective burst使用 denominators

\[
2,3,\ldots,L,
\tag{1.5}
\]

对应 physical gaps

\[
\frac{M_L}{2},
\frac{M_L}{3},
\ldots,
\frac{M_L}{L}.
\tag{1.6}
\]

到 denominator \(L\) 时 cumulative lcm恰为 \(D_L\)。Effective stages正是
\(d=p^a\le L\) 首次引入新的最大 prime power exponent的 stages；其余
\(2\le d\le L\) 已经是 redundant，但整个 burst仍是显式的 dense consecutive block。

## 2. Divisors of \(D_L\) are 2-dense

称整数 \(n\) 的 divisors为 2-dense，若把它们递增排列为

\[
1=t_0<t_1<\cdots<t_v=n,
\]

则

\[
t_{i+1}\le2t_i
\qquad(0\le i<v).
\tag{2.1}
\]

### Lemma 2.1（prime-power layer extension）

若 \(n\) 的 divisors为 2-dense，\(p\nmid n\) 是 prime，且 \(p\le2n\)，则对任意
\(a\ge1\)，整数 \(np^a\) 的 divisors也为 2-dense。

### Proof

Divisors of \(np^a\) 是 layers

\[
p^k\operatorname{Div}(n),
\qquad
0\le k\le a
\tag{2.2}
\]

的 union。每个 layer内部相邻 ratios至多为 \(2\)。第 \(k\) 个 layer最大值为
\(p^kn\)，下一 layer最小值为 \(p^{k+1}\)，边界 ratio为

\[
\frac{p^{k+1}}{p^kn}
=
\frac pn
\le2.
\tag{2.3}
\]

若相邻 layers overlap，向 union加入额外 points只会进一步缩小 consecutive ratios。
所以整个 divisor set为 2-dense。\(\square\)

### Theorem 2.2（Chebyshev--lcm divisor density）

对每个 \(L\ge2\)，\(D_L=\operatorname{lcm}(1,\ldots,L)\) 的 divisors为
2-dense。

### Proof

把不超过 \(L\) 的 primes递增写成

\[
2=p_1<p_2<\cdots<p_t
\]

并令 \(a_i\) 是满足 \(p_i^{a_i}\le L\) 的最大 exponent。Divisors of
\(p_1^{a_1}=2^{a_1}\) 的 consecutive ratios恰为 \(2\)。

归纳假设

\[
n_{i-1}=\prod_{u<i}p_u^{a_u}
\]

已有 2-dense divisors。由 Bertrand postulate，

\[
p_i<2p_{i-1}\le2n_{i-1}.
\tag{2.4}
\]

应用 Lemma 2.1 加入完整 prime-power layer \(p_i^{a_i}\)。归纳到 \(p_t\) 即得

\[
n_t
=
\prod_{p\le L}p^{\lfloor\log_pL\rfloor}
=
D_L.
\]

\(\square\)

## 3. Deterministic \([2,4)\)-ratio filler

因为 \(L\mid D_L\)，从

\[
f_0=L
\]

开始递归定义：若 \(f_i<D_L\)，令 \(f_{i+1}\) 是第一个满足

\[
f_{i+1}\mid D_L,
\qquad
f_{i+1}\ge2f_i
\tag{3.1}
\]

的 divisor。

这个 divisor总存在。确实，任意 proper divisor \(f_i<D_L\) 都满足
\(f_i\le D_L/2\)，所以 terminal divisor \(D_L\) 本身已是 (3.1) 的 candidate。

令 \(a_i\) 是 \(f_{i+1}\) 在完整 ordered divisor list中的前驱。由 minimality，

\[
f_i\le a_i<2f_i.
\]

Theorem 2.2给

\[
f_{i+1}\le2a_i<4f_i.
\]

因此

\[
\boxed{
2
\le
\frac{f_{i+1}}{f_i}
<
4.
}
\tag{3.2}
\]

每步至少翻倍，故过程在

\[
s
\le
1+\log_2(D_L/L)
=
O(\log D_L)
\tag{3.3}
\]

步内到达 \(f_s=D_L\)。这条 filler完全由 ordered divisors的 first-successor rule
决定，不搜索 gap words。

## 4. The complete physical and normalized schedules

完整 bridge denominators定义为

\[
\boxed{
2,3,\ldots,L,
f_1,f_2,\ldots,f_s=D_L.
}
\tag{4.1}
\]

因为 \(f_1\ge2L\)，它们严格递增。Physical bridge gaps为

\[
\mathcal B_L
=
\left(
\frac{M_L}{2},
\frac{M_L}{3},
\ldots,
\frac{M_L}{L},
\frac{M_L}{f_1},
\ldots,
\frac{M_L}{D_L}
\right).
\tag{4.2}
\]

由 (1.4)、(3.3)，pass count为

\[
(L-1)+s
=
O(\log D_L)
=
O(\log M_L).
\tag{4.3}
\]

每个 physical gap都是 \(m_L=D_L\) 的倍数。除去该公共 factor，得到 length-\(D_L\)
normalized schedule

\[
\boxed{
\omega_L
=
\left(
\frac{D_L}{2},
\frac{D_L}{3},
\ldots,
\frac{D_L}{L},
\frac{D_L}{f_1},
\ldots,
1
\right).
}
\tag{4.4}
\]

这就是本 note唯一研究的 full burst-plus-filler actual schedule。

## 5. Product decomposition

取 aligned size

\[
N=KM_L=KD_L^2.
\tag{5.1}
\]

因为 \(\mathcal B_L\) 的每个 gap都是 \(m_L\) 的倍数，bridge保持 positions modulo
\(m_L\)。所以物理数组分解成 \(m_L=D_L\) 条 residue chains，每条 chain长度为
\(KD_L\)，并执行 normalized schedule \(\omega_L\)。

一般 input在每条 normalized chain上仍可能跨越相邻 \(M_L\)-blocks互动；因此这只是
length-\(KD_L\) direct-product decomposition，不自动给 length-\(D_L\) upper bound。
下一节的 block-order lift则给出反方向的 exact lower-bound interface。

## 6. Exact block-order lifting

任取 \(y\in S_{D_L}\)。把 physical position唯一写成

\[
i
=
\ell M_L+a+t m_L,
\qquad
0\le\ell<K,
\quad
0\le a<m_L,
\quad
0\le t<D_L.
\tag{6.1}
\]

定义 lifted permutation

\[
\boxed{
x_i
=
\bigl(\ell D_L+y_t\bigr)m_L+a.
}
\tag{6.2}
\]

这确实把 ranks \(0,\ldots,N-1\) 各使用一次。不同 \(M_L\)-blocks按 \(\ell\)
严格 value-ordered；每个 residue \(a\) 在每个 block内都携带同一个 pattern \(y\)。

第 74 篇 top anchor的全部 gaps至少为 \(M_L\)。沿任何这样的 forward edge，destination
至少进入下一个 \(M_L\)-block，所以 (6.2) 的 value严格增加。因此

\[
x
\in
\operatorname{Fix}(\mathcal A_{M_L})
=
\operatorname{Im}(T_{\mathcal A_{M_L}}).
\tag{6.3}
\]

Bridge gaps保持 residue \(a\)。每条 corresponding chain是 \(K\) 个 copies of \(y\)
的串接，而 earlier block中的全部 values都小于 later block中的全部 values，所以不存在
cross-block inversion。每一 pass都独立作用于这 \(K D_L\) 个 normalized copies。

因此有 exact identity

\[
\boxed{
C_{\rm move}(x;\mathcal B_L)
=
KD_L\,C_{\rm move}(y;\omega_L)
=
\frac N{D_L}C_{\rm move}(y;\omega_L).
}
\tag{6.4}
\]

Terminal anchor只会增加非负成本，所以定义

\[
\boxed{
\mathcal T_L
:=
\max_{y\in S_{D_L}}C_{\rm move}(y;\omega_L)
}
\tag{6.5}
\]

后，bridge rescue supremum满足

\[
\boxed{
\mathscr B_N(M_L,m_L)
\ge
\frac N{D_L}\mathcal T_L.
}
\tag{6.6}
\]

所以

\[
\mathcal T_L=\omega(D_LL)
\Longrightarrow
\mathscr B_N(M_L,m_L)=\omega(NL)=\omega(N\log M_L).
\tag{6.7}
\]

反之，\(\mathcal T_L=O(D_LL)\) 只先证明 normalized laboratory便宜；一般
top-fixed inputs可能跨 \(M_L\)-blocks互动，仍需额外 upper-bound lifting，不能从
(6.4) 反向推出完整 bridge theorem。

## 7. Binary dense-burst orbit is already amortized

对 binary word \(b\in\{0,1\}^{D_L}\)，定义 position moment

\[
P(b)
=
\sum_{i=0}^{D_L-1}i b_i.
\tag{7.1}
\]

一次 successful binary gap-\(h\) swap把 \((1,0)\) 变成 \((0,1)\)，所以 \(P\)
精确增加 \(h\)。Dense burst gaps为

\[
\frac{D_L}{2},
\frac{D_L}{3},
\ldots,
\frac{D_L}{L},
\]

全部至少为 \(D_L/L\)。若 word weight为 \(w\)，则 position moment到最大状态还可
增加至多

\[
w(D_L-w)
\le
\frac{D_L^2}{4}.
\tag{7.2}
\]

因此同一个 binary orbit在整个 dense burst中的 successful moves满足

\[
\boxed{
C_{\rm burst}^{01}(b)
\le
\frac{D_L^2/4}{D_L/L}
=
\frac14D_LL.
}
\tag{7.3}
\]

提升后，全部 copies的 dense-burst cost至多

\[
\boxed{
\frac N{D_L}C_{\rm burst}^{01}(b)
\le
\frac14NL.
}
\tag{7.4}
\]

这个 theorem直接作用于一个动态 binary orbit，不相加逐 stage ideals。它停止以下
路线：共同实现多个 component-cut maxima、nested binary packets、逐 stage
\(\mathcal J\) 的累计版本。

边界必须保留：式 (7.3) 只覆盖 dense burst。Filler包含小于 \(D_L/L\) 的 gaps，不能
用同一个 minimum-gap denominator直接吸收到 (7.3)。Full binary schedule可在指定小
\(L\) 上 exact检查，但其一般 filler bound仍属于完整 \(\mathcal T_L\) 问题。

## 8. Multilevel weighted Bellman identity

对 length-\(D_L\) permutation \(y\)，定义 Spearman quadratic displacement

\[
\mathcal Q(y)
=
\frac12
\sum_{v=0}^{D_L-1}
\bigl(\operatorname{pos}_y(v)-v\bigr)^2.
\tag{8.1}
\]

若一次 successful distance-\(h\) swap交换 values \(a>b\)，直接展开两个被交换
positions的 squares得到

\[
\boxed{
\mathcal Q(y)-\mathcal Q(y')
=
h(a-b).
}
\tag{8.2}
\]

所以对任意 orbit interval都有 exact Bellman identity

\[
\boxed{
\sum_{\rm moves}h(a-b)
=
\mathcal Q(y_{\rm in})-\mathcal Q(y_{\rm out}).
}
\tag{8.3}
\]

这说明真正危险的 moves必须同时具有长 physical distance与小 rank gap。

定义

\[
\mathcal C_{\le R}(y;\omega_L)
=
\#\{\text{actual moves }(a,b):a-b\le R\}.
\tag{8.4}
\]

这里有一个必须保留的 Shellsort边界：同一 value pair可以在不同 gaps中被直接交换
多次。Distance-\(h\) swap会跳过其他 residue classes，从而无需直接交换就改变与中间
values的 physical relative order。

最小反例已经出现在 \(L=3\)、\(\omega_3=(3,2,1)\)。取

\[
y=(0,1,4,5,2,3).
\]

Gap \(3\) 先直接交换 pair \((4,3)\)，状态经过 gap \(2\) 后变成
\((0,1,2,4,3,5)\)，最终 gap \(1\) 又直接交换同一个 pair \((4,3)\)。所以未经额外
结构证明，不能使用 \(\mathcal C_{\le R}\le D_LR\)。

安全的静态 bound只对单 pass成立：一个 fixed gap-sort内，每个 rank pair至多作为该
chain inversion交换一次。因此 dense burst的 \(L-1\) 个 passes满足

\[
\boxed{
\mathcal C_{{\rm burst},\le R}
\le
(L-1)
\sum_{r=1}^R(D_L-r)
\le
D_LRL.
}
\tag{8.5}
\]

在 dense burst中，rank gap大于 \(R\) 的每个 move由 (8.2)支付至少
\((D_L/L)R\)。故

\[
\boxed{
\mathcal C_{{\rm burst},>R}
\le
\frac{
\mathcal Q(y_{\rm in})-
\mathcal Q(y_{\rm out})
}{(D_L/L)R}.
}
\tag{8.6}
\]

全排列上的粗范围为

\[
0
\le
\mathcal Q(y)
\le
\frac{D_L(D_L^2-1)}6,
\tag{8.7}
\]

其中 reversal取到上界。把 (8.5)--(8.7)机械平衡只得到
\(O(LD_L^{3/2})\)，远大于目标 \(D_LL\)。所以真正缺失的 theorem恰好是：指定
\(\omega_L\) 的 dynamics能否把同一 small-rank pair的 repeated direct swaps从
\(O(L)\) 压到可摊还常数，或用 weighted payment为这些 repeats收费。继续更换
displacement norm不会自动封口。

## 9. Exact diagnostics

工具
[shell_sort_chebyshev_lcm_bridge.py](../../tools/shell_sort_chebyshev_lcm_bridge.py)
只构造本文指定 family。它：

1. 生成 \(D_L\) 的 prime-power factorization与 ordered divisors；
2. 检查全部 consecutive divisor ratios至多为 \(2\)；
3. 构造 first-successor filler并检查每步 ratio属于 \([2,4)\)；
4. 输出 effective/redundant ledger与 normalized schedule；
5. 在允许的小 \(D_L\) 上穷举 binary words或 permutations；
6. 直接检查 binary moment identity与 (7.3)；
7. 检查 block-order lift被全部可用 top gaps固定，并核对 (6.4)；
8. 记录跨 passes重复直接交换的 value pair，并把第 8 节的最小反例固定为
   regression assertion；
9. 对指定 greedy filler输出 exact conductor、ray holes与 cumulative ray-hole mass；
10. 为每个 stage输出最强的 prefix-local-gcd analytic lower certificate。

它不搜索 denominator schedules，也不生成 generic potential library。

所有 filler ratios都以整数 numerator/denominator pairs输出，并用交叉乘法检查
\([2,4)\)，不经过 binary floating point。当前工具 SHA-256 为

```text
80B9466BEA62B66D19651AEB4FF7D5AC5ADD39E0F0B2266021728BF7E1B54985
```

最小非平凡 permutation实例为

\[
L=3,
\qquad
D_L=6,
\qquad
\omega_L=(3,2,1).
\tag{9.1}
\]

穷举全部 \(6!=720\) 个 inputs得到

\[
\boxed{
\mathcal T_3=9.
}
\tag{9.2}
\]

一个 maximizing witness为

\[
y=(3,5,2,1,4,0),
\]

逐 pass moves为 \((3,4,2)\)。对 \(L=4\)、\(D_L=12\)，穷举全部 \(2^{12}\)
个 binary words得到：

\[
\max C_{\rm burst}^{01}=7
\le
\frac{D_LL}{4}=12,
\qquad
\max C_{\rm full}^{01}=10.
\tag{9.3}
\]

同一个 \(L=3\) permutation exhaustion也精确返回第 8 节反例：input
\((0,1,4,5,2,3)\) 的 pair \((4,3)\) 在 gap \(3\) 已交换，gap \(2\) 后状态为
\((0,1,2,4,3,5)\)，并在 gap \(1\) 再交换一次。这是
\(\mathcal C_{\le R}\le D_LR\) 失效的 actual-orbit regression，而不是仅靠图形解释。

这些有限值只作 formula regression，不是渐近证据。

## 10. Filler rescue as cumulative semigroup ray-hole mass

第 8 节的 repeated-pair现象说明一个朴素 pair budget不成立，但 pair multiplicity并不是
filler总成本的首选坐标。Dense burst与每个 filler prefix已经提供更强的 simultaneous
fixedness。

记

\[
P_L
=
\left\{
\frac D2,\frac D3,\ldots,\frac DL
\right\},
\qquad
g_i=\frac D{f_i},
\qquad
g_0=\frac DL>g_1>\cdots>g_s=1,
\tag{10.1}
\]

并定义 cumulative numerical semigroups

\[
S_0=\langle P_L\rangle,
\qquad
S_i=\langle P_L,g_1,\ldots,g_i\rangle.
\tag{10.2}
\]

第 1、73 篇的 gap-order preservation theorem说明任意后续 gap-sort保持全部 earlier
gap-orders。再由 order的传递性，固定 generators也固定其小于 cutoff的全部正线性组合。
所以 dense burst结束后的状态属于 \(\operatorname{Fix}(S_0)\)，而第 \(i\) 个 filler
pass开始前的实际状态属于 \(\operatorname{Fix}(S_{i-1})\)。这不是对 orbit增加的
假设，而是 prefix retraction interface的直接应用。

定义精确 filler rescue radius

\[
\boxed{
\mathcal R_L^{\rm fill}
:=
\max_{y\in\operatorname{Fix}(S_0)}
C_{\rm move}(y;g_1,\ldots,g_s).
}
\tag{10.3}
\]

它同时具有 upper与lower interface：uniform upper bound控制所有 dense-burst outputs；
反之，任意昂贵的 \(y\in\operatorname{Fix}(S_0)\) 可直接作为 normalized原始输入，使
dense burst全部 no-op并把同一真实轨道的成本完整放入 filler。

### Lemma 10.1（single-stage ray-hole upper bound）

固定 filler stage \(i\)，令 \(y\in\operatorname{Fix}(S_{i-1})\)。定义

\[
\mathcal H_i
=
\left\{
q\ge1:
qg_i<D,
\quad
qg_i\notin S_{i-1}
\right\}
\tag{10.4}
\]

以及

\[
\boxed{
\mathsf W_i^{\rm ray}
:=
\sum_{q\in\mathcal H_i}(D-qg_i).
}
\tag{10.5}
\]

则真实 gap-\(g_i\) moves满足

\[
\boxed{
\kappa_{g_i}(y)
\le
\mathsf W_i^{\rm ray}.
}
\tag{10.6}
\]

### Proof

Gap-\(g_i\) stable chain sort的 moves精确等于各 chains中的 inversion数。任意
chain-position pair的距离唯一写成 \(qg_i<D\)。若 \(qg_i\in S_{i-1}\)，simultaneous
fixedness强迫该 position pair已经按 value递增，不能贡献 inversion。若该距离是 hole，
全数组中具有该距离的 position pairs恰有 \(D-qg_i\) 个。对全部允许距离求和即得
(10.6)。\(\square\)

逐 stage把这个 uniform bound应用到同一动态 orbit是安全的，因而

\[
\boxed{
\mathcal R_L^{\rm fill}
\le
\mathfrak W_L^{\rm fill}
:=
\sum_{i=1}^s\mathsf W_i^{\rm ray}.
}
\tag{10.7}
\]

这里没有相加不同 inputs的 maxima。若能证明

\[
\mathfrak W_L^{\rm fill}=O(D_LL),
\tag{10.8}
\]

则 filler moves已经解决。Insertion chain sort中每个非首元素至多增加一次失败比较，
故单 pass comparisons至多 moves加 \(D-g_i\)；由 \(s=O(L)\)，filler comparisons也会
是 \(O(D_LL)\)。

定义 hole-count profile

\[
H_i(u)
=
\#\{1\le q\le u:qg_i\notin S_{i-1}\}.
\tag{10.9}
\]

离散分部求和给出 exact identity

\[
\boxed{
\mathsf W_i^{\rm ray}
=
g_i
\sum_{u< D/g_i}H_i(u).
}
\tag{10.10}
\]

因此 maximum ray depth

\[
R_i
=
\max(\mathcal H_i\cup\{0\})
\tag{10.11}
\]

只给较强的 sufficient condition \(\sum_iR_i=O(L)\)；应优先保留 (10.10) 的
完整 area，而不是由少量 deep holes过早判负。

### Lemma 10.2（local gcd barrier）

固定 stage \(i\)。设存在 \(B<D\) 与 \(\delta>1\)，使 \(S_{i-1}\) 的全部
generators中，小于 \(B\) 的那些非空且 gcd为 \(\delta\)。若

\[
\gcd(g_i,\delta)=1,
\tag{10.12}
\]

则

\[
1\le q<\frac B{g_i},
\qquad
\delta\nmid q
\quad\Longrightarrow\quad
q\in\mathcal H_i.
\tag{10.13}
\]

确实，若 \(qg_i<B\) 属于旧 semigroup，则任何 representation都不能使用一个至少为
\(B\) 的 generator；余下 generators全被 \(\delta\) 整除，故
\(\delta\mid qg_i\)。结合 (10.12) 得 \(\delta\mid q\)，矛盾。因此

\[
\boxed{
\mathsf W_i^{\rm ray}
\ge
\sum_{\substack{1\le q<B/g_i\\\delta\nmid q}}
(D-qg_i).
}
\tag{10.14}
\]

这个 lemma识别出 finite ledger中最危险的模式：小 generators可以在很长区间内保持
一个非平凡 gcd，完整 gcd-one只由很大的 dense-burst generator见证；新小 gap首次打破
该 local gcd时，会同时暴露一条长 ray。要解析否定 (10.8)，仍需证明这种 late
gcd-breakthrough在一个 parameterized \(L\)-subsequence中持续发生。

### Exact ledger implementation

同一个 checker现加入 `--ray-hole-ledger`。它用 incremental unbounded-knapsack bitset
精确计算每个 \(S_i\cap[0,D)\)，并用最小 generator模下的 Apéry shortest paths精确
计算完整 numerical-semigroup conductor。另一个 `--local-gcd-ledger` mode不分配
length-\(D\) bitset，只计算 Lemma 10.2 的解析 certificates，因此可检查更大的指定
family members。每个 full ray stage输出

\[
g_i,quad
c(S_{i-1}),quad
|\mathcal H_i|,quad
R_i,quad
\mathsf W_i^{\rm ray}/D,
\tag{10.15}
\]

以及累计 \(\mathfrak W_L^{\rm fill}/D\)。所有 ratios均以约分整数分数输出。

有限 exact ledger没有支持“每 stage \(O(D)\)”的最初猜测。代表值为

\[
\begin{array}{c|r|r|r}
L&D_L&s&\mathfrak W_L^{\rm fill}/(D_LL)\\
\hline
4&12&1&0.583333\ldots\\
8&840&6&7.976488\ldots\\
12&27720&10&66.415076\ldots\\
13&360360&14&130.462342\ldots\\
16&720720&15&2189.986717\ldots\\
17&12252240&19&906.805874\ldots\\
18&12252240&19&1049.431016\ldots
\end{array}
\tag{10.16}
\]

最清楚的 concentration发生在 \(L=16\) 的 gap \(g_i=2\) stage。此时

\[
c(S_{i-1})=144140,
\qquad
|\mathcal H_i|=36034,
\qquad
R_i=72067,
\tag{10.17}
\]

而单 stage已有

\[
\mathsf W_i^{\rm ray}
=24094858784,
\qquad
\frac{\mathsf W_i^{\rm ray}}D
=
\frac{1505928674}{45045}
=33431.65\ldots.
\tag{10.18}
\]

这个 concentration也有不依赖 bitset的解析交叉验证：在该 stage以前，小于
\(B=48048\) 的全部 generators gcd为 \(5\)，而 \(g_i=2\)。Lemma 10.2取
\(\delta=5\)，便证明 \(1\le q\le24023\) 中全部非 \(5\) 倍数均为 holes，共
\(19219\) 个，并给出

\[
\mathsf W_i^{\rm ray}
\ge
13389805228
>
1161D_LL.
\tag{10.19}
\]

不使用 length-\(D\) bitset的 local-gcd mode还能精确检查 \(L=32\)。此时

\[
D_{32}=144403552893600,
\]

最强 stage为 \(g_i=31\)，其旧 small-generator gcd barrier为

\[
\delta=3,
\qquad
B=1078282205,
\qquad
\#\text{ certified holes}=23188864,
\tag{10.20}
\]

并解析给出

\[
\mathsf W_i^{\rm ray}
\ge
3348541847097130426368
>
724649D_{32}L.
\tag{10.21}
\]

这进一步排除了 \(L=16\) 数值只是一个孤立的 bitset artifact，但仍只是两个有限
family members，不能替代所需的 parameterized subsequence theorem。

加入 gap \(2\) 后 conductor立刻降到 \(4\)，所以最后 gap \(1\) 只支付常数量级的
ray mass。也就是说，大 ledger值来自“新小 generator加入前的长 Apéry ray”，不是
实现或 terminal gap边界错误。

这些 finite values推翻了一个小常数 per-stage certificate，并表明 (10.8) 若成立也绝非
局部 \(O(D)\) 论证；但有限表本身不构成对 asymptotic big-\(O\) 的反证。更重要的是，
即使最终解析证明 \(\mathfrak W_L^{\rm fill}\gg D_LL\)，也只说明这个 uniform
position-slot upper certificate失败，不能推出 actual filler cost大。合格负结果仍必须
构造同一个 \(y_L\in\operatorname{Fix}(S_0)\) 并计算其完整 filler orbit。

## 11. Resolution by the late-prime protected suffix

第 81 篇已经达到此前负向门槛。对标准 PNT推论

\[
\#\{p:L/2<p\le L\}
\ge
\frac L{4\log L}
\tag{11.1}
\]

和显式 \(\eta=\sqrt{\log2/32}\)，prime-coverage counting证明任意至少逐次翻倍的 divisor
filler都存在一个 \(p\in(L/2,L]\)，其 first containing denominator满足

\[
f_i>\exp(\eta\sqrt L).
\tag{11.2}
\]

取 \(B=D/p\) 的顶端 protected suffix：所有小于 \(B\) 的 earlier generators均被
\(p\) 整除，而唯一 non-\(p\) dense generator恰为 \(B\)，不能完全落在 suffix内。
Localized component cut遂给同一个 prefix-fixed height-key input，并在真实
\(g=D/f_i\) pass满足

\[
\boxed{
\kappa_g
\ge
\frac{Df_i}{32p^2}
>
\frac{D}{32L^2}\exp(\eta\sqrt L)
=
\omega(DL).
}
\tag{11.3}
\]

Block-order lift得到 \(\mathscr B_N(D^2,D)=\omega(N\log D^2)\)。所以当前 greedy filler
以及全部 multiplicatively sparse redundant divisor fillers均关闭。Cumulative ray-hole
mass不再需要先行作 asymptotic判定；其 finite ledger保留为发现 late local-gcd window的
theorem-finding记录。

新的唯一 CRT survivor是 dense smooth saturation之后仍使用 scale-dense prime-cover
filler的机制。第 81 篇没有关闭这种 suffix，也没有关闭一般 random-band或 non-CRT
bridges。
