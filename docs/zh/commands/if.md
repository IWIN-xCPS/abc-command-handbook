# `if`

[English](../../en/commands/if.md)

将当前网络划分为适合 FPGA 查找表（LUT）的逻辑节点，便于比较不同输入宽度下的节点数与逻辑深度。

![adder8 在不同 LUT 宽度和面积目标下的节点数和层数](../figures/if.svg)

## 何时用

当你想知道“这段逻辑用四输入 LUT 实现需要几层”时，先试 `if -K 4`。它替换当前普通网络。若电路已在 ABC9 的 GIA 中，请用 [`&if`](gia-if.md)。

`abc.rc` 将 `sif` 展开为 `if -s`。使用这个短名会改变映射选项。

## 快速上手

先观察与反相器图（AIG）的层数，再看四输入 LUT 映射结果。

```abc
read examples/pilot.blif
strash
print_stats
if -K 4
print_stats
```

本示例的 AIG 有 20 个二输入与节点（`and`）、7 层。映射后得到 7 个逻辑节点（`nd`）、3 层。`lev` 随表示变化，映射后统计的是逻辑节点层数。

重新读入相同输入，只改变 LUT 宽度。

```abc
read examples/pilot.blif
strash
if -K 6
print_stats
```

这次得到 5 个逻辑节点、2 层。更宽的 LUT 在这张图中容纳了更多逻辑。要单独研究面积优先策略，请固定 K，再追加 `-a` 做对照。

### 对照实验

每格为 **映射节点数 / 层数**。先固定四输入 LUT 比较目标，再改变宽度。

| 电路 | `if -K 3` | `if -K 4` | `if -K 4 -a` | `if -K 6` |
| --- | --- | --- | --- | --- |
| `pilot` | 8 / 4 | 7 / 3 | 7 / 3 | 5 / 2 |
| `shared` | 4 / 2 | 3 / 1 | 3 / 1 | 3 / 1 |
| `adder8` | 16 / 8 | 18 / 6 | 16 / 8 | 12 / 4 |
| `mux16` | 15 / 4 | 13 / 4 | 13 / 4 | 5 / 2 |
| `i10` | 1252 / 24 | 862 / 17 | 842 / 26 | 612 / 11 |

若 `adder8` 的上限是 6 层，四输入默认解刚好达标。加 `-a` 省了 2 个节点，却回到 8 层。`mux16` 从三输入改为四输入可省 2 个节点，仍为 4 层。先按器件支持的宽度筛选，再在满足深度的结果中比较节点数。

从手册根目录启动已加载 `abc.rc` 的 ABC，运行 `read examples/lab/adder8.blif; strash; if -K 4; print_stats; cec examples/lab/adder8.blif`。每次对照另开会话。只将 `if -K 4` 换成表头的另一条命令。末尾的 `cec` 对照原始输入检查等价性。

`pilot` 在 `examples/`，其余三个 BLIF 在 `examples/lab/`。`i10` 是外部对照，手册不附该文件。参见[输入与复现方法](../experiments.md)。

## 工作原理

假设某个节点的输出可由四个边界信号决定，那么这四个信号形成一个可用的“割”，中间的逻辑可以装进一张四输入 LUT。即使中间包含许多与门，LUT 仍只需要一层。

IF 映射器从输入向输出组合候选割，每个节点只保留一组优先割。默认先比较几种初始映射，再根据预计的逻辑共享程度回收面积，最后按当前解逐个核算替换代价。先运行 [`dch`](dch.md) 可以提供更多等价结构供它选择。

### 手算示例中最长的一条链

单独看 `match`，它把八个输入相与。若只用四输入 LUT，第一张读四个输入，第二张读第一张的结果和三个新输入，第三张再读最后一个输入。原来的链需要三张表、三层。若改成先并行计算两组四输入与，再合并，仍要三张表，却只有两层。

这里可以算出下界。第一张表最多接 K 个原始输入，随后每多一张表至少要留一个输入用于连接，所以 n 个输入的单输出与至少要 ⌈(n−1)/(K−1)⌉ 张表。n 为 8 时，K 为 4 至少三张，K 为 6 至少两张。这个估算只针对单独的 `match`，其余输出可能共享逻辑，不能把下界直接相加。

### 哪些割会进入下一轮

IF 把两个扇入节点的候选割合并，重复信号只算一次。超过 K 个叶子的割无法由一张表直接实现。其余候选还要经过包含关系筛选、排序，并受 `-C` 限制。例如 `{a,b}` 和 `{b,c}` 合起来只有三个信号。若映射结果差，先固定 K，再增加 `-C` 对照，避免把器件容量和搜索范围混在一起。

单位延迟下，候选割的输出时间是最晚到达的叶子时间加 1。若叶子时间为 0、1、2，输出就是 3。给根节点规定时间 4，该 LUT 的每个输入最晚可在时间 3 到达，这就留下了替换空间。

### 共享逻辑怎样计价

面积流先估算。如果根 LUT 面积为 1，上游只有一张额外 LUT 且预计供两个地方使用，本次估价约为 1 + 1/2 = 1.5。精确面积轮再按当前覆盖核算，试着撤销旧割和加入新割，只有失去最后一个引用的部分才能真正删除。这里的“精确”只涉及当前替换，整个映射依然是启发式搜索。

### 为什么最后的节点数还会变化

从输出沿选定的割向前追溯，ABC 只为覆盖需要的函数重建逻辑节点。普通 `if` 还会分离组合输出的驱动，需要时复制驱动节点，或在 `-o` 下使用缓冲器。因此应看最终 [`print_stats`](print_stats.md)。[`&if`](gia-if.md) 则把映射保存在 GIA 中，用 [`&ps`](gia-ps.md) 看 `Mapping` 一行。两者比较时也要统一前处理，直接在未哈希网络上调用 `if` 会先自动平衡。

## 参数

`if [-K n] [-C n] [-D d] [-a] [-v] …`。`n` 是整数，`d` 是浮点数。除 `-h` 外，不带值的选项每出现一次就翻转当前设置。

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
| `-h` | — | 打印用法。 |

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
| `-W d` | 0 | 解析非负连线延迟值。普通 `if` 路径未见将它计入延迟的代码。 |
| `-N n` | 0 | 设置不可分解节点的最大规模，`n ≥ 2`。仅见参数解析，未见后端使用。 |
| `-l` | 关 | 关注锁存器路径的延迟，其他路径侧重面积。 |
| `-o` | 关 | 用缓冲器或反相器隔离组合输出驱动，默认可复制门。 |
| `-f` | 关 | 写出二进制数据。K ≤ 6 时为割信息，更大的 K 需要启用真值表。 |

### 结构与专用模式

| 选项 | 初始值 | 含义 |
| --- | --- | --- |
| `-S str` | 未设 | 指定两到三个 LUT 的结构，如 `44` 或 `555`。 |
| `-J str` | 未设 | 启用新版结构检查。解析器接受两或三字符，按帮助建议使用两位，例如 `44`。 |
| `-T n` | 0 | 三 LUT 分解中，第二个叶 LUT 使用第一个叶 LUT 输出的规则。0 允许，1 禁止，2 要求。 |
| `-s` | 关 | 与 `-S` 配合，按延迟评价 LUT 结构。 |
| `-z` | 关 | 从结构映射结果中生成各个 LUT。 |
| `-Z n` | 未设 | 在时延驱动的分解中采用 n 输入 LUT。取 3–6，且 `n < K`、`4 ≤ K ≤ 11`。 |
| `-U n` | 未设 | 同 `-Z` 的尺寸限制，使用 `acd2_decompose`，`-Z` 使用 `acd_decompose`。 |
| `-g` | 关 | 用积之和（SOP）平衡优化延迟。 |
| `-x` | 关 | 用不交支撑分解（DSD）平衡优化延迟。与 `-S`、`-J` 冲突。 |
| `-n` | 关 | 为割函数计算 DSD。 |
| `-k` | 关 | 使用预先建立的 DSD 管理器做匹配。 |
| `-c` | 关 | 采用带输入置换的真值表计算路径。 |
| `-d` | 关 | 对 K ≤ 8 的常规映射结果用双分解重综合局部逻辑。 |
| `-b` | 关 | 用 BAT 真值表查找检查候选函数，限 K 为 4–6。 |
| `-y` | 关 | 使用已加载的记录库。先用 `rec_start3` 启动，库输入数必须等于 K。 |
| `-u` | 关 | 使用 SAT 合成库，先用 `bms_start` 启动，库输入数至少为 K。 |
| `-i` | 关 | 检查余因子变量，需要奇数 K。 |

## 易错点

- 没有指定 `-K` 时，`if` 读取当前 LUT 库。缺少库就会报错。输入若尚未结构哈希，命令会先尝试 [`strash`](strash.md) 和 [`balance`](balance.md)。
- `-D` 是目标，达不到时映射仍可能继续。LUT 层数也无法直接换算成布局布线后的纳秒数。
- `-S`、`-J` 结构模式最终有效的 K 为 6–15。需要真值表的选项上限是 15。`-g`、`-x` 和 `-y` 会把结果重新转为 AIG。
- 本版本的用法摘要列有 `-M`，但 `if` 解析器不接受它。`-K` 的入口检查允许 2。`ifif` 另有入口，不能当作 `if` 的别名。

## 源码与延伸阅读

- [注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L105-L113) · `abcMapLut.c`
- [参数解析](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L1728-L2020) · `abcMapLut.c`
- [参数约束与输入转换](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L2021-L2310) · `abcMapLut.c`
- [映射及结果重建](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcIf.c#L107-L195) · `abcIf.c`
- [默认参数](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCore.c#L45-L66) · `ifCore.c`
- [初始 LUT 库](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCom.c#L55-L62) · `ifCom.c`
- [输入规模上限](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/if.h#L52-L55) · `if.h`
- [延迟优化和面积恢复](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCore.c#L126-L186) · `ifCore.c`
- [延迟放宽与目标约束](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifTime.c#L381-L399) · `ifTime.c`
- [三 LUT 连接限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifDec16.c#L1995-L2001) · `ifDec16.c`
- [二进制文件内容](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMan.c#L350-L392) · `ifMan.c`
- [`If_ObjPerformMappingAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L163-L306) 合并扇入割并筛选。
- [`If_ObjPerformMappingChoice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifMap.c#L603-L674) 引入等价实现的候选割。
- [`If_CutAreaFlow`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L927-L952) 按预计引用数分摊代价。
- [`If_CutAreaDerefed`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifCut.c#L1056-L1120) 计算当前覆盖下的局部面积。
- [`Abc_NtkFromIf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcIf.c#L316-L369) 重建网络并分离输出驱动。

[Combinational and Sequential Mapping with Priority Cuts](https://people.eecs.berkeley.edu/~alanmi/publications/2007/iccad07_map.pdf#page=4) 讨论了保留少量优先割的依据。[Improvements to Technology Mapping for LUT-Based FPGAs](https://people.eecs.berkeley.edu/~alanmi/publications/2006/tcad06_map.pdf#page=7) 解释了面积流与局部精确面积的分工。
