# `&sat`

[English](../../en/commands/gia-sat.md)

对 GIA 的组合输出逐项检查能否置 1，适合处理多输出差异电路。

![二输入与门 → 两输入都置 1 → 找到满足赋值 · 二输入与门只有在输入 11 时才能输出 1。这一个见证足以判定可满足。](../figures/gia-sat.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/lab/and2.blif
strash
&get
&sat -v
```

输出示例

```text
SAT solver statistics:
CO =        1  AND =        1  Conf =   100  MinVar =  2000  MinCalls =   200
Unsat calls      0  (  0.00 %)   Ave conf =      0.0   Time =     0.00 sec (  0.00 %)
Sat   calls      1  (100.00 %)   Ave conf =      0.0   Time =     0.00 sec (  0.00 %)
Undef calls      0  (  0.00 %)   Ave conf =      0.0   Time =     0.00 sec (  0.00 %)
Total time =     0.00 sec
```

## 工作原理

本例统计有一次可满足调用和零次未决调用。多输出时还要核对各自的查询结果。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&sat [-JCRSN <num>] [-anmctxzvh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-J num` | SAT 求解器类型 | -1 |
| `-C num` | 每个节点的最大冲突次数 | 100 |
| `-R num` | 每个节点允许的最大重启次数 | 1 |
| `-S num` | 回收求解器所需的最小变量数 | 2000 |
| `-N num` | 回收求解器前的最少调用次数 | 200 |
| `-a` | 切换求解全部输出并保存反例 | 否 |
| `-n` | 切换非顺序回溯 | 是 |
| `-m` | 切换比较电路（miter）与一般电路模式 | circuit |
| `-t` | 切换电路求解器的学习功能 | 否 |
| `-c` | 切换是否使用基于电路的 SAT 求解器 | 否 |
| `-x` | 切换是否使用新求解器 | 否 |
| `-y` | 切换是否使用新求解器 | 否 |
| `-z` | 切换是否用常量 0 替代已证明的逻辑锥 | 否 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L87) · [`Abc_CommandAbc9Sat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1462)

处理函数中出现的符号 · [`Cbs2_ManSolveMiterNc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1464) · [`Cbs3_ManSolveMiterNc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1465) · [`Cec_ManSatSetDefaultParams`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1470) · [`Tas_ManSolveMiterNc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1576) · [`Cbs_ManSolveMiterNc`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1578)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
