# `l2s`

[English](../../en/commands/l2s.md)

用额外输入和影子寄存器记录候选循环，将活性违例转成可由安全验证器检查的目标。

![保存候选起点 → 继续跟踪状态 → 再次回到保存的状态 · 状态重复使路径有机会成环。安全监视器还要检查环上的活性和公平性条件，单凭重复不能判定违例。](../figures/l2s.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read properties.aig
l2s
```

## 工作原理

`-1` 假定所有循环都是自环，因而省去影子逻辑。如果可能出现长度大于一的循环，就不应采用这一假设。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
l2s [-1lsh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-1` | 假设所有循环均为自环，省去影子逻辑 | — |
| `-s` | 忽略安全性断言与假设 | — |
| `-l` | 忽略活性与公平性输出 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L112) · [`Abc_CommandAbcLivenessToSafety`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1254)

处理函数中出现的符号 · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1329) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1331) · [`Aig_ManRegNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1358) · [`Aig_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1527) · [`Saig_ManPiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L1529)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
