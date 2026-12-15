# `print_buf`

[English](../../en/commands/print_buf.md)

在有 Liberty 时序信息的已映射网络上查看缓冲树，检查高扇出信号如何分配到各缓冲级。

![高扇出信号 → 追踪各级缓冲器 → 各级负载分布](../figures/print_buf.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`buffer`](buffer.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
read examples/pilot.blif
strash
map
buffer
print_buf
```

## 工作原理

程序只从非缓冲根节点出发，列出下游缓冲器总数超过 3 的树。小型缓冲树可能完全不显示，因此空报告也可能对应有缓冲器的设计。

输入输出、逻辑节点和层数描述不同维度。先确认电路表示，再选择要比较的字段。

## 参数

```text
print_buf [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

`and` 数与映射后的 `nd` 数口径不同。结构统计也无法证明功能等价。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L123) · [`Scl_CommandPrintBuf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1949)

处理函数中出现的符号 · [`Abc_SclCheckNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1978) · [`Abc_SclHasDelayInfo`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1983) · [`Abc_SclPrintBuffers`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L1989)

[`print_stats`](print_stats.md) · [`print_io`](print_io.md) · [`print_level`](print_level.md) · [`read_lib`](read_lib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [`buffer`](buffer.md) · [术语表](../glossary.md)
