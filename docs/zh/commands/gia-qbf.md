# `&qbf`

[English](../../en/commands/gia-qbf.md)

为单输出组合电路求一组参数，使其余输入取任意值时输出都为 1。前 P 个主输入作为待求参数。

![要求 p ∧ x 为 1 → 测试 x 为 0 → 没有通用的 p · x 为 0 时，无论 p 如何取值，输出都为 0。因此找不到对所有 x 都有效的 p。](../figures/gia-qbf.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&qbf -P 1
```

输出示例

```text
The problem is UNSAT after 0 iterations.  Time =     0.00 sec
```

## 工作原理

示例要求找到参数 p，让 `p AND x` 对任意 x 都为 1。取 x = 0 就能否决所有 p，因此结果是 `UNSAT`。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&qbf [-PICTK num] [-degcsvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 参数 p 的个数（须位于主输入序列开头） | -1 |
| `-I num` | 即使尚未求解也在指定迭代后退出 | 0 |
| `-C num` | 每个问题的冲突数上限 | 0 |
| `-T num` | 全局超时时间 | 0 |
| `-K num` | 输入位数（仅用于编码比较电路） | 0 |
| `-d` | 切换为导出取反 QBF 的 QDIMACS 文件并跳过求解 | 否 |
| `-e` | 切换为导出原始 QBF 的 QDIMACS 文件并跳过求解 | 否 |
| `-g` | 切换是否使用 Gilles Audemard 和 Laurent Simon 开发的 Glucose 3.0 | 否 |
| `-c` | 切换使用 Armin Biere 开发的 CaDiCaL | 否 |
| `-s` | 仅在找到解时打印 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L91) · [`Abc_CommandAbc9Qbf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1902)

处理函数中出现的符号 · [`Gia_QbfDumpFile`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1904) · [`Gia_QbfDumpFileInv`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1905) · [`Gia_QbfSolve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1906)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
