# `debug`

[English](../../en/commands/debug.md)

将自动调试流程接到内置重定时检查函数，适合缩小触发重定时问题的逻辑网络。

![逻辑网络 → 缩小后重试重定时 → 缩小故障复现用例](../figures/debug.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/flows/safe.blif
debug
```

## 工作原理

入口要求逻辑网络，并将 `Abc_NtkRetimeDebug` 作为判错函数。命令行没有用于选择任意检查脚本的参数。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

```text
debug [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L112) · [`Abc_CommandDebug`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1523)

处理函数中出现的符号 · [`Abc_NtkAutoDebug`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1527) · [`Abc_NtkRetimeDebug`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L1528)

[`help`](help.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [术语表](../glossary.md)
