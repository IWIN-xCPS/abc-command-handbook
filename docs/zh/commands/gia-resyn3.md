# `&resyn3`

[English](../../en/commands/gia-resyn3.md)

在 GIA 上交替执行平衡、重写与重构，用层次信息约束局部替换。

![逻辑层级信息 → 平衡并重写 → 在深度限制内重构](../figures/gia-resyn3.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&resyn3
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      19  lev =    4 (   3.67)  mem = 0.00 MB
```

## 工作原理

详细日志中 `RewriteZ` 和 `RefactorZ` 允许当轮不减少节点。替换后的结构可能让下一轮平衡更容易缩短路径。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&resyn3 [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L124) · [`Abc_CommandAbc9Resyn3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2196)

处理函数中出现的符号 · [`Gia_ManResyn3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2198)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
