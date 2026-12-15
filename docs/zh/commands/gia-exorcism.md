# `&exorcism`

[English](../../en/commands/gia-exorcism.md)

启发式合并异或积之和中的立方项并写到文件。可从当前图或已有 ESOP 文件开始。

![异或积之和的立方项 → 合并相容的项 → 写出简化后的表达式](../figures/gia-exorcism.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&exorcism result.esop
```

生成文件 · `result.esop`

## 工作原理

`-C` 限制初始覆盖能容纳的立方项数，最终项数取决于化简结果。默认详细度为 0，示例虽没有打印结果，仍生成了 `result.esop`。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
&exorcism [-Q N] [-V N] [-C N] -q [file_in] <file_out>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-Q N` | 最小化质量等级 | 2 |
| `-V N` | 输出详细程度 | 0 |
| `-C N` | 初始覆盖的最大立方项数 | 20000 |
| `-q` | 切换是否使用量子代价 | 否 |
| `-v` | 源码 · 切换详细日志 | — |
| `-h` | 显示用法 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L169) · [`Abc_CommandAbc9Exorcism`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5028)

处理函数中出现的符号 · [`Abc_ExorcismMain`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5030) · [`Abc_ExorcismNtk2Esop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5031) · [`Eso_ManCompute`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5033) · [`Io_ReadPla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5116) · [`Gia_ManCiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L5134)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
