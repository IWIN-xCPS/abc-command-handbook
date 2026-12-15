# `write_bblif`

[English](../../en/commands/write_bblif.md)

将网络编码为二进制 BLIF。需要人工查看时可另存一份文本 BLIF。

![逻辑网络 → 编码二进制记录 → 二进制 BLIF 文件](../figures/write_bblif.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

```abc
read examples/pilot.blif
write_bblif case.bblif
```

生成文件 · `case.bblif`

## 工作原理

用对应的 `read_bblif` 检查 `case.bblif`，不要依赖把文件改为文本后缀来转换格式。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
write_bblif [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L154) · [`IoCommandWriteBblif`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2489)

处理函数中出现的符号 · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2515)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
