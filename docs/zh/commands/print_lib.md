# `print_lib`

[English](../../en/commands/print_lib.md)

查看当前 Liberty 库的单元分类。`-i` 只列单输入类别，便于核对反相器和缓冲器的驱动选项。

![读入 Liberty 库 → 归并同功能的各个版本 → 比较三项代价 · 在同一功能类别中比较面积 A、漏电功耗 L 和延迟 D。比较时要固定转换时间和增益设置。](../figures/print_lib.svg)

## 何时用

示例准备步骤 · [`read_lib`](read_lib.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read_lib cells.lib
print_lib -i
```

## 工作原理

同类单元可对照 `A` 表示的面积、`L` 表示的漏电和 `D` 表示的延迟估计。`D` 依赖所用的转换时间与增益，比较时保持这两个条件一致。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
print_lib [-SG float] [-ish]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-S float` | 生成库使用的输入转换时间参数 | 0.00 |
| `-G float` | 生成库使用的增益参数 | 100.00 |
| `-i` | 切换只打印反相器和缓冲器 | 否 |
| `-s` | 切换简短格式打印 | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L107) · [`Scl_CommandPrintLib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L425)

处理函数中出现的符号 · [`Abc_SclPrintCells`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/scl/scl.c#L478)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [`read_lib`](read_lib.md) · [术语表](../glossary.md)
