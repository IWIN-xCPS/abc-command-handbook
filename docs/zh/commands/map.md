# `map`

[English](../../en/commands/map.md)

把当前网络的组合逻辑实现为库中的标准单元，按库模型估算延迟和面积。

![用教学库比较两个串联的 AND2 与一个 AND3](../figures/map.svg)

## 何时用

想知道一个异或会用哪种门、某条路径能否少过一级门，先用 [`read_genlib`](read_genlib.md) 加载目标库，再做 `map`。已有 GIA 时可试 [`&nf`](gia-nf.md)。目标是 FPGA 查找表时用 [`if`](if.md)。

两次都显式执行 [`strash`](strash.md)，让映射器从同一个与反图（AIG）起步。库中的代价是教学数值。

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_stats
print_gates
```

默认得到 13 个单元、面积 20.00、延迟 4.90、4 层。`print_gates` 列出各类型总面积，例如 3 个 `AND3` 各占 2，合计 6。下面仅改变优化目标。

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map -a
print_stats
print_gates
```

`-a` 得到 14 个单元、面积 20.00、延迟 5.00、5 层。清单中少了一个 `AND2`，多了一个 `NAND2` 和一个 `INV`。面积净变化是 −1.5 + 1 + 0.5 = 0。本例保留默认结果更合算。

### 对照实验

每格为 **单元数 / 面积 / 延迟**。两种模式使用同一份教学库，数值只适合在该模型内比较。

| 电路 | `map` | `map -a` |
| --- | --- | --- |
| `pilot` | 13 / 20.00 / 4.90 | 14 / 20.00 / 5.00 |
| `shared` | 5 / 6.00 / 1.50 | 5 / 6.00 / 1.50 |
| `adder8` | 44 / 66.50 / 13.30 | 40 / 64.00 / 13.40 |
| `mux16` | 32 / 42.50 / 5.70 | 17 / 38.50 / 6.00 |
| `i10` | 2042 / 2621.50 / 35.60 | 2018 / 2588.50 / 41.30 |

`mux16` 选 `-a` 可省 15 个单元，面积却只减少 4.00。尽管逻辑层数从 7 降到 4，延迟仍从 5.70 增至 6.00。不同门和引脚的延迟不同。假设要求时间为 5.80，这两个结果中只有默认解达标。

从手册根目录启动已加载 `abc.rc` 的 ABC，运行 `read_genlib examples/mapping/teaching.genlib; read examples/lab/mux16.blif; strash; map; print_stats; cec examples/lab/mux16.blif`。每次对照另开会话。只将 `map` 换成 `map -a`，再检查 `area` 和 `delay`。末尾的 `cec` 对照原始输入检查等价性。

`pilot` 在 `examples/`，其余三个 BLIF 在 `examples/lab/`。`i10` 是外部对照，手册不附该文件。参见[输入与复现方法](../experiments.md)。

## 工作原理

### 从一段逻辑到可选的门

设 `x = a·b`，`y = x·c`。从 `y` 向输入方向划一道边界，所有路径都经过边界上的信号，这组信号叫割。割 `{x,c}` 的函数是二输入与，割 `{a,b,c}` 的函数是三输入与。映射器计算割的真值表，在库的匹配表里查找实现，同时考虑正反极性。若下游需要 `¬x`，一个 `NAND2` 就有机会省掉单独的反相器。

库侧用“超级门”描述候选。一个候选可以描述一棵门树。仅加载 GENLIB 并不保证穷举所有门组合。[`dch`](dch.md) 提供的等价结构可以给同一根节点带来不同的割。

### 手算共享带来的取舍

假设三个输入同时到达，线路代价为零。两个 `AND2` 串联，面积为 3，延迟为 2。一个 `AND3` 实现同一函数，面积为 2，延迟为 1.3。若别处也要 `x`，选三输入门后仍须保留 `x` 的 `AND2`，总面积变成 3.5。复用 `x` 则仍只要 3。能否删除旧门决定了实际节省多少。

### 从延迟优先到面积恢复

第一轮向输出传播到达时间。简化到单一转换方向时，某个门的到达时间是各输入到达时间加相应引脚延迟后的最大值。随后从输出反推每个信号最晚允许到达的时间。有余量的地方可以换成更小、更慢的门。

默认先用面积流估计共享成本，再按当前覆盖的实际引用做局部面积恢复，并尝试调整极性。最后从输出沿选中的匹配重建网络。`-r` 可用于观察关闭恢复后的结果。若有明确时限，单独试 `-D`，用最终 `delay` 判断是否满足。

## 参数

`map [-D t] [-A a] [-B b] [-F f] [-S s] [-G g] [-M n] [-arspfuovh]`

### 常用参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-D` | 自动 | 正浮点数，指定全局要求时间。过紧时仍可返回超限结果。 |
| `-a` | 关 | 把要求时间放宽到无穷，覆盖 `-D`，重建时启用输出缓冲选项。 |
| `-r` | 开 | 切换面积恢复。指定一次后只做首轮匹配。 |
| `-v` | 关 | 打印各轮统计和运行时间。 |
| `-h` | — | 显示用法。 |

### 进阶参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-A` | 0 | 匹配时按扇入数的 a 次幂缩放面积。 |
| `-B` | 0 | 匹配时按扇入数的 b 次幂缩放延迟。 |
| `-F` | 0 | 非负对数扇出延迟系数。 |
| `-S` | 0 | 从 SCL 派生门库时指定正的输入转换时间，默认依库而定。 |
| `-G` | 250 | 从 SCL 派生门库时的正增益参数。 |
| `-M` | 0 | 从 SCL 派生库时跳过成员少于 n 的门类。 |
| `-s` | 关 | 映射后再做一次等价节点清扫。 |
| `-p` | 关 | 以开关活动为恢复目标，替换默认的精确面积恢复轮。 |
| `-f` | 关 | 限制高扇出节点可用的宽割。 |
| `-u` | 关 | 在匹配中使用已有的标准单元使用统计。 |
| `-o` | 关 | 需要分离组合输出时使用缓冲器。 |

## 易错点

- 输入还不是结构哈希 AIG 时，命令先做结构哈希和平衡。显式 `strash` 会跳过这次自动平衡，比较实验要统一前处理。
- `lev` 只数层。`delay` 依赖库模型，不能替代布局布线后的时序分析。
- 切换目标前用 [`unmap`](unmap.md) 可解除单元绑定。要精确复现起点，请重新读入原设计。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L79) · [`Abc_CommandMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapCell.c#L737-L968)
- [`Abc_NtkMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMap.c#L62-L185) 准备库、设置代价并调用映射器。
- [`Map_Mapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperCore.c#L50-L227) 调度初始匹配和各轮恢复。
- [`Map_MappingCuts`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperCut.c#L172-L225) 为内部节点计算割。
- [`Map_MappingTruths`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperTruth.c#L47-L98) 计算真值表和极性匹配。
- [`Map_MatchCompare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperMatch.c#L77-L121) 比较时间与面积。
- [`Map_TimeComputeRequiredGlobal`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mapper/mapperTime.c#L385-L414) 处理过紧和宽松目标。
- [`Abc_NtkFromMap`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcMap.c#L483-L546) 由覆盖重建标准单元网络。

Mishchenko 等人的 [Technology Mapping with Boolean Matching, Supergates and Choices](https://people.eecs.berkeley.edu/~alanmi/publications/2005/tech05_map.pdf) 解释布尔匹配、超级门和结构选择分别怎样扩大搜索范围。
