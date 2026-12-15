# `autotuner`

[English](../../en/commands/autotuner.md)

根据配置与设计文件清单试验多组优化方案。

![设计与参数组合 → 分配并行试验 → 比较各组配置](../figures/autotuner.svg)

## 何时用

先检查配置里将执行的命令和计算预算。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
autotuner -N 5 -C tuning.txt -F designs.txt
```

## 工作原理

并发数包含控制进程。例如 `-N 5` 给工作任务留下最多四个并发位置。

脚本依次解释各条命令。前一步修改的网络、库或配置会成为后续步骤的输入。

## 参数

```text
autotuner [-N num] [-C file] [-F file] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 包含控制进程在内的并发作业数 | 3 |
| `-C cmd` | 自动调优的设置文件 | — |
| `-F cmd` | 自动调优所用的 AIGER 文件清单 | — |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L126) · [`CmdCommandAutoTuner`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2764)

处理函数中出现的符号 · [`Cmd_RunAutoTuner`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2766) · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2828) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2832)

[`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [术语表](../glossary.md)
