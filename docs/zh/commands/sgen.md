# `sgen`

[English](../../en/commands/sgen.md)

运行实验性脚本生成器，用较小的命令数和迭代数观察生成内容。

![命令数 → 生成候选脚本 → 按指定次数试验](../figures/sgen.svg)

## 何时用

想先看一小段自动生成的综合流程长什么样时，先把规模调小。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
sgen -N 3 -I 2
```

## 工作原理

命令数决定单个候选流程的长度，迭代数控制重复尝试的次数。两者都会增加工作量。

相对文件名以 ABC 进程的工作目录为起点。脚本中同名路径可能指向不同设计。

## 参数

```text
sgen [-N num] [-I num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 要使用的命令数 | 10 |
| `-I num` | 迭代次数 | 10 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先在空目录中试运行，备份目标文件，检查命令会枚举或改写哪些路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L120) · [`CmdCommandSGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L3109)

处理函数中出现的符号 · [`Cmd_CommandSGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L3111)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [术语表](../glossary.md)
