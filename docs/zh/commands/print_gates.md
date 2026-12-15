# `print_gates`

[English](../../en/commands/print_gates.md)

统计网络中的门类型及使用数量。映射后可据此检查哪些库单元占比高。

![pilot 的 14 个逻辑节点 → 按逻辑功能分组 → 与节点占比 · 这个例子尚未执行映射。9 个与、2 个或及 3 个其他函数恰好覆盖全部逻辑节点。](../figures/print_gates.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

别名与简写 · `pg`

## 快速上手

```abc
read examples/pilot.blif
print_gates
```

输出示例

```text
Const        =        0      0.00 %
Buffer       =        0      0.00 %
Inverter     =        0      0.00 %
…
Other        =        3     21.43 %
TOTAL        =       14    100.00 %
```

## 工作原理

在同一库下比较映射前后的门型分布。出现次数多的小门未必占据最大面积。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_gates [-luvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 映射后使用库中门的名称 | 是 |
| `-u` | 打印前更新统计 | 否 |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L114) · [`Abc_CommandPrintGates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1312)

处理函数中出现的符号 · [`Abc_NtkPrintGates`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1320) · [`Abc_NtkPrintGates2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1321)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read`](read.md) · [术语表](../glossary.md)
