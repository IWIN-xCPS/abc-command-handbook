# `unalias`

[English](../../en/commands/unalias.md)

删除会话中指定的短名。

## 何时用

加载 abc.rc 可以重新定义其中的标准别名。

## 快速上手

在手册根目录启动 ABC，先输入 `source abc.rc` 加载示例用到的别名。

```abc
unalias rw
alias rw
```

## 工作原理

删掉短名后，解释器仍会查找同名内置入口。例如 `ps` 在本版也直接注册为内置命令。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
unalias [-h] alias_names
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L103) · [`CmdCommandUnalias`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L598)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
