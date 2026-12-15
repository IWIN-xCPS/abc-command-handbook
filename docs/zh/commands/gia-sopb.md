# `&sopb`

[English](../../en/commands/gia-sopb.md)

通过乘积项分解和平衡来调整逻辑路径，适合检查局部两级表达式的深度。

![积之和 → 分解并平衡乘积项 → 检查局部深度](../figures/gia-sopb.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&sopb
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      20  lev =    4 (   4.00)  mem = 0.00 MB
```

## 工作原理

平衡乘积项中的与树及项间的或树可以缩短路径。本例得到 20 个与节点、4 层。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&sopb [-LWCR num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-L num` | 优化层级高于此值的路径 | 0 |
| `-W num` | 优化落入指定窗口的路径 | 0 |
| `-C num` | 每个节点的割数 | 8 |
| `-R num` | 延迟放宽比例（num ≥ 0） | 0 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L161) · [`Abc_CommandAbc9Sopb`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4353)

处理函数中出现的符号 · [`Gia_ManPerformSopBalanceWin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4425) · [`Gia_ManPerformSopBalance`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4427)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
