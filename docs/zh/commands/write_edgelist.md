# `write_edgelist`

[English](../../en/commands/write_edgelist.md)

将连接逐边写入文本文件，供图算法统计入度、出度或可达关系。

![网络连接 → 逐边列出两个端点 → 图分析用边列表](../figures/write_edgelist.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
write_edgelist edges.txt
```

生成文件 · `edges.txt`

输出示例

```text
WriteEdgelist (Verilog-to-PyG @ https://github.com/ycunxi/Verilog-to-PyG) starts writing to edges.txt.
```

## 工作原理

同一信号被多个节点使用时会对应多条边。保留边方向才能区分驱动端和负载。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
write_edgelist [-N] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N` | 切换在边列表中保留原网表命名，默认关闭 | — |
| `-h` | 显示帮助信息 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L165) · [`IoCommandWriteEdgelist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3532)

处理函数中出现的符号 · [`Io_WriteEdgelist`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3567)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [`strash`](strash.md) · [术语表](../glossary.md)
