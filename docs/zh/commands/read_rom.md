# `read_rom`

[English](../../en/commands/read_rom.md)

把 ROM 数据转换成 PLA 后载入网络。

![ROM 数据 → 转换为 PLA 表行 → 载入逻辑网络](../figures/read_rom.svg)

## 何时用

运行前检查同名中间文件是否会被覆盖。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_rom table.rom
```

## 工作原理

中间 PLA 以地址位作输入、数据位作输出。先确认数据宽度和地址顺序。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
read_rom [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L145) · [`IoCommandReadRom`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2018)

处理函数中出现的符号 · [`Io_TransformROM2PLA`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2020) · [`Io_Read`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2052) · [`Extra_FileNameGeneric`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2057)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
