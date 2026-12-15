# `write_bench`

[English](../../en/commands/write_bench.md)

将网络导出为 BENCH 门级描述。回读时核对反相与常量节点的表示。

![逻辑网络 → 描述门级连接 → BENCH 网表](../figures/write_bench.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

别名与简写 · `wb`

## 快速上手

```abc
read examples/pilot.blif
strash
write_bench case.bench
```

生成文件 · `case.bench`

## 工作原理

逻辑先转换为目标可接受的门连接。读回的门数和原始多输入节点数可能不同。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
write_bench [-lh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-l` | 切换在输出中使用 LUT | 是 |
| `-h` | 显示帮助信息 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L157) · [`IoCommandWriteBench`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2661)

处理函数中出现的符号 · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2693) · [`Abc_NtkToNetlist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2697) · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2698) · [`Io_WriteBenchLut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2699)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [术语表](../glossary.md)
