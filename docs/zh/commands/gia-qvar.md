# `&qvar`

[English](../../en/commands/gia-qvar.md)

保留前 P 个输入作为参数，对其余输入取余因子。对余因子求或得到存在量化，求与得到全称量化。

![保留参数 p → 分别固定 x 的两种取值 → 合并余因子 · 对两个余因子取或得到存在量化结果，取与得到全称量化结果。](../figures/gia-qvar.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&qvar -P 1 -e
&print_truth
```

输出示例

```text
Output        0 : 0xA
```

## 工作原理

示例对 `p AND x` 消去 x，两个余因子是 0 和 p。`-e` 取或得到 p，所以 `0xA` 的四个位只随第一个输入交替变化。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&qvar [-P num] [-uevh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-P num` | 参数 p 的个数（须位于主输入序列开头） | -1 |
| `-u` | 切换对余因子求与（全称量化） | 否 |
| `-e` | 切换对余因子求或（存在量化） | 否 |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L165) · [`Abc_CommandAbc9QVar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4740)

处理函数中出现的符号 · [`Gia_QbfQuantifyAll`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcLogic.c#L4742)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
