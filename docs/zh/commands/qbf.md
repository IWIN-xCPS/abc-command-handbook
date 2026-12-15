# `qbf`

[English](../../en/commands/qbf.md)

寻找一组参数使单输出组合函数对所有其余输入成立。参数必须占据前若干个主输入。

![选择参数 a → 要求任意 b 下 a∧b 成立 → b = 0 排除所有 a · 参数必须对所有输入有效。当 b = 0 时，无论怎样选择 a，输出都为 0，因此无解。](../figures/qbf.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
qbf -P 1 -I 3
```

输出示例

```text
Implementation does not exist.  Total runtime =     0.01 sec
```

## 工作原理

示例问是否存在一个固定的 `a`，使 `a ∧ b` 对所有 `b` 都为 1。只要取 `b = 0` 就能否定任意 `a`，因此结果是 `Implementation does not exist`。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
qbf [-PI num] [-dvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 参数 p 的个数（须位于主输入序列开头） | -1 |
| `-I num` | 即使尚未求解也在指定迭代后退出 | 500 |
| `-d` | 切换为导出 QDIMACS 文件并跳过求解 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L78) · [`Abc_CommandQbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L285)

处理函数中出现的符号 · [`Abc_NtkQbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L294) · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L363)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
