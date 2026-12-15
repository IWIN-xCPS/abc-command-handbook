# `dsat`

[English](../../en/commands/dsat.md)

在单输出组合 AIG 上查找输出为 1 的赋值。若输入是差异电路，满足赋值就是区分两侧实现的反例。

![目标 a∧b = 1 → SAT 找到输入 11 → 仿真核验满足赋值 · 将满足赋值代回电路核验。二输入与门只有在输入 11 时才输出 1。](../figures/dsat.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
dsat
```

输出示例

```text
SATISFIABLE    Time =     0.01 sec
```

## 工作原理

二输入与门只有输入 `11` 能触发输出，因此示例返回 `SATISFIABLE`。单输出路径会重新仿真求得的输入以核验模型。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
dsat [-CILDE num] [-pansvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 0 |
| `-I num` | 子句检查次数上限 | 0 |
| `-L num` | 开始清理学习子句的初始阈值 | 0 |
| `-D num` | 清理学习子句时的阈值增量 | 0 |
| `-E num` | 清理学习子句所用的百分比 | 0 |
| `-p` | 对齐 SAT 变量的极性 | 否 |
| `-a` | 切换用与运算或用或运算合并差异电路输出 | ORing |
| `-n` | 切换是否使用新求解器 | 否 |
| `-s` | 静默计算，不输出报告 | 否 |
| `-v` | 打印详细信息 | 否 |
| `-w` | 源码 · 切换显示输入模式 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L80) · [`Abc_CommandDSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L590)

处理函数中出现的符号 · [`Abc_NtkDSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L608) · [`Cnf_DataSolveFromFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L709) · [`Abc_NtkVerifySimulatePattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L722) · [`Abc_CexCreate`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L726) · [`Abc_NtkMiterSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L760)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
