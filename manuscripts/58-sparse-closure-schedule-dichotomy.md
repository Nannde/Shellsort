# 稀疏 closure schedule 的二分与 bounded-defect dependency DAG

> **2026-10-10 superseding literature correction.** Poonen1993 Theorem4 与第57篇
> costbridge已给全部completewords的certificate
> $\mathfrak C_n\ge\Omega((\log n/\log\log n)^2)$，强化本文旧Omega(logn)下界。
> Worstcase $O(n\log n)$ comparison已由经典结果排除，不再是本文提出的开放构造分支。
> Certificate的matchinggap仍未关闭；本文DAG/受限family命题保留。
> 详见 scratch-agent-poonen-universal-lower-audit-61.md 及主文§164。

第 57 篇把任意趟 Shellsort 的逐输入 comparison 上界转化成纯组合
certificate

$$\mathfrak C_n(w) =p(w)+\sum_j\Delta_j.$$

本篇停止扩大有限 closure-state DP，转而问这个 certificate 本身是否可能达到
信息论最优阶：

$$\boxed{ \mathfrak C_n^*=O(\log n) \quad\text{还是 closure-hole 方法必然需要超对数成本？} }$$

一般模型的这道二分在本篇仍未最终解决。本篇完成第一组必须先封口的结构结果：

1. `Omega(log n)<=mathfrak C_n^*<=O(log^2 n)` 的严格基本窗口；
2. bounded defect 强迫短尺度内出现连续倍数见证；
3. 将这些见证展开为 bounded-fan-in、bounded-scale dependency DAG；
4. 证明 divisibility-respecting 的 defect-one 模型必然包含完整 Pratt lattice；
5. 证明任何固定 finite ratio family，只要能有有限 numerical-semigroup
   genus，就至少产生 `Omega(log^2 n)` 个 multiplicative down-set 节点。

这排除了两条最直接的 `O(log n)` 尝试，但也精确指出一般模型还剩下什么自由：
不同尺度可以使用非整除的 additive representations，并跨节点共享 summands。

## 1. Certificate 的信息论下界

对任意严格递减且以 gap `1` 结束的 schedule `w`，第 57 篇逐输入证明

$$C_{\mathrm{cmp},w}(x) \le n\mathfrak C_n(w).$$

另一方面，`w` 是一个 comparison sorting algorithm。其 comparison decision
tree 必须区分 `n!` 个输入排列，所以存在输入 `x` 满足

$$C_{\mathrm{cmp},w}(x) \ge \lceil\log_2(n!)\rceil.$$

两式不是同方向的实际成本估计，但可以夹住 certificate：

$$n\mathfrak C_n(w) \ge \max_x C_{\mathrm{cmp},w}(x) \ge \log_2(n!).$$

因此对第 57 篇定义的最小 certificate，

$$\boxed{ \mathfrak C_n^* \ge \frac{\log_2(n!)}n. }$$

Stirling 公式给出

$$\frac{\log_2(n!)}n = \log_2n-\log_2e +O\!\left(\frac{\log n}{n}\right).$$

完整 Pratt schedule 满足

$$\mathfrak C_n(\mathrm{Pratt}) \le2|\mathcal P_n| = \frac{(\log n)^2}{\log2\log3} +O(\log n),$$

其中最后一个公式使用自然对数。于是：

$$\boxed{ \log_2n-\log_2e+o(1) \le \mathfrak C_n^* \le O(\log^2n). }$$

所以若 `O(log n)` certificate 存在，它在阶上已经达到 comparison sorting 的
信息论极限。这里不能反过来把信息论下界当成任何 additive-structure 下界；
它只给出所有 certificate 都必须满足的第一道必要条件。

## 2. 连续倍数见证引理

固定 prefix `P` 和当前 gap `g`。令

$$M=\left\lfloor\frac{n-1}{g}\right\rfloor, \qquad D=\Delta_n(P;g).$$

### 引理 58.1

若

$$M\ge2D+3,$$

则存在整数

$$2\le a\le2D+2$$

使

$$\boxed{ ag\in C_n(P), \qquad (a+1)g\in C_n(P). }$$

**证明。** 区间

$$I_D=\{2,3,\ldots,2D+3\}$$

有 `2D+2` 个整数，且全部不超过 cutoff `M`。整个 cutoff 内总共只有
`D` 个 holes，所以 `I_D` 内至少有

$$(2D+2)-D=D+2$$

个 covered distances。

但长度为 `2D+2` 的整数区间中，一个不含相邻整数的集合至多有

$$\left\lceil\frac{2D+2}{2}\right\rceil=D+1$$

个元素。因此 covered distances 中必有相邻的 `a,a+1`。它们位于
`I_D`，所以 `2<=a<=2D+2`。`□`

特别地，当 `D=1` 且 `M>=5` 时，必有

$$a\in\{2,3,4\}$$

提供连续倍数见证。Pratt 使用最短的 `a=2`：

$$2g,3g\in C_n(P).$$

一般 schedule 则可能使用例如 `4g,5g`，而且它们的 additive proofs 不必由
`g` 的整数倍 gaps 组成。

## 3. Closure proof 的局部大小

若

$$ag\in C_n(P),$$

则存在 prefix gaps `h_i>g`，允许重复，满足

$$ag=h_1+\cdots+h_q.$$

由于每个 `h_i>g`，

$$qg<h_1+\cdots+h_q=ag,$$

故

$$\boxed{q<a.}$$

同理，`(a+1)g` 有一个 summand 数严格小于 `a+1` 的 closure proof。结合
引理 58.1：defect 为 `D` 的非顶部 pass 可选择两份 proof，使

- 每个 proof 使用 `O(D)` 个 summands；
- 每个依赖 gap 位于 `(g,(2D+3)g]`；
- 两份 proof 的 distinct dependencies 总数为 `O(D)`。

定义 dependency DAG：每个执行 gap 是一个节点；对当前 `g` 选取一对连续
倍数见证，并从 `g` 向两份 proof 中使用的每个较大 prefix gap `h` 连边：

$$g\longrightarrow h.$$

因为 `h>g`，沿边 gap 严格增加，所以图自动无环。bounded defect 给出局部
bounded fan-in 与 bounded scale ratio；真正未解决的是不同节点能否大量共享
同一批较大 summands，从而把 Pratt 的二维 DAG 压缩到线性于 `log n` 的节点数。

## 4. 假设总 certificate 为 `O(log n)` 后的强制结构

假设存在常数 `K` 使

$$p+\sum_j\Delta_j\le K\log n.$$

则分别有

$$p\le K\log n, \qquad \sum_j\Delta_j\le K\log n.$$

对任意固定阈值 `A>=0`，Markov counting 给出

$$\boxed{ \mathrm{card}\,\{j:\Delta_j>A\} \le \frac{K\log n}{A+1}. }$$

对其余满足 `Delta_j<=A` 且

$$\left\lfloor\frac{n-1}{g_j}\right\rfloor\ge2A+3$$

的节点，引理 58.1 提供

$$a_jg_j,(a_j+1)g_j\in C_n(P_{j-1}), \qquad a_j\le2A+2,$$

以及 `O(A)` 大小的局部 proofs。

这里必须比“绝大多数 passes 的 defect 为常数”更谨慎：若 `p` 本身远小于
`log n`，上述 expensive-node 上界不自动给出相对于 `p` 的正比例结论。严格
可用的陈述是：对固定 `A`，不满足 bounded defect 的节点绝对数量至多
`O_K(log n/A)`；顶部 cutoff 不足的节点另作为 DAG roots 处理。

所以假想的 `O(log n)` certificate 会给出一个只有 `O(log n)` 个节点、除受控
例外外具有 bounded local proofs 的 dependency DAG。一般二分问题正是：

$$\boxed{ \text{这种 DAG 能否依靠非整除 representations 与共享节点覆盖最终 closure？} }$$

## 5. Divisibility-respecting defect-one 模型

先定义一个严格受限子类。称 schedule 是 **divisibility-respecting**，若对
每个当前 gap `g` 和每个已覆盖距离 `d`，membership

$$dg\in C_n(P)$$

都可由 prefix 中那些本身是 `g` 的整数倍的 gaps 表示。也就是说，存在

$$dg=c_1h_1+\cdots+c_rh_r, \qquad g\mid h_i,quad h_i>g.$$

### 定理 58.2：Pratt lattice 强制定理

若一个 divisibility-respecting schedule 严格递减、以 `1` 结束，并且每趟

$$\Delta_n(P;g)\le1,$$

则它包含全部 Pratt gaps：

$$\boxed{ \mathcal P_n =\{2^a3^b<n:a,b\ge0\} \subseteq w. }$$

因此

$$\boxed{ p(w)\ge|\mathcal P_n|=\Theta(\log^2n). }$$

**证明。** 对任一当前 gap `g`，prefix gaps 全部严格大于 `g`，故正加法
closure 不可能包含 `g` 本身。因此 `d=1` 总是一个 hole。由于总 defect 至多
为 `1`，每个满足 `dg<n` 的 `d>=2` 都必须 covered。

若 `2g<n`，则 `2g` 有一份只使用 `g`-倍数 prefix gaps 的表示。除以 `g`
后，右侧每个正 summand ratio 至少为 `2`，而总和为 `2`；唯一可能是单个
ratio `2`。所以 gap `2g` 本身已经执行。

若 `3g<n`，同理要把 `3` 写成若干个至少为 `2` 的整数之和，唯一可能是
单个 `3`。所以 gap `3g` 已经执行。

从 schedule 必含的 gap `1` 出发，反复应用

$$g\mapsto2g, \qquad g\mapsto3g$$

直到 cutoff `n`，便得到每个 `2^a3^b<n`。`□`

完整 Pratt schedule 达到这个受限模型的 inclusion-minimal down-set，故
Pratt 的二维 lattice 不是选择 `2,3` 后偶然出现的冗余，而是
divisibility-respecting、逐趟 defect one 这两个假设共同强迫的结构。

这个定理不能用于一般 schedule。一般 additive proof 可以使用不被 `g` 整除
的 summands；第 7 节给出一个具体见证。

## 6. 固定 generator-ratio families

再考虑另一严格子类。固定有限 ratio set

$$A=\{a_1,\ldots,a_k\}\subseteq\{2,3,\ldots\}.$$

称 schedule 是 **`A`-hereditary**，若每当它包含 gap `g` 时，也包含所有仍
小于 `n` 的 `a_i g`。因为完整 schedule 包含 `1`，它必包含 multiplicative
down-set

$$\mathcal M_A(n) = \left\{ a_1^{e_1}\cdots a_k^{e_k}<n: e_i\in\mathbb Z_{\ge0} \right\}.$$

令 `r(A)` 为整数 ratios `a_i` 的乘法秩：把每个 `a_i` 写成 prime-exponent
vector 后，它们在 `Q` 上张成空间的维数。

### 定理 58.3：固定 ratio down-set 计数

对固定 `A`，

$$\boxed{ |\mathcal M_A(n)|=\Theta((\log n)^{r(A)}). }$$

**证明提要。** 取 `r=r(A)` 个乘法独立 ratios。它们的指数向量线性无关，
所以

$$b_1^{e_1}\cdots b_r^{e_r}$$

的表示唯一；满足

$$\sum_i e_i\log b_i<\log n$$

的非负格点形成一个 `r` 维 simplex，数量为 `Omega((log n)^r)`。

反向地，全部 prime-exponent vectors 位于一个固定 `r` 维有理向量空间；其
非负 semigroup 在 weighted radius `log n` 内的不同格点数为
`O((log n)^r)`。`□`

若 fixed ratio numerical semigroup `〈A〉` 要在任意大 cutoff 下只有有限
holes，必须有

$$\gcd(A)=1.$$

此时

$$r(A)\ge2.$$

否则所有 prime-exponent vectors 都共线，全部 `a_i>1` 会共享至少一个 prime
factor，与 `gcd(A)=1` 矛盾。因此任何 fixed finite ratio、finite-genus 的
hereditary scheme 都满足

$$\boxed{ p(w)\ge|\mathcal M_A(n)|=\Omega(\log^2n). }$$

特别地，对任意固定互质 ratios `a,b>1`，乘积 `a^u b^v` 唯一，故节点数
严格为

$$\Theta(\log^2n).$$

如果 `k` 个 ratios 乘法独立，指数才是 `k`：

$$\Theta((\log n)^k).$$

因此不能无条件把“`k` 个固定 generators”写成 `Theta(log^k n)`；有乘法关系
时正确指数是 `r(A)`。

这个结果排除了“把 Pratt 的 `(2,3)` 换成另一个固定有限 ratio set 就自动得到
`O(log n)`”的方案。要获得线性于 `log n` 的节点数，ratio system 必须随尺度
变化、利用非 hereditary proofs，或大量共享跨整除类的 additive nodes。

## 7. Dependency-DAG 提取器与两个对照样本

新增工具

`tools/shell_sort_sparse_closure_witness.py`

SHA-256：

```text
F845680C9070753DA51CBF06C01D36AF7B132E4DF937D4E8908C0E60EA7C6100
```

对给定严格递减 schedule：

1. 逐趟计算 `Delta` 与 cutoff；
2. 对每个满足 `M>=2D+3` 的 pass 寻找最小连续倍数见证；
3. 用最少 summands 的 coin-change DP 提取两份 closure proofs；
4. 输出 `g->h` dependency edges、proof lengths 与是否全部依赖都为 `g` 的
   倍数。

### Pratt `n=256`

完整 Pratt schedule 有

$$p=27, \qquad \sum_j\Delta_j=27, \qquad \mathfrak C_{256}=54.$$

所有适用的 witness checks 均通过；提取的内部 edges 正是

$$g\longrightarrow2g, \qquad g\longrightarrow3g,$$

完整显示二维 Pratt DAG。

### 第 57 篇的 `n=32` 最优 certificate

对 schedule

$$(5,4,2,1)$$

工具复核

$$(\Delta_5,\Delta_4,\Delta_2,\Delta_1) =(6,6,2,2), \qquad \mathfrak C_{32}=20.$$

在 gap `2` 处，连续见证为

$$8=4+4, \qquad 10=5+5.$$

也就是 ratios `4,5` 被 covered，但 proofs 使用 gaps `4,5`；其中 `5` 不被
当前 gap `2` 整除。这个有限见证严格说明：一般 closure schedule 可以利用
跨整除类 additive representations，定理 58.2 不能未经新论证推广到一般模型。

工具只用于结构提取和反例发现，不把较大 `n` 的启发式输出当成渐近证明。

## 8. 严格二分的当前状态

定义归一化比率

$$R_n=\frac{\mathfrak C_n^*}{\log n}.$$

逻辑上精确的两支是：

$$\boxed{ \sup_n R_n<\infty }$$

时，第 57 篇立即给出一族确定性的 `O(n log n)` worst-case Shellsort
schedules；或者

$$\boxed{ \sup_n R_n=\infty, }$$

即不存在统一的 `O(log n)` closure-hole certificate。后者的更强形式可能是
`R_n->infinity`，甚至 `mathfrak C_n^*=Omega(log^2 n)`，但这些不能由逻辑
二分本身自动推出。

本篇已经证明第二支在以下两个子模型中成立，而且有
`Omega(log^2 n)` 强度：

- divisibility-respecting 且每趟 `Delta<=1`；
- fixed finite、finite-genus generator-ratio hereditary families。

一般模型仍开放，因为它可以同时使用：

- 随尺度变化的 witness ratios；
- 非整除 additive representations；
- 多个低尺度节点共享相同高尺度 summands；
- 少量高-defect nodes 与大量 bounded-defect nodes 的混合。

## 9. 若 certificate 失败，意味着什么

即使最终证明

$$\mathfrak C_n^*=\Omega(\log^2n),$$

也不能推出 Shellsort 不存在 `O(n log n)` worst-case schedule。它只说明第 57
篇的收费规则

$$\text{每个 closure hole }d \mapsto n-dg\text{ 个候选位置对}$$

太粗。届时应转向 weighted/spectral hole energy，研究：

- 缺失距离实际成为 inversion 的概率；
- 不同 hole layers 的相关性；
- residue Fourier energy；
- 一次 pass 对整个 disorder spectrum 的收缩。

反过来，若构造出

$$\mathfrak C_n(w_n)=O(\log n),$$

第 57 篇会直接给出

$$\boxed{C_{\mathrm{cmp},w_n}(x)=O(n\log n)}$$

的逐输入定理。由于这会触及 Shellsort 的核心公开难题，任何候选构造都必须
经过独立证明、实现交叉验证和完整 prior-art 审计。

## 10. 复现

检查工具：

```powershell
python -m py_compile tools\shell_sort_sparse_closure_witness.py
```

提取 Pratt `n=256` DAG：

```powershell
python -B tools\shell_sort_sparse_closure_witness.py `
    --n 256 `
    --pratt
```

检查非整除 witness：

```powershell
python -B tools\shell_sort_sparse_closure_witness.py `
    --n 32 `
    --word 5,4,2,1
```

## 11. 结论与下一硬目标

本篇已经严格完成：

- `Omega(log n)<=mathfrak C_n^*<=O(log^2 n)`；
- bounded-defect 连续倍数见证引理；
- closure proofs 的 bounded summand/factor 性与 dependency DAG 定义；
- `O(log n)` 假设下 expensive nodes 的严格计数；
- divisibility-respecting defect-one 模型的 `Omega(log^2 n)`；
- fixed finite ratio、finite-genus hereditary 模型的 `Omega(log^2 n)`；
- Pratt 与非整除有限 schedule 的 DAG 对照。

本篇没有解决：

- 一般 `mathfrak C_n^*` 是否为 `O(log n)`；
- 一般 dependency DAG 是否必须有超对数节点／总 defect；
- `mathfrak C_n^*` 的超对数 lower bound；
- `O(n log n)` Shellsort；
- weighted/spectral hole energy。

下一步不再是扩大 `n=32` 的 exact DP，而应对 dependency DAG 做 relaxed
SAT/MILP 或构造性分析，核心对象是

$$\boxed{ O(\log n)\text{ 个 bounded-local-proof nodes} \text{ 能否通过跨整除类共享覆盖终端 closure？} }$$

只有这个一般 DAG 问题出现明确障碍后，才应进入 weighted/spectral hole
energy。

**后续状态：**第 59 篇已把一般 dependency sharing 重新编码为 prefix
numerical-semigroup quotient chain，证明 gcd-changing passes 在低 certificate
family 中只能发生于顶部 `g=Omega(n/log n)` 区域，并将每趟 defect 精确识别为
`S(P)/g` 的 truncated genus。后续搜索不再以自由 DAG edges 为状态，而以完整
quotient holes、conductor tail 与可递归 input/output interface 为状态；只有能
形成固定缩放率 cycle 的候选才值得进入 SAT/CP-SAT/MILP。

**第 60 篇后续状态：**连续倍数见证的反方向现已补齐。若显式证明
`ag,(a+1)g in S(P)`，则 `<a,a+1> subseteq S(P)/g`，从而对任意 cutoff 都有
`Delta<=a(a-1)/2`。因此 bounded defect 与 bounded consecutive witnesses 在
第 58 篇的 `M>=2D+3` 条件下等价到常数／二次损失；前向上界候选可只保存显式
加法 identities，完整 quotient holes 则继续用于独立审计和下界状态。
