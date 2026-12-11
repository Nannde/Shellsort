# Prefix numerical-semigroup quotients 与可重整化 closure gadgets

第 57 篇建立逐输入 closure-hole 成本 certificate，第 58 篇把 bounded defect
展开为局部 dependency DAG。但两条连续倍数 witness 只是必要条件，并不记录
其余距离层是否全部 covered。本篇改用一个更完整、也更标准的坐标：

$$\boxed{ \text{prefix numerical semigroup }S(P) \quad\text{及其 quotient }S(P)/g. }$$

本篇完成三件事：

1. 证明 prefix gcd 对低 defect pass 的全局 barrier；
2. 把 `Delta_n(P;g)` 精确识别为 quotient semigroup 的 truncated genus，并用
   conductor 得到完整 tail coverage；
3. 定义能够递归提升到任意 `n` 的 quotient-state gadget interface，证明常数
   摊销、固定缩放率 gadget 一旦存在，便严格推出 `O(n log n)` worst-case
   Shellsort。

本篇没有声称已经找到这样的非整除 gadget。新增工具是独立的 exact quotient
checker，用于验证候选的 gcd、holes、genus、conductor 和递归接口所需状态；
有限候选仍必须另行证明可以对全部尺度迭代。

## 1. Prefix gcd barrier

设非空 prefix 为

$$P=(h_1,\ldots,h_k), \qquad q=\gcd(h_1,\ldots,h_k),$$

当前准备执行 gap `g`。令

$$M=\left\lfloor\frac{n-1}{g}\right\rfloor, \qquad r=\frac{q}{\gcd(q,g)}.$$

prefix 的完整正加法半群

$$S(P)=\langle h_1,\ldots,h_k\rangle$$

中的每个正整数都被 `q` 整除。若距离 `d` 被 prefix closure 覆盖，则

$$dg\in C_n(P)\subseteq S(P),$$

所以

$$q\mid dg.$$

把 `q` 与 `g` 的公因子约去，得到必要条件

$$r\mid d.$$

在 `1<=d<=M` 中，`r` 的倍数只有 `floor(M/r)` 个。因此：

### 定理 59.1：gcd barrier

$$\boxed{ \Delta_n(P;g) \ge M-\left\lfloor\frac Mr\right\rfloor, \qquad r=\frac{\gcd(P)}{\gcd(\gcd(P),g)}. }$$

若 `q` 不整除 `g`，则 `r>=2`，从而

$$\boxed{ \Delta_n(P;g) \ge M-\left\lfloor\frac M2\right\rfloor = \left\lceil\frac M2\right\rceil. }$$

取逆否命题：

$$\boxed{ M>2\Delta_n(P;g) \Longrightarrow \gcd(P)\mid g. }$$

若 `q|g`，则

$$\gcd(P,g)=q,$$

所以把 `g` 加入 prefix 不改变 prefix gcd。也就是说，在 cutoff 严格大于
两倍 defect 的内部尺度上，低成本 pass 不能改变 gcd。

## 2. `O(log n)` certificate 中 gcd 必须在顶部变成 1

考虑一族 schedules 满足

$$\mathfrak C_n(w) =p+\sum_j\Delta_j \le K\log n.$$

任一 gcd-changing pass 都有 `q` 不整除当前 `g`，所以定理 59.1 给出

$$M\le2\Delta_j\le2K\log n.$$

等价地，除去取整，当前物理 gap 必须满足

$$\boxed{ g \ge \frac{n-1}{2K\log n+1}. }$$

因此所有 prefix-gcd changes 都集中在物理 gaps 至少为 `Omega(n/log n)` 的
顶部带中。

而最终 gap 是 `1`。若执行最终 pass 前 prefix gcd `q>1`，则它本身是一次
gcd-changing pass，且

$$M=n-1.$$

于是

$$\Delta_n(P;1) \ge \left\lceil\frac{n-1}{2}\right\rceil,$$

与总 certificate 为 `O(log n)` 矛盾。因此：

### 推论 59.2：top-band gcd-one reduction

任何假想的 `O(log n)` certificate family 都必须在 gaps 仍为

$$\Omega\!\left(\frac n{\log n}\right)$$

时已经把 prefix gcd 降为 `1`；此后所有内部尺度的 prefix gcd 永久保持为
`1`。

第一 pass 的 prefix 为空，不属于 gcd-changing transition；它只建立初始 gcd。
后续所有真正 gcd changes 都受上述 top-band barrier 控制。

这把一般问题分成两段：

1. 只有 `O(log n)` cutoff 的顶部 gcd-normalization；
2. gcd 已为 `1` 的长内部区间，其中可使用完整 numerical-semigroup quotient
   理论。

## 3. Quotient semigroup 与 defect 的精确等式

以下假设

$$\gcd(P)=1.$$

于是

$$S(P)=\langle P\rangle$$

是一个 numerical semigroup：它包含 `0`、对加法封闭，并且只缺有限多个
非负整数。

对当前 gap `g` 定义 quotient numerical semigroup

$$\boxed{ S(P)/g = \{d\in\mathbb Z_{\ge0}:dg\in S(P)\}. }$$

它确实是 numerical semigroup：加法封闭显然；又因为 `S(P)` 包含全部充分大
整数，所以 `dg` 对全部充分大的 `d` 都在 `S(P)` 中。

对任何满足 `dg<n` 的正整数 `d`，有精确等价

$$dg\in C_n(P) \iff dg\in S(P),$$

因为 `C_n(P)` 正是 `S(P)` 在 `[1,n-1]` 上的截断。因此：

### 定理 59.3：quotient truncated-genus identity

令

$$M=\left\lfloor\frac{n-1}{g}\right\rfloor.$$

则

$$\boxed{ \Delta_n(P;g) = \left| [1,M]\setminus(S(P)/g) \right|. }$$

这不是上界或类比，而是当前 pass defect 的精确坐标。

记 numerical semigroup `Q` 的 conductor 为

$$c(Q)=\min\{c:\;d\ge c\Longrightarrow d\in Q\},$$

genus 为

$$\mathrm{genus}(Q) = |\mathbb Z_{\ge1}\setminus Q|.$$

若 cutoff 已覆盖全部 quotient holes，例如

$$M\ge c(S(P)/g),$$

则

$$\boxed{ \Delta_n(P;g) = \mathrm{genus}(S(P)/g). }$$

事实上 `M>=c-1` 已足够；使用 `M>=c` 只是一个更整洁的充分条件。

## 4. Conductor--genus bound 与完整 tail coverage

对任意 numerical semigroup `Q`，令 genus 为 `D`，Frobenius number 为

$$F=c(Q)-1.$$

若 `D=0`，则 `Q=Z_(>=0)`、`c(Q)=0`，结论显然。以下设 `D>=1`。

映射

$$x\longmapsto F-x$$

把 `Q intersect [0,F]` 单射到 `[0,F]` 中的 holes：若 `x` 与 `F-x` 都在 `Q`，则
`F` 也在 `Q`，矛盾。区间 `[0,F]` 中 non-holes 数为 `F+1-D`，holes 数为
`D`，所以

$$F+1-D\le D.$$

因此得到经典界

$$\boxed{ c(Q)\le2\mathrm{genus}(Q). }$$

应用于

$$Q=S(P)/g, \qquad D=\mathrm{genus}(Q),$$

便有完整 tail coverage：

$$\boxed{ d\ge2D \Longrightarrow d\in S(P)/g \Longrightarrow dg\in S(P). }$$

这严格加强第 58 篇的连续倍数见证。连续见证只抽取两个局部 covered
distances；quotient genus 则说明从 `2D` 开始的整个无限 tail 都 covered。

当有限数组 cutoff `M` 已超过 conductor 时，这个 tail statement 与当前
`Delta=D` 使用同一个 defect 参数，不需要额外损失常数。

## 5. Schedule 变成 numerical-semigroup chain

设 schedule 已经过 top-band gcd normalization。对随后 gaps

$$g_1>g_2>\cdots>g_s=1$$

定义 prefix semigroup chain

$$S_0 \subset S_1=\langle S_0,g_1\rangle \subset S_2=\langle S_1,g_2\rangle \subset\cdots.$$

每个 `S_j` 都保持 gcd `1`。第 `j` 步的 defect 精确为

$$\boxed{ \Delta_j = \left| [1,M_j]\setminus(S_{j-1}/g_j) \right|, \qquad M_j=\left\lfloor\frac{n-1}{g_j}\right\rfloor. }$$

若 cutoff 超过 quotient conductor，则成本进一步化成完整 genus：

$$\Delta_j = \mathrm{genus}(S_{j-1}/g_j).$$

所以第 57 篇的组合优化可以重写为：寻找一条递增 numerical-semigroup chain，
最小化

$$\boxed{ p+ \sum_j \left| [1,M_j]\setminus(S_{j-1}/g_j) \right|. }$$

这个坐标自动容纳非整除 sharing。例如 prefix gaps `5,4` 生成

$$S=\langle4,5\rangle.$$

对当前 gap `2`，

$$S/2 = \{0,2,4,5,6,7,\ldots\}$$

的 holes 是

$$\{1,3\}.$$

因此 quotient genus 为 `2`、conductor 为 `4`。等式

$$8=4+4, \qquad 10=5+5$$

只是完整 tail `d>=4` 被覆盖的两个最初见证；不再需要把它们特殊标记成
“跨整除类例外”。

## 6. Apéry-set exact checker

新增工具

`tools/shell_sort_semigroup_quotients.py`

SHA-256：

```text
7C3C69D64CC342913F9A2BBED78776DC07199A531F35730997234319ECF38280
```

对 gcd-one prefix `P`，取

$$m=\min P.$$

工具在 residues `Z_m` 上运行 exact Dijkstra，计算 Apéry minima

$$w_r=\min\{s\in S(P):s\equiv r\pmod m\}.$$

于是

$$x\in S(P) \iff x\ge w_{x\bmod m},$$

而

$$c(S(P))=\max_r w_r-m+1.$$

若

$$d\ge\left\lceil\frac{c(S(P))}{g}\right\rceil,$$

则 `dg>=c(S(P))`，必有 `dg in S(P)`。所以只需在这个显式有限 cutoff 前
枚举 `d`，便能精确得到 quotient 的全部 holes、genus 和 conductor。

工具同时独立检查：

- gcd barrier lower bound；
- `M>2Delta` 时 gcd 不改变；
- truncated closure holes 等于 quotient holes 在 `[1,M]` 的截断；
- cutoff 越过 conductor 时 `Delta=genus`；
- `c(Q)<=2 genus(Q)`。

### 非整除 schedule `n=32`

对

$$(5,4,2,1)$$

得到：

- gap `4` 前 `q=5`、`r=5`、`M=7`；
- gcd barrier 为
$$7-\lfloor7/5\rfloor=6,$$
  与实际 `Delta_4=6` 相等；
- 加入 `4` 后 prefix gcd 变成 `1`；
- gap `2` 的 quotient holes 为 `{1,3}`，genus `2`、conductor `4`；
- gap `1` 的 quotient 同样有 genus `2`、conductor `4`。

### Pratt prefix `n=64`

对

$$(27,24,18,16,12,9,8,6,4,3,2,1)$$

prefix gcd 只在顶部发生：

$$27\xrightarrow{24}3 \xrightarrow{16}1,$$

对应 cutoffs 分别只有 `2` 和 `3`。进入 gcd one 后，余下各 pass 的 quotient
均为 genus `1`、conductor `2`，即只有 ratio hole `1`。

## 7. 可重整化 gadget 的严格接口

一个大 `n` 上偶然低成本的 schedule segment 不能称为可递归 gadget。为避免
SAT/MILP 只找到有限尺寸伪象，定义如下抽象接口。

固定常数：

$$\rho>1, \qquad B<\infty, \qquad b<\infty, \qquad N_0<\infty,$$

以及有限状态集合 `Sigma`。一个 **`(rho,B,b,Sigma)` 可重整化 quotient gadget
schema** 必须对每个 scale `N>=N_0` 和每个 reachable input state
`sigma in Sigma` 给出：

1. 至多 `b` 个严格递减的新 gaps；
2. 每一步的完整 prefix semigroup 与 quotient holes；
3. segment certificate
$$\sum_{j\in\text{segment}}(1+\Delta_j)\le B;$$
4. 一个 output state `tau in Sigma` 与新 scale `N'`，满足
$$N'\le N/\rho+O(1);$$
5. output semigroup/interface 与下一份 gadget 的 input interface 完全兼容；
6. segments 拼接后 gaps 仍严格递减；
7. `N<N_0` 时存在统一有界的 base schedule 完成 gap `1` sorting。

“状态”至少必须编码下一轮验证所需的 semigroup boundary data，例如有限 Apéry
profile、quotient holes、conductor tail 和缩放／取整 phase。只记录两条连续
witness edges 不够，因为它不保证完整 quotient tail 与其他低 distances。

### 定理 59.4：gadget iteration theorem

若存在上述固定参数的可重整化 quotient gadget schema，则存在完整 schedules
`w_n` 使

$$\boxed{ \mathfrak C_n(w_n) \le B\log_\rho n+O(1). }$$

因此第 57 篇逐输入推出

$$\boxed{ C_{\mathrm{cmp},w_n}(x) =O(n\log n) \qquad\text{对每个输入 }x. }$$

**证明。** 每次 gadget transition 把 scale 至少缩小固定因子 `rho`，加上统一
`O(1)` rounding slack。经过

$$L\le\log_\rho n+O(1)$$

层后 scale 小于 `N_0`。每层 certificate 至多 `B`，base cost 为常数，所以

$$\mathfrak C_n(w_n)\le BL+O(1).$$

接口兼容性保证各 segments 可拼接成同一严格递减完整 schedule。最后应用第 57
篇的 `C_cmp<=n mathfrak C_n`。`□`

这个定理是条件式组合桥梁，不是 gadget 存在性证明。它明确规定一个候选必须
证明哪些 uniform statements，防止把若干有限 `n` 的低 defect 数据直接外推。

## 8. 候选搜索与独立验证协议

候选发现可以使用 CP-SAT、SAT 或 MILP，但搜索变量必须至少包括：

- gadget 内的归一化／参数化 gaps；
- 每一步完整 prefix semigroup，而不只是局部 witness edges；
- `S/g` 的 truncated holes、genus 与 conductor tail；
- input/output boundary state；
- scale、rounding phase 与下一轮接口；
- pass 数和总 defect。

验证严格分两层：

### 第一层：有限候选发现

优化器可以在若干 scales 上寻找低 `B`、高 `rho` 的结构，并输出完整整数 proof
object。该输出只能称为候选。

### 第二层：递归提升证明

候选必须：

1. 由独立 exact integer closure/Apéry checker 复核每个有限 transition；
2. 将 gap formulas、rounding phases 和 semigroup interface 写成参数化组合引理；
3. 对所有充分大 scales 证明同一 transition 有效；
4. 检查所有有限 base cases；
5. 最后才能应用定理 59.4。

新增 quotient checker 承担第一项，但不替代第二至第四项。

如果有限 gadget 搜索持续失败，正确的否定目标是“某个明确有限状态接口下不存在
常数摊销、固定缩放率 gadget”。这仍不等于一般
`mathfrak C_n^*=Omega(log^2 n)`。后者需要一个随尺度增长的势函数，例如：

- Apéry-set entropy；
- quotient-genus potential；
- residue-profile complexity；
- semigroup-chain information growth。

## 9. Prior-art 与声明边界

Numerical-semigroup quotient、Apéry set、conductor、genus 以及

$$c(S)\le2\mathrm{genus}(S)$$

都是标准数值半群工具。本篇不主张这些一般事实是新的。Pratt 的
`O(n log^2 n)` 上界同样归经典。

项目内新增组合是：

- 把第 57 篇的 prefix closure defect 精确识别为 `S(P)/g` 的 truncated
  genus；
- 用 gcd barrier 证明假想 `O(log n)` certificate 必须在 top band 完成 gcd
  normalization；
- 为 Shellsort closure certificate 定义可递归提升的 quotient-state gadget
  interface 和条件式 iteration theorem。

当前没有完成更广的 numerical-semigroup quotient/gadget 文献检索，因此不能
声称这些对象级组合在世界文献中首次出现。

## 10. 复现

工具：

`tools/shell_sort_semigroup_quotients.py`

语法检查：

```powershell
python -m py_compile tools\shell_sort_semigroup_quotients.py
```

非整除 quotient：

```powershell
python -B tools\shell_sort_semigroup_quotients.py `
    --n 32 `
    --word 5,4,2,1
```

Pratt prefix：

```powershell
python -B tools\shell_sort_semigroup_quotients.py `
    --n 64 `
    --word 27,24,18,16,12,9,8,6,4,3,2,1
```

## 11. 结论与下一步

本篇严格证明：

- gcd barrier
  `Delta>=M-floor(M/r)`；
- `M>2Delta` 强迫 prefix gcd 不改变；
- `O(log n)` certificate 必须在 `g=Omega(n/log n)` 的顶部带把 gcd 降为
  `1`；
- gcd-one 区域中 `Delta` 精确等于 `S(P)/g` 的 truncated genus；
- cutoff 越过 conductor 后 `Delta=genus`；
- `c(Q)<=2 genus(Q)` 给出 `d>=2D` 的完整 tail coverage；
- 固定摊销、固定缩放率、有限状态 quotient gadget 的条件式迭代定理。

本篇没有证明：

- 存在可重整化非整除 gadget；
- `mathfrak C_n^*=O(log n)`；
- `O(n log n)` Shellsort；
- 常数状态 gadget 不存在；
- 一般 certificate 的超对数下界。

当前下一步不应直接运行自由度很大的黑箱 MILP。应先选取一个明确的小型
quotient-state interface，以第 59 篇工具生成和复核候选 transitions，然后只
搜索能够形成 scale-reducing cycle 的 proof objects。成功时证明参数化递归引理；
失败时分析 Apéry/genus 势函数为何阻止该接口闭合。

### 第 60 篇后续说明

第 60 篇证明了一个只用于前向上界的接口压缩：若显式给出
`ag,(a+1)g in S(P)`，则经典 `genus<a,a+1>=a(a-1)/2` 已足以 uniform 控制
当前 defect。因此候选发现与递归上界证明不必携带完整 Apéry vector。这里的
quotient-state 坐标仍承担不可替代的独立审计职责：计算真实 holes、检查候选的
实际 defect，以及为潜在下界构造全局势函数。两种接口互补，并不互相否定。
