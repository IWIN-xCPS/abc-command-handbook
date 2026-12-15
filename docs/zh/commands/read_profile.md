# `read_profile`

[English](../../en/commands/read_profile.md)

把门使用记录载入当前 GENLIB 库，供支持使用统计的映射模式参考。先确保门名与记录一致。

![读取教学统计文件 → 在 GENLIB 中匹配名称 → 核对几个更新后的计数 · 第二列是次数。若门名重复，后一个数值覆盖前一个，两行 NOR2 的次数不会累加。](../figures/read_profile.svg)

## 何时用

示例准备步骤 · [`read_genlib`](read_genlib.md)

## 快速上手

```abc
read_genlib examples/mapping/teaching.genlib
read_profile examples/mapping/teaching.profile
print_profile
```

输出示例

```text
AND2                           1
AND3                           3
INV                            2
MUX2                           1
NOR2                           4
XOR2                           2
```

## 工作原理

每行用门名和整数计数，例如 `NOR2 4`。重复的门名会覆盖先前的计数，找不到的门名会报出并跳过。

标准单元库把布尔函数关联到具体门及其面积和时序模型。可用门型和输入极性会影响可行匹配。

## 参数

```text
read_profile [-h] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 实际跳到帮助分支。帮助中的这行文字有误 | — |

## 易错点

先确认所需的库格式和驱动条件。同一网表使用不同库得到的面积与延时不能直接比较。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L206) · [`Mio_CommandReadProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L673)

处理函数中出现的符号 · [`Io_FileOpen`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L710) · [`Extra_FileGetSimilarName`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L713) · [`Mio_LibraryReadProfile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/map/mio/mio.c#L720)

[`read_genlib`](read_genlib.md) · [`map`](map.md) · [`unmap`](unmap.md) · [术语表](../glossary.md)
