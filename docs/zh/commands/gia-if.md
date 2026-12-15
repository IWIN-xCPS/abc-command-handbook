# `&if`

[English](../../en/commands/gia-if.md)

`&if` 把电路划分成一组查找表（LUT）。例如，`&if -K 4` 让每张表最多接收 4 个输入。用 `&ps` 就能看到用了多少张表、最长路径经过几层。

![用两个三输入 LUT 实现四输入与](../figures/gia-if.svg)

## 何时用

要估算 FPGA 上的 LUT 数量和层数，先看电路在哪个工作区。用 `&get` 导入电路或用 [`&dch`](gia-dch.md) 生成备选结构后，电路在 GIA 工作区，用 `&if`。如果还在普通工作区，直接用 [`if`](if.md)。

## 快速上手

同一个电路，限制每张表最多接 4 个输入，要用多少张表？

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&ps
```

看 `Mapping` 行。本示例有 7 个 LUT（`lut`）、24 条输入连接（`edge`），最大深度为 3 层（`lev`）。上一行的 `lev = 7` 统计底层 AIG 的层数。

用同一输入评估结构选择带来的影响。

```abc
read examples/pilot.blif
strash
&get
&dch
&if -K 4
&ps
```

本例仍有 7 个 LUT、24 条输入连接，深度降到 2 层。`Mapping` 行的 `K` 表示所用 LUT 的最大输入数，可能小于设置的上限。

### 对照实验

都从 `strash` 后直接 `&get`，不生成结构选择。各格为 **LUT 数 / LUT 层数**。末两列分别单独改变四输入映射的面积目标和每个节点保留的割数。

| 电路 | K = 3 | K = 4 | K = 6 | K = 4 `-a` | K = 4 `-C 4` |
| --- | --- | --- | --- | --- | --- |
| `pilot` | 8 / 4 | 7 / 3 | 5 / 2 | 7 / 3 | 7 / 3 |
| `shared` | 4 / 2 | 3 / 1 | 3 / 1 | 3 / 1 | 3 / 1 |
| `adder8` | 16 / 8 | 18 / 6 | 12 / 4 | 16 / 8 | 18 / 6 |
| `mux16` | 15 / 4 | 13 / 4 | 5 / 2 | 13 / 4 | 13 / 4 |
| `i10` | 1241 / 24 | 851 / 17 | 601 / 11 | 831 / 26 | 856 / 17 |

假设 `i10` 只能用四输入 LUT，深度上限是 17 层。`-a` 省了 20 个 LUT，但超出预算 9 层。`-C 4` 保持在 17 层，却多用 5 个 LUT。下一次可保持 K 不变，先运行 [`&dch`](gia-dch.md)，这个实验得到 742 / 12。只有目标器件允许更宽 LUT 时，才考虑 K = 6。

[术语速查](../glossary.md) · [实验方法与输入](../experiments.md)

## 工作原理

### 用一张 LUT 能覆盖多少逻辑

想象从某个与节点开始，向输入方向画一条边界。若从任一输入通往该节点的每条路径都经过边界上的某个信号，这组信号就构成一个**割**。边界上的信号叫叶节点，被计算的节点叫根。只要不同叶节点不超过 K 个，这就是一个 **K 可行割**，一张 K 输入查找表（LUT）可以实现从叶节点到根的整个布尔函数。

手算 `u = a·b`、`v = c·d`、`z = u·v`。假设只有 z 是输出，各原始输入同时到达，每张 LUT 延迟为 1。

| K | z 的候选割 | 先前需要的 LUT | 总 LUT 数 | 层数 |
| --- | --- | --- | --- | --- |
| 3 | `{u, v}` | 分别算出 u 和 v | 3 | 2 |
| 3 | `{u, c, d}` | 只需先算出 u，根 LUT 直接计算 `u·c·d` | 2 | 2 |
| 4 | `{a, b, c, d}` | 无，根 LUT 一次算完 | 1 | 1 |

在 K = 3 时，四个原始输入放不进一张表，但选用三叶割比两叶割还省一张表。**割的叶子少，不代表整张网的 LUT 数少。**

### 如何从许多可行割中选出优先割

IF 按拓扑顺序处理节点，把左右扇入各自的割两两求并集，共同的叶子只算一次。超过 K 的组合直接淘汰。同一个根下，如果一个割的叶集已经包含另一个可行割的全部叶子，通常可去掉前者。剩余候选按当轮目标排序，每个节点默认保留 8 个优先割（`-C`）。此外通常还会保留只含当前节点自身的平凡割，供下游节点直接把它当作输入。

有 [`&dch`](gia-dch.md) 生成的等价结构时，IF 把各实现的割汇入代表节点，再执行过滤和排序。增加 `-C` 能保留更多已有边界，`&dch` 则可能创造原图里没有的边界。两者都会增加搜索工作量，也都无法保证全局最优。

### 延迟、面积流和精确面积

1. **先估到达时间。** 对单位延迟的普通 LUT，根的到达时间是 `1 + max(叶节点到达时间)`。上表第二行就是 `1 + max(1, 0, 0) = 2`。默认预处理尝试两种延迟排序和一种面积排序。每轮根据输出要求向输入反推各节点最迟可以何时就绪，供后续筛选。
2. **面积流估算共享。** 默认一轮 `-F` 恢复。一个割的面积流等于自身 LUT 面积加上各叶节点分摊的上游面积流。例如根 LUT 成本为 1，u 的面积流为 1，若 u 预计有两个使用者，另外两片叶子均是原始输入，则这个割的评分为 `1 + 1/2 = 1.5`。尚未被引用的叶节点需计入全部成本。1.5 是估值。
3. **精确面积核算局部替换。** 默认两轮 `-A` 恢复。暂时撤下旧割，再试接候选割。只有当某个 LUT 的引用数从 0 变为 1，才需要把它及新增的上游逻辑计入成本。若另一个输出已经需要 u，这次试接只新增根 LUT，成本为 1。若只有 z 需要 u，成本就是 2。精确性只针对当前覆盖下这次局部改动。
4. **从输出反推覆盖。** 从每个输出沿选中割的叶子递归回溯，共享 LUT 只计一次。上表第二行中，v 的逻辑已经被吸收到 z 内，无需单独为 v 分配 LUT。最终把实际用到的 LUT 根和叶子写入 GIA 的映射表。普通工作区保持原状。

### 怎样决定下一次试什么

- **时序紧**时固定目标器件的 K，先看 `-v`，再单独尝试提高 `-C` 或加入 `&dch`。`-D` 过紧时工具可能发出警告并继续映射，请核查最终深度或延迟报告。
- **面积紧**时先对比 `-F` 和 `-A` 的恢复效果。允许放宽延迟时再试 `-R`。组合逻辑的 `-a` 模式跳过常规要求时间回传，有硬时限时不要只靠 `-a` 和 `-D`。
- **只关心 AIG 深度**时可先看 [`balance`](balance.md)。LUT 层数与 AIG 层数使用不同的计量单位，二者都不能直接给出布局布线后的物理延迟。

## 参数

`&if [-K n] [-C n] [-D d] [-a] [-v] …`。`n` 为整数，`d` 为浮点数。无值开关会反转当前设置。**`-h` 也会执行映射。**

### 常用选项

| 选项 | 初始值 | 含义 |
| --- | --- | --- |
| `-K n` | 库 | 最大 LUT 输入数。初始库为四输入，显式 `-K` 绕过库。入口允许 2–32。 |
| `-C n` | 8 | 每个节点保留的优先割上限，取 1–4095。增大可探索更多候选。 |
| `-D d` | 自动 | 正浮点数，指定映射延迟目标。未设时由映射器决定。 |
| `-a` | 关 | 优先考虑面积。 |
| `-F n` | 1 | 面积流恢复轮数，非负整数。按预计共享次数分摊面积。 |
| `-A n` | 2 | 精确面积恢复轮数，非负整数。按当前覆盖的实际引用关系计算局部面积增减。 |
| `-v` | 关 | 显示各轮映射统计。 |
| `-h` | 关 | 映射后重新做结构哈希。这里 `-h` 并非帮助开关。 |
| `-w` | 关 | 打印延迟路径信息。 |

### 高级选项

| 选项 | 初始值 | 含义 |
| --- | --- | --- |
| `-R n` | 0 | 以整数百分比放宽延迟目标，`n ≥ 0`。 |
| `-E d` | 0.005 | 比较浮点代价时的容差，范围 0–1。 |
| `-q` | 开 | 从多个初始解开始搜索。面积优先模式会跳过这组预处理。 |
| `-r` | 开 | 扩张或缩减当前最优割。存在结构选择或启用割最小化时会关闭。 |
| `-e` | 开 | 在割排序中考虑连边成本。 |
| `-p` | 关 | 在割排序中考虑信号翻转活动。 |
| `-m` | 关 | 移除不影响割函数的输入，需要计算真值表。 |
| `-t` | 关 | 选择平均逻辑层级优化策略。 |
| `-G n` | 0 | 指定 AND/OR 门最大扇入，`n ≥ 2`。会覆盖 K 并启用真值表。 |
| `-X n` | 0 | 单个 AND 的延迟成本，用 LUT 库单位表示。 |
| `-Y n` | 0 | 单个 AND 的面积成本，用 LUT 库单位表示。 |
| `-W d` | 0 | 临时给 LUT 库延迟加上非负连线延迟。显式 `-K` 会绕过该库。 |
| `-l` | 关 | 限制可用的六输入 LUT 函数。 |
| `-o` | 关 | 设置输出驱动隔离标志。本版本的 GIA 后端未见读取此标志。 |

### 结构与专用模式

| 选项 | 初始值 | 含义 |
| --- | --- | --- |
| `-S str` | 未设 | 指定两到三个 LUT 的结构，如 `44` 或 `555`。 |
| `-J str` | 未设 | 指定两位 LUT 结构，启用新的结构检查，如 `44`。 |
| `-T n` | 0 | 三 LUT 分解中，第二个叶 LUT 使用第一个叶 LUT 输出的规则。0 允许，1 禁止，2 要求。 |
| `-s` | 关 | 与 `-S` 配合，按延迟评价 LUT 结构。 |
| `-z` | 关 | 从结构映射结果中生成各个 LUT。 |
| `-Z n` | 未设 | 在时延驱动的分解中采用 n 输入 LUT。取 3–6，且 `n < K`、`4 ≤ K ≤ 11`。 |
| `-g` | 关 | 用积之和（SOP）平衡优化延迟。 |
| `-x` | 关 | 用不交支撑分解（DSD）平衡优化延迟。与 `-S`、`-J` 冲突。 |
| `-n` | 关 | 为割函数计算 DSD。 |
| `-k` | 关 | 使用预先建立的 DSD 管理器做匹配。 |
| `-c` | 关 | 采用带输入置换的真值表计算路径。 |
| `-y` | 关 | 用记录库优化延迟。默认 K 为 6，没有外部库时加载内置六输入库。 |
| `-d` | 关 | 专用真值表匹配，强制将 K 设为 4。 |
| `-b` | 关 | 用 `If_MatchCheck1` 检查六输入割。限定 K ≤ 6。 |
| `-i` | 关 | 用 `If_MatchCheck2` 检查达到 K 个输入的割。限定 K ≤ 6。 |
| `-f` | 关 | 启用 `Check75` 分解检查，入口接受 K 为 5–8。 |
| `-u` | 关 | 启用 `Check75u` 变体，K 为 5–8，与 `-f` 互斥。 |
| `-j` | 关 | 进入专用单元匹配流程，K ≤ 9，至少保留 16 个候选名额。此版本的 `If_CutPerformCheckJ` 总返回 1。 |
| `-M n` | 0 | 配置单元分解是否考虑延迟，0 关闭，1 开启。 |

## 易错点

- 输入应是尚未映射的 GIA 图，不能含有屏障缓冲器（barrier buffer）。

- `&if -h` 会改变图。仅查看用法时，本版本可输入 `&if -?`，它会先报告未知选项，再输出用法。
- 若出现 `Current AIG has mapping`，先用 `&st` 去掉已有映射。做严格对照时从同一输入重新运行 `&get`。导入传统网络的选择时按提示使用 `&get -s`。
- `-b` 和 `-i` 的帮助引用了其他标志。上表按实际分支列出。`-l`、`-d`、`-f`、`-u` 的含义也与 [`if`](if.md) 不同。
- `-S`、`-J` 可用的 K 实际为 6–15。要求计算真值表的模式最多支持 15 个输入。`-g`、`-x` 或 `-y` 会改为重建 AIG，输出不一定带有 LUT 映射。
- 当没有 LUT 库时，`&if` 会创建六输入库作为后备。若已有库，默认以现有库为准。带时序盒的设计还需要盒库。

## 源码与延伸阅读

### 常规组合映射的调用顺序

1. **命令与输入。** [`&if`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L113) 注册到 [`Abc_CommandAbc9If`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2966-L3264)。[`Gia_ManSetIfParsDefault`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L61-L96) 设置参数初值。解析后进行[输入检查与映射调用](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L3293-L3617)，把当前 GIA 交给 [`Gia_ManPerformMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L3146-L3185)。
2. **导入图。** [`Gia_ManPerformMappingInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L2988-L3059) 准备到达时间与要求时间。[`Gia_ManToIf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L895-L951) 创建 IF 对象，沿 `pSibls` 读取备选结构，用 [`If_ManCreateChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMan.c#L657-L673) 标记代表节点。
3. **安排各轮优化。** 在[映射与重建分支](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L3091-L3125)中，[`If_ManPerformMappingTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCore.c#L87-L97) 建立输入割集与逆拓扑次序，[`If_ManPerformMappingCombTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCore.c#L126-L186) 依次安排初始映射、面积流和精确面积恢复。每一轮由 [`If_ManPerformMappingRoundTimed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L688-L768) 遍历节点。
4. **枚举割。** [`If_ObjPerformMappingAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L163-L306) 在默认路径调用 [`If_CutMergeOrdered`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L290-L349) 与 [`If_CutFilter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L146-L188) 合并叶集并去掉被支配的割。遇到代表节点，[`If_ObjPerformMappingChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L603-L674) 还要合并各等价实现的割并校正反相。
5. **比较代价。** [评估和保存最佳割](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L538-L581)时，[`If_CutDelay`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifTime.c#L91-L178) 计算到达时间。面积成本使用 [`If_CutAreaFlow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L927-L952) 或 [`If_CutAreaDerefed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L1056-L1120)，后者试增引用后再撤回。[`If_CutSort`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L746-L792) 调用 [`If_ManSortCompare`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L502-L665) 按当轮规则保留优先割。
6. **确定覆盖。** 每轮末尾，[`If_ManComputeRequired`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifTime.c#L341-L444) 先用 [`If_ManMarkMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifUtil.c#L400-L449) 从输出回溯所选割并统计引用，再计算时序要求。默认重建由 [`Gia_ManFromIfLogic`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L2472-L2534) 跳过未引用的内部节点，将叶子和根写入 [`vMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L2618-L2673)。`&ps` 通过 [`Gia_ManPrintMappingStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaIf.c#L534-L609) 统计实际映射。

### 专用参数的核对位置

[初始 LUT 库](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L55-L62)与[输入规模上限](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/if.h#L52-L55)决定常规宽度范围。结构与单元选项还可对照[三 LUT 连接限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifDec16.c#L1995-L2001)、`-b/-i` 的[匹配检查](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifDec07.c#L1119-L1137)和 `-j` 的[专用检查函数](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifDecJ.c#L34-L37)。

### 论文和实现的对应关系

- Mishchenko、Cho、Chatterjee 与 Brayton，[Combinational and Sequential Mapping with Priority Cuts](https://people.eecs.berkeley.edu/~alanmi/publications/2007/iccad07_map.pdf#page=4)，ICCAD 2007。第 4 节说明如何在枚举割时限制候选数，并随优化阶段改变排序。实际排序与默认轮数见上面的源码。
- Mishchenko、Chatterjee 与 Brayton，[Improvements to Technology Mapping for LUT-Based FPGAs](https://people.eecs.berkeley.edu/~alanmi/publications/2006/tcad06_map.pdf#page=7)，IEEE TCAD 2007。第 5 节比较面积分摊估计与局部精确面积，图 4、5 则给出选择图的构造实例。
