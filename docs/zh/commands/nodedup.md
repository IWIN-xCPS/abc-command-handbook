# `nodedup`

[English](../../en/commands/nodedup.md)

复制高扇出内部节点来分摊负载，观察扇出降低与逻辑数量增加之间的取舍。

![高扇出节点 → 复制节点逻辑 → 各副本分摊负载](../figures/nodedup.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
nodedup -N 2
print_stats
```

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  nd =    16  edge =     33  cube =    21  lev = 7
```

## 工作原理

`-N 2` 后网络节点数从 14 增至 16，边数从 29 增至 33，逻辑层数仍为 7。

普通逻辑网络的节点可以有多个扇入，并以局部布尔函数描述。换成 SOP 后，每个乘积项对应一个立方体。

## 参数

```text
nodedup [-Nvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 开始复制节点的扇出数阈值 | 30 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先检查节点函数表示。转成 SOP 时，少量输入也可能展开成大量乘积项。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L144) · [`Abc_CommandNodeDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2806)

处理函数中出现的符号 · [`Abc_NtkNodeDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L2808)

[`sop`](sop.md) · [`strash`](strash.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
