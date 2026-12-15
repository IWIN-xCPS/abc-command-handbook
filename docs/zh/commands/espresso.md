# `espresso`

[English](../../en/commands/espresso.md)

把 PLA 文件交给 Espresso 做双层逻辑最小化，从输出覆盖表观察哪些输入模式能合并。

![原始 PLA → 合并或函数的相邻模式 → 化简后的覆盖表 · 或函数只需任一输入为 1，短横线表示另一输入可自由取值。与函数仍要求输入为 11。](../figures/espresso.svg)

## 何时用

真值表写成 PLA 后，想用更少的乘积项表达相同的输出函数时使用。

## 快速上手

```abc
espresso examples/lab/logic.pla
```

输出示例

```text
.i 2
.o 2
.ilb a b
…
1- 01
.e
```

## 工作原理

`.ob and or` 给出两列输出的顺序。行 `-1 01` 表示只要第二个输入为 1，这个乘积项就覆盖或门的导通集。

PLA 用输入立方体和输出掩码描述两级逻辑。一个含无关位的立方体可覆盖多个最小项。

## 参数

```text
espresso [options] [file [file2]]
```

使用 Espresso 自己的参数解析器。`espresso -h` 会列出子命令与策略，部分子命令需要两个文件。横线表示帮助未列出初值。

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 开启调试输出 | — |
| `-e opt` | 选择化简选项，例如 `fast` 或 `strong` | — |
| `-o type` | 选择输出格式，例如 `f`、`fd` 或 `eqntott` | — |
| `-r n-m` | 限制子命令处理的范围。`d1merge` 和 `minterms` 按变量编号，`opoall` 按输出编号，从 0 开始 | — |
| `-s` | 显示简短的运行摘要 | — |
| `-t` | 打印较详细的运行过程 | — |
| `-x` | 跳过解的输出 | — |
| `-v type` | 选择详细调试信息的类别 | — |
| `-D cmd` | 选择子命令，例如 `exact` 做精确化简，`verify` 比较两个文件，`stats` 打印统计 | — |
| `-h` | 列出用法、子命令和可选策略 | — |
| `-S n` | 选择子命令的策略。对 `opoall`，0 为常规化简，1 为精确化简 | — |

## 易错点

区分输入中的自由位与输出无关集，核对文件声明的集合类型和输出相位。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L141) · [`Abc_CommandEspresso`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2853) · [参数解析](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/misc/espresso/main.c#L127) · [参数处理](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/misc/espresso/main.c#L221)

处理函数中出现的符号 · [`Espresso_Main`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2855)

[`read_pla`](read_pla.md) · [`sop`](sop.md) · [`print_stats`](print_stats.md) · [术语表](../glossary.md)
