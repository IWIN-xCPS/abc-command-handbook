# `inv_put`

[English](../../en/commands/inv_put.md)

把普通工作区中的网络解释为候选不变式。

![普通网络 → 将逻辑解释为子句 → 候选不变式](../figures/inv_put.svg)

## 何时用

与目标设计的状态位对应后还需进行归纳检查。

## 快速上手

**用法示意**　请按你的设计和输入文件调整。

```text
inv_put
```

## 工作原理

候选网络的输入顺序需要与被验证设计的寄存器顺序对应。导入之后执行 `inv_check`。

时序验证从初始寄存器状态出发，沿转移关系检查坏输出。有限帧展开寻找短反例，归纳证明则需要覆盖后续所有步。

## 参数

```text
inv_put [-vh]
```

| 参数 | 作用 | 帮助默认值 |
| --- | --- | --- |
| `-v` | **不生效**。不改变输出的详细程度。 | — |
| `-h` | 显示命令用法 | — |

## 易错点

核对初始状态、约束和坏输出极性。在帧数上限内没有反例仍可能在后面失败。

## 源码与延伸阅读

[注册位置](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L104) · [`Abc_CommandInvPut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1968)

处理函数中出现的符号 · [`Wlc_NtkGetPut`](https://github.com/berkeley-abc/abc/blob/564d3abc8d9b6d68d37e4a588318a4a951d14708/src/base/wlc/wlcCom.c#L1970)

[`pdr`](pdr.md) · [`bmc`](bmc.md) · [`dsec`](dsec.md) · [术语表](../glossary.md)
