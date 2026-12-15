# `renamefiles`

[English](../../en/commands/renamefiles.md)

批量改写目录中的文件名，按扩展名选择对象。

![目录内容 → 按扩展名筛选 → 磁盘文件名变更](../figures/renamefiles.svg)

## 何时用

操作会影响磁盘上的原文件，先准备独立副本。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
renamefiles -D copies -E blif -N case
```

## 工作原理

批量重命名会按文件集合计算编号和位数。先在副本上检查顺序以及目标名是否冲突。

相对文件名以 ABC 进程的工作目录为起点。脚本中同名路径可能指向不同设计。

## 参数

```text
renamefiles [-DEN str] [-B num]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-D str` | 读取文件的目录 | current |
| `-E str` | 要查找的文件扩展名 | 无 |
| `-N str` | 输出文件的公共名称前缀 | 无 |
| `-B num` | 所有文件编号的起始值 | 0 |

## 易错点

先在空目录中试运行，备份目标文件，检查命令会枚举或改写哪些路径。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L113) · [`CmdCommandRenameFiles`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1486)

处理函数中出现的符号 · [`Abc_QuickSortCost`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1596) · [`Abc_Base10Log`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1599)

[`read`](read.md) · [`write_blif`](write_blif.md) · [`source`](source.md) · [术语表](../glossary.md)
