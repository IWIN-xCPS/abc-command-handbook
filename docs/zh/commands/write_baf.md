# `write_baf`

[English](../../en/commands/write_baf.md)

将网络按 BAF 写出。此版本帮助首句误写为 BLIF，处理函数实际选择 IO_FILE_BAF。

![从 pilot 的图开始 → 写出二进制 BAF → 读回后比较 · 检查读回后的与节点数是否仍为 20。仅凭节点数相同无法证明功能等价。](../figures/write_baf.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
write_baf case.baf
```

生成文件 · `case.baf`

## 工作原理

写入器选择 BAF 文件类型。可将同一文件交给 `read_baf`，再核对原图的 20 个与节点。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
write_baf [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L153) · [`IoCommandWriteBaf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2441)

处理函数中出现的符号 · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2467)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [术语表](../glossary.md)
