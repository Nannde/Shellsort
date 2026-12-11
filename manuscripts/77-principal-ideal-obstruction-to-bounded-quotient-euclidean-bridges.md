# Principal-ideal obstruction to bounded-quotient Euclidean bridges

## 1. 结论与范围

第 76 篇用 pure Haar height-key permutations关闭了全部 nested-divisor bridges。
随后未编号 Euclidean-shear scratch选择 continued-fraction remainder ladder作为第一个
真正 nonnested laboratory：

$$g_{k-1}=a_k g_k+g_{k+1}, \qquad 1\le a_k\le A. \qquad\text{(1.1)}$$

单个 internal cell确实会 shear 掉 fresh current-modulus bits；若连续两个 partial
quotients bounded，这类 fresh bits 的下一 pass cost只有 $$O_A(N)$$。本篇证明这个
局部事实不能沿 bridge迭代。原 top modulus上的一个 reflected principal semigroup
ideal能穿过任意长 Euclidean prefix，并在 bridge第一次跨过 $$\sqrt M$$ 时产生
polynomial actual-move load。

主结论是：

$$\boxed{ \text{任意下降穿过 }\sqrt M\text{ 的 bounded-quotient Euclidean bridge 都有 } \Omega_A(N\sqrt M) \text{ 的 same-input prefix-fixed refusal。} } \qquad\text{(1.2)}$$

这里不要求 quotient word固定、周期、eventually periodic，或来自 finite
substitution。结果统一覆盖任意

$$1\le a_k\le A.$$

本篇自身只关闭下降穿过 $$\sqrt M$$ 的 bounded-quotient
Euclidean/continued-fraction shear bridges。它不覆盖：

- arbitrary nonnested sparse bridges；
- unbounded quotients 与 deliberately irregular scale jumps；
- randomized sheared gaps；
- 不经过 $$\sqrt M$$ band 的其他 anchor geometry；
- 一般 Shellsort worst-case $$O(N\log N)$$ 的全部可能证明机制。

后续第 78 篇用 quotient-transport／principal-box三分法去掉 quotient bound，但仍保留
“下降穿过 $$\sqrt M$$”这一尺度条件。

Actual-move identity先在 aligned cutoff $$N=KM$$ 上陈述。该参数化子列已经足以否定
要求对全部 $$N$$ uniform 成立的 bridge rescue theorem；本篇不声称已经处理任意
$$N\bmod M$$ 的最优 boundary constant。

## 2. Bounded-quotient bridge interface

固定 $$A\ge1$$。设

$$M=g_0>g_1>\cdots>g_s \qquad\text{(2.1)}$$

是严格递减 gap ladder。先假设

$$\gcd(g_0,g_1)=1. \qquad\text{(2.2)}$$

Euclidean gcd invariance 因而保证每个相邻 pair都 coprime。再对
$$1\le k<s$$ 假设

$$g_{k-1}=a_k g_k+g_{k+1}, \qquad 1\le a_k\le A. \qquad\text{(2.3)}$$

并把 terminal truncated quotient也计入 bounded-quotient hypothesis：

$$\frac{g_{s-1}}{g_s}<A+1. \qquad\text{(2.4)}$$

对 $$k<s$$，(2.3) 已自动给出

$$1<\frac{g_{k-1}}{g_k}<A+1. \qquad\text{(2.5)}$$

所以 (2.4) 只是防止最后一步偷偷变成 unbounded direct jump；若 ladder 再保留一个
Euclidean remainder，(2.4) 同样自动成立。

假设 bridge下降到

$$g_s\le\sqrt M. \qquad\text{(2.6)}$$

这正是连接 power-spaced anchors $$M\mapsto M^{1/2}$$ 时必须穿过的 band。

Top anchor只需满足

$$\mathcal A_M\subset[M,\infty). \qquad\text{(2.7)}$$

第 74 篇的 dense anchors满足该条件；本篇 obstruction不使用其 small-bias 或
Poincaré 性质。

## 3. Legal height bits 的 exact semigroup reduction

对 top modulus $$M$$，写 position 为

$$i=r+\ell M, \qquad 0\le r<M.$$

给定 $$z\in\{0,1\}^M$$，按 key

$$\boxed{ i\longmapsto(\ell-z_r,i) } \qquad\text{(3.1)}$$

排序 positions并赋 ranks，所得 permutation 记为 $$x_z^{(M)}$$。

### Lemma 3.1（single-gap bit criterion）

对 $$0<h<M$$，

$$\boxed{ F_hx_z^{(M)}=x_z^{(M)} \iff z_{r+h}\le z_r \quad(0\le r<M-h). } \qquad\text{(3.2)}$$

### Proof

Nonwrap edge $$r+\ell M\to r+h+\ell M$$ 的第一 key coordinate增量为
$$z_r-z_{r+h}$$。Wrap edge自动增加一个 coarse level，其增量为

$$1+z_r-z_{r+h}\ge0.$$

Key相等时由 physical position正向 tie-break，故只有 nonwrap edges给出 (3.2)。
$$\square$$

对 prefix $$Q_j=\{g_1,\ldots,g_j\}$$，relation paths的 labels只作非负加法。因此
Lemma 3.1 立即给出：

$$z_v\le z_u \quad\text{whenever}\quad 0\le u<v<M, \quad v-u\in\langle g_1,\ldots,g_j\rangle. \qquad\text{(3.3)}$$

Euclidean recurrence又把整个 prefix closure压到最后两个 gaps。

### Lemma 3.2（last-two-generator reduction）

对 $$j\ge2$$，

$$\boxed{ \langle g_1,\ldots,g_j\rangle = \langle g_{j-1},g_j\rangle. } \qquad\text{(3.4)}$$

### Proof

由

$$g_{i-1}=a_i g_i+g_{i+1},$$

从 $$(g_{j-1},g_j)$$ 反向归纳，全部更早 gaps都是这两者的非负整数组合。反向包含
因 $$g_{j-1},g_j$$ 已在 prefix 中而平凡成立。$$\square$$

所以 prefix legal bits精确等价于 numerical-semigroup order
$$\langle g_{j-1},g_j\rangle$$ 的截断 order ideals。

## 4. Actual moves 的 exact residue-chain area

以下 identity把 obstruction直接放在真实 successful moves上，而不是某个
quadratic/Fourier majorant上。

对任意 modulus $$M$$ bits，令 $$\pi_z\in S_M$$ 是 ones-first stable partition：先
按自然 residue order列出所有 $$z_r=1$$ 的 residues，再列出所有 $$z_r=0$$ 的
residues，并令 $$\pi_z(r)$$ 为 residue $$r$$ 的 rank。

### Lemma 4.1（block factorization）

若 $$N=KM$$，则

$$\boxed{ x_z^{(M)}(\ell M+r) = \ell M+\pi_z(r). } \qquad\text{(4.1)}$$

### Proof

Key $$-1$$ 只含 level zero 的 one-residues。一般 key $$q$$ 依次含 level $$q$$
的 zero-residues与 level $$q+1$$ 的 one-residues；physical tie-break保持各组 residue
order。于是每个 physical $$M$$-block重复同一个 stable partition，而且 block
$$\ell$$ 的 values恰为 $$[\ell M,(\ell+1)M)$$。$$\square$$

对下一 gap $$h<M$$，定义

$$I_h(z) = \sum_{a=0}^{h-1} \mathrm{card}\left\{ r<s<M: r\equiv s\equiv a\pmod h, \ z_r=0, \ z_s=1 \right\}. \qquad\text{(4.2)}$$

### Lemma 4.2（actual prefix-area identity）

$$\boxed{ \kappa_h(x_z^{(M)}) = K I_h(z). } \qquad\text{(4.3)}$$

### Proof

由 (4.1)，较晚 coarse block 的任意 value都大于较早 block 的任意 value，故
gap-$$h$$ chain inversions不能跨 $$M$$-block。单个 block内，同
$$h$$-residue的 $$r<s$$ 构成 inversion当且仅当 stable partition把后者移到前者
之前，也就是 $$z_r=0,z_s=1$$。每 block贡献 $$I_h(z)$$，共有 $$K$$ blocks。
$$\square$$

## 5. Reflected principal ideal

考虑任意 Euclidean cell

$$U=aV+R, \qquad 1\le a\le A, \qquad 0<R<V, \qquad \gcd(U,V)=1. \qquad\text{(5.1)}$$

令

$$S=\langle U,V\rangle.$$

在 top residue interval $$[0,M)$$ 上定义

$$\boxed{ z_r = \mathbf 1_{\{M-1-r\in S\}}. } \qquad\text{(5.2)}$$

这是 semigroup order中由 top residue $$M-1$$ 生成的 principal ideal indicator。
确实，若 $$z_{r+g}=1$$ 且 $$g\in S$$，则

$$M-1-r-g\in S \Longrightarrow M-1-r\in S \Longrightarrow z_r=1. \qquad\text{(5.3)}$$

所以当已执行 prefix closure 为 $$S$$ 时，$$x_z^{(M)}$$ 被整个 prefix固定。

## 6. General cell pairing lemma

### Theorem 6.1（same-remainder hole--semigroup box）

固定 $$A\ge1$$ 与 $$\delta>0$$。在 (5.1) 下，若

$$M\ge\delta V^2, \qquad\text{(6.1)}$$

则对所有充分大的 $$V$$，(5.2) 满足

$$\boxed{ I_R(z) \ge c_{A,\delta}V^3, } \qquad\text{(6.2)}$$

其中可以显式取

$$c_{A,\delta} = \frac18 \left( \min\left\{ \frac18, \frac{\delta}{8(A+1)} \right\} \right)^3. \qquad\text{(6.3)}$$

### Proof

令

$$c=min\left\{\frac18,\frac{\delta}{8(A+1)}\right\}, \qquad L=\lfloor cV\rfloor. \qquad\text{(6.4)}$$

取整数 box

$$V-4L\le i<V-3L, \qquad aL\le j<2aL. \qquad\text{(6.5)}$$

其中恰有 $$L\cdot aL$$ 个 $$(i,j)$$。定义

$$t_{i,j}=UV-iU-jV. \qquad\text{(6.6)}$$

由 $$V-i\ge3L$$、$$j<2aL$$ 与 $$U>aV$$，

$$t_{i,j}>0.$$

另一方面，$$V-i\le4L$$、$$U<(A+1)V$$ 给出

$$t_{i,j} < 4L(A+1)V \le \frac\delta2V^2 \le M. \qquad\text{(6.7)}$$

并且 $$t_{i,j}\notin S$$。否则若

$$t_{i,j}=x_0U+y_0V, \qquad x_0,y_0\ge0,$$

则

$$UV=(i+x_0)U+(j+y_0)V.$$

Modulo $$V$$ 与 $$\gcd(U,V)=1$$ 强迫 $$V\mid i+x_0$$。由于
$$0<i<V$$，有 $$i+x_0\ge V$$，右边第一项已经至少为 $$UV$$，再加严格正的
$$(j+y_0)V$$，矛盾。因此每个 $$t_{i,j}$$ 都是 cutoff内的 semigroup hole。

现在对每个

$$0\le x<L$$

令

$$k=V-i-x, \qquad y=ak-j, \qquad t'_{i,j,x}=xU+yV. \qquad\text{(6.8)}$$

由 (6.5)，$$k>2L$$ 且 $$j<2aL$$，所以 $$y\ge0$$，从而
$$t'_{i,j,x}\in S$$。精确相减得到

$$\boxed{ t_{i,j}-t'_{i,j,x} = k(U-aV) = kR >0. } \qquad\text{(6.9)}$$

故 hole $$t_{i,j}$$ 与 semigroup element $$t'_{i,j,x}$$ 同余 modulo $$R$$，且
后者更小。反射为

$$r=M-1-t_{i,j}, \qquad s=M-1-t'_{i,j,x}$$

以后，每个 triple $$(i,j,x)$$ 给出 (4.2) 中一个

$$r<s, \qquad r\equiv s\pmod R, \qquad z_r=0, \qquad z_s=1$$

pair。

这些 pairs两两不同。不同 $$(i,j)$$ 若给出相同 hole，则

$$(i-i')U+(j-j')V=0.$$

因 $$|i-i'|<V$$ 与 coprimality，必有 $$i=i'$$、$$j=j'$$；固定
$$(i,j)$$ 后，不同 $$x$$ 在 (6.8) 中相差 $$U-aV=R$$，也给出不同
$$t'$$。所以

$$I_R(z) \ge aL^3 \ge L^3. \qquad\text{(6.10)}$$

当 $$V$$ 足够大使 $$cV\ge2$$ 时，$$L\ge cV/2$$，(6.2)--(6.3) 随即成立。
$$\square$$

这个 proof没有使用 Christoffel balance、Fourier modes或 quotient word的周期性；
核心只是 two-generator Frobenius holes与 Euclidean identity
$$R=U-aV$$ 之间的 exact lattice pairing。

## 7. Crossing the square-root scale

令 $$j$$ 是满足

$$g_j\le\sqrt M$$

的最小 index。对固定 $$A$$ 与充分大 $$M$$，(2.5) 保证 $$j\ge3$$。写

$$U=g_{j-2}, \qquad V=g_{j-1}, \qquad R=g_j. \qquad\text{(7.1)}$$

由 minimality 与 bounded adjacent quotient，

$$\sqrt M<V<(A+1)R\le(A+1)\sqrt M. \qquad\text{(7.2)}$$

所以

$$M\ge\frac{V^2}{(A+1)^2}. \qquad\text{(7.3)}$$

Prefix $$g_1,\ldots,g_{j-1}$$ 的 additive semigroup由 Lemma 3.2 精确等于
$$\langle U,V\rangle$$。对这个 cell 使用 Theorem 6.1 与

$$\delta=\frac1{(A+1)^2}$$

可取

$$c=\frac1{8(A+1)^3}.$$

因此对充分大 $$M$$，principal ideal (5.2) 给出

$$I_R(z) \ge \frac{V^3}{4096(A+1)^9}. \qquad\text{(7.4)}$$

## 8. Uniform bounded-quotient bridge obstruction

### Theorem 8.1（bounded-quotient Euclidean bridge no-go）

在 (2.1)--(2.7) 下，令 $$N=KM$$。对每个固定 $$A$$，所有充分大 $$M$$ 都存在

$$x\in \mathrm{Fix} \left( \mathcal A_M\cup\{g_1,\ldots,g_{j-1}\} \right)$$

使 top anchor与此前全部 bridge passes在同一个 input $$x$$ 上 no-op，而下一 pass
满足

$$\boxed{ \kappa_{g_j}(x) \ge \frac{N\sqrt M}{4096(A+1)^9}. } \qquad\text{(8.1)}$$

### Proof

取 Section 7 的 crossing cell与 reflected principal ideal，令
$$x=x_z^{(M)}$$。Section 3 与 (5.3) 证明 same-input prefix fixedness；所有 top
anchor gaps至少为 $$M$$，也自动固定 amplitude-one height key。Lemma 4.2 与 (7.4)
给出

$$\kappa_R(x) = K I_R(z) \ge \frac{N}{M} \frac{V^3}{4096(A+1)^9}.$$

由 $$V>\sqrt M$$，有 $$V^3/M>\sqrt M$$，得到 (8.1)。$$\square$$

由于

$$N\sqrt M = \omega(N\log M),$$

bridge在 terminal anchor或更晚 suffix开始前已经支付超出目标预算的 moves。这个
lower bound来自单个合法 permutation的单个真实 pass；不存在不同-input maxima
相加、reachability、threshold incompatibility或 quadratic-majorant 松弛。

## 9. 对 power-spaced anchors 的后果

考虑 anchor jump

$$M\longmapsto m=M^{1/2}$$

以及长度 $$O(\log(M/m))$$ 的 bounded-quotient Euclidean bridge。它必满足 (2.6)，
故 Theorem 8.1 强迫

$$\mathscr B_N(M,m) \ge c_A N\sqrt M. \qquad\text{(9.1)}$$

这远大于正向 bridge interface 所要求的

$$O(N\log M).$$

因此下面这份 survivor现已关闭：

$$\boxed{ \text{power-spaced dense anchors} + \text{bounded-quotient Euclidean/continued-fraction sparse bridges}. } \qquad\text{(9.2)}$$

这与第 76 篇互补：nested-divisor bridge保留 exact fibers，因 pure Haar block merge
失败；Euclidean bridge虽作 unimodular shear，却保留 top-modulus principal
semigroup ideal，因 same-remainder Frobenius pairings失败。

## 10. Reproducibility

未编号
[Euclidean shear scratch](scratch-euclidean-shear-bridge.md) 保留 theorem-finding
过程、fresh-cell修正、unit-remainder exact family与 finite diagnostics。配套工具为
[shell_sort_euclidean_shear_bridge.py](../../tools/shell_sort_euclidean_shear_bridge.py)，
SHA-256：

`6194C915ADF6A32E91E819A0E2194F03808F9E8D1393023D26674666CDDDBD61`

（工具后由第 79 篇增加 shallow Apéry-staircase constructor；本篇 regression保持。）

关键回归命令：

```powershell
python -B tools/shell_sort_euclidean_shear_bridge.py --self-test
python -B tools/shell_sort_euclidean_shear_bridge.py --fibonacci-index 10 --blocks 3
```

第二条命令构造 quotient-one special case

$$(M,U,V,R)=(10946,89,55,34),$$

验证完整 prefix fixedness，并输出

$$I_R(z)=29260, \qquad \kappa_R=87780 \quad(K=3).$$

计算只作 exact formula regression；Theorem 6.1 与 Theorem 8.1 不依赖有限搜索。

## 11. 路线决定

$$\boxed{ \begin{array}{c} \text{nested quotient filtration 已由第 76 篇关闭；}\\ \text{穿过 }\sqrt M\text{ 的 bounded-quotient Euclidean shear 由本篇关闭。} \end{array} }$$

不再尝试：

- Fibonacci、golden-ratio 或其他 periodic continued-fraction variants；
- 改变 bounded quotient word的有限 pattern；
- 用 Christoffel balance修补 actual merge upper bound；
- 为同一 Euclidean laboratory增加 generic Fourier/electrical potentials。

若继续 sparse transport bridge，下一 family必须真正破坏

$$\boxed{ \text{top-modulus semigroup principal ideals} \quad\text{与}\quad \text{next-gap same-remainder pairings}. }$$

本篇不声称这种 family不存在，也不声称标准 fixed-gap Shellsort 不可能达到
worst-case $$O(N\log N)$$。

第 78 篇随后证明：若 quotient unbounded，则巨大 $$U/V$$ 或 $$V/R$$ 由
block-reversal transport直接收费；若二者都不大，则以
$$B=M^{1/20}$$ 代入本篇 explicit box。由此所有穿过 $$\sqrt M$$ 的 Euclidean
remainder ladders统一满足 $$\Omega(NM^{1/20})$$ lower bound。Shallow
$$m=M^\theta$$、$$\theta>1/2$$ transitions不由本篇或第 78 篇覆盖；后续第 79
篇以 global Apéry staircase处理 $$M\ll V^2$$ 的 wide-and-short truncated poset，
并关闭全部 fixed-power shallow Euclidean anchor transitions。
