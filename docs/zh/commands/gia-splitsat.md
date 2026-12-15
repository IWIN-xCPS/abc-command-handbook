# `&splitsat`

[English](../../en/commands/gia-splitsat.md)

对 CNF 随机选择划分变量并分支求解，比较不同随机种子对搜索的影响。

![CNF 子句 → 随机选择划分变量 → 分正负两支求解](../figures/gia-splitsat.svg)

## 何时用

一个 SAT 问题求解很慢时，试试先固定少量变量，把它拆成几个子问题。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&splitsat examples/lab/tiny.cnf
```

## 工作原理

选 k 个不同变量并穷举它们的赋值，最多得到 2 的 k 次方个子问题。分支之间的难度可能相差很大。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&splitsat [-BENVTPIS num] [-pvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-B num` | 首个参与划分的 CNF 变量 | 0 |
| `-E num` | 最后一个参与划分的 CNF 变量 | 1000000000 |
| `-N num` | 参与划分的 CNF 变量数 | 10 |
| `-V num` | 变量取值，0、1 或 2（任意） | 2 |
| `-T num` | 每个子问题的运行时限，单位为秒 | 5 |
| `-P num` | 并发进程数 | 1 |
| `-I num` | 最大迭代次数，0 表示不限 | 1 |
| `-S num` | 生成余因子的随机种子 | 0 |
| `-p` | 切换是否使用 SatELite 预处理 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L89) · [`Abc_CommandAbc9SplitSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1696)

处理函数中出现的符号 · [`Cnf_SplitSat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1698)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [术语表](../glossary.md)
