# `testscorr`

[English](../../en/commands/testscorr.md)

在文件给出的时序电路上运行等价类计算，把结果写到另一文件，供离线分析。

![时序设计文件 → 计算等价信号 → 将等价类存入文件](../figures/testscorr.svg)

## 何时用

需要把时序等价类保存下来，交给另一个步骤分析时使用。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
testscorr design.aig equivalents.txt
```

## 工作原理

处理函数同时更新当前网络。`-f` 与 `-s` 选择不同的候选信号范围，二者同时给出时会在读取电路前被拒绝。

开发和诊断入口常依赖特定内部对象。先用小设计隔离要观察的阶段，再对照处理函数中的分支。

## 参数

```text
testscorr [-CS num] [-nfsvh] <file_in> <file_out>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 100 |
| `-S num` | 细化迭代上限，-1 表示无限制，0 表示在有界模型检查后停止 | -1 |
| `-n` | 在 scorr 和 &scorr 之间切换 | scorr |
| `-f` | 切换只报告触发器间的等价关系 | 否 |
| `-s` | 切换仅报告触发器之间及触发器与节点之间的等价关系 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L119) · [`Abc_CommandTestScorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2377)

处理函数中出现的符号 · [`Abc_NtkTestScorr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSeq.c#L2379)

[`help`](help.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
