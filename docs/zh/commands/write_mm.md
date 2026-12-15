# `write_mm`

[English](../../en/commands/write_mm.md)

将映射后的普通网络写到文件，与 read_mm 配合保存映射结构。

![已映射的普通网络 → 保留单元结构 → 可用 read_mm 恢复](../figures/write_mm.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md) → [`read`](read.md) → [`strash`](strash.md) → [`map`](map.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read examples/pilot.blif
strash
map
write_mm cells.mm
```

生成文件 · `cells.mm`

## 工作原理

文件保存的是单元映射结果。普通网络回读后可用 `print_gates` 比较单元构成。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
write_mm [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 显示帮助信息 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L182) · [`IoCommandWriteMM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4593)

处理函数中出现的符号 · [`Abc_NtkWriteToFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L4595)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
