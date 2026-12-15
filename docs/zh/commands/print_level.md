# `print_level`

[English](../../en/commands/print_level.md)

按逻辑深度统计组合输出，定位最深的输出，或查询单个节点的逻辑锥。

![输出深度 7、5、4 → 统计深度不超过 5 的输出 → 3 个输出中有 2 个 · 对 pilot 电路执行 strash 后，66.7% 是累计占比。第 4 层和第 5 层各有一个输出。](../figures/print_level.svg)

## 何时用

当 [`print_stats`](print_stats.md) 只给出最大深度，想知道有多少输出接近它时使用。要对应回电路端口，配合 [`print_io`](print_io.md) 查看索引。

加载 `abc.rc` 后，`pl` 是 `print_level` 的短名。

## 快速上手

```abc
read examples/pilot.blif
strash
print_level
```

第 4、5、7 层各有一个输出。百分比是累计值，第 5 层的 66.7% 表示三个输出中已有两个在五层以内。

```abc
read examples/pilot.blif
strash
print_level -o
```

`0=7 1=5 2=4` 中左侧是组合输出编号，右侧是深度。第 0 个输出 `match` 最深，适合作为 [`balance`](balance.md) 前后的对照。

## 工作原理

在与反图（AIG）里，输入为第 0 层，与节点的层数等于两个扇入层数中较大者加 1。反相边不增加层数。示例的八输入与串联用了七层，形成直方图最右边的一项。组合输出包括主输出及寄存器输入。对已绑定标准单元的网络，默认统计改为按库延迟划分 12 个区间。

## 参数

`print_level [-npovh] [node]`

| 参数 | 初始值 | 作用 |
| --- | --- | --- |
| `-n` | 关 | 逐层列出节点。 |
| `-o` | 关 | 按组合输出索引打印层数，优先于 `-n`。 |
| `-p` | 开 | 切换分布统计，指定一次关闭，并要求输入为结构哈希 AIG。 |
| `-v` | 关 | 关闭分布后逐输出显示名称和逻辑锥信息，通常配合 `-p`。 |
| `-h` | — | 显示帮助。 |

## 易错点

- 名称参数可省略。提供名称时优先打印该节点的信息，可能包含最大无扇出锥（MFFC）及完整扇入锥规模。
- `-p` 单独使用会关闭默认分布且未开启详细输出，可能看不到结果。要看输出编号和层数，直接用 `-o`。

## 源码与延伸阅读

- [命令注册](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L102) · [`Abc_CommandPrintLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L703-L785)
- [`Abc_NtkPrintLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L1254-L1368) 选择逐项、分层或延迟分布。
- [`Abc_NodePrintLevel`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abcPrint.c#L1381-L1411) 检查驱动节点与逻辑锥。
