# §466 互素双生成元的 Apéry 孔洞与首次逃逸 actual-atom 来源

2026-10-16。Root 独立推进 §465 的 gcd-essential 缺口。这里研究两个互素保序小增量 p<r，不把它们误当成“gcd=1 所以没有 source”。结果给出一个全尺寸、同一初始输入、可嵌入任意后缀的首次逃逸证书；它仍是 gap-set 依赖的局部 lower mechanism，不能直接成为所有 schedule 的 minimax 下界。新推导未 Lean 验证。

### 1. Apéry 孔洞和周期源

令 gcd(p,r)=1，并令
\[
 {cal H}_{p,r}=\{h>=1:h notin <p,r>\},\qquad
 c_{p,r}=(p-1)(r-1),\qquad
 |{cal H}_{p,r}|=(p-1)(r-1)/2.
 \tag{466.1}
\]
每个孔洞唯一写成 h=rd-pm，其中 1<=d<p、1<=m<=floor(rd/p)。考虑周期 p 的 raw key
\[
 y_i=i-(r-1)((i+s)r^{-1} mod p),\qquad s in Z/pZ,
 \tag{466.2}
\]
再在每个有限 H-block 内做一次 rank normalization，并把连续 blocks 按 rank 区间递增拼接。raw key 的每个 p-step 和 r-step 都是正的，因此所得普通输入同时 p-sorted、r-sorted；rank normalization 不改变任何 gap inversion。所有 gap >= H 也被保持，只要 H>=2pr。

对物理距离 h，p 个 phase 中恰有
\[
 0\quad(h in <p,r>),\qquad
 p-(hr^{-1} mod p)\quad(h in {cal H}_{p,r})
 \tag{466.3}
\]
个 phase 产生反序。这来自 y_{i+h}<y_i 的直接余数计算；不是把不同 phase 的最大值拼在一起。固定目标 gap g 后，仅孔洞 h divisible by g 能在该 g 趟产生实际 exchanges。定义
\[
 A_g={cal H}_{p,r}\cap gZ,\qquad
 \bar F_H(p,r;g)=sum_{h in A_g}(H-h)[p-(hr^{-1} mod p)]/p.
 \tag{466.4}
\]
它是同一 p-phase family 的 exact 平均目标趟 moves；选择 fee 最大的一个 phase，单个 H-block 的费用至少 \bar F_H。

### 2. 全尺寸 actual lower 与边界

取 N=tH+u>=2H，0<=u<H，并用同一 phase 的完整 blocks 加一个递增 tail。令 X 为 rank-normalized 输入。若目标 g<H 且 g notin <p,r>，则 X 在 p,r 以及所有 gap >=H 上有序，首次 g-趟的实际 moves 为 tF_H(s)，其余这些保留趟均为 genuine zero-move passes。因此
\[
 W_g(X)=tF_H(s)>=N \bar F_H(p,r;g)/4,
 \qquad
 W_g(X)<=N|A_g|/2.
 \tag{466.5}
\]
第一不等式只用了 tH>=N/2 和所选 phase 不低于平均值；第二是该 retained semigroup 下的 physical-hole 上界。两个端点都计的是同一实际输入上的真实轨道。

几个可复用的特例是：

* g=1 时，全部孔洞参与。由对余数的配对计数，\bar F_H>=|{cal H}_{p,r}|/6，故该 source 的首次 gap-one moves 至少 N(p-1)(r-1)/24。
* 当 2g<=p、8g<=r 时，孔洞的 g-multiple 子族给 \bar F_H>=pr/(16g)，故 W_g>=Npr/(64g)。这正是 §465 的局部 gcd 门槛在 coprime semigroup 中的替代物。
* 不能把 |A_g| 个孔洞都当作同权。取 r=p+1、g=pr-p-r 时 A_g={g}，而 \bar F_H=1/p。因此“genus 大”不自动给出目标趟的 genus 级搬移；必须保留 endpoint residue weight。

### 3. 首次离开保留半群的 whole-word 结论

设固定合法 word w=(g0,...,g_{m-1})，并令 j 是最小的使 gj notin <p,r> 的下标。若 N>=4pr，取上面的 X，将 H=2pr。j 以前的所有小 gap 都属于 <p,r>，大于等于 H 的 gap 也已被保持；故它们在 X 上逐趟真正零搬移，只支付各自 comparisons/scans。第 j 趟正是一个首次逃逸 gap，支付 (466.5) 的同一 X 费用。之后的任意 gap 顺序、重复和 sorting suffix 只能增加 moves，所以
\[
 \max_x W_w(x)>=W_{g_j}(X),\qquad
 C_w(X)>=W_{g_j}(X)+sum_{i != j}(N-g_i)_+.
 \tag{466.6}
\]
这里第二项只是对同一 whole word 的逐趟比较下界；不把不同 target 或不同 gap-set 的 source 相加。若 word 没有离开该半群，本证书返回 NO_ESCAPE_CERTIFICATE；若 H<2pr、site/孔洞枚举超出限制，则返回 UNKNOWN，不输出伪造 cost 或 input。

### 4. 对 §423/§424 模型的核对

§423 的局部 q-basis/min-plus 等式和 §424 的 shared-paid-prefix 记录公式在各自 hypotheses 下没有代数错误；真正的问题是把 generic band-closure fee 当作完成排序后的 suffix value。§425 已用同一输入展示了 completed suffix 可以反转该排序。§466 的首次逃逸式写法保留 actual residual trajectory 和 paid prefix，因此不重犯该错误；它仍不能比较两个不同 gap-set 的全局最优值。

### 5. 复现、范围和下一步

纯模块 scratch_root_coprime_apery_actual_atom.py 给出孔洞、phase fee、有限 source 和首次逃逸接口；verify_root_coprime_apery_actual_atom.py 以独立正整数 DP 和 literal standard insertion 复核。核验包括 2790 个半群/目标密度、549086 个 phase-distance、162 个全尺寸 source、2077 个任意穿插 whole-word passes、45 个 arbitrary suffix 首次逃逸 word、5 个 gcd-robust 三 gap 完整排序 witness，以及 47 个高孔洞非均匀权重边界。所有检查通过；未读取 Lean 源，未运行旧 frozen verifier。

这项结果覆盖了 §465 的“互素小增量可能没有单 target gcd source”的方法边界：互素 pair 仍有 Apéry-hole actual source；但 {1,2,3}、{2,3,5} 这类三 gap support 可让每个 target 都落入其余 gap 的 gcd，故需要真正的 multi-target traffic/endpoint Green-energy 联动。主问题的 ALL-schedule matching bounds、O(N log N) 构造或排除仍未解决；均匀随机 original input 的 expected TOTAL 次方向也仍独立开放。

| verifier/source | SHA-256 |
|---|---|
| scratch_root_coprime_apery_actual_atom.py | 8ce46291c3015823b8e351f3aaa5fdd71e3e715abb2a6d894b0e1268b4fde26d |
| verify_root_coprime_apery_actual_atom.py | 8cb97786942091a180eface4446887b834ca9c8f1f3681f975db42383680caa8 |
| scratch-root-coprime-apery-actual-atom-audit.json | 5e68dac96b832f56c2490d47d4bcd5f2463f0cd2c45baf0626cf45caa88aba30 |
