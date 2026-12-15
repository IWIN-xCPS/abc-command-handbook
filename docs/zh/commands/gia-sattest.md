# `&sattest`

[English](../../en/commands/gia-sattest.md)

测试按需加载 CNF 的过程。这个入口用于观察约束加载行为。

![待加载的约束 → 按需加载子句 → 观察求解器收到的约束](../figures/gia-sattest.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&sattest
```

输出示例

```text
Callbacks = 2.  Loadings = 2.
```

## 工作原理

查询涉及新的逻辑时才需要加载相应约束。本例显示 `Callbacks = 2` 和 `Loadings = 2`，分别统计回调与加载次数，不能据此推断 CNF 子句总数。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

```text
&sattest [-cvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换动态加载 CNF | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L90) · [`Abc_CommandAbc9SatTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1853)

处理函数中出现的符号 · [`Bmc_LoadTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1855)

[`help`](help.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
