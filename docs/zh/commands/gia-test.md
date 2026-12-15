# `&test`

[English](../../en/commands/gia-test.md)

调用 GIA 实验入口。提供一份 AIGER 文件时，代码读取那份图并更新当前图的组合输出相位。

![第二份 AIGER 电路 → 读取参考图 → 更新 GIA 输出相位](../figures/gia-test.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
strash
&get
&test alternate.aig
```

## 工作原理

更新的是组合输出的相位信息。提供参考文件前先核对两张图的输出数量和次序。本版在调用更新函数前未检查参考图读取是否成功。请先在独立进程中用 `&read` 验证文件可用。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

```text
&test [-FW num] [-svh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-W num` | 机器字数 | 1000 |
| `-P num` | 源码 · 读取进程数，未见后续使用 | — |
| `-F num` | 时间帧数 | 5 |
| `-s` | **不生效**。不改变测试行为。 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L92) · [`Abc_CommandAbc9Test`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2394)

处理函数中出现的符号 · [`Gia_ManPrintArray`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2396) · [`Gia_ManPerformNewResub`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2397) · [`Gia_RsbEnumerateWindows`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2398) · [`Gia_ManSumTotalOfSupportSizes`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2399) · [`Abc_Tt6MinTest2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L2400)

[`help`](help.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
