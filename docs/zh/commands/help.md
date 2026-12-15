# `help`

[English](../../en/commands/help.md)

按用途列出 ABC 命令，帮你找到需要的操作。

## 何时用

记不清命令怎么拼，或想看看有哪些操作可以选，先用 `help`。

## 快速上手

```abc
help
```

输出示例

```text
      Welcome to ABC compiled on Dec 15 2026 15:12:54!
ABC9 commands:
 &acec            &acec2           &add1hot         &addflop
…
 %ufar            %write           inv_check        inv_get
 inv_min          inv_print        inv_ps           inv_put
```

## 工作原理

输出按注册组排列。查到名称后，再看该命令自己的选项表，特别留意带前缀的同名命令。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
help [-a] [-d] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换显示隐藏命令 | 否 |
| `-d` | 打印全部命令的用法详情 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L104) · [`CmdCommandHelp`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L650)

[`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
