# `mvsis`

[English](../../en/commands/mvsis.md)

通过临时 BLIF 与外部 MVSIS 交换网络并调用其命令。需要本地可用且可信的 MVSIS。

![当前网络 → 通过 BLIF 与 MVSIS 交换 → 读回处理后的网络](../figures/mvsis.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
mvsis fullsimp
```

## 工作原理

接口遇到已映射网络时会先解除映射。后续若需要对比标准单元面积，应保留原映射结果。

ABC 先读入启动配置，再解释命令。别名可以把一个词展开成带参数的多条命令。

## 参数

```text
mvsis [-h] <com>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

排查脚本差异时，从 `abc -s` 启动，再显式加载可信的 `abc.rc`。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L123) · [`CmdCommandMvsis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2282)

处理函数中出现的符号 · [`Cmd_FlagReadByName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2317) · [`Abc_NtkMapToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2336) · [`Abc_NtkToSop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2342) · [`Abc_NtkToNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2343) · [`Io_WriteBlif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2349)

[`help`](help.md) · [`alias`](alias.md) · [`source`](source.md) · [`read`](read.md) · [术语表](../glossary.md)
