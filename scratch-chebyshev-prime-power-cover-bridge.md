# Scratch: Chebyshev prime-power-cover bridge

状态：未编号 survivor laboratory，不是第 82 篇。本文实例化 Report 81留下的
scale-dense prime-cover escape，证明 carrier arithmetic、pass budget、binary block bound
与 covered-tail ray interface。Exact ledger同时发现关键修正：单次 prime-power cover只把
protected suffix缩短到 carrier gap，并不永久消灭 prime local fibers。尚无参数化
same-input lower bound或完整 positive bridge theorem。

## 1. Explicit prime-power carriers

固定

\[
D=D_L=\operatorname{lcm}(1,\ldots,L),
\qquad
M=D^2,
\qquad
m=D.
\tag{1.1}
\]

对每个 prime \(p\le L\)，令

\[
P_p
=
p^{\lfloor\log_pL\rfloor}
\tag{1.2}
\]

为 \(D\) 中的完整 \(p\)-primary factor。于是

\[
P_p\le L<pP_p.
\tag{1.3}
\]

对 odd prime定义

\[
c_p
=
2^{\left\lceil\log_2(L/P_p)\right\rceil},
\qquad
u_p=c_pP_p.
\tag{1.4}
\]

因为 \(c_p\) 是不小于 \(L/P_p\) 的最小 2-power，

\[
L\le u_p<2L.
\tag{1.5}
\]

又因 \(P_p\ge3\)，有 \(c_p<2L/P_p\le L\)。所以 \(c_p\) 不超过 \(D\) 中的最大
2-power，且与 odd \(P_p\) 互素；因此

\[
u_p\mid D.
\tag{1.6}
\]

对 \(p=2\)，定义

\[
c_2
=
3^{\left\lceil\log_3(L/P_2)\right\rceil},
\qquad
u_2=c_2P_2.
\tag{1.7}
\]

最大 2-power满足 \(P_2>L/2\)，故 \(c_2\in\{1,3\}\)，并有

\[
L\le u_2<3L,
\qquad
u_2\mid D
\tag{1.8}
\]

对充分大 \(L\) 成立；小值由直接检查覆盖。

将 \(\{u_p:p\le L\}\) 去重，删除 \(u_p=L\) 的项并递增排序为

\[
L=u_0<u_1<\cdots<u_r<3L.
\tag{1.9}
\]

### Lemma 1.1（complete prime-power cover）

\[
\boxed{
\operatorname{lcm}(L,u_1,\ldots,u_r)=D.
}
\tag{1.10}
\]

### Proof

每个 term都整除 \(D\)，故左侧整除 \(D\)。反过来，对每个 \(p\le L\)，对应的
\(u_p\) 含有完整 \(P_p\)；若 \(u_p=L\)，该 factor已由 \(L\) 提供。故左侧含有
\(D=\prod_{p\le L}P_p\) 的全部 primary factors。\(\square\)

Cover passes数满足

\[
r\le\pi(L)=O\left(\frac L{\log L}\right).
\tag{1.11}
\]

## 2. Deterministic sparse tail and pass budget

令

\[
U_L=\max\{L,u_1,\ldots,u_r\}<3L.
\tag{2.1}
\]

从 \(v_0=U_L\) 开始，递归令 \(v_{j+1}\) 是第一个满足

\[
v_{j+1}\mid D,
\qquad
v_{j+1}\ge2v_j
\tag{2.2}
\]

的 ordered divisor，直到 \(v_t=D\)。Chebyshev--lcm scratch的 2-dense divisor
theorem给

\[
2
\le
\frac{v_{j+1}}{v_j}
<
4,
\qquad
t=O(\log D)=O(L).
\tag{2.3}
\]

完整 normalized denominator schedule为

\[
2,3,\ldots,L;
u_1,\ldots,u_r;
v_1,\ldots,v_t=D,
\tag{2.4}
\]

重复 denominators删除。对应 gaps严格下降，总 pass数为

\[
(L-1)+O(L/\log L)+O(\log D)
=
O(L)
=
O(\log M).
\tag{2.5}
\]

所以 prime cover没有牺牲全局 pass budget。

## 3. What one-time prime extinction does prove

完成 cover后定义

\[
S_L^{\rm pc}
=
\left\langle
\frac D2,\ldots,\frac DL,
\frac D{u_1},\ldots,\frac D{u_r}
\right\rangle.
\tag{3.1}
\]

对每个 \(p\mid D\)，取其 carrier gap

\[
a_p=\frac D{u_p}.
\tag{3.2}
\]

若 \(u_p=L\)，相同 gap已在 dense burst中。由 \(u_p\ge L\) 且 \(u_p\) 含完整
\(P_p\)，

\[
\boxed{
a_p\le\frac DL,
\qquad
p\nmid a_p.
}
\tag{3.3}
\]

因此在进入 sparse tail前，每个 prime都至少出现过一个 top-window transverse
generator。对真正新增的 \(u_p>L\)，还有

\[
a_p<\frac DL\le\frac Dp.
\tag{3.4}
\]

这确实破坏 Report 81 使用的原始长度-\(D/p\) protected suffix。

但 (3.3) 只是 one-time coverage statement；它不是 scale-relative local-gcd extinction。
一个 old transverse gap恰好位于长度 \(a_p\) 的新 suffix边界，不能完全放进该 suffix。
若后续所有 strictly shorter old gaps重新被 \(p\) 整除，则 \(p\)-components会在缩短后的
window内复活。

## 4. Binary dense-plus-cover block remains cheap

Dense与 cover denominators均小于 \(3L\)，故对应 gaps满足

\[
h>\frac D{3L}.
\tag{4.1}
\]

对任意同一个 binary orbit，position moment的全部可增长量至多 \(D^2/4\)。因此

\[
\boxed{
C_{\rm dense+cover}^{01}
\le
\frac{D^2/4}{D/(3L)}
=
\frac34DL.
}
\tag{4.2}
\]

这个 bound与 cover pass数无关。Prime-power burst没有重新开启逐 stage binary maxima的
累计问题；剩余困难仍是 full permutation levels与 tail geometry。

## 5. Exact covered-tail suffix object

记 tail gaps

\[
h_j=\frac D{v_j}
\tag{5.1}
\]

并定义

\[
S_{L,0}^{\rm tail}=S_L^{\rm pc},
\qquad
S_{L,j}^{\rm tail}
=
\langle S_L^{\rm pc},h_1,\ldots,h_j\rangle.
\tag{5.2}
\]

正确的 suffix rescue radius为

\[
\boxed{
\mathcal R_L^{\rm pc-tail}
:=
\max_{y\in\operatorname{Fix}(S_L^{\rm pc})}
C_{\rm move}(y;h_1,\ldots,h_t).
}
\tag{5.3}
\]

对 stage \(j\) 定义

\[
\mathcal H_j^{\rm pc}
=
\{q\ge1:qh_j<D,\ qh_j\notin S_{L,j-1}^{\rm tail}\}
\tag{5.4}
\]

和

\[
\mathsf W_j^{\rm pc-ray}
=
\sum_{q\in\mathcal H_j^{\rm pc}}(D-qh_j).
\tag{5.5}
\]

Simultaneous fixedness逐 stage给出安全的 uniform upper certificate

\[
\boxed{
\mathcal R_L^{\rm pc-tail}
\le
\sum_{j=1}^t\mathsf W_j^{\rm pc-ray}.
}
\tag{5.6}
\]

Ray mass大仍不自动推出 actual cost大；只有一个 prefix-fixed input上的完整 tail orbit才是
合格负结果。

## 6. Exact covered-tail ledger

现有 `shell_sort_chebyshev_lcm_bridge.py` 增加唯一指定 family的
`--prime-power-cover` 与 `--covered-tail-ray-ledger` modes。它验证：

1. carrier范围与 divisibility；
2. cover lcm精确等于 \(D\)；
3. denominator/gap strict order；
4. tail ratios属于 \([2,4)\)；
5. 每个 prime有 gap \(a_p\le D/L\)、\(p\nmid a_p\)；
6. covered-tail conductors、ray holes、local-gcd barriers与 cumulative mass。

当前工具 SHA-256 为

```text
80B9466BEA62B66D19651AEB4FF7D5AC5ADD39E0F0B2266021728BF7E1B54985
```

对 \(3\le L\le16\) 的 exact ledger得到：

\[
\begin{array}{c|r|r|r|r}
L&D_L&\#\text{cover}&\#\text{tail}&
\sum_j\mathsf W_j^{\rm pc-ray}/(D_LL)\\
\hline
4&12&1&1&0.229167\\
5&60&2&2&1.853333\\
7&420&2&4&4.631633\\
8&840&3&5&5.718601\\
9&2520&3&6&9.417196\\
11&27720&4&9&44.458186\\
12&27720&5&9&40.041973\\
13&360360&5&13&86.039369\\
15&360360&6&13&74.321893\\
16&720720&5&14&262.356410
\end{array}
\tag{6.1}
\]

所以 one-time prime cover没有把 finite ray certificate压到明显的 \(O(DL)\) 常数。质量
仍由 local gcd barriers主导，而不只是 genuinely gcd-one directed holes。

## 7. The endpoint flaw: prime fibers can revive

定义在某个 tail stage以前的 scale-relative transverse depth

\[
B_p
=
\min\{a\text{ old generator}:p\nmid a\}.
\tag{7.1}
\]

Carrier只保证 \(B_p\le D/L\)。但长度恰为 \(B_p\) 的 top suffix看不到这个
generator：一个 distance-\(B_p\) edge不能完全位于 half-open interval
\([D-B_p,D)\)。因此若全部 old generators strictly below \(B_p\) 被 \(p\) 整除，
Report 81的 component profile可在这个更短 suffix内重新合法化。

这说明所提条件

\[
\forall p\mid D,
\quad
\exists a_p\le D/L,
\quad
p\nmid a_p
\tag{7.2}
\]

虽然成立，却不足以推出 prime local-gcd extinction。真正需要的是对每个当前 tail scale
都有一个**严格更短**的 old transverse generator，或在每个 multiplicative scale重复
prime coverage。

### Exact relapse at \(L=8\)

此时

\[
D=840,
\qquad
u_3=12,
\qquad
B_3=D/12=70.
\tag{7.3}
\]

Tail denominator \(120\) 对应新 gap \(g=7\)，且此前全部 gaps strictly below \(70\)
被 \(3\) 整除。长度-\(70\) protected suffix在每条 new chain中含

\[
R=70/7=10
\tag{7.4}
\]

个 slots。Deterministic component cut

\[
W=(0,1,0)
\tag{7.5}
\]

给一个被 dense、cover与 earlier tail全部固定的 height-key input，并在真实 gap \(7\)
支付

\[
\boxed{
\kappa_7=78.
}
\tag{7.6}
\]

### Exact relapse at \(L=16\)

Carrier ledger含

\[
u_{13}=26,
\qquad
B_{13}=D/26=27720.
\tag{7.7}
\]

Covered tail为

\[
56,112,231,462,924,1848,3696,7920,16016,\ldots,D.
\tag{7.8}
\]

在 denominator \(16016\) 的 gap

\[
g=45
\tag{7.9}
\]

之前，所有 old generators strictly below \(27720\) 的 gcd为 \(13\)。又有

\[
27720=616\cdot45,
\tag{7.10}
\]

所以 protected suffix精确对齐。Conditional expectation产生一个确定
\(W\in\{0,1\}^{13}\)，checker逐 old generator验证 ideal legality，并由 height-key
identity得到真实 pass moves

\[
\boxed{
\kappa_{45}=2121998.
}
\tag{7.11}
\]

这些 finite actual witnesses证明“全部 prime fibers在 cover后永久死亡”这一结构命题为
假；但它们没有给出 \(L\to\infty\) 的 super-\(DL\) lower bound，故尚未达到 Report 82
负向门槛。

## 8. Correct next theorem-design question

本 laboratory仍满足 pass budget与 binary upper bound，但 single top-window cover不够。
当前准确分叉是：

1. **Repeated prime-cover positive route：**在 tail的每个 geometric band再次加入足够多
   denominators，使每个 prime \(p\mid D\) 始终有一个严格低于当前 protected window的
   transverse gap，同时仍保持总 pass数 \(O(L)\)。
2. **Parameterized relapse obstruction：**证明任意只在 top window覆盖一次、随后使用
   sparse tail的 family，都存在一个 prime和一个 late stage，使 protected suffix产生
   \(\omega(DL)\) same-input actual moves。
3. **Composite/directed fallback：**若 repeated prime coverage消灭全部 prime barriers，
   再判断 composite local gcd或 gcd-one Apéry holes是否仍产生 actual staircase。

因此若要用 prime-fiber extinction证明正向 theorem，候选机制必须加强为

\[
\boxed{
\text{dense smooth saturation}
+
\text{multiscale repeated prime-cover filler},
}
\tag{8.1}
\]

而不能只依赖一次性 top-window prime-power cover。当前 one-time-cover family本身尚未被
参数化关闭；有限 relapse只否定了它最直接的结构证明。

后续未编号 quadratic prime-refresh scratch已经实例化第一条分叉，但没有在每个几何
scale机械重复全部 primes。它按 \(F_{p,k+1}\asymp LF_{p,k}^2\) 刷新完整
\(P_p\)-layer；deleted-layer 3-density与 pass counting证明整个 refreshed union仍只有
\(O(L)\) passes。对每个 stage，它把本 note发现的 pure local-component suffix capacity
压到 \(<3D_LL/2\)。Gcd-one directed holes与 same-orbit accumulation仍未解决，所以这个
后续也没有建立 Report 82。

## 9. Report 82 threshold

本轮不建立第 82 篇。

正向门槛仍是证明一个完整显式 repeated-cover schedule满足

\[
\mathscr B_N(D^2,D)=O(N\log D).
\tag{9.1}
\]

负向门槛必须证明一个 parameterized same-input theorem，例如对当前 one-time-cover
family构造

\[
y_L\in\operatorname{Fix}(S_L^{\rm pc}),
\qquad
C_{\rm move}(y_L;\text{tail})
=
\omega(D_LL).
\tag{9.2}
\]

单独的 large ray ledger、有限 protected witnesses或 local-gcd instrumentation都不足以
成篇。
