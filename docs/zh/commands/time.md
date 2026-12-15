# `time`

[English](../../en/commands/time.md)

查看上次计时以来的用时。先清零，再只运行需要测量的流程。

![计时器清零 → 执行指定命令 → 查看 elapse 和 total](../figures/time.svg)

## 何时用

某一步明显变慢时，在它前后分别查看用时。

## 快速上手

```abc
time -c
read examples/pilot.blif
strash
time -p
```

输出示例

```text
elapse: 0.049000 seconds, total: 0.050000 seconds
```

## 工作原理

`elapse` 是分段用时，`total` 是累计值。很短的操作可重复多次后取平均。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
time [-cph]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 清零经过时间，不打印 | — |
| `-p` | 以六位小数显示经过时间和总用时 | — |
| `-h` | 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L95) · [`CmdCommandTime`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L182)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [术语表](../glossary.md)
