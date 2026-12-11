# 82. Cyclic prime-fan obstruction to quadratic-refresh bridges

状态：解析 no-go theorem。本文关闭第 81 篇之后提出的 explicit quadratic-refresh
Chebyshev--lcm bridge。即使每个 prime按 denominator平方尺度重复覆盖、全部 refreshes与
geometric backbone合计只有 $O(L)$ passes，而且每个 local-component single-pass
capacity都为 $O(D_LL)$，仍存在一个完全显式的 binary same-orbit input。它只使用一个
codimension-one atom $D_L/p$，在两次 $p$-covers之间产生
$\Omega(D_LL^2)$ weighted height energy及 actual moves。

本文不关闭所有 $O(L)$-pass repeated-cover schedules，也不否定 non-divisor、adaptive或
其他 refresh laws，更不证明一般 Shellsort不可能达到 worst-case $O(N\log N)$。

## 1. Frozen quadratic-refresh schedule

令

$$D=D_L=\mathrm{lcm}(1,\ldots,L), \qquad M=D^2, \qquad m=D. \qquad\text{(1.1)}$$

对每个 prime $q\le L$，记

$$P_q=q^{\lfloor\log_qL\rfloor}. \qquad\text{(1.2)}$$

Initial carrier $F_{q,0}\in[L,3L)$ 含完整 $P_q$。后续 refresh chain按 restricted
ordered-divisor first successor定义，并满足

$$LF_{q,k}^2 \le F_{q,k+1} < 3LF_{q,k}^2. \qquad\text{(1.3)}$$

另取 geometric backbone

$$V_{j+1} = \min\{v\mid D:v\ge2V_j\}, \qquad\text{(1.4)}$$

从 top window接到 terminal $D$。Frozen denominator schedule是

$$2=d_1<d_2<\cdots<d_s=D, \qquad\text{(1.5)}$$

其中集合为 dense block $2,\ldots,L$、全部 initial carriers、全部 quadratic
refreshes、backbone与 terminal的 sorted union。已有 arithmetic theorem给出

$$s=O(L), \qquad 1<\frac{d_{j+1}}{d_j}<4. \qquad\text{(1.6)}$$

Normalized gaps为 $h_j=D/d_j$。本文不修改这条 schedule。

## 2. Main theorem

### Theorem 2.1（cyclic prime-fan same-orbit obstruction）

存在绝对常数 $c>0$ 与 $L_0$，使对每个 $L\ge L_0$，存在 prime

$$\frac L2<p<L \qquad\text{(2.1)}$$

以及由 $(L,p)$ 显式给出的 binary word $b^{(p)}\in\{0,1\}^D$，满足

$$\boxed{ C_{\mathrm move}^{01} (b^{(p)};D/d_1,\ldots,D/d_s) \ge cDL^2. } \qquad\text{(2.2)}$$

同一个 word的 weighted checkpoint energy满足

$$\boxed{ \mathsf W(b^{(p)}) := \sum_{j<s} \frac{d_{j+1}-d_j}{d_j}\mathsf E_j \ge \frac{DL^2}{2048}. } \qquad\text{(2.3)}$$

更具体地，(2.3)只使用 atom $\mathcal A_{D/p}$ 的一个 birth--preserve--death
episode。

### Corollary 2.2（normalized permutation and physical obstruction）

存在 length-$D$ permutations $y_L$ 满足

$$C_{\mathrm move}(y_L;D/d_1,\ldots,D/d_s) = \Omega(DL^2). \qquad\text{(2.4)}$$

对每个 aligned $N=KD^2$，已有 block-order lift给

$$\boxed{ \mathscr B_N(D^2,D) = \Omega(NL^2) = \Omega\!\left(N(\log M)^2\right). } \qquad\text{(2.5)}$$

所以该 bridge family的 rescue cost不是 $O(N\log M)$。

## 3. A large prime with a quadratic cover gap

只考虑 primes $p\in(L/2,L)$。此时

$$P_p=p, \qquad v_p(D)=1, \qquad F_{p,0}=2p. \qquad\text{(3.1)}$$

令 $V_p$ 为 $2p$ 以后第一项满足 $p\mid d_j$ 的 executed denominator。

在 cutoff $L^2$ 以下：

1. dense denominators中含 $p$ 的只有 $p$；
2. initial carrier burst中含 $p$ 的只有自身 carrier $2p$；
3. 任意 prime $q$ 的第一次 quadratic refresh满足

   $$F_{q,1}\ge LF_{q,0}^2\ge L^3, \qquad\text{(3.2)}$$

   因而不存在 quadratic refresh；
4. backbone逐项至少翻倍，所以 $[L,L^2)$ 内至多有
   $1+\lceil\log_2L\rceil$ 项。

当 $L$充分大时，一个 $v<L^2$ 至多含两个 $(L/2,L)$ primes，因为三个这种
primes的乘积大于 $(L/2)^3>L^2$。所以 early backbone合计至多覆盖

$$2(1+\lceil\log_2L\rceil) \qquad\text{(3.3)}$$

个 interval primes。PNT固定比例区间推论另一方面给

$$\mathrm{card}\{p:L/2<p<L\} \ge \frac{L}{4\log L} \qquad\text{(3.4)}$$

for all sufficiently large $L$。因此存在一个 $p$ 未被任何 post-carrier、sub-$L^2$
backbone denominator覆盖，故

$$\boxed{V_p\ge L^2.} \qquad\text{(3.5)}$$

令 $a_p$ 为 carrier $2p$ 的 immediate schedule successor。由 (1.6)，

$$a_p<8p<8L. \qquad\text{(3.6)}$$

所以对充分大 $L$，

$$\boxed{ V_p-a_p \ge L^2-8L \ge \frac{L^2}{2}. } \qquad\text{(3.7)}$$

这一步只对 frozen schedule做 counting；没有寻找 alternative carriers或 schedules。

## 4. Explicit cyclic prime fan

固定第 3 节选出的 $p$，令

$$h=\frac D{2p}. \qquad\text{(4.1)}$$

因 $\gcd(h,p)=1$，

$$c_k=kh\pmod p, \qquad 0\le k<p, \qquad\text{(4.2)}$$

排列全部 modulo-$p$ residues。定义

$$T_{c_k}=kh, \qquad b_x^{(p)} = \mathbf1_{\{x\ge T_{x\bmod p}\}}. \qquad\text{(4.3)}$$

因为 $T_c\le(p-1)h<D/2$，定义没有右边界问题。

若 gap $t$ 被 $p$ 整除，则 endpoints位于同一 modulo-$p$ fiber；每条 fiber上
$b^{(p)}$ 随 physical position不减，所以该 pass为 no-op。对于 carrier gap $h$，
非 wrap step满足

$$T_{c_{k+1}}=T_{c_k}+h, \qquad\text{(4.4)}$$

而 wrap destination $c_0$ 的 threshold为 $0$。故

$$b_x^{(p)}\le b_{x+h}^{(p)}, \qquad\text{(4.5)}$$

并且 fan也被 $h$ 的所有整数倍固定。

在 $V_p$ 以前，若 $p\nmid d_j$，则 $v_p(D)=1$ 给 $p\mid D/d_j$；若
$p\mid d_j$，第 3 节的 audit说明只有 $p$ 与 $2p$，其 gaps分别为 $2h$ 与
$h$。因此

$$\boxed{ b^{(p)}\in \mathrm{Fix}(D/d_j:d_j<V_p). } \qquad\text{(4.6)}$$

这是同一个 initial input的 actual prefix fixedness，不需要 semigroup ideal optimizer或
reachability推测。

## 5. Prime-atom energy

考虑 divisor atom $\mathcal A_{D/p}$。因为 $D/(D/p)=p$，

$$P_{\mathcal A_{D/p}}=P_{D/p}-P_D. \qquad\text{(5.1)}$$

对 centered common-space height vector $U$，常数 projection $P_DU$ 为零。若当前
denominator不含 $p$，令

$$Z_c = \mathrm{card}\{x:b_x=0,\ x\equiv c\pmod p\}, \qquad w=\sum_cZ_c. \qquad\text{(5.2)}$$

沿 modulo-$p$ fibers直接平均给出

$$\boxed{ \|P_{\mathcal A_{D/p}}U\|_2^2 = \frac pD \sum_{c=0}^{p-1} \left(Z_c-\frac wp\right)^2. } \qquad\text{(5.3)}$$

对 (4.3)，由 $T_{c_k}=kh\equiv c_k\pmod p$，

$$Z_{c_k} = \frac{kh-c_k}{p} = \left\lfloor\frac{kh}{p}\right\rfloor. \qquad\text{(5.4)}$$

所以 birth energy精确为 Beatty variance

$$\mathsf B_p = \frac pD \sum_{k=0}^{p-1} \left( \left\lfloor\frac{kh}{p}\right\rfloor - \frac1p\sum_{u=0}^{p-1} \left\lfloor\frac{uh}{p}\right\rfloor \right)^2. \qquad\text{(5.5)}$$

写 $h=mp+s$、$0\le s<p$。Centered vector分解成

$$m\left(k-\frac{p-1}{2}\right) + \left( \left\lfloor\frac{ks}{p}\right\rfloor -\mathrm{mean}_u \left\lfloor\frac{us}{p}\right\rfloor \right). \qquad\text{(5.6)}$$

第一项的 squared norm为

$$m^2\frac{p(p^2-1)}{12}. \qquad\text{(5.7)}$$

第二项的 range小于 $p$，故 centered norm至多 $p^{3/2}/2$。又

$$m=\left\lfloor\frac{D}{2p^2}\right\rfloor\to\infty \qquad\text{(5.8)}$$

uniformly for $p\le L$，因为 $\log D=\Theta(L)$。Reverse triangle inequality与
$m\ge h/(2p)$ 因而对充分大 $L$ 给

$$\boxed{ \mathsf B_p \ge \frac{D(p^2-1)}{768p^2} \ge \frac D{1024}. } \qquad\text{(5.9)}$$

同一计算还给精确主项

$$\mathsf B_p = \left(\frac1{48}+o(1)\right)D. \qquad\text{(5.10)}$$

## 6. One nonnegative atom episode

在 $a_p$ checkpoint，$p\nmid a_p$，所以 atom $D/p$ 出生；由 (4.6)，state仍是
原始 fan，birth energy正是 $\mathsf B_p$。在 $a_p$ 到 $V_p$ 之间，每个
denominator都不含 $p$，因而整除 $D/p$。Exact atom overwrite theorem说明该 atom
vector被逐 checkpoint原样 preserve。到 $V_p$ 时 $V_p\nmid D/p$，atom完全死亡。

Exact nonnegative episode identity

$$\mathsf W = \sum_{r<D} \sum_{\text{maximal episodes }[a,b]} (d_{b+1}-d_a)\mathsf B_{a,r} \qquad\text{(6.1)}$$

中的这一个 summand给出

$$\mathsf W(b^{(p)}) \ge (V_p-a_p)\mathsf B_p \ge \frac{DL^2}{2048}. \qquad\text{(6.2)}$$

Binary inversion deficit的 two-sided Abel--height theorem为

$$C_{\mathrm move}^{01}(b) > \mathsf I_0 + \frac14 \left(\mathsf W(b)-\frac{2D}{3}\right), \qquad \mathsf I_0\ge0. \qquad\text{(6.3)}$$

由 (6.2)，对充分大 $L$ 可例如取

$$C_{\mathrm move}^{01}(b^{(p)}) \ge \frac{DL^2}{16384}. \qquad\text{(6.4)}$$

这证明 Theorem 2.1。注意 (6.2) 没有相加不同 primes的 capacities，也没有相加不同
inputs上的 stage maxima。

## 7. Stable threshold and block-order lifts

把 fan的 zero positions赋较小 ranks、one positions赋较大 ranks，并在每组内任意
distinct refinement，得到 permutation $y_L$。对 threshold projection $\phi$，stable
chain sorting满足

$$\phi(F_hy)=F_h\phi(y). \qquad\text{(7.1)}$$

每条 chain中的 permutation inversions包含全部 one-before-zero cross-threshold pairs，
所以逐 pass有

$$\kappa_h(y)\ge\kappa_h^{01}(\phi(y)). \qquad\text{(7.2)}$$

沿完整 orbit归纳 (7.1)--(7.2)，得到 (2.4)。这里不声称 moves逐趟相等：非相邻 swap
可能产生额外 same-bit rank inversions；这些额外 moves只加强 lower bound。

最后对 $N=KD^2$ 使用第 81 篇以前已经建立的 block-order lift。每个 normalized copy
携带同一 $y_L$，不同 $D^2$-blocks按 value严格排序；top anchors全为 no-op，而 bridge
cost精确放大为

$$\frac ND C_{\mathrm move}(y_L;\omega_L^{\mathrm refresh}). \qquad\text{(7.3)}$$

结合 (2.4)与 $\log M=2\log D=\Theta(L)$，得到 (2.5)。

## 8. Exact finite regression

Checker新增公式模式

```powershell
python -B tools/shell_sort_chebyshev_lcm_bridge.py `
  --limit 16 `
  --refresh-binary-prime-fan 13
```

并逐项 exact验证：actual carrier、pre-cover gap分类、全部 pre-cover passes no-op、Beatty
zero counts、direct modulo-$p$ variance、Möbius atom energy、birth/death checkpoints、
episode contribution、完整 $\mathsf W$ 支配及 actual-move two-sided lower。

对 $L=16,p=13$：

$$(F_{p,0},a_p,V_p,\tau_p)=(26,28,1092,1064), \qquad\text{(8.1)}$$

$$\mathsf B_p = \frac{768390481}{51480}, \qquad \tau_p\mathsf B_p = \frac{102195933973}{6435}. \qquad\text{(8.2)}$$

该 energy精确等于 theorem-finding scratch中 principal orbit的 dominant
$D/13=55440$ atom。

工具也以 actual carrier运行 $L=16,p=7$ 的 generalized regression。此时 carrier为
$28=4p$，所以它不属于 (3.1) 的 asymptotic interval-prime theorem；但 exact identity
仍给

$$(F_{p,0},a_p,V_p,\tau_p)=(28,33,1092,1059), \qquad\text{(8.3)}$$

$$\mathsf B_p = \frac{94642303}{25740}, \qquad \tau_p\mathsf B_p = \frac{33408732959}{8580}, \qquad\text{(8.4)}$$

精确等于先前 dominant $D/7=102960$ atom。Finite regression只验证公式与 actual
orbit；Theorem 2.1 的渐近结论来自第 3--7 节，不依赖扫描。

当前工具 SHA-256 为

```text
80B9466BEA62B66D19651AEB4FF7D5AC5ADD39E0F0B2266021728BF7E1B54985
```

## 9. Scope

本文关闭的是唯一 frozen family

$$\boxed{ \text{Chebyshev dense saturation} + \text{quadratically refreshed prime-power covers} + \text{geometric divisor backbone}. } \qquad\text{(9.1)}$$

它揭示平方 refresh law的准确失败机制：该 law足以把 Report 81型单个 protected suffix
area压到 $O(DL)$，却允许大素数 $p\asymp L$ 的下一 cover等待
$\Theta(L^2)$ denominator distance。Cyclic fan在 $D/p$ atom中出生
$\Theta(D)$ energy；atom overwrite使同一 packet在整个等待期不衰减，最终 episode成本为
$\Theta(DL^2)$。

不能从本文推出：

1. 所有 $O(L)$-pass repeated-prime-cover families失败；
2. 每个 quadratic refresh transition都昂贵；
3. 所有 codimension-one atom都有 $\Omega(D)$ reachable birth energy；
4. non-divisor、random-band、adaptive或 non-CRT bridges失败；
5. 一般 Shellsort不存在 worst-case $O(N\log N)$ gap sequences。

后续若继续 prime-refresh方向，必须在 large-prime layer上避免
$\Theta(L^2)$ cover gaps，或证明相应 cyclic-fan atom根本不能出生；当前 frozen family两者
都不满足。
