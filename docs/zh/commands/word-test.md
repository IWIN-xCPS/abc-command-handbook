# `%test`

[English](../../en/commands/word-test.md)

调用实验性的字级存储器分析或模拟入口。先查看本版参数所选分支，再运行特定测试。

![字级存储器 → 选择测试分支 → 分析或模拟](../figures/word-test.svg)

## 何时用

示例准备步骤 · [`%read`](word-read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
%read memory.v
%test
```

## 工作原理

实验路径直接访问字级模型。先确认模型中确实有待分析的存储器对象。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

```text
%test [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L98) · [`Abc_CommandTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2090)

处理函数中出现的符号 · [`Wlc_NtkExploreMem`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2092) · [`Wlc_NtkSimulateTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2093) · [`Wlc_AbcGetNtk`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L2094)

[`help`](help.md) · [`print_stats`](print_stats.md) · [`%read`](word-read.md) · [术语表](../glossary.md)
