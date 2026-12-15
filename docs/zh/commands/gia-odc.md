# `&odc`

[English](../../en/commands/gia-odc.md)

将节点分别固定为 0 和 1，比较受影响输出后对差异取反。此版本输出 1 表示变化不可观察，与帮助所写的极性相反。

![分别强制节点为 0 和 1 → 对输出差值取或非 → 1 表示变化不可见 · 每个 d 是一个输出的异或差值。所有差值都为零时 ODC 才为 1。直接连接输出的节点其 ODC 恒为 0。](../figures/gia-odc.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&odc -N 3
&print_truth
```

输出示例

```text
Output        0 : 0x0
```

## 工作原理

示例的节点 3 直接驱动输出，翻转它总能被观察到。于是没有任何输入组合属于无关项，`&print_truth` 显示 `0x0`。本版帮助把 `-v` 的默认值打印成不稳定的整数。处理函数将详细输出初始化为关闭。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&odc [-N num] [-vh]
```

`-v` 的默认值取自处理函数，帮助打印的整数不可靠。

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 节点编号 | undefined |
| `-v` | 切换详细信息输出 | 关（源码初值） |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L170) · [`Abc_CommandAbc9Odc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5173)

处理函数中出现的符号 · [`Gia_ManDupOdc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5175) · [`Gia_ObjIsAnd`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5208) · [`Gia_ManObj`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5208)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
