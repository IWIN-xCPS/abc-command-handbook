# `write_pla`

[English](../../en/commands/write_pla.md)

导出两级乘积项覆盖表。先折叠多级网络再观察表示规模的变化。

![从 a ∧ b 开始 → 列出唯一的导通立方 → 写出两级覆盖表 · 记录 11 1 中前两位限定输入，最后一位给出该模式的输出值。](../figures/write_pla.svg)

## 何时用

示例准备步骤 · [`read_truth`](read_truth.md) → [`collapse`](collapse.md)

别名与简写 · `wp`

## 快速上手

```abc
read_truth 8
collapse
write_pla case.pla
```

生成文件 · `case.pla`

## 工作原理

一个中间函数被多个输出共享时，展成两级形式可能让同一逻辑出现在多个乘积项中。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
write_pla [-M <num>] [-mh] <file>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M <num>` | 要写出的开集最小项数 | 0 |
| `-m` | 切换写出多输出 PLA | 否 |
| `-h` | 显示帮助信息 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L170) · [`IoCommandWritePla`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3850)

处理函数中出现的符号 · [`Io_WriteMoPlaM`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3852) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3895) · [`Io_Write`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/io/io.c#L3901)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [`read_truth`](read_truth.md) · [`collapse`](collapse.md) · [术语表](../glossary.md)
