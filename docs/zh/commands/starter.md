# `starter`

[English](../../en/commands/starter.md)

按指定并发度执行文件中列出的命令行。

![命令行文件 → 限制并发任务数 → 并行执行](../figures/starter.svg)

## 何时用

先检查任务文件可信且各任务的输出路径互不冲突。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
starter -P 2 jobs.txt
```

## 工作原理

指定 `-C` 时，任务文件的每行改为电路文件名，所有电路共用同一组 ABC 命令。并发数 `-P` 包含控制进程。

脚本依次解释各条命令。前一步修改的网络、库或配置会成为后续步骤的输入。

## 参数

```text
starter [-P num] [-C cmd] [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 包含控制进程在内的并发作业数 | 3 |
| `-C cmd` | 可选的 ABC 命令行，用于处理文件列出的基准电路 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

执行前检查别名展开、文件路径和覆盖行为。排错时分步执行并记录统计。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L125) · [`CmdCommandStarter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2679)

处理函数中出现的符号 · [`Cmd_RunStarter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2681) · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2728) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2732)

[`alias`](alias.md) · [`source`](source.md) · [`resyn2`](resyn2.md) · [术语表](../glossary.md)
