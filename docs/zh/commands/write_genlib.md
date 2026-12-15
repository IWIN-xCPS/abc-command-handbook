# `write_genlib`

[English](../../en/commands/write_genlib.md)

导出当前 GENLIB 库，可只选最小面积门。`-g` 改写为 Verilog，适合检查门的逻辑函数。

![当前 GENLIB 库 → 选择要导出的门 → 默认库格式或 -g 写 Verilog](../figures/write_genlib.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md)

别名与简写 · `write_library`

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
write_genlib copy.genlib
```

生成文件 · `copy.genlib`

输出示例

```text
The current genlib library is written into file "copy.genlib".
```

## 工作原理

`-g` 由选项本身切换到 Verilog 格式。若准备把文件交给 `read_genlib` 重新读入，请保留默认的 `GATE` 和 `PIN` 记录格式。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
write_genlib [-agvh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-a` | 切换只写出最小面积门 | 否 |
| `-g` | 切换以 Verilog 格式写出库 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L203) · [`Mio_CommandWriteGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L529)

处理函数中出现的符号 · [`Mio_WriteLibraryVerilog`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L581) · [`Mio_WriteLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L583)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
