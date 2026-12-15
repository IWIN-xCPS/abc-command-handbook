# `&sat3`

[English](../../en/commands/gia-sat3.md)

用 SAT3 求解 GIA。指定 `-s` 会逐个提取输出锥，入口只把分拆设置传给求解过程。

![GIA 的多个输出 → -s 逐个提取输出锥 → 分别提交 SAT3 查询](../figures/gia-sat3.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/pilot.blif
strash
&get
&sat3 -s
```

输出示例

```text
Output      0 : SATISFIABLE    Time =     0.00 sec
Output      1 : SATISFIABLE    Time =     0.00 sec
Output      2 : SATISFIABLE    Time =     0.00 sec
Total time =     0.00 sec
```

## 工作原理

三个输出各自都显示 `SATISFIABLE`，每次可以选不同的输入。若要同一个输入使三者同时为真，应先把输出取与。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&sat3 [-C num] [-sivh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | **不生效**。不能限制求解器的冲突次数。 | — |
| `-s` | 按输出拆分多输出差异电路 | 否 |
| `-i` | **不生效**。不会启用增量求解。要逐个检查输出，请用 `-s`。 | — |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

在这个三输出示例中，`&sat3 -i` 只给出一行 `Total`。用 `&sat3 -s` 才能分别看到输出 0、1、2 的结果。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L84) · [`Abc_CommandAbc9Sat3`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1109)

处理函数中出现的符号 · [`Gia_ManSat3Call`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L1111)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
