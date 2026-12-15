# `l3s`

[English](../../en/commands/l3s.md)

把活性检查转成安全检查。多性质模式可保留各个活性目标的独立输出，便于定位失败性质。

![多个活性目标 → 转成安全性检查 → 保留独立的失败输出](../figures/l3s.svg)

## 何时用

示例准备步骤 · [`read`](read.md)

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
read properties.aig
l3s
```

## 工作原理

若只保留安全输出，`-l` 会忽略活性和公平性。选择 `-s` 则反过来忽略安全断言和假设。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
l3s [-1lsh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-1` | 假设所有循环均为自环，省去影子逻辑 | — |
| `-s` | 忽略安全性断言与假设 | — |
| `-l` | 忽略活性与公平性输出 | — |
| `-h` | 显示命令用法 | — |
| `-f` | 源码 · 本版进入非法分支并退出进程，避免使用 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/abcc/abcAbstract.c#L114) · [`Abc_CommandAbcLivenessToSafetyWithLTL`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2268)

处理函数中出现的符号 · [`Abc_NtkStrash`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2364) · [`Abc_NtkToDar`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2366) · [`Aig_ManRegNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2391) · [`Aig_ManPrintStats`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2532) · [`Saig_ManPiNum`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/proof/live/liveness.c#L2534)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [`read`](read.md) · [术语表](../glossary.md)
