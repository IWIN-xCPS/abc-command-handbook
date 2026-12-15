# `testssw`

[English](../../en/commands/testssw.md)

从文件启动时序归纳扫描测试，便于对固定输入比较不同归纳深度。

![从文件读入设计 → 设置前缀 -N 和深度 -F → 测试时序归约](../figures/testssw.svg)

## 何时用

在同一个时序电路上改变归纳深度，观察能验证哪些等价关系。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
testssw -F 2 design.aig
```

## 工作原理

`-F 2` 指归纳深度，启动前缀长度另由 `-N` 控制。测试入口把文件名传给归纳程序，当前网络不会被返回结果替换。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

```text
testssw [-PQNFL num] [-lrfetvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 分区大小上限，0 表示不分区 | 0 |
| `-Q num` | 分区重叠量，0 表示不重叠 | 0 |
| `-N num` | 作为前缀的时间帧数 | 0 |
| `-F num` | 归纳帧数，1 表示简单归纳 | 1 |
| `-I num` | 源码 · 设置最大蕴含数，须为正数 | — |
| `-L num` | 考虑的逻辑层数上限，0 表示全部层 | 0 |
| `-i` | 源码 · 切换使用蕴含关系 | — |
| `-r` | 切换 AIG 改写 | 否 |
| `-f` | 切换 FRAIG 化简（组合 SAT 扫描） | 否 |
| `-l` | 切换是否只计算寄存器对应关系 | 否 |
| `-e` | 切换是否将蕴含关系写成断言 | 否 |
| `-t` | 切换是否使用独热约束 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L118) · [`Abc_CommandTestSeqSweep`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2213)

处理函数中出现的符号 · [`Fra_FraigInductionTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2219)

[`help`](help.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
