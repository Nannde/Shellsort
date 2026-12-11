# 突破十三：截断正加法闭包构成 convex geometry

截断正加法闭包不仅形成普通 closure system，还满足 anti-exchange axiom。因此 support 格可以放进 convex geometry／antimatroid 的标准结构中。这个结果增强了像格语言，但不消除同 support 内不同 retraction 的次序效应。

## 1. 闭包算子

在有限 ground set

$$E_n=\{1,\ldots,n-1\}$$

上定义

$$\mathrm{cl}_n(A)=C_n(A),$$

即由 `A` 中元素的有限非空正整数和生成、再截断到 `<n` 的集合。

它满足：

1. `A subseteq cl_n(A)`；
2. `A subseteq B` 推出 `cl_n(A) subseteq cl_n(B)`；
3. `cl_n(cl_n(A))=cl_n(A)`；
4. `cl_n(emptyset)=emptyset`。

所以这是一个有限零闭包 closure system。

## 2. Anti-exchange 定理

### 定理

设 `C` 已闭，且不同的 `x,y` 都不属于 `C`。若

$$y\in\mathrm{cl}_n(C\cup\{x\}),$$

则

$$\boxed{ x\notin\mathrm{cl}_n(C\cup\{y\}). }$$

**证明。** `y` 可以写成 `C union {x}` 中元素的正整数和。这个表示必须至少使用一次 `x`，否则 `y` 已经属于 `cl_n(C)=C`。

若表示只含一次 `x` 且没有其他项，则 `y=x`，与二者不同矛盾。其他情况下，因为所有生成元都是正整数，必有

$$y>x.$$

若反过来还有

$$x\in\mathrm{cl}_n(C\cup\{y\}),$$

同一个论证会推出 `x>y`，矛盾。因此 anti-exchange 成立。`□`

由定义立即得到：

$$\boxed{ (E_n,\mathrm{cl}_n) \text{ 是一个有限 convex geometry。} }$$

## 3. Extreme points 就是最小加法生成元

对闭集 `C`，convex geometry 中的 extreme points 定义为

$$\mathrm{ex}(C) =\{x\in C:x\notin\mathrm{cl}_n(C\setminus\{x\})\}.$$

这与本项目此前定义的不可由其他 gap 正和生成的最小加法生成元完全相同。因此：

$$\boxed{ \mathrm{ex}(C) =\mathrm{mingen}(C). }$$

convex geometry 的标准唯一生成性质在这里具体化为：

$$\mathrm{cl}_n(\mathrm{ex}(C))=C,$$

并且 `ex(C)` 是生成 `C` 的唯一包含最小集合。这给出了 minimal support generators 唯一性的另一种结构证明。

## 4. 闭包格与像格的加强

Convex geometry 的闭集格是 meet-distributive lattice。这个一般结论可追溯到 Edelman 1980 对 anti-exchange closure 与 meet-distributive lattice 的对应。

因此本项目的截断 support 闭包格不仅是有限格，而且是：

$$\boxed{ \text{meet-distributive}. }$$

Shell 变换的像格与 support 闭包格反序同构，所以对应的像格是其对偶结构，即 join-distributive。

闭集补集

$$\mathcal A_n =\{E_n\setminus C:C\text{ 是闭集}\}$$

构成 antimatroid 的 feasible sets。由此可以使用：

- extreme-point deletion；
- antimatroid basic words／shelling；
- rooted circuits；
- feasible continuation 与 greedoid 路径语言；
- meet-distributive／join-distributive 格的区间结构。

这些工具可能帮助描述无冗余 support-growth 路径，即一个新 gap 何时会严格扩张闭包、何时已经成为加法 no-op。

## 5. 它能解决什么，不能解决什么

Convex geometry 精确控制的是 support／共同像层：

- 哪些 order 约束已经由已有 gaps 蕴含；
- 一个 support 的唯一最小生成 gap 集；
- support 的严格增长链；
- image lattice 的组合结构。

它不能单独决定完整变换和路径成本。同一个闭包仍可能有多个不同 retractions；即使像相同，不同 word 也可能产生不同 labeled fiber distribution 和不同未来成本。

因此 antimatroid 的贪心定理不能未经证明就直接推出 gap 次序最优。更合理的用途是：

1. 作为带成本搜索的 support 层下界或启发式；
2. 删除已经在当前闭包中的必然冗余 gaps；
3. 规范化“选择哪些约束”的组合部分；
4. 再由概率分布状态处理同 support 内的次序和质量分配。

## 6. 计算验证

新增工具 [shell_sort_convex_geometry.py](../../tools/shell_sort_convex_geometry.py) 枚举全部截断闭包，并检查：

- anti-exchange 的每个非平凡前件；
- extreme points 与现有 `minimal_additive_generators` 实现逐闭包一致。

在 `n=18` 上：

```text
ground_set_size                         = 17
closed_set_count                        = 1250
anti_exchange_implications_checked      = 33318
extreme_point_sets_checked              = 1250
anti_exchange                           = true
extreme_points_equal_minimal_generators = true
```

实验不是一般证明的替代，但检查了截断边界、空闭包、非最小生成元和多种不可比外部元素情形。

## 7. 文献与新颖性边界

Anti-exchange closure、convex geometry 与 meet-distributive lattice 的一般对应是已知理论，不能作为本项目新理论宣称。直接相关的一般文献包括：

- Paul H. Edelman, “Meet-distributive lattices and the anti-exchange closure,” *Algebra Universalis* 10 (1980), 290–299, DOI `10.1007/BF02482912`；
- Gleb A. Koshevoy, “Path-independence and closure operators with the anti-exchange property,” *Discrete Applied Mathematics* 147 (2005), 81–89, DOI `10.1016/j.dam.2004.06.022`。

本轮使用 Crossref、OpenAlex 和本项目已有文献快照检索了：

```text
"additive closure" "anti-exchange"
"numerical semigroup" antimatroid
"numerical semigroup" "convex geometry"
"sum-closed" antimatroid
```

没有直接命中“有限区间上的截断正加法闭包构成 convex geometry”这一具体识别。但未命中不能证明新颖性；正式主张前仍需检查 MathSciNet、zbMATH、Google Scholar、数值半群的 closure-system 文献，以及 convex geometry 中由有序交换幺半群诱导的例子。

目前最稳妥的表述是：

> 把本项目已有的截断加法 support closure 识别为一个 convex geometry，并据此引入 extreme points、antimatroid 对偶和 meet-distributive 格结构；一般理论本身是经典的，具体 additive specialization 的既有出处尚未找到。

## 8. 复现

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
python tools/shell_sort_convex_geometry.py --n 18
```
