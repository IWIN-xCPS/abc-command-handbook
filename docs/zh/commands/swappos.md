# `swappos`

[English](../../en/commands/swappos.md)

将第 0 个输出的驱动与指定输出的驱动互换，便于把待分析目标放到首位。

![第 0 和第 i 个输出 → 交换驱动信号 → 目标 i 改接第 0 个输出](../figures/swappos.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
swappos -N 2
print_io
```

输出示例

```text
Primary inputs (10):  0=a 1=b 2=c 3=d 4=e 5=f 6=g 7=h 8=k 9=sel
Primary outputs (3): 0=match 1=mux 2=parity
Latches (0):
```

## 工作原理

交换的是驱动信号，端口名留在原位。因此 `print_io` 仍列出 `match`、`mux`、`parity`，但首个端口现在输出原来的奇校验函数。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
swappos [-N <num>] [-h]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N <num>` | 要交换的主输出编号，从 0 开始 | -1 |
| `-h` | 显示命令用法 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L117) · [`Abc_CommandSwapPos`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L668)

处理函数中出现的符号 · [`Abc_NtkSwapOneOutput`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L672) · [`Abc_NtkDup`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcNet.c#L719)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [术语表](../glossary.md)
