# `&solver2`

[English](../../en/commands/gia-solver2.md)

把指定参数直接交给外部 solver。

![求解器参数 → 先查当前目录再查 PATH → 直接转交参数](../figures/gia-solver2.svg)

## 何时用

输入文件由调用方提供，命令不会导出当前图。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
&solver2 problem.cnf
```

## 工作原理

接口先在当前目录查找名为 `solver` 的程序，再查 PATH。查找失败时，求解器还没有读到输入。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

```text
&solver2 <args>
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-h` | 帮助记录 · 显示命令用法 | — |

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L128) · [`CmdCommandSolver2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/cmd/cmd.c#L3000)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [术语表](../glossary.md)
