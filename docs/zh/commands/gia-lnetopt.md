# `&lnetopt`

[English](../../en/commands/gia-lnetopt.md)

按输入支持大小、输出组和样本阈值优化 LNet 电路，成功时替换当前 GIA。

![支撑集与输出组 → 应用样本阈值 → 成功时更新 GIA](../figures/gia-lnetopt.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
&get
&lnetopt -I 10 -O 1 inputs.bin
```

## 工作原理

`-I` 要容得下同一组所有输出用到的输入并集。若两个输出的输入集分别为 （a，b）和（b，c），合并处理至少需要三个输入。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&lnetopt [-IORX num] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-I num` | 输入支持集大小 | 6 |
| `-O num` | 输出分组大小 | 2 |
| `-R num` | 从此阈值起将样本视为关心项 | 0 |
| `-X num` | 优化轮数 | 20 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L140) · [`Abc_CommandAbc9LNetOpt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3177)

处理函数中出现的符号 · [`Gia_ManPerformLNetOpt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3179) · [`Gia_ManPerformLNetOptNew`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3180) · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcRewrite.c#L3247)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
