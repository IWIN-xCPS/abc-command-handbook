# `varmin`

[English](../../en/commands/varmin.md)

测试如何从差异矩阵中选择更少的支撑变量。

![差异矩阵 → 选择可区分样本的位 → 候选精简支撑集](../figures/varmin.svg)

## 何时用

可指定组合的置位数并验证最终选择。

## 快速上手

```abc
varmin -N 8 -M 2 -c
```

输出示例

```text
M =  2  N =  8 : K =     28   Total =          378  Distinct =       98  Reduction time =     0.00 sec
Solution with 6 variables found.  Covering time =     0.00 sec
Verification successful.
```

## 工作原理

从八个位置中选两个置 1 共有 `8 × 7 ÷ 2 = 28` 种组合，两两比较得到 `28 × 27 ÷ 2 = 378` 对。报告中的 `Distinct = 98` 是去重后的差异数。

沿扇入遍历可以得到结构支持集。若某个输入的两种取值在所有其余赋值下都给出相同结果，函数就不依赖它。

## 参数

```text
varmin [-MN <num>] [-ocvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-M <num>` | 组合中 1 的数量 | 4 |
| `-N <num>` | 问题的变量总数 | 20 |
| `-o` | 切换计算缩减的差异矩阵 | 否 |
| `-c` | 切换验证最终结果 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

重整逻辑可能改变可达节点。检查输入次序，再解读支持集中的编号。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L133) · [`Abc_CommandVarMin`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2158)

处理函数中出现的符号 · [`Abc_SuppTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2160) · [`Abc_SuppReadMinTest`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L2161)

[`print_supp`](print_supp.md) · [`print_io`](print_io.md) · [`cec`](cec.md) · [术语表](../glossary.md)
