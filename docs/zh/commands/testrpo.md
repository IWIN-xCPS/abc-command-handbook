# `testrpo`

[English](../../en/commands/testrpo.md)

对文件中的函数运行 RPO 测试算法。

![函数文件 → 指定变量数 → 在给定阈值下测试 RPO](../figures/testrpo.svg)

## 何时用

变量数与搜索阈值决定本次实验的输入解释和规模。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
testrpo functions.txt
```

## 工作原理

输入函数的变量数决定真值表长度。先用能手算的函数检查文件格式和位序。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

```text
testrpo [-NT <num>] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-T <num>` | 中止前允许的递归次数 | INFINITE |
| `-N <num>` | 支撑变量数（仅适用于二进制文件） | unused |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L129) · [`Abc_CommandTestRPO`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1908)

处理函数中出现的符号 · [`Abc_RpoTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L1909)

[`help`](help.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
