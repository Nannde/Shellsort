# Component-entropy obstruction to scale-sparse CRT divisor bridges

## 1. Main result

考虑 aligned top modulus $$M$$ 上的 CRT divisor bridge

$$h_j=\frac{M}{d_j}, \qquad 1<d_1<\cdots<d_s=D, \qquad d_j\mid M. \qquad\text{(1.1)}$$

记

$$\lambda_{j-1} = \mathrm{lcm}(d_1,\ldots,d_{j-1}), \qquad e_j=\gcd(d_j,\lambda_{j-1}), \qquad r_j=\frac{d_j}{e_j}. \qquad\text{(1.2)}$$

Stage称为 effective，当且仅当 $$r_j\ge2$$，即它严格增加 cumulative lcm。

本篇的局部定理是：对每个 stage，不论此前 prefix如何排列，均存在同一个
prefix-fixed、top-anchor-fixed height-key permutation，使该真实 pass满足

$$\boxed{ \kappa_{M/d_j} \ge \frac N8(d_j-e_j). } \qquad\text{(1.3)}$$

因此每个 effective stage都有

$$\boxed{ \kappa_{M/d_j} \ge \frac{Nd_j}{16}. } \qquad\text{(1.4)}$$

Witness不是此前只选择一个 cumulative-lcm component 的 one-sparse Haar profile，
而是在全部旧 directed components上同时作 balanced cut。它直接计算 actual
`0-before-1` merge area，不使用 Fourier norm、quadratic majorant或不同 inputs的成本
求和。

由 (1.4) 得到一个完整 class theorem。固定 $$\alpha>0$$、$$\rho>1$$ 与
$$B<\infty$$。若

$$D=M^\alpha \qquad\text{(1.5)}$$

且每个 multiplicative denominator band

$$[\rho^u,\rho^{u+1}) \qquad\text{(1.6)}$$

至多含 $$B$$ 个 effective stages，则

$$\boxed{ \mathscr B_N(M,m) \ge \frac N{16} \exp\left( \sqrt{\frac{\alpha\log\rho}{2B}\log M} \right) = \omega(N\log M). } \qquad\text{(1.7)}$$

允许任意数量的 ineffective $$r_j=1$$ fillers，也允许 early full-lcm saturation。
所以 fixed-power、scale-sparse CRT/lcm-accelerating divisor bridges全部失败。

本篇不关闭 scale-dense early-saturation bridges：它们可以把
$$\Omega(\log M/\log\log M)$$ 个小 effective denominators集中在
$$d=O(\log M)$$ 的 top physical window中。

## 2. Directed components before one stage

固定 stage $$j$$，简写

$$\lambda=\lambda_{j-1}, \qquad q=\frac M\lambda, \qquad d=d_j, \qquad h=\frac Md, \qquad e=\gcd(d,\lambda), \qquad r=\frac de. \qquad\text{(2.1)}$$

每个 earlier denominator $$d_i\mid\lambda$$，因此 earlier physical gap满足

$$\frac M{d_i} = q\frac{\lambda}{d_i}. \qquad\text{(2.2)}$$

所以旧 prefix directed poset的每条 edge都保留 residue modulo $$q$$。特别地，旧
poset分解为 $$q$$ 个互不连接的 components。这个结论比 cyclic subgroup
invariance弱得多，也正因如此在 $$\lambda=M$$ 时不能推出整个 common fixed image只剩
常数；但在当前 stage之前，它允许对各 components独立赋 bits。

对任意

$$W=(W_0,\ldots,W_{q-1})\in\{0,1\}^q$$

定义 top-$$M$$ residue profile

$$\boxed{ z_x=W_{x\bmod q}. } \qquad\text{(2.3)}$$

沿每条 earlier edge，(2.3) 的两端 bits相等。因此所有 $$W$$ 都是旧 directed
poset的 ideals，并且对应的 amplitude-one height-key permutation被此前全部 bridge
passes固定。第 74 篇的 top anchor gaps均至少为 $$M$$，故相同 input也被 top anchor
固定。

这提供了一个 same-input actual-orbit interface：可把任意 component assignment直接
作为原始 input，它经 top anchor与 earlier bridge prefix全部 no-op，原封不动到达
当前 $$h$$-pass。

## 3. Exact cross-component pair count

每条 $$h$$-chain在一个完整 $$M$$-block中含 $$d$$ 个 residues。沿 chain连续加
$$h$$ 时，访问的不同 old components数为

$$\begin{aligned} \frac q{\gcd(q,h)} &= \frac{M/\lambda}{M/\mathrm{lcm}(\lambda,d)}\\ &= \frac d{\gcd(d,\lambda)} = r. \end{aligned} \qquad\text{(3.1)}$$

所以每个 visited component恰出现 $$e=d/r$$ 次。

现在独立均匀选择全部 $$W_a$$。一条 chain上共有 $$\binom d2$$ 个
earlier--later position pairs。同一 component内的 pairs恰有

$$r\binom e2 \qquad\text{(3.2)}$$

个；其 bits必然相同。其余 pairs来自两个不同 components，两个 bits独立，并以概率
$$1/4$$ 形成 `0-before-1`。这里只使用期望的线性性；不同 position-pair indicators
彼此不需要独立。因此

$$\begin{aligned} \mathbb E I_{\mathrm chain} &= \frac14 \left[ \binom d2-r\binom e2 \right]\\ &= \frac18de(r-1). \end{aligned} \qquad\text{(3.3)}$$

最后一个 identity由 $$d=re$$ 直接化简。共有

$$h=\frac Md$$

条 chains，所以

$$\boxed{ \mathbb E I_h(z) = \frac Md\cdot\frac18de(r-1) = \frac M8e(r-1) = \frac M8(d-e). } \qquad\text{(3.4)}$$

故至少存在一个确定 assignment满足

$$\boxed{ I_h(z) \ge \frac M8(d-e). } \qquad\text{(3.5)}$$

## 4. From residue area to actual moves

### Theorem 4.1（component-entropy actual-pass obstruction）

取 aligned cutoff

$$N=KM. \qquad\text{(4.1)}$$

第 77 篇的 amplitude-one height-key identity对任意 bit profile给出

$$\boxed{ \kappa_h(x_z^{(M)}) = K I_h(z) = \frac NM I_h(z). } \qquad\text{(4.2)}$$

把 (3.5) 代入，得到

$$\kappa_{M/d}(x_z^{(M)}) \ge \frac N8(d-e). \qquad\text{(4.3)}$$

若 stage effective，则 $$r=d/e\ge2$$，所以 $$e\le d/2$$，并有

$$\boxed{ \kappa_{M/d}(x_z^{(M)}) \ge \frac{Nd}{16}. } \qquad\text{(4.4)}$$

这是单个真实 pass的 successful moves。没有先对 thresholds求和，也没有把不同
stages的 witnesses成本相加。对 bridge rescue supremum而言，只需在任意一个 stage取
该 stage自己的 prefix-fixed input，(4.4) 就是整个 bridge suffix cost的 lower bound。

## 5. Deterministic conditional-expectation selector

式 (3.4) 的随机选择可以完全确定性化。对不同 components $$a\ne b$$，令
$$C_{ab}$$ 为全部 new chains中 component $$a$$ 的位置严格早于 component $$b$$ 的
position pairs数量。则 exact area是

$$I_h(W) = \sum_{a\ne b}C_{ab}(1-W_a)W_b. \qquad\text{(5.1)}$$

初始令全部 bits fair independent。依次处理 $$a=0,1,\ldots,q-1$$：分别计算
$$W_a=0$$ 与 $$W_a=1$$ 时、其余 undecided bits仍 fair的条件期望，选择较大者；若
相等则选择 $$0$$。由 total expectation，每一步至少有一个选择不降低当前条件期望。

最终得到唯一的 lexicographically first selector $$W^*$$，满足

$$I_h(W^*) \ge \mathbb E I_h(W) = \frac M8(d-e). \qquad\text{(5.2)}$$

所以 Theorem 4.1 是确定性存在定理；随机性不进入 schedule、input或算法执行。

## 6. Why the one-component Haar endpoint was misleading

第 76 篇及 CRT scratch最初使用 one-sparse selector：在每个 cumulative sum-coset中
只选一个 old component为 one。它给出

$$\kappa_{M/d} \ge N\frac{r-1}{2r}(e-1). \qquad\text{(6.1)}$$

当 $$e=1$$ 时，该 profile在每条 new chain中只有一个 one，其实际 cost确实小于
$$N$$。这项上界本身没有错误。

Component selector则在约一半旧 components上同时放 one。即使每个 component在 chain
中只出现一次，仍有 $$\Theta(d^2)$$ 个 cross-component position pairs，其中常数比例
形成 `0-before-1`。所以

$$e=1 \Longrightarrow \kappa_{M/d} \ge \frac N8(d-1). \qquad\text{(6.2)}$$

两者分别陈述一个特定 sparse selector和全部 directed ideals的 maximum，完全不矛盾。
正确路线结论是

$$\boxed{ \text{one-sparse Haar便宜，不代表 directed-component entropy便宜。} } \qquad\text{(6.3)}$$

## 7. Fermat filler family is obstructed

CRT scratch曾构造 Fermat numbers

$$F_i=2^{2^i}+1, \qquad M_k=\prod_{i=2}^kF_i, \qquad\text{(7.1)}$$

以及 bounded-ratio subset denominators。其 effective stages为 $$d=F_i$$，而
$$F_i$$ 与此前 lcm互素，所以 $$e=1$$。由 (6.2)，每个这样的 stage都有某个
prefix-fixed input满足

$$\kappa_{M_k/F_i} \ge \frac N8(F_i-1). \qquad\text{(7.2)}$$

特别在 full-lcm stage $$d=F_k$$，Fermat product identity给

$$M_{k-1} = \frac{F_k-2}{15}, \qquad M_k=F_kM_{k-1}<\frac{F_k^2}{15}. \qquad\text{(7.3)}$$

所以 $$F_k>\sqrt{15M_k}$$，并对充分大 $$k$$ 有

$$\boxed{ \kappa_{M_{k-1}} \ge \frac N8(F_k-1) \ge \frac{\sqrt{15}}{16}N\sqrt{M_k} = \omega(N\log M_k). } \qquad\text{(7.4)}$$

Witness被 top anchor和此前全部 Fermat passes固定，原封不动到达 saturation pass。
所以该 family在进入其 exact recursive filler tail以前已经失败。Full-lcm 后的
self-similarity仍是正确的 arithmetic identity，但不再提供正向 bridge seed。

## 8. Scale-sparse counting theorem

下面把单 pass lemma推广到完整参数化 class。

### Theorem 8.1

固定 $$\alpha>0$$、$$\rho>1$$ 与整数 $$B\ge1$$。设 CRT bridge满足

$$d_s=D=M^\alpha, \qquad\text{(8.1)}$$

并且对每个整数 $$u\ge0$$，band

$$[\rho^u,\rho^{u+1}) \qquad\text{(8.2)}$$

至多含 $$B$$ 个 effective denominators。Ineffective fillers数量与位置任意。则对充分大
aligned parameters，式 (1.7) 成立。

### Proof

令

$$E=\max\{d_j:r_j\ge2\} \qquad\text{(8.3)}$$

并令 effective stages总数为 $$J$$。Band occupancy给出

$$J \le B\left(1+\frac{\log E}{\log\rho}\right). \qquad\text{(8.4)}$$

只有 effective stages增加 lcm。又因 terminal denominator $$D=d_s$$ 本身包含在
sequence中，必有 $$D\mid\lambda_s$$。因此

$$\begin{aligned} D &\le \lambda_s\\ &= \prod_{r_j\ge2}\frac{d_j}{e_j}\\ &\le \prod_{r_j\ge2}d_j \le E^J. \end{aligned} \qquad\text{(8.5)}$$

写 $$x=\log E$$。由 (8.1)、(8.4)--(8.5)，

$$\alpha\log M \le Bx+\frac B{\log\rho}x^2. \qquad\text{(8.6)}$$

对充分大 $$M$$，必有 $$x\ge\log\rho$$；否则右侧一致有界。于是

$$Bx \le \frac B{\log\rho}x^2$$

并得到

$$x \ge \sqrt{\frac{\alpha\log\rho}{2B}\log M}. \qquad\text{(8.7)}$$

在达到 denominator $$E$$ 的 effective stage应用 (4.4)，即得 (1.7)。
$$\square$$

Theorem 8.1 的条件是 effective denominators的 fixed-band sparsity。它覆盖每个
constant-ratio band只有 $$O(1)$$ 个有效 transport directions的 scale-regular
families，也覆盖 Fermat fillers与任意 redundant fillers。单独假设 adjacent ratios只有
固定上界，并不排除同一 band内出现很多极密 stages，所以不能替代 (8.2)。

## 9. Necessary form of any remaining CRT survivor

假设某个 CRT bridge希望满足 uniform bound

$$\mathscr B_N(M,m) \le CN\log M. \qquad\text{(9.1)}$$

由 (4.4)，每个 effective denominator必须满足

$$\boxed{ d_j\le16C\log M. } \qquad\text{(9.2)}$$

令 $$L=\lfloor16C\log M\rfloor$$。因为全部 lcm growth来自不超过 $$L$$ 的
denominators，terminal denominator必须满足

$$\boxed{ D \mid \lambda_* \mid \mathrm{lcm}(1,2,\ldots,L). } \qquad\text{(9.3)}$$

若 effective stages数为 $$J$$，则

$$D \le \prod_{ m effective}d_j \le L^J.$$

对 fixed-power $$D=M^\alpha$$，这强迫

$$\boxed{ J \ge \frac{\alpha\log M}{\log L} = \Omega\left( \frac{\log M}{\log\log M} \right). } \qquad\text{(9.4)}$$

所以任何尚存 CRT bridge都必须把大量小 effective denominators密集放在
$$d=O(\log M)$$、即 physical gaps $$h\ge M/O(\log M)$$ 的 top window中，先完成
smooth lcm saturation，再使用 redundant divisor fillers下降物理 gaps。准确形状是

$$\boxed{ \text{early smooth saturation} + \text{scale-dense effective burst} + \text{later redundant fillers}. } \qquad\text{(9.5)}$$

这里不能把不同 effective stages的 component-cut maxima相加；下一问题必须控制同一个
input经过 earlier costly passes后还剩多少 component entropy。它是真正的
same-orbit、suffix-aware amortization问题。

## 10. Diagnostics and reproducibility

工具
[shell_sort_crt_lcm_bridge.py](../../tools/shell_sort_crt_lcm_bridge.py)
只接受显式 denominator sequence，不搜索 schedules。新增

```text
--verify-component-cut
```

模式后，它：

1. 构造全部 cross-component pair weights $$C_{ab}$$；
2. 按 Section 5 的 lexicographic conditional expectation决定 bits；
3. 检查 witness被全部 earlier passes固定；
4. 计算 exact residue-chain area；
5. 核对 $$8I_h\ge M(d-e)$$；
6. 可选构造完整 height-key permutation并验证 actual moves等于 $$KI_h$$。

Self-test穷举 $$2\le M\le30$$ 的 508 个 divisor-pair component cuts；对
$$M\le16$$ 直接比较完整 permutation moves。原 cumulative-Haar regression仍检查
$$2\le M\le60$$ 的 1466 个 subgroup pairs。

指定实例

```text
python -B tools/shell_sort_crt_lcm_bridge.py \
  --sequence 360,2,3,4,5,8,9,10 \
  --blocks 2 --verify-permutation --verify-component-cut
```

在 $$d=8$$、$$(e,r)=(4,2)$$ stage，deterministic component cut给

$$I_{45}=366, \qquad \kappa_{45}=732, \qquad\text{(10.1)}$$

而 theorem只要求

$$\kappa_{45} \ge \frac{N}{8}(8-4) = 360. \qquad\text{(10.2)}$$

有限程序只验证 exact construction与 accounting；Theorems 4.1、8.1均为解析证明。

当前工具 SHA-256 为
`D97027864AEFDD989C3BC780D3666147BC8068141502D46E35C1E5BC0EFEF70C`。

## 11. Route boundary after Report 80

Reports 76--80 现在依次关闭：

1. nested-divisor bridges；
2. bounded-quotient Euclidean bridges；
3. arbitrary-quotient Euclidean bridges穿过 $$\sqrt M$$ 的情形；
4. fixed-power shallow Euclidean bridges；
5. fixed-power scale-sparse CRT divisor bridges。

本篇也解释了两个此前边界：

- early full lcm不自动产生 actual mixing；smaller-scale directed profiles仍可重启；
- 但 low-overlap effective stages也不便宜，因为 component entropy给出
  $$\Omega(Nd)$$ single-pass cost。

准确尚存 CRT candidate不是 Fermat recursion，也不是 arbitrary random-band search，而是

$$\boxed{ \Lambda_L=\mathrm{lcm}(1,\ldots,L), \qquad L\asymp\log M, } \qquad\text{(11.1)}$$

驱动的 scale-dense early saturation：使用
$$\Omega(\log M/\log\log M)$$ 个小 effective denominators，在 top polylog window
集中完成 lcm growth，再接 fillers。下一 laboratory必须研究这些 dense passes上的
same-input cumulative actual cost。

本篇没有关闭所有 $$O(\log M)$$-pass CRT bridges，没有证明一般 non-Euclidean或
random-band bridges失败，也没有证明标准 fixed-gap Shellsort不可能达到 worst-case
$$O(N\log N)$$。

后续未编号 `scratch-chebyshev-lcm-dense-burst-bridge.md` 已把 (11.1) 实例化成完整
burst-plus-filler schedule，并建立 exact product lift与 binary dense-burst orbit上界；
第 81 篇再以 prime-coverage counting选出 late uncovered $$p\in(L/2,L]$$，并在顶端
protected suffix上同时实现 component cut，得到一个真实 filler pass的
$$D_Lf_i/(32p^2)=\omega(D_LL)$$ normalized moves。因此 greedy filler与全部至少逐次
翻倍的 redundant divisor fillers均关闭；尚存的是后半段同样 scale-dense的 prime-cover
fillers。
