# `|test`

[English](../../en/commands/pla-test.md)

用于试验 PLA 乘积项变换，目前不会改变覆盖表。

## 何时用

想试试相近的操作，可以看 [`espresso`](espresso.md)。

## 快速上手

可以用下面的例子观察它返回的内容。

```abc
|test -N 4
```

## 工作原理

处理函数不会调用覆盖表修改例程。样例仅验证该入口可以返回，无法用它评价优化效果。

## 参数

```text
|test [-N num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-N num` | 变量数 | 4 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在独立进程中保留原始输入。实验入口可能只有部分实现，或直接产生调试文件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L64) · [`Abc_CommandTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/pla/plaCom.c#L452)

[`espresso`](espresso.md) · [`help`](help.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
