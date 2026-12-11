# §467 record-low 与 retained-semigroup 首次逃逸接口

2026-10-16。把 fixed word 的下一 gap 分成两个不可混用的分支：严格小于此前最小 gap的 record-low 分支，和不小于此前最小 gap的 non-record 分支。新结果未 Lean 验证。

### 1. Record-low block source

设前缀所有 gap 至少为 H，目标为 1<=g<H。构造 R(N,H)：连续 H-block 的 rank 区间递增，每个 block 内部严格递减。任何此前 gap d>=H 在 R 上是真正零 moves。

令
\[
 I(l,g)=sum_{u=0}^{min(g-1,l-1)} binom(ceil((l-u)/g),2).
 \tag{467.1}
\]
对 N=tH+r，0<=r<H，目标趟的实际 moves 精确为
\[
 W_g(R(N,H))=t I(H,g)+I(r,g).
 \tag{467.2}
\]
这是同一实际 insertion 轨道的等式，不是不同输入上的 stage maxima。由 g-chain 长度平方和，
\[
 I(H,g)=(sum_u L_u^2-H)/2 >= H^2/(2g)-H/2,
\qquad H>=2g \Longrightarrow W_g>=NH/(8g) \quad(N>=2H).
 \tag{467.3}
\]

### 2. Whole-word record-low lower

若 j 是 word 中首次严格小于此前 prefix minimum H_j 的位置，使用同一个 R(N,H_j)，则 j 以前的 pass 全部 genuine no-op，第 j 趟支付 (467.2)：
\[
 max_x W_w(x) >= floor(N/H_j) I(H_j,g_j)+I(N mod H_j,g_j).
 \tag{467.4}
\]
比较只保留安全同源下界：已付前缀扫描加上目标趟 moves。不能写成 W+N-g_j；反转 block 中一些插入直接到达 chain root，缺少失败比较。精确比较必须使用 §432/§464 的真实 prefix-MIN records。

### 3. Non-record branch

若下一 gap g>=H_j，它不是 record-low；反转 H_j-block 不再保证目标趟费用。此时必须保留 retained prefix S 的全部约束，使用 §433 的同模数 retraction 与 signed credit：
\[
 G_{S,gQ}(e)=U_g(e)+G_{S+<g>,Q}(Phi_g(e)),
 \tag{467.5}
\]
其中 residual 是 acquisition fee 减去实际输出边继承的 suffix deficit。record source、Apéry-hole source 和不同 target 的 isolated maxima 不得相加。

### 4. Verification and scope

`verify_root_record_low_escape_interface.py` 使用 literal standard insertion 检查 moves 等式和安全 comparison lower：穷举 N=6..14、长度至4的 97,968 个 words，其中 67,800 个含 record-low；127,500 个 prefix passes 全部通过。另对 15<=N<201 的 18,600 个随机 words 检查 13,369 个 record-low cases，全部通过。

这只是 record-low branch 的 exact interface；non-record branch 委托 §433，未给出全 schedule matching lower。它为 §466 的多生成元问题划出边界：真正未解的部分是 non-record 的共同 multi-target traffic、signed occupation 和跨尺度 Green-energy 控制。§423/§424 仍按 §425 的 suffix-value 修正处理，主目标和 uniform-random-original-input expected TOTAL 方向继续 OPEN/ACTIVE。

| verifier/source | SHA-256 |
|---|---|
| verify_root_record_low_escape_interface.py | 2d48c1fa6361b2c8fe075fbdf82e044f1dea68aa011d374bbed52358ea59bbea |
| scratch-root-record-low-escape-interface-audit.json | 726c53eab968831f84be379759faf1e6591c324699728aa6590737f87b879c4d |
