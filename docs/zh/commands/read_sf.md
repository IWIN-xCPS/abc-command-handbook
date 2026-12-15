# `read_sf`

[English](../../en/commands/read_sf.md)

先把 SF 文件转换为 PLA，再调用网络读取流程。

![SF 描述文件 → 转成 PLA → 载入覆盖表](../figures/read_sf.svg)

## 何时用

保留原始输入以便核对生成表。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_sf design.sf
```

## 工作原理

先从输入文件名生成中间文件名，再按 PLA 读取。选择不会覆盖其他设计的工作目录。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_sf [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L144) · [`IoCommandReadSF`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1950)

处理函数中出现的符号 · [`Io_TransformSF2PLA`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1952) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1984) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1989)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
