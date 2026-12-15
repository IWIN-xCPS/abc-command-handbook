# `&pack`

[English](../../en/commands/gia-pack.md)

在已有 LUT 覆盖上按块容量分组，分别给直连和经布线的连接计时。仅处理最多六输入的 LUT。

![至多六输入的 LUT → 按块容量分组 → 区分直连与布线延迟](../figures/gia-pack.svg)

## 何时用

本例先把电路映射到查找表（LUT），再使用映射结果。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&if`](gia-if.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&if -K 4
&pack -N 2 -v
```

输出示例

```text
Global delay = 22.
```

## 工作原理

默认直连代价为 2，经布线代价为 10。示例的 `Global delay = 22` 对应 10 + 2 + 10，单位由这个简化模型定义。

一个 K 输入 LUT 能实现至多依赖 K 个叶节点的函数。映射时选择一组局部函数，覆盖输出所需的逻辑。

## 参数

```text
&pack [-NRD num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 每个块中的 LUT 数量 | 2 |
| `-R num` | LUT 经可编程布线的延迟 | 10 |
| `-D num` | LUT 专用直连的延迟 | 2 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

固定 K 和输入网络，再对比 LUT 数与层数。多用几张表有时能缩短关键路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L126) · [`Abc_CommandAbc9Pack`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5341)

处理函数中出现的符号 · [`Gia_ManLutPacking`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5343) · [`Gia_ManHasMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5406) · [`Gia_ManLutSizeMax`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcMapLut.c#L5411)

[`if`](if.md) · [`&if`](gia-if.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
