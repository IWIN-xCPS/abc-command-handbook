# `dress`

[English](../../en/commands/dress.md)

把参考文件中能对应上的内部节点名转移到当前逻辑网络，方便追踪优化后的信号。

![参考网络中的名称 → 按功能匹配信号 → 为匹配节点恢复名称](../figures/dress.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
dress examples/pilot.blif
print_stats
```

输出示例

```text
Total number of equiv classes                =      15.
Participating nodes from both networks       =      28.
Participating nodes from the first network   =      14. (  93.33 % of nodes)
…
Total runtime =     0.04 sec
pilot                         : i/o =   10/    3  lat =    0  nd =    14  edge =     29  aig  =    20  lev = 7
```

## 工作原理

`any polarity` 统计包括反相对应在内的配对，`same polarity` 只统计同极性配对。本例两行都是 14，说明这些配对都无需反相。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
dress [-C num] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-v` | 打印详细信息 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L106) · [`Abc_CommandFraigDress`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L820)

处理函数中出现的符号 · [`Abc_NtkDress`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L822) · [`Abc_NtkDress2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L823) · [`Abc_NtkSpec`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L869) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L878)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
