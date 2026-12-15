# `&satenum`

[English](../../en/commands/gia-satenum.md)

枚举组合差异电路的可满足赋值。为能产生大量反例的设计设定时间或冲突预算。

![要求 a ∧ b 为 1 → 只有 11 满足 → 排除 11 后再求解 · 用 ¬a ∨ ¬b 排除 11 后，与门不可能再为 1，因此只枚举到一个满足赋值。](../figures/gia-satenum.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&satenum
```

输出示例

```text
Enumerated the complete set of 1 assignments.  Time =     0.00 sec
```

## 工作原理

每找到一个解就需要排除已见赋值。两输入与只有两位同时为 1 时满足，因此总数为一。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&satenum [-CT <num>] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 每个节点的最大冲突次数 | 0 |
| `-T num` | 全局超时时间 | 0 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L88) · [`Abc_CommandAbc9SatEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1629)

处理函数中出现的符号 · [`Gia_ManSatEnum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1631)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
