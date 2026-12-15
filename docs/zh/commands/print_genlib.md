# `print_genlib`

[English](../../en/commands/print_genlib.md)

列出当前 GENLIB 库的门，核对映射前可用的函数和代价。`-s` 可缩短输出。

![教学库 → 读取函数和面积 → 读取引脚时序 · 教学库中的二输入与门面积为 1.50。通配引脚给出的上升和下降延迟均为 1.0。](../figures/print_genlib.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md)

别名与简写 · `print_library`

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
print_genlib -s
```

输出示例

```text
# The genlib library "examples/mapping/teaching.genlib" with 11 gates written by ABC on Tue Dec 15 17:55:10 2026
GATE ZERO      0.00  Y=CONST0;
GATE ONE       0.00  Y=CONST1;
…
GATE XOR2      2.50  Y=(!A*B)+(A*!B); PIN *  UNKNOWN   1   9     1.80     0.00     1.80     0.00
GATE MUX2      2.50  Y=(S*A)+(!S*B);  PIN *  UNKNOWN   1   9     1.50     0.00     1.50     0.00
```

## 工作原理

教学库中 `GATE AND2 1.50 Y=A*B` 给出门名、面积和逻辑函数。随后 `PIN` 行描述输入负载与上升、下降延迟参数。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
print_genlib [-savh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-s` | 切换简短格式输出 | 否 |
| `-a` | 切换只写出最小面积门 | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L204) · [`Mio_CommandPrintGenlib`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L610)

处理函数中出现的符号 · [`Mio_WriteLibrary`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L648)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
