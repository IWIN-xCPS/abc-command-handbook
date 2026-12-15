# `|merge`

[English](../../en/commands/pla-merge.md)

原本用于合并只相差一位的 PLA 乘积项。这里的合并步骤没有实现，覆盖表会保持原样。

## 何时用

示例准备步骤 · [`|read`](pla-read.md)

## 快速上手

可以用下面的例子观察它返回的内容。

```abc
|read examples/lab/logic.pla
|merge
|ps
```

输出示例

```text
logic            :  In =   2  Out =   2  Cube =       3  LitIn =       6  LitOut =       4  Div =     0
```

## 工作原理

例如输出相同的 `10` 和 `11` 可合并为 `1-`。本版 `Pla_ManDist1Merge` 直接返回 0，示例的 `Cube = 3` 只反映原覆盖表。若需化简 PLA 文件，可试 `espresso`。

## 参数

```text
|merge [-mvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-m` | **不生效**。不会改变合并行为。 | — |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L63) · [`Abc_CommandMerge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L404) · [后端与限制](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaMerge.c#L44)

处理函数中出现的符号 · [`Pla_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L406) · [`Pla_ManDist1Merge`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L431)

[`espresso`](espresso.md) · [`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`|read`](pla-read.md) · [术语表](../glossary.md)
