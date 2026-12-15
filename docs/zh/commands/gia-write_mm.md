# `&write_mm`

[English](../../en/commands/gia-write_mm.md)

将已有标准单元映射信息的 GIA 转为网络并写入映射文件。仅做 LUT 映射不能满足这一前提。

![单元映射后的 GIA → 重建单元网络 → 映射文件](../figures/gia-write_mm.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md) → [`&nf`](gia-nf.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
&get
&nf
&write_mm cells.mm
```

生成文件 · `cells.mm`

## 工作原理

写入前会检查单元映射。只有 LUT 覆盖时还缺少目标单元及其引脚对应信息。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&write_mm [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L183) · [`IoCommandWriteMMGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4644)

处理函数中出现的符号 · [`Abc_NtkFromCellMappedGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4646) · [`Abc_NtkWriteToFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4647) · [`Gia_ManHasCellMapping`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4669)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [`&nf`](gia-nf.md) · [术语表](../glossary.md)
