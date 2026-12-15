# `unfold2`

[English](../../en/commands/unfold2.md)

在时序 AIG 中提取尚未单列的约束。使用功能提取时，先将多个目标合并为单输出。

![单个时序目标 → 在一帧内提取 → 显式列出隐含约束](../figures/unfold2.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read folded.aig
unfold2
```

## 工作原理

虽然用法行出现 `-F`，实际分支固定使用一帧。可调的 `-C` 和 `-P` 分别限制 SAT 冲突次数和约束传播次数。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
unfold2 [-C num] [-P num] [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-C num` | SAT 求解的冲突次数上限 | 1000 |
| `-P num` | 约束传播次数上限 | 1000 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L89) · [`Abc_CommandUnfold2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L13)

处理函数中出现的符号 · [`Abc_NtkDarUnfold2`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L23) · [`Abc_NtkConstrNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abci/abciUnfold2.c#L92)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
