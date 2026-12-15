# `pa_place`

[English](../../en/commands/pa_place.md)

为结构哈希 AIG 或单元网络建立初始布局，供布局感知的重写、重构和重代入使用。

![AIG 或单元网络 → 安排节点位置 → 供 pa_rw 使用的布局](../figures/pa_place.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
pa_place -v
pa_stats
```

输出示例

```text
pa_place: nodes = 20  HPWL = 46.248  overflow = 0.0990
pa_stats: nodes = 20  HPWL = 46.248  overflow = 0.0990
```

## 工作原理

本例的 20 个节点给出初始 HPWL 46.248、溢出 0.0990。分别测试重写与重构时，每次都从同一原图重新布局，便于比较两种操作。

物理估算需要把逻辑对象与位置、连线或负载对应起来。节点重排可能改变这套对应关系。

## 参数

```text
pa_place [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对坐标单位和网表版本。外部工具生成的文件应与本次设计配套。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L384) · [`Pa_CommandPlace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L97)

处理函数中出现的符号 · [`Pa_ManClearPlacement`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L124) · [`Pa_ManPlace`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L126) · [`Pa_PrintMetrics`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/opt/pa/paCommands.c#L128)

[`map`](map.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
