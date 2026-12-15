# `&reshape`

[English](../../en/commands/gia-reshape.md)

尝试通过重代入重新组织逻辑，复用已有信号。

## 何时用

想试试相近的操作，可以看 [`resub`](resub.md)。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

切换 `-a` 只会换到另一个空实现。图更新函数收到空结果时报告 `Transformation has failed` 并保留当前图，可继续尝试 `&resub`。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换算法 | 否 |
| `-s` | 切换简化方法 | 否 |
| `-v` | 切换详细信息输出 | 否 |
| `-w` | 切换附加信息输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L132) · [`Abc_CommandAbc9Reshape`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2707)

处理函数中出现的符号 · [`Gia_ManReshape1`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2709) · [`Gia_ManReshape2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2710) · [`Abc_CommandAbc9Resub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L2741)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [术语表](../glossary.md)
