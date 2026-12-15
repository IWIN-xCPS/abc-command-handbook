# `&ps`

[English](../../en/commands/gia-ps.md)

显示当前 GIA 的节点数、深度以及已有的映射信息。

![为什么 &if -K 4 之后会有两个深度？ 在 pilot 上，&ps 先报告与节点构成的图。Mapping 行按覆盖这张图的 LUT 计数。一个 LUT 可以跨越多层与节点。](../figures/gia-ps.svg)

## 何时用

在 [`&get`](gia-get.md) 后或两个 `&` 优化步骤之间执行。普通 [`print_stats`](print_stats.md) 读取的是另一个工作区。

## 快速上手

```abc
read examples/pilot.blif
strash
&get -n
&ps -x
```

`-x` 方便保存纯文本日志。当前图有 20 个与节点。`lev = 7 (5.33)` 给出最大和平均输出深度。

```abc
read examples/pilot.blif
strash
&get -n
&if -K 4
&ps -l -x
```

映射后首行仍描述底层图，有 22 个与节点、7 层。`Mapping (K=4)` 才显示 7 张查找表（LUT）、24 条边、3 层。

## 工作原理

GIA 同时保存逻辑结构和覆盖它的映射信息。底层统计按图中节点计数，映射统计按实现同一逻辑的 LUT 或单元计数。用 `-l` 可以核对连接数。上例有 4 张三输入和 3 张四输入 LUT，共计 4×3 + 3×4 = 24 个输入连接，平均每张 24÷7 ≈ 3.43。

## 参数

`&ps [-tpcnlmasozxbh] [-D file]`

### 常用参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-x` | 关 | 关闭彩色输出。 |
| `-l` | 关 | 列出已映射 LUT 的输入数分布。 |
| `-o` | 关 | 显示 LUT 映射的输出统计。 |
| `-m` | 关 | 显示多路器和异或统计。 |
| `-z` | 关 | 跳过常规映射摘要。 |
| `-D` | 无 | 写统计文件，内容依赖映射类型。 |
| `-h` | — | 显示帮助。 |

### 进阶参数

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-b` | 关 | 查看已保存的最佳 GIA，需要相应快照。 |
| `-n` | 关 | 按输入取反、排列和输出取反等价类（NPN）统计 LUT 函数。 |
| `-a` | 关 | 按等价检查的比较电路（miter）打印并提前返回。 |
| `-p` | 关 | 估计开关活动。 |
| `-c` | 关 | 显示遍历时的前沿割大小。 |
| `-s` | 关 | 打印余量分布。 |
| `-t` | 关 | 打印有界模型检查相关的分层统计（tents）。 |

## 易错点

- `-z` 只跳过常规映射摘要。显式的 `-l`、`-n`、`-o` 会单独判断 LUT 映射是否存在。
- `-D` 可能覆盖目标文件。请选可写路径。普通 AIG 的文件里 `input`、`output` 计数组合端口，包含寄存器边界。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L125) · [`Abc_CommandAbc9Ps`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L2424-L2524)
- [`Gia_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMan.c#L498-L615) 分别统计图和映射。
- [`Gia_ManPrintLutStats / Gia_ManPrintOutputLutStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMan.c#L617-L670) 处理可选的分类与分布。
- [`Gia_ManLogAigStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/aig/gia/giaMan.c#L473-L485) 普通图的文件字段。
