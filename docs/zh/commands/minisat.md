# `minisat`

[English](../../en/commands/minisat.md)

从 ABC 调用 MiniSat，判断一组布尔约束能否同时成立。

## 何时用

想试试相近的操作，可以看 [`sat`](sat.md)。

## 快速上手

这个入口暂时无法完成上述操作。

## 工作原理

此入口立即以错误码 1 返回。不要把命令返回码与 `print_status` 中表示不可满足的求解状态 1 混为一谈。

SAT 查询寻找能同时满足全部约束的赋值。若查询编码了坏状态，可满足赋值就给出触发条件。

## 参数

没有单独列出的短选项。

## 易错点

先说清目标极性和量词。UNSAT 的含义取决于实际编码的公式，超时仍属未决。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L75) · [`Abc_CommandMinisat`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcSat.c#L421)

[`sat`](sat.md) · [`miter`](miter.md) · [`write_cnf`](write_cnf.md) · [术语表](../glossary.md)
