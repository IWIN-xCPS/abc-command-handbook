# `scandir`

[English](../../en/commands/scandir.md)

运行此构建专用的目录扫描逻辑。

![目录 → 筛选匹配文件 → 将内容读入内存](../figures/scandir.svg)

## 何时用

它会读取文件内容，单纯查看文件名可用 ls。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
scandir -D copies
```

## 工作原理

扫描会把匹配文件的内容读入内存。先缩小目录和文件范围，控制读取量。

相对文件名以 ABC 进程的工作目录为起点。脚本中同名路径可能指向不同设计。

## 参数

```text
scandir [-D string]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D str` | 读取文件的目录 | current |

## 易错点

先在空目录中试运行，备份目标文件，检查命令会枚举或改写哪些路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L112) · [`CmdCommandScanDir`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1291)

处理函数中出现的符号 · [`Extra_FileReadContents`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1369)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [术语表](../glossary.md)
