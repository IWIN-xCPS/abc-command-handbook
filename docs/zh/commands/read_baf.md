# `read_baf`

[English](../../en/commands/read_baf.md)

从 ABC 的 BAF 二进制表示恢复网络。与 AIGER 交换时应改用对应的读写器。

![读取二进制 BAF → 还原与反相图 → 检查 pilot 往返结果 · 读回的示例有 10 个输入、3 个输出，深度为 7。不同的二进制格式要选用各自的读取器。](../figures/read_baf.svg)

## 何时用

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`write_baf`](write_baf.md)

## 快速上手

```abc
read examples/pilot.blif
strash
write_baf case.baf
read_baf case.baf
print_stats
```

生成文件 · `case.baf`

输出示例

```text
pilot                         : i/o =   10/    3  lat =    0  and =     20  lev =  7
```

## 工作原理

样例回读后仍为 20 个与节点、7 层。对真实设计，结构统计一致后还可运行等价检查。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_baf [-ch] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-c` | 切换读取后的网络检查 | 是 |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L124) · [`IoCommandReadBaf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L407)

处理函数中出现的符号 · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L434)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [`write_baf`](write_baf.md) · [术语表](../glossary.md)
