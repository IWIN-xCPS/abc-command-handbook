# `demiter`

[English](../../en/commands/demiter.md)

尝试把时序差异电路拆回左右两路。成对输出尚未异或时用 `-d`。

![时序差异电路 → 拆分参与比较的逻辑 → 成功时得到两路电路](../figures/demiter.svg)

## 何时用

示例准备步骤 · [`miter`](miter.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
miter first.aig second.aig
demiter
```

## 工作原理

双输出模式要求主输出数为偶数。例如四个输出可以分成两对，三个输出会在拆分前被拒绝。

典型的组合 miter 对应比较两侧输出，再把差异汇总为一个信号。任何使它为真的赋值都会区分两侧。

## 参数

```text
demiter [-dvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-d` | 输入应为未做异或的成对输出差异电路 | 否 |
| `-v` | 切换详细信息输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

核对名称和位置配对。单向蕴含只排除一个方向的差异，双向等价需要更强的条件。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L105) · [`Abc_CommandDemiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L523)

处理函数中出现的符号 · [`Abc_NtkDarDemiter`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L527) · [`Abc_NtkDarDemiterDual`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcCec.c#L528)

[`miter`](miter.md) · [`cec`](cec.md) · [`sat`](sat.md) · [术语表](../glossary.md)
