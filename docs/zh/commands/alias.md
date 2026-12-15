# `alias`

[English](../../en/commands/alias.md)

列出、查询或定义命令别名。先查看 resyn2 的展开式，再判断脚本里实际运行了哪些优化。

![查询脚本名 → 展开其中的简写 → 依次读出十步操作 · alias resyn2 只打印定义，直接输入 resyn2 才会执行。rwz 中的 z 允许不减少节点的重写。](../figures/alias.svg)

## 何时用

读到 `rwz` 这样的短名时，用 `alias rwz` 看它究竟执行了哪条命令。

## 快速上手

在手册根目录启动 ABC，先输入 `source abc.rc` 加载示例用到的别名。

```abc
alias resyn2
```

输出示例

```text
resyn2          b; rw; rf; b; rw; rwz; b; rfz; rwz; b
```

## 工作原理

本例的展开式中 `b` 表示平衡，`rwz` 表示允许零收益的重写。需要追踪参数时继续查询短名。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
alias [-h] [command [string]]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |

## 易错点

查询未定义的别名时，ABC 不显示任何内容。输入 `alias` 查看当前会话中的全部别名。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L102) · [`CmdCommandAlias`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L541)

[`help`](help.md) · [`source`](source.md) · [术语表](../glossary.md)
