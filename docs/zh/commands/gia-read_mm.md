# `&read_mm`

[English](../../en/commands/gia-read_mm.md)

先读取已映射网络，再转成 GIA。需要保留普通工作区网络时注意区分 read_mm。

![映射文件 → 转换单元网络 → GIA 工作区](../figures/gia-read_mm.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md) → [`write_mm`](write_mm.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
write_mm cells.mm
&read_mm cells.mm
&ps
```

生成文件 · `cells.mm`

输出示例

```text
mapped   : i/o =     10/      3  and =      20  lev =    7 (   5.33)  mem = 0.00 MB
Mapping (K=3)  :  lut =     11  edge =      26  lev =    4 (3.33)  mem = 0.00 MB
```

## 工作原理

处理路径经过映射网络、AIG 再到 GIA。本例转换后有 10 个输入、3 个输出和 20 个与节点。

文件中的对象编号、补边和输出顺序需要与当前 GIA 的编码对应。导入附加数据前先确定它属于哪张图。

## 参数

```text
&read_mm [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示命令摘要 | — |

## 易错点

写出后在新会话中回读，核对端口数、寄存器数和顺序。重建图可能使旧编号失效。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L147) · [`IoCommandReadMMGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2130)

处理函数中出现的符号 · [`Abc_NtkToAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2152) · [`Abc_NtkAigToGia`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L2153)

[`&read`](gia-read.md) · [`&write`](gia-write.md) · [`&ps`](gia-ps.md) · [`read_genlib`](read_genlib.md) · [`read`](read.md) · [`strash`](strash.md) · [`map`](map.md) · [`write_mm`](write_mm.md) · [术语表](../glossary.md)
