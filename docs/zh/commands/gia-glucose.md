# `&glucose`

[English](../../en/commands/gia-glucose.md)

用 Glucose 求解 DIMACS CNF，省略文件时处理当前 GIA。

![DIMACS CNF 或 GIA → 调用 Glucose → 查看可满足性状态 · 在 tiny.cnf 中，单子句固定 x₂，另一个子句随之要求 x₁ 也为 1。](../figures/gia-glucose.svg)

## 何时用

可限制冲突数或导出 CNF。

## 快速上手

```abc
&glucose examples/lab/tiny.cnf
```

输出示例

```text
c Simplification removed 0 variables and 0 clauses.  Time =     0.01 sec
SATISFIABLE      Time =     0.01 sec
```

## 工作原理

试例 `tiny.cnf` 的单文字子句 `2 0` 要求变量 2 为真，于是 `1 -2 0` 又要求变量 1 为真。两者同时为真就能解释 `SATISFIABLE`。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&glucose [-C num] [-pdvh] <file.cnf>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 0 |
| `-p` | 启用预处理 | 1 |
| `-d` | 启用预处理后的 CNF 导出 | 0 |
| `-v` | 输出详细程度 | 0 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L60) · [`Abc_CommandGlucose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L78)

处理函数中出现的符号 · [`Glucose_CreatePars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L119) · [`Glucose_SolveCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L123) · [`Glucose_SolveAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose/AbcGlucoseCmd.cpp#L133)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [术语表](../glossary.md)
