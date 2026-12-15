# `&glucose2`

[English](../../en/commands/gia-glucose2.md)

用第二套 Glucose 接口求解 CNF 或当前 GIA。

![子句或当前逻辑图 → 调用第二套 Glucose 接口 → 查看求解结论](../figures/gia-glucose2.svg)

## 何时用

可切换预处理并与 `&glucose` 对照。

## 快速上手

```abc
&glucose2 examples/lab/tiny.cnf
```

输出示例

```text
c Simplification removed 0 variables and 0 clauses.  Time =     0.00 sec
SATISFIABLE      Time =     0.00 sec
```

## 工作原理

`Simplification removed 0 variables and 0 clauses` 表示预处理未删去变量或子句。最终是否有解要看后面的 `SATISFIABLE`。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&glucose2 [-C num] [-pvh] <file.cnf>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | 冲突次数上限 | 0 |
| `-p` | 启用预处理 | 1 |
| `-v` | 输出详细程度 | 0 |
| `-h` | 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L60) · [`Abc_CommandGlucose`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L78)

处理函数中出现的符号 · [`Glucose_CreatePars`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L115) · [`Glucose2_SolveCnf`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L119) · [`Glucose2_SolveAig`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/sat/glucose2/AbcGlucoseCmd2.cpp#L129)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [术语表](../glossary.md)
