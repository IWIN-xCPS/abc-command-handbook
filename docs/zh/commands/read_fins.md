# `read_fins`

[English](../../en/commands/read_fins.md)

为现有网络读入扇入信息，更新网络的 vFins 数据。先载入对应网表。

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/pilot.blif
read_fins inputs.fins
```

## 工作原理

扇入数据依附于已有节点，重建网络后旧文件中的编号可能指向不同对象。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_fins [-vh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | 启用详细输出 | 否 |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L133) · [`IoCommandReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1217)

处理函数中出现的符号 · [`Io_ReadFins`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L1219)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
