# `xsat`

[English](../../en/commands/xsat.md)

直接读取 DIMACS 文件并求解，适合对已导出的 CNF 单独检查可满足性。

![单元子句强制 x₂ 为真 → x₁ ∨ ¬x₂ 强制 x₁ 为真 → 两次传播，无需决策](../figures/xsat.svg)

## 何时用

已从电路导出 CNF 时，可以单独检查这份公式有没有解。

## 快速上手

```abc
xsat examples/lab/tiny.cnf
```

输出示例

```text
==========================================[ BLACK MAGIC ]================================================
|                                |                                |                                     |
| - Restarts:                    | - Reduce Clause DB:            | - Minimize Asserting:               |
…
propagations  :          2
SATISFIABLE    Time =     0.00 sec
```

## 工作原理

样例的单子句 `2 0` 强制第二个变量为真，`1 -2 0` 随即强制第一个变量为真。因此统计显示两次传播、零次决策。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
xsat [-CILDE num] [-hv]<file>.cnf
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 0 |
| `-I num` | 子句检查次数上限 | 0 |
| `-L num` | 开始清理学习子句的初始阈值 | 0 |
| `-D num` | 清理学习子句时的阈值增量 | 0 |
| `-E num` | 清理学习子句所用的百分比 | 0 |
| `-h` | 显示命令用法 | — |
| `-v` | **不生效**。不改变输出的详细程度。 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L81) · [`Abc_CommandXSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L806)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [术语表](../glossary.md)
