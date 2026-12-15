# `|ps`

[English](../../en/commands/pla-ps.md)

查看 PLA 工作区的输入输出规模、立方体数及文字数，量化两级覆盖的压缩效果。

![两级逻辑覆盖表 → 统计乘积项 → 分别统计输入与输出文字](../figures/pla-ps.svg)

## 何时用

示例准备步骤 · [`|read`](pla-read.md)

## 快速上手

```abc
|read examples/lab/logic.pla
|ps
```

输出示例

```text
logic            :  In =   2  Out =   2  Cube =       3  LitIn =       6  LitOut =       4  Div =     0
```

## 工作原理

本例 `LitIn = 6` 统计输入文字，`LitOut = 4` 统计输出端的文字。一个立方体可贡献多个输出。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
|ps [-madvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-m` | **不生效**。不会额外列出乘法器。 | — |
| `-a` | **不生效**。不会额外列出加法器。 | — |
| `-d` | **不生效**。不会打印分布统计。 | — |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L61) · [`Abc_CommandPs`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L232)

处理函数中出现的符号 · [`Pla_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L234) · [`Pla_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L267)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`|read`](pla-read.md) · [术语表](../glossary.md)
