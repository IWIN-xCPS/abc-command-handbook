# `print_delay`

[English](../../en/commands/print_delay.md)

沿标准单元映射网络追踪一条关键路径。可按输出名和输入名缩小范围，需先加载库并完成映射。示例库没有完整时序约束，负十亿的裕量是占位值。

![从输入 b 出发 → 读取累计到达时间 → 到达输出 match · pilot 中一个 AND2 贡献 1.0，三级 AND3 各贡献 1.3，最终到达时间为 1.0 + 3 × 1.3 = 4.9。](../figures/print_delay.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
print_delay
```

输出示例

```text
Critical path from PI "b" to PO "match":
Level   0 : Primary input "b".   Arrival time =   0.0.
Level   1 :        n14/A    (AND2)   Arrival =   1.0.   I/O times: (0.0, 0.0 -> 1.0)
…
Level   4 :        n17/A    (AND3)   Arrival =   4.9.   I/O times: (3.6, 0.0, 0.0 -> 4.9)
Level   5 : Primary output "match".   Required time = -1000000000.0.  Path slack = -1000000000.0.
```

## 工作原理

本例关键路径起于输入 `b`，止于输出 `match`。沿路径检查哪一级贡献了较多延时。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
print_delay [-h] <CO_name> <CI_name>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L121) · [`Abc_CommandPrintDelay`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1859)

处理函数中出现的符号 · [`Nm_ManFindIdByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1894) · [`Abc_NtkObj`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1898) · [`Abc_NtkDelayTrace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcPrint.c#L1919)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
