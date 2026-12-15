# `abcrc`

[English](../../en/commands/abcrc.md)

重新查找并执行 abc.rc。

![查找 abc.rc → 重新执行脚本 → 更新会话设置](../figures/abcrc.svg)

## 何时用

若标准别名丢失，先检查当前目录及上级目录中的同名配置。

## 快速上手

```abc
abcrc
```

## 工作原理

观察日志里加载的文件名。配置脚本中的命令会在当前会话再次执行，已有设置可能被覆盖。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
abcrc [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 实际跳到帮助分支。帮助中的这行文字有误 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L99) · [`CmdCommandAbcrc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L411)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
