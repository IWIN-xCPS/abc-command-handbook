# `&dg`

[English](../../en/commands/gia-dg.md)

将多输出逻辑转成决策图结构。默认取当前 GIA，使用 `-f` 时从 IWLS 格式文件学习。

![多输出逻辑 → 按输入取值分支 → 决策图](../figures/gia-dg.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&dg
&ps
```

输出示例

```text
pilot    : i/o =     10/      3  and =      29  lev =    9 (   6.67)  mem = 0.00 MB
```

## 工作原理

对一个变量做决策，相当于分别求它取 0 和 1 时的函数，再按该变量选取结果。示例重构后有 29 个 AND、9 层，比原图更大。

GIA 将与图按对象编号紧凑保存，供多数 `&` 命令使用。普通网络与 GIA 各有自己的当前对象。

## 参数

```text
&dg [-h] [-f file]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-f` | 从 IWLS 格式文件读取 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在 GIA 中用 `&ps` 观察变化。要继续用普通网络命令，先确认是否需要 `&put` 取回结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L163) · [`Abc_CommandAbc9DecGraph`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4578)

处理函数中出现的符号 · [`Abc_CommandAbc9BCore`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4615) · [`Gia_ManDecGraphFromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4622) · [`Gia_ManDecGraph`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4624)

[`&get`](gia-get.md) · [`&ps`](gia-ps.md) · [`&put`](gia-put.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
