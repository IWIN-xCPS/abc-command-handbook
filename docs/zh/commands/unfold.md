# `unfold`

[English](../../en/commands/unfold.md)

从差异逻辑中识别隐含约束，恢复为独立输出，便于检查约束与目标的分界。

![带隐含约束的比较电路 → 提取约束条件 → 单列为约束输出](../figures/unfold.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read folded.aig
unfold
```

## 工作原理

对于只有一个输出的组合 miter，入口会单独走组合约束提取路径。若组合图有多个输出，需先确认它们能否合并为一个目标。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
unfold [-FCP num] [-savh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-F num` | 考虑的时间帧数上限 | 1 |
| `-C num` | SAT 求解的冲突次数上限 | 1000 |
| `-P num` | 约束传播次数上限 | 1000 |
| `-s` | 切换检测结构约束 | 否 |
| `-a` | 切换快速蕴含检测 | 是 |
| `-v` | 切换详细输出 | 否 |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L87) · [`Abc_CommandUnfold`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L639)

处理函数中出现的符号 · [`Abc_NtkDarUnfold`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L649) · [`Gia_ManDupWithConstr`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L723) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L725) · [`Gia_ManFromAigSimple`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L726) · [`Aig_ManStop`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L727)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
