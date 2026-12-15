# `quit`

[English](../../en/commands/quit.md)

退出命令解释器。

## 何时用

交互会话结束前先导出需要保留的网络。

别名与简写 · `q`

## 快速上手

```abc
quit
```

## 工作原理

解释器收到退出信号后停止取下一条命令，导出语句应放在退出之前。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
quit [-sh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令用法 | — |
| `-s` | 退出前释放全部内存 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L98) · [`CmdCommandQuit`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L369)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
