# `ls`

[English](../../en/commands/ls.md)

列出 ABC 当前目录里的文件。

## 何时用

读文件时找不到路径，先确认 ABC 当前能看到哪些文件。

## 快速上手

```abc
ls
```

输出示例

```text
 .                   ..                  abc.rc              examples
```

## 工作原理

示例同时看见 `abc.rc` 和 `examples`，说明后面的相对路径能从此处解析。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
ls [-l] [-b]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 使用详细列表格式 | short |
| `-b` | 只列出 .mv 文件 | all |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L114) · [`CmdCommandLs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L1647)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
