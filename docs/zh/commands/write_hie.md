# `write_hie`

[English](../../en/commands/write_hie.md)

按原始层次设计和当前网络重写输出文件。原始文件提供模块边界与接口信息。

![当前逻辑 → 复用原始层次与接口 → 层次化网表](../figures/write_hie.svg)

## 何时用

别名与简写 · `wh`

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
write_hie orig.v result.v
```

## 工作原理

原文件提供模块与实例边界，当前网络提供更新后的逻辑。两者接口要能对应。

电路文件在端口、节点函数、锁存器和初始化的表达上各有约束。转换时必须选择目标格式能表示的结构。

## 参数

```text
write_hie [-h] <orig> <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-m` | 切换以已映射 Verilog 读取原始设计 | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

用小文件往返读写，核对名称与初值。写文件前保留原件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L150) · [`IoCommandWriteHie`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2242)

处理函数中出现的符号 · [`Io_WriteHie`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2274)

[`read`](read.md) · [`print_io`](print_io.md) · [`write_blif`](write_blif.md) · [术语表](../glossary.md)
