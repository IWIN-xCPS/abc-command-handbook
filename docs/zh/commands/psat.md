# `psat`

[English](../../en/commands/psat.md)

把组合 AIG 的满足性问题按分区处理，便于试验分区规模对求解的影响。

![组合 AIG → 按规模划分子问题 → 分区求解 SAT](../figures/psat.svg)

## 何时用

本例在普通工作区的与反相图（AIG）上操作。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
psat
```

输出示例

```text
Partitioning derived 1 partitions. Time =     0.00 sec
Partions were transformed into AIGs. Time =     0.00 sec
   0 : Aig =      1. Vs =       6. RootCs =       5. LearnCs =      0. Time =     0.02 sec
SATISFIABLE    Time =     0.02 sec
```

## 工作原理

示例只生成一个分区，因此没有跨区协调的开销。要研究分区效果，可换大电路并调整 `-P`。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
psat [-APC num] [-psvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-A num` | 分区算法 | 0 |
| `-P num` | 分区大小上限 | 10000 |
| `-C num` | 冲突次数上限 | 1000000 |
| `-p` | 对齐 SAT 变量的极性 | 是 |
| `-s` | 对每个分区分别执行逻辑综合 | 否 |
| `-v` | 打印详细信息 | 是 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L86) · [`Abc_CommandPSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1305)

处理函数中出现的符号 · [`Abc_NtkPartitionedSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1319) · [`Abc_NtkVerifySimulatePattern`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1405) · [`Abc_NtkMiterSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1407)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [术语表](../glossary.md)
