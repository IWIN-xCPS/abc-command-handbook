# `eco`

[English](../../en/commands/eco.md)

尝试生成局部补丁，让已有电路满足修改后的规格。

## 何时用

想试试相近的操作，可以看 [`&str_eco`](gia-str_eco.md)。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

三个文件名均由入口收集，但调用的函数没有读取它们。即便返回成功，也不能据此确认文件存在或修补有效。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L113) · [`Abc_CommandEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1574)

处理函数中出现的符号 · [`Abc_NtkEco`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1576)

[`help`](help.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
