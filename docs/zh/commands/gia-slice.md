# `&slice`

[English](../../en/commands/gia-slice.md)

按支持集规模截取图靠近输入的一部分，隔离仅依赖少量原始输入的逻辑。

![靠近输入的逻辑 → 限制支撑集大小 → 截取小支撑集区域](../figures/gia-slice.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&slice -S 4
&ps
```

输出示例

```text
pilot    : i/o =     10/      4  and =      13  lev =    4 (   3.25)  mem = 0.00 MB
```

## 工作原理

截取后边界会成为新的输出。本例从 3 个输出变为 4 个，不能按原接口直接判等。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&slice [-S num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S num` | 切片保留的最大支持集规模 | 6 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L166) · [`Abc_CommandAbc9Slice`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4695)

处理函数中出现的符号 · [`Gia_ManDupSliced`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L4729)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
