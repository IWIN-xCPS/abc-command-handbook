# `&solver`

[English](../../en/commands/gia-solver.md)

将当前 GIA 写入临时 AIGER 文件，把路径作为最后一个参数交给外部 solver。只在可信且支持该接口的环境使用。

![当前 GIA → 写出临时 AIGER → 把路径放在求解器参数末尾](../figures/gia-solver.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read examples/lab/and2.blif
strash
&get
&solver
```

## 工作原理

调用结束后接口会清除临时文件。若需要独立重现实验，应另存输入 AIG。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&solver <args>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L127) · [`CmdCommandSolver`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2876)

处理函数中出现的符号 · [`Gia_AigerWrite`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L2878)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
