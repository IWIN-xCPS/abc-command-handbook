# `|write`

[English](../../en/commands/pla-write.md)

把 PLA 工作区的乘积项写出到指定文件。显式给出 .pla 文件名便于识别格式。

![PLA 工作区 → 写出乘积项 → 生成 .pla 文件](../figures/pla-write.svg)

## 何时用

示例准备步骤 · [`|read`](pla-read.md)

## 快速上手

```abc
|read examples/lab/logic.pla
|write copy.pla
```

生成文件 · `copy.pla`

## 工作原理

示例把当前覆盖表保存到 `copy.pla`。可在新会话中用 `|read` 和 `|ps` 比较立方体数。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
|write [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L60) · [`Abc_CommandWritePla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L177)

处理函数中出现的符号 · [`Pla_AbcGetMan`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L179) · [`Extra_FileNameGenericAppend`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L202) · [`Pla_WritePla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L210)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`|read`](pla-read.md) · [术语表](../glossary.md)
