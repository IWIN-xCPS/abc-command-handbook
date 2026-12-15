# `test`

[English](../../en/commands/test.md)

供开发者临时试验内部算法的入口。

## 何时用

想试试相近的操作，可以看 [`help`](help.md)。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

即使给出 `-K` 和 `-C`，处理函数也只把数值存入局部变量。返回 0 不能证明电路已通过任何测试。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 割数上限 | 1 |
| `-K num` | 叶节点数上限 | 4 |
| `-D num` | 候选因子数上限 | 2 |
| `-N num` | 单个节点的输入数上限 | 3 |
| `-M num` | 向量中 1 的个数上限 | 0 |
| `-a` | **不生效**。不会切换算法。 | — |
| `-o` | **不生效**。不会改变处理顺序。 | — |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-w` | **不生效**。不会增加诊断信息。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L78) · [`Abc_CommandTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1045)

处理函数中出现的符号 · [`Gia_Gen2CodeTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1047) · [`Dau_NetworkEnumTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcGen.c#L1048)

[`help`](help.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
