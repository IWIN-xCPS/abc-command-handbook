# `history`

[English](../../en/commands/history.md)

查看最近输入的命令，按行数或子串缩小范围。适合确认交互实验的执行次序。

## 何时用

刚才哪一步改了电路？用它找回执行过的命令。

别名与简写 · `hi`

## 快速上手

```abc
history 5
```

## 工作原理

条目来自会话的命令历史。通过单次批处理调用时，这个列表可能为空。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
history [-h] [substring] [num]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L100) · [`CmdCommandHistory`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L447)

处理函数中出现的符号 · [`Abc_MaxInt`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L498)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
