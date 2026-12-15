# `senseinput`

[English](../../en/commands/senseinput.md)

在约束条件下分析输出对输入的敏感性，要求组合 AIG 至少有两个输出。

![带约束的 AIG → 改变输入取值 → 观察输出敏感性](../figures/senseinput.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/pilot.blif
strash
senseinput
```

输出示例

```text
The outputs are sensitive to 7 (out of 10) inputs:
0 1 4 5 6 7 9
```

## 工作原理

程序把某个输入分别固定为 0 和 1，比较其他输出，并将末个输出用作约束。未决输入也会列出，示例中的七个编号应视作候选。

沿扇入遍历可以得到结构支持集。若某个输入的两种取值在所有其余赋值下都给出相同结果，函数就不依赖它。

## 参数

```text
senseinput [-C num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 1000 |
| `-v` | 切换详细输出 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

重整逻辑可能改变可达节点。检查输入次序，再解读支持集中的编号。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L146) · [`Abc_CommandSenseInput`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3260)

处理函数中出现的符号 · [`Abc_NtkSensitivity`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3266) · [`Abc_NtkGetChoiceNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L3300)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
