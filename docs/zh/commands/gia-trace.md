# `&trace`

[English](../../en/commands/gia-trace.md)

原意是追踪映射后电路的关键路径。它目前不会打印路径或生成路径文件。

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

可以用下面的例子观察它返回的内容。

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&trace
```

## 工作原理

`Gia_ManDelayTraceDump` 的函数体为空。`-F` 接收文件名却不创建文件，`-v` 也没有输出。查看 LUT 层数时可用 `&ps`。

## 参数

```text
&trace [-F file] [-lcvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F file` | 接收输出路径。此版的追踪函数为空，不会创建文件 | stdout |
| `-l` | 选择 LUT 库，与 `-c` 互斥。本版不会输出路径 | 否 |
| `-c` | 选择单元库，与 `-l` 互斥。本版不会输出路径 | 否 |
| `-v` | 切换详细标记。本版没有可输出的追踪摘要 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L132) · [`Abc_CommandAbc9Trace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5972) · [后端与限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/if/ifTrace.c#L34)

处理函数中出现的符号 · [`Gia_ManDelayTraceDump`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5974) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L6012)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
