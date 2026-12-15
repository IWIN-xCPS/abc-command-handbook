# `&gprove`

[English](../../en/commands/gia-gprove.md)

对每组性质输出分别执行验证命令。本版处理带反例的组时可能异常退出，示例使用不产生反例的安全电路。

![性质输出 → 按性质分组 → 逐组验证 · 此版本遇到含反例的组时可能异常退出。](../figures/gia-gprove.svg)

## 何时用

本例先将电路转成与反相图（AIG），再送入 GIA 工作区。

示例准备步骤 · [`read`](read.md) → [`strash`](strash.md) → [`&get`](gia-get.md)

## 快速上手

```abc
read examples/flows/safe.blif
strash
&get
&gprove -G 1 -S &bmc
```

输出示例

```text
RUNNING MultiProve: Group size = 1. Command line = "&bmc".
GROUP    0 :    0 <= PoId <    1 : SUMMARY:  Properties =      1. UNSAT =      0. SAT =      0. UNDEC =      1.
Command time =     0.00 sec
Total time   =     0.00 sec
```

## 工作原理

示例的 `UNDEC = 1` 表示唯一的性质仍未判定。组大小超过 1 时需要逐输出的状态数组，本版帮助只列出 `bmc3` 和 `pdr` 支持这种模式。

组合等价验证把对应输出的差异组成一个查询。能使差异为真的输入就是反例。

## 参数

```text
&gprove [-GS num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-G num` | 每组输出数量 | 1 |
| `-S str` | 对每组执行的命令行 | 无 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对端口对应关系。达到资源上限时只能保留未决结论。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L134) · [`Abc_CommandAbc9GroupProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3967)

处理函数中出现的符号 · [`Gia_ManGroupProve`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcVerify.c#L3969)

[`cec`](cec.md) · [`miter`](miter.md) · [`sat`](sat.md) · [`read`](read.md) · [`strash`](strash.md) · [`&get`](gia-get.md) · [术语表](../glossary.md)
