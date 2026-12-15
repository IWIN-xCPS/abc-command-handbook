# `scrgen`

[English](../../en/commands/scrgen.md)

为一批输入生成 ABC 脚本。

![设计文件目录 → 逐个输入生成命令 → ABC 批处理脚本](../figures/scrgen.svg)

## 何时用

生成后先检查读写路径和命令顺序，再用 source 执行。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
scrgen -F batch.s -R copies -C ps
```

## 工作原理

对照输入目录逐行检查生成的脚本，尤其是路径中空格以及输出名的拼接。

相对文件名以 ABC 进程的工作目录为起点。脚本中同名路径可能指向不同设计。

## 参数

```text
scrgen -F <str> -R <str> -C <str> -W <str> -ch
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F str` | 脚本文件名 | "test.s" |
| `-R str` | 读取文件的目录 | current |
| `-C str` | 要执行的命令序列 | "ps" |
| `-W str` | 输出文件存放目录 | no writing |
| `-c` | 切换把文件放在当前目录或目标目录 | target |
| `-h` | 显示命令用法 | — |

## 易错点

先在空目录中试运行，备份目标文件，检查命令会枚举或改写哪些路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L115) · [`CmdCommandScrGen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1750)

处理函数中出现的符号 · [`Extra_TimeStamp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1898)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [术语表](../glossary.md)
