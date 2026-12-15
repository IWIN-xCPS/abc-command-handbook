# `write_hmetis`

[English](../../en/commands/write_hmetis.md)

将网络导出为 hMetis 超图，便于以跨分区连线为目标做划分。

![电路连线 → 编码成超边 → hMetis 划分输入](../figures/write_hmetis.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
write_hmetis case.hgr
```

生成文件 · `case.hgr`

## 工作原理

一条超边可连接多个对象。高扇出网只需一条超边就能表达多个接收端。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
write_hmetis <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 明确排除作为汇点的主输出 | 是 |
| `-w` | 模拟超边权重 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L169) · [`IoCommandWriteHMetis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3665)

处理函数中出现的符号 · [`Io_WriteHMetis`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3711)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [术语表](../glossary.md)
