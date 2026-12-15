# `write_blif_mv`

[English](../../en/commands/write_blif_mv.md)

将网络导出为 BLIF-MV，便于与多值网表处理工具交换数据。

![网络函数 → 编码多值逻辑 → BLIF-MV 网表](../figures/write_blif_mv.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
write_blif_mv case.mv
```

生成文件 · `case.mv`

## 工作原理

检查输出文件中的变量域和表项。多值变量重新编码后可能需要若干二值信号。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
write_blif_mv [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L156) · [`IoCommandWriteBlifMv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2613)

处理函数中出现的符号 · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2639)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
